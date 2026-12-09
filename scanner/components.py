"""Find repeated structures (product cards, list rows) and describe each one as a component.

Without this, a page with six product cards scans as six copies of every element, each with a per-item
locator (`add-to-cart-sauce-labs-backpack`, `text="$29.99"`). A component is instead:
  - a root locator that matches every instance and nothing else (`data-test="inventory-item"`), and
  - locators resolved *inside* one instance that are the same for every instance (`role=button`).

Detection: sibling elements with the same tag skeleton (SHAPE_DEPTH levels deep, ignoring text and
attribute values) form a group if there are at least MIN_INSTANCES of them and each contains at least
MIN_ELEMENTS scanned elements. That second rule keeps simple repeats (a list of single links) flat.
When groups nest, the outermost one wins.

Inside a component the root already narrows the search, so a bare role (`role=button`) is preferred
over role + name: names are copy that varies per item or changes with state ("Add to cart" -> "Remove").
A candidate is kept only if it finds exactly one element in *every* instance. As in the flat scanner,
XPath and nth() are never generated.
"""

from __future__ import annotations

import re
from collections import Counter

from playwright.sync_api import Locator, Page

from framework.locator_spec import LocatorSpec
from scanner.extract import COMPONENT_ATTR, SCAN_ATTR
from scanner.models import ComponentSuggestion, ElementInfo, LocatorSuggestion
from scanner.rank import (
    MAX_FALLBACKS,
    ROLE_SUFFIX,
    ROLES_WITHOUT_MEANING,
    build_candidates,
    is_interactive,
    to_snake,
)

MIN_INSTANCES = 2
MIN_ELEMENTS = 2
SHAPE_DEPTH = 2
COMPONENT_SUFFIX = {**ROLE_SUFFIX, "img": "image"}
IMPLICIT_ROLE = {"li": "listitem", "tr": "row", "article": "article"}
_SIMPLE_CLASS = re.compile(r"^[A-Za-z_][\w-]*$")

# Runs in the browser after collect_elements has marked elements with SCAN_ATTR. Marks every instance
# root with COMPONENT_ATTR="<group>:<instance>" and returns facts about each group.
_FIND_GROUPS_JS = """
([scanAttr, compAttr, minInstances, minElements, depth]) => {
  const shape = (el, d) => el.tagName +
    (d > 0 && el.children.length ? '(' + [...el.children].map((c) => shape(c, d - 1)).join(',') + ')' : '');
  const marked = (el) => [...el.querySelectorAll(`[${scanAttr}]`)];
  const groups = [];
  for (const parent of document.querySelectorAll('body, body *')) {
    if (parent.children.length < minInstances) continue;
    const byShape = new Map();
    for (const child of parent.children) {
      const key = shape(child, depth);
      if (!byShape.has(key)) byShape.set(key, []);
      byShape.get(key).push(child);
    }
    for (const members of byShape.values()) {
      if (members.length >= minInstances && members.every((m) => marked(m).length >= minElements)) {
        groups.push(members);
      }
    }
  }
  const roots = groups.flat();
  const outermost = groups.filter((g) => !g.some((el) => roots.some((r) => r !== el && r.contains(el))));
  const simple = /^[A-Za-z_][\\w-]*$/;
  return outermost.map((members, g) => {
    members.forEach((el, i) => el.setAttribute(compAttr, `${g}:${i}`));
    const first = members[0];
    const testIds = {};
    for (const a of first.getAttributeNames()) {
      if (/^data-(testid|test|qa|cy)$/.test(a) && members.every((m) => m.getAttribute(a) === first.getAttribute(a))) {
        testIds[a] = first.getAttribute(a);
      }
    }
    // For each scanned element of the first instance: the classes of its nearest classed ancestor
    // inside the root (for `.ancestor-class tag` locators), and whether it wraps other scanned elements.
    const firstInfo = {};
    for (const el of marked(first)) {
      let anc = el.parentElement;
      while (anc && anc !== first && ![...anc.classList].some((c) => simple.test(c))) anc = anc.parentElement;
      const ancClasses = anc && anc !== first ? [...anc.classList].filter((c) => simple.test(c)) : [];
      firstInfo[el.getAttribute(scanAttr)] = {
        class_paths: ancClasses.map((c) => `.${c} ${el.tagName.toLowerCase()}`),
        container: marked(el).length > 0,
      };
    }
    const parent = first.parentElement;
    return {
      tag: first.tagName.toLowerCase(),
      role: first.getAttribute('role'),
      classes: [...first.classList].filter((c) => simple.test(c) && members.every((m) => m.classList.contains(c))),
      test_ids: testIds,
      parent_id: parent && parent.id && simple.test(parent.id) ? parent.id : null,
      parent_test_ids: Object.fromEntries(
        parent.getAttributeNames().filter((a) => /^data-(testid|test|qa|cy)$/.test(a)).map((a) => [a, parent.getAttribute(a)])),
      root_scan_ids: members.map((m) => m.getAttribute(scanAttr)).filter((x) => x !== null),
      instances: members.map((m) => marked(m).map((e) => e.getAttribute(scanAttr))),
      first: firstInfo,
    };
  });
}
"""

# For each element a locator matched: the instance it's in (nearest marked root) and its scan id.
_HITS_JS = """
(els, [compAttr, scanAttr]) => els.map((e) => {
  const root = e.closest(`[${compAttr}]`);
  return [root ? root.getAttribute(compAttr) : null, e.getAttribute(scanAttr)];
})
"""


def instance_hits(roots: Locator, spec: LocatorSpec) -> list[tuple[str | None, str | None]]:
    """(instance mark, scan id) for every element `spec` matches inside any of `roots`."""
    return [tuple(hit) for hit in spec.resolve(roots).evaluate_all(_HITS_JS, [COMPONENT_ATTR, SCAN_ATTR])]


def hits_per_instance(roots: Locator, spec: LocatorSpec, instance_marks: list[str]) -> list[int]:
    """How many elements `spec` matches inside each instance, in instance order."""
    counts = Counter(mark for mark, _ in instance_hits(roots, spec))
    return [counts.get(mark, 0) for mark in instance_marks]


def _matches_exactly(page: Page, spec: LocatorSpec, marks: set[str]) -> bool:
    """True if spec matches the instance roots and nothing else."""
    found = spec.resolve(page).evaluate_all("(els, a) => els.map((e) => e.getAttribute(a))", COMPONENT_ATTR)
    return len(found) == len(marks) and set(found) == marks


def _root_candidates(group: dict) -> list[LocatorSpec]:
    tag = group["tag"]
    candidates = [LocatorSpec("test_id", v, attribute=a) for a, v in group["test_ids"].items()]
    role = group["role"] or IMPLICIT_ROLE.get(tag)
    if role:
        candidates.append(LocatorSpec("role", role))
    candidates += [LocatorSpec("css", f"{tag}.{c}") for c in group["classes"]]
    candidates += [LocatorSpec("css", f'[{a}="{v}"] > {tag}') for a, v in group["parent_test_ids"].items()]
    if group["parent_id"]:
        candidates.append(LocatorSpec("css", f"#{group['parent_id']} > {tag}"))
    return candidates


def _slot_candidates(el: ElementInfo, class_paths: list[str]) -> list[LocatorSpec]:
    """Candidates in component priority order: test id, bare role, then the flat scanner's order, then classes."""
    flat = build_candidates(el)
    ordered = [c for c in flat if c.strategy == "test_id"]
    if el.role and el.role not in ROLES_WITHOUT_MEANING:
        ordered.append(LocatorSpec("role", el.role))
    ordered += [c for c in flat if c.strategy != "test_id"]
    ordered += [LocatorSpec("css", f"{el.tag}.{c}") for c in el.classes if _SIMPLE_CLASS.match(c)]
    ordered += [LocatorSpec("css", path) for path in class_paths]
    seen, unique = set(), []
    for spec in ordered:
        if repr(spec) not in seen:
            seen.add(repr(spec))
            unique.append(spec)
    return unique


def _slot_name(el: ElementInfo, spec: LocatorSpec, valid: list[LocatorSpec], prefix: str) -> str:
    """'price' for data-test="inventory-item-price" in component 'inventory_item'; 'add_to_cart_button'
    for a bare role=button whose name is the same in every instance."""
    named_role = next((s for s in valid if s.strategy == "role" and s.name), None)
    if spec.strategy == "test_id":
        base = to_snake(spec.value)
    elif named_role:
        base = to_snake(named_role.name)
    elif spec.strategy in ("label", "placeholder", "text"):
        base = to_snake(spec.value)
    elif spec.strategy == "css":
        classes = re.findall(r"\.([\w-]+)", spec.value)
        base = to_snake(classes[-1]) if classes else ""
    else:
        base = ""
    if base.startswith(prefix + "_"):
        base = base[len(prefix) + 1 :]
    elif base == prefix:
        base = ""
    suffix = COMPONENT_SUFFIX.get(el.role or "", "")
    if suffix and not base.endswith(suffix):
        base = f"{base}_{suffix}" if base else suffix
    return base or el.tag


def _component_name(group: dict) -> str:
    if group["test_ids"]:
        return to_snake(next(iter(group["test_ids"].values())))
    if group["classes"]:
        return to_snake(group["classes"][0])
    return f"{group['tag']}_item"


def _free(base: str, taken: set[str]) -> str:
    name, counter = base, 2
    while name in taken:
        name, counter = f"{base}_{counter}", counter + 1
    taken.add(name)
    return name


def find_components(page: Page, elements: list[ElementInfo]) -> tuple[list[ComponentSuggestion], set[str]]:
    """Group repeated structures. Returns the components and the scan ids they absorbed (root included).

    Expects collect_elements to have marked the page; leaves COMPONENT_ATTR marks for clear_marks.
    """
    by_id = {el.scan_id: el for el in elements}
    groups = page.evaluate(_FIND_GROUPS_JS, [SCAN_ATTR, COMPONENT_ATTR, MIN_INSTANCES, MIN_ELEMENTS, SHAPE_DEPTH])
    components: list[ComponentSuggestion] = []
    absorbed: set[str] = set()
    names: set[str] = set()
    for g, group in enumerate(groups):
        marks = [f"{g}:{i}" for i in range(len(group["instances"]))]
        roots_ok = [spec for spec in _root_candidates(group) if _matches_exactly(page, spec, set(marks))]
        if not roots_ok:
            continue  # no locator for "all the cards and only them": leave the elements flat
        name = _free(_component_name(group), names)
        component = ComponentSuggestion(name, roots_ok[0], len(marks), root_fallbacks=roots_ok[1 : 1 + MAX_FALLBACKS])
        roots = page.locator(f'[{COMPONENT_ATTR}^="{g}:"]')
        slot_names: set[str] = set()
        for scan_id in group["instances"][0]:
            el, info = by_id.get(scan_id), group["first"].get(scan_id, {})
            if el is None or (info.get("container") and not is_interactive(el)):
                continue  # wrappers like a card's description block: their children are the useful parts
            valid = [spec for spec in _slot_candidates(el, info.get("class_paths", []))
                     if _valid_slot(roots, spec, marks, scan_id)]
            if not valid:
                label = f"{el.tag} {el.accessible_name or el.text or ''}".strip()
                if label not in component.skipped:
                    component.skipped.append(label)
                continue
            slot = _free(_slot_name(el, valid[0], valid, name), slot_names)
            component.locators.append(LocatorSuggestion(slot, valid[0], unique=True,
                                                        fallbacks=valid[1 : 1 + MAX_FALLBACKS]))
        if not component.locators:
            continue
        components.append(component)
        absorbed |= {i for instance in group["instances"] for i in instance} | set(group["root_scan_ids"])
    return components, absorbed


def _valid_slot(roots: Locator, spec: LocatorSpec, marks: list[str], scan_id: str) -> bool:
    """Exactly one match in every instance, and in the first instance it's the element we're naming."""
    hits = instance_hits(roots, spec)
    if sorted(mark for mark, _ in hits) != sorted(marks):
        return False
    return dict(hits).get(marks[0]) == scan_id
