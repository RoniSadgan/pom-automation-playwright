"""Find repeated structures (product cards, list rows) and describe each one as a component.

Without this, a page with six product cards scans as six copies of every element, each with a per-item
locator (`add-to-cart-sauce-labs-backpack`, `text="$29.99"`). A component is instead:
  - a root locator that matches every instance and nothing else (`data-test="inventory-item"`), and
  - locators resolved *inside* one instance that are the same for every instance (`role=button`).

Detection: among the children of one parent that contain scanned elements, siblings are clustered by
`cluster_siblings`. Two siblings belong together if they have the same tag and either share a root test id
value (`data-test="product"`) or have similar structure: the Jaccard similarity of their tag paths
(SHAPE_DEPTH levels deep, ignoring text and attribute values) plus root classes is at least SIMILARITY.
So a card with an extra badge, or one missing its button, stays in its group. A cluster is a group if
it has at least MIN_INSTANCES members and its median member contains at least MIN_ELEMENTS scanned
elements. That second rule keeps simple repeats (a list of single links) flat.
When groups nest, the outermost one wins.

Inside a component the root already narrows the search, so a bare role (`role=button`) is preferred
over role + name: names are copy that varies per item or changes with state ("Add to cart" -> "Remove").
Candidates come from the elements of every instance, not just the first, so an element missing from
the first card is still found. A candidate is kept if it finds at most one element in every instance,
finds one in at least MIN_SLOT_INSTANCES instances, and none of them is already claimed by another
locator. Of the kept candidates, the best-priority one decides *which* elements the slot is; a weaker
candidate replaces it only if it finds all of those and more (`span.price` in every card when the test id
is missing from one). A slot found in fewer than all instances is `optional`, with `present_in`.

Requiring MIN_SLOT_INSTANCES (2) instances is what keeps per-item values out: a product name or a
per-product test id exists in one card only. The trade-off is that an element in exactly one card
(the only "Sale" badge on the page) can't be told apart from per-item content, so it's skipped.
As in the flat scanner, XPath and nth() are never generated.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Callable
from statistics import median

from playwright.sync_api import Locator, Page

from framework.locator_spec import LocatorSpec
from scanner.extract import COMPONENT_ATTR, SCAN_ATTR, SIBLING_ATTR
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
MIN_SLOT_INSTANCES = 2
SHAPE_DEPTH = 3
SIMILARITY = 0.6
COMPONENT_SUFFIX = {**ROLE_SUFFIX, "img": "image"}
IMPLICIT_ROLE = {"li": "listitem", "tr": "row", "article": "article"}
_SIMPLE_CLASS = re.compile(r"^[A-Za-z_][\w-]*$")

# Runs in the browser after collect_elements has marked elements with SCAN_ATTR. For every parent with at
# least MIN_INSTANCES children that contain scanned elements, marks those children with
# SIBLING_ATTR="<parent>:<child>" and returns structural features of each one for cluster_siblings.
_SIBLINGS_JS = """
([scanAttr, siblingAttr, minInstances, depth]) => {
  const simple = /^[A-Za-z_][\\w-]*$/;
  const testIdAttr = /^data-(testid|test|qa|cy)$/;
  const paths = (el, prefix, d, out) => {
    const p = prefix + el.tagName.toLowerCase();
    out.add(p);
    if (d > 0) for (const c of el.children) paths(c, p + '>', d - 1, out);
    return out;
  };
  const parents = [];
  for (const parent of document.querySelectorAll('body, body *')) {
    const kids = [...parent.children].filter((c) => c.querySelector(`[${scanAttr}]`));
    if (kids.length < minInstances) continue;
    const p = parents.length;
    parents.push(kids.map((c, i) => {
      c.setAttribute(siblingAttr, `${p}:${i}`);
      return {
        tag: c.tagName.toLowerCase(),
        test_ids: Object.fromEntries(c.getAttributeNames().filter((a) => testIdAttr.test(a)).map((a) => [a, c.getAttribute(a)])),
        classes: [...c.classList].filter((x) => simple.test(x)),
        paths: [...paths(c, '', depth, new Set())],
        marked: c.querySelectorAll(`[${scanAttr}]`).length,
      };
    }));
  }
  return parents;
}
"""

# Takes the clusters that passed the size rules, as lists of SIBLING_ATTR values. Keeps the outermost
# ones, marks every instance root with COMPONENT_ATTR="<group>:<instance>", removes the SIBLING_ATTR
# marks, and returns facts about each group's roots.
_GROUPS_JS = """
([scanAttr, compAttr, siblingAttr, clusters]) => {
  const marked = (el) => [...el.querySelectorAll(`[${scanAttr}]`)];
  const simple = /^[A-Za-z_][\\w-]*$/;
  const groups = clusters.map((ids) => ids.map((id) => document.querySelector(`[${siblingAttr}="${id}"]`)));
  document.querySelectorAll(`[${siblingAttr}]`).forEach((el) => el.removeAttribute(siblingAttr));
  const roots = groups.flat();
  const outermost = groups.filter((g) => !g.some((el) => roots.some((r) => r !== el && r.contains(el))));
  return outermost.map((members, g) => {
    members.forEach((el, i) => el.setAttribute(compAttr, `${g}:${i}`));
    const first = members[0];
    const testIds = {};
    for (const a of first.getAttributeNames()) {
      if (/^data-(testid|test|qa|cy)$/.test(a) && members.every((m) => m.getAttribute(a) === first.getAttribute(a))) {
        testIds[a] = first.getAttribute(a);
      }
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
    };
  });
}
"""


# Runs on a component's roots (in instance order). For each instance, the scan ids inside it; for each of
# those elements, the classes of its nearest classed ancestor inside its root (for `.ancestor-class tag`
# locators) and whether it wraps other scanned elements.
_INSTANCES_JS = """
(roots, scanAttr) => {
  const simple = /^[A-Za-z_][\\w-]*$/;
  const marked = (el) => [...el.querySelectorAll(`[${scanAttr}]`)];
  const info = {};
  const instances = roots.map((root) => marked(root).map((el) => {
    let anc = el.parentElement;
    while (anc && anc !== root && ![...anc.classList].some((c) => simple.test(c))) anc = anc.parentElement;
    const ancClasses = anc && anc !== root ? [...anc.classList].filter((c) => simple.test(c)) : [];
    const id = el.getAttribute(scanAttr);
    info[id] = {class_paths: ancClasses.map((c) => `.${c} ${el.tagName.toLowerCase()}`), container: marked(el).length > 0};
    return id;
  }));
  return {instances, info};
}
"""

Hits = list[tuple[str | None, str | None]]


def describe_instances(roots: Locator) -> tuple[list[list[str]], dict[str, dict]]:
    """For roots marked with COMPONENT_ATTR: the scan ids in each instance, and details per scan id."""
    data = roots.evaluate_all(_INSTANCES_JS, SCAN_ATTR)
    return data["instances"], data["info"]


def _features(sibling: dict) -> set[str]:
    return set(sibling["paths"]) | {f".{c}" for c in sibling["classes"]}


def similarity(a: dict, b: dict) -> float:
    """Jaccard similarity of two siblings' tag paths plus root classes (1.0 = same structure)."""
    fa, fb = _features(a), _features(b)
    return len(fa & fb) / len(fa | fb) if fa | fb else 1.0


def _belongs(sibling: dict, members: list[dict], threshold: float) -> bool:
    if sibling["tag"] != members[0]["tag"]:
        return False
    own_ids = set(sibling["test_ids"].items())
    if own_ids and all(own_ids & set(m["test_ids"].items()) for m in members):
        return True  # same root test id as every member: the page itself says they're the same thing
    return sum(similarity(sibling, m) for m in members) / len(members) >= threshold


def cluster_siblings(siblings: list[dict], threshold: float = SIMILARITY) -> list[list[int]]:
    """Cluster one parent's children into likely instances of the same structure.

    Each sibling is {tag, test_ids, classes, paths}. Greedy and order-stable: a sibling joins the first
    cluster it belongs to (same tag, and a test id shared with every member or an average similarity
    to the members of at least `threshold`), otherwise starts a new one. Returns lists of indexes.
    """
    clusters: list[list[int]] = []
    for i, sibling in enumerate(siblings):
        for cluster in clusters:
            if _belongs(sibling, [siblings[j] for j in cluster], threshold):
                cluster.append(i)
                break
        else:
            clusters.append([i])
    return clusters


def _is_group(members: list[dict]) -> bool:
    return len(members) >= MIN_INSTANCES and median(m["marked"] for m in members) >= MIN_ELEMENTS


def _find_groups(page: Page) -> list[dict]:
    parents = page.evaluate(_SIBLINGS_JS, [SCAN_ATTR, SIBLING_ATTR, MIN_INSTANCES, SHAPE_DEPTH])
    clusters = [
        [f"{p}:{i}" for i in cluster]
        for p, siblings in enumerate(parents)
        for cluster in cluster_siblings(siblings)
        if _is_group([siblings[i] for i in cluster])
    ]
    return page.evaluate(_GROUPS_JS, [SCAN_ATTR, COMPONENT_ATTR, SIBLING_ATTR, clusters])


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
    if _is_custom_element(tag):
        # <app-article-preview>, <product-card>: a component's own tag, named for exactly this purpose.
        candidates.append(LocatorSpec("css", tag))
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


def _is_custom_element(tag: str) -> bool:
    """Custom element names (web components, Angular/Vue components) must contain a hyphen."""
    return "-" in tag


def _component_name(group: dict) -> str:
    if group["test_ids"]:
        return to_snake(next(iter(group["test_ids"].values())))
    if _is_custom_element(group["tag"]):
        return to_snake(group["tag"])  # app-article-preview -> app_article_preview
    if group["classes"]:
        return to_snake(group["classes"][0])
    return f"{to_snake(group['tag'])}_item"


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
    components: list[ComponentSuggestion] = []
    absorbed: set[str] = set()
    names: set[str] = set()
    for g, group in enumerate(_find_groups(page)):
        marks = [f"{g}:{i}" for i in range(len(group["instances"]))]
        roots_ok = [spec for spec in _root_candidates(group) if _matches_exactly(page, spec, set(marks))]
        if not roots_ok:
            continue  # no locator for "all the cards and only them": leave the elements flat
        name = _free(_component_name(group), names)
        component = ComponentSuggestion(name, roots_ok[0], len(marks), root_fallbacks=roots_ok[1 : 1 + MAX_FALLBACKS])
        roots = page.locator(f'[{COMPONENT_ATTR}^="{g}:"]')
        instances, info = describe_instances(roots)
        component.locators, component.skipped = build_slots(roots, marks, instances, info, by_id, name)
        if not component.locators:
            continue
        components.append(component)
        absorbed |= {i for instance in group["instances"] for i in instance} | set(group["root_scan_ids"])
    return components, absorbed


def build_slots(roots: Locator, marks: list[str], instances: list[list[str]], info: dict[str, dict],
                by_id: dict[str, ElementInfo], prefix: str, claimed: set[str] = frozenset(),
                min_instances: int = MIN_SLOT_INSTANCES, allow: Callable[[LocatorSpec], bool] | None = None,
                ) -> tuple[list[LocatorSuggestion], list[str]]:
    """Locators inside one component, aggregated across every instance. Returns them plus the labels of
    elements with no locator shared by `min_instances` instances.

    State scans (scanner.states) pass min_instances=1 and an `allow` filter (content-based strategies only),
    because an element revealed in one card can't be compared across cards.

    `roots` must be the instance roots marked with COMPONENT_ATTR values `marks`, and `instances` the scan ids
    in each (from describe_instances). `claimed` are scan ids existing locators already find (pom-scan
    --verify): those elements are not suggested again, and no new locator may find them. Slot names are
    unique among the returned ones only; `prefix` (the component name) is stripped from them.
    """
    cache: dict[str, Hits] = {}

    def hits(spec: LocatorSpec) -> Hits:
        if repr(spec) not in cache:
            cache[repr(spec)] = instance_hits(roots, spec)
        return cache[repr(spec)]

    slots: list[LocatorSuggestion] = []
    skipped: list[str] = []
    slot_names: set[str] = set()
    claimed = set(claimed)  # grows as locators are chosen
    # Instance order, so the first card's elements are named first; elements a locator already
    # covers are skipped, and an element missing from the first card is still considered.
    for scan_id in (i for instance in instances for i in instance):
        el, details = by_id.get(scan_id), info.get(scan_id, {})
        if scan_id in claimed or el is None or (details.get("container") and not is_interactive(el)):
            continue  # wrappers like a card's description block: their children are the useful parts
        valid = [spec for spec in _slot_candidates(el, details.get("class_paths", []))
                 if (allow is None or allow(spec)) and _valid_slot(hits(spec), scan_id, claimed, min_instances)]
        if not valid:
            label = f"{el.tag} {el.accessible_name or el.text or ''}".strip()
            if label not in skipped:
                skipped.append(label)
            continue
        primary = _widest(valid, hits)
        found = set(hits(primary))
        same = [spec for spec in valid if spec is not primary and set(hits(spec)) == found]
        claimed |= {hit for _, hit in found if hit is not None}
        optional = len(found) < len(marks)
        slot = _free(_slot_name(el, primary, [primary, *same], prefix), slot_names)
        slots.append(LocatorSuggestion(slot, primary, unique=True, fallbacks=same[:MAX_FALLBACKS],
                                       optional=optional, present_in=len(found) if optional else None))
    return slots, skipped


def _valid_slot(hits: Hits, scan_id: str, claimed: set[str], min_instances: int = MIN_SLOT_INSTANCES) -> bool:
    """At most one match per instance, matches in at least `min_instances` instances, one of them is the
    element we're naming, and none of them is already found by another locator."""
    per_instance = Counter(mark for mark, _ in hits)
    if len(per_instance) < min_instances or any(count > 1 for count in per_instance.values()):
        return False
    found = {hit for _, hit in hits}
    return scan_id in found and not found & claimed


def _widest(valid: list[LocatorSpec], hits) -> LocatorSpec:
    """The best-priority candidate decides which elements the slot is. A later one wins only if it finds
    all of those plus more instances; among equals, priority order is kept (max returns the first)."""
    base = set(hits(valid[0]))
    return max((spec for spec in valid if set(hits(spec)) >= base), key=lambda spec: len(hits(spec)))
