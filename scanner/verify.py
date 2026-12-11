"""Drift detection: compare a page's locator file (and its page object) against the live page.

`verify_page` works on a page that is already open, so it runs offline against static HTML too.
It reuses the scan's two steps: `collect_elements` marks every interactive element with a scan id,
then each YAML entry is resolved and the scan ids it hits tell us which elements are covered.

Locator file keys that only verify reads (load_locators ignores the rest):
  dynamic: true   on an entry: it only appears after a user action, so being absent is not drift.
  state: <name>   with dynamic: the page state (config/sites, pages.<page>.states) it appears in. With a
                  StateReplay, verify runs that state in a fresh browser and checks the entry there: it
                  must appear (a visible match; for a component locator, in at least one instance).
  optional: true  on a component locator: missing from some instances by design (a "Sale" badge), so
                  only "missing from every instance" is drift (unless it's dynamic too).
  components.<name>.ignore: [...]   like `ignore:`, for elements inside an instance that should never
                  be suggested as new component locators (resolved inside each instance).
Inside a component, elements no locator finds are offered as new component locators, by the same rules
pom-scan uses (at most one per instance, in at least 2 instances; optional if not in every instance).
  ignore: [...]   top-level list of locators (a plain string is CSS) for elements left out on purpose.
                  An ignored element's descendants are ignored too, e.g. `- footer` skips footer links.
Elements inside something a list entry (unique: false) matches belong to that list, not reported as new.

Components (the `components:` section): the root must match at least one instance (a changed count is
info, like a list), and each component locator must find exactly one element in *every* instance
(`unique: false` ones: at least one). Everything inside an instance is covered, never reported as new.
"""

from __future__ import annotations

import ast
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from playwright.sync_api import Locator, Page

from framework.locator_spec import (STRATEGIES, ComponentDef, LocatorEntry, LocatorSpec, load_components,
                                    load_locators, parse_ignore)
from scanner.components import MIN_SLOT_INSTANCES, build_slots, describe_instances, hits_per_instance, instance_hits
from scanner.extract import COMPONENT_ATTR, SCAN_ATTR, clear_marks, collect_elements
from framework.config import SiteConfig
from scanner import RedirectedError, ensure_on_page
from scanner.models import ElementInfo
from scanner.rank import choose_locator, element_name, is_interactive
from scanner.states import StateError, load_targets, run_steps, visible_count

# Drift: the locator file no longer describes the page. Info: worth knowing, not a failure by default.
DRIFT_KINDS = ("broken", "ambiguous", "changed", "new", "missing_key", "state_failed")
INFO_KINDS = ("list_count", "dynamic_absent", "state_missing", "state_checked")
STRICT_KINDS = ("list_count", "state_missing")  # info that --strict promotes to drift

# Scan ids of every element a locator matches (and optionally their marked descendants).
_SCAN_IDS_JS = """
(els, [attr, withDescendants]) => els.flatMap((el) => {
  const ids = el.hasAttribute(attr) ? [el.getAttribute(attr)] : [];
  if (withDescendants) el.querySelectorAll(`[${attr}]`).forEach((d) => ids.push(d.getAttribute(attr)));
  return ids;
})
"""


@dataclass
class Finding:
    kind: str  # one of DRIFT_KINDS or INFO_KINDS
    name: str  # locator name (for "new": the suggested name; "" for a component's root)
    detail: str
    old: LocatorSpec | None = None
    new: LocatorSpec | None = None  # proposed replacement, or the suggestion for a new element
    fallbacks: list[LocatorSpec] = field(default_factory=list)  # go with `new`
    matches: int | None = None  # list_count: the live count
    component: str | None = None  # set for findings about a component (its root, or a locator inside it)
    # Component locators only, set when the finding comes from the scanner's slot rules (a new locator,
    # or a broken one paired with it): True/False is written to the entry by --fix; None leaves it alone.
    optional: bool | None = None
    present_in: int | None = None  # with optional: how many instances have it

    @property
    def fixable(self) -> bool:
        return self.new is not None or self.kind == "list_count"

    @property
    def label(self) -> str:
        """How the report names it: 'login_button', 'inventory_item' (root), 'inventory_item.price'."""
        if self.component is None:
            return self.name
        return f"{self.component}.{self.name}" if self.name else self.component

    def to_dict(self) -> dict:
        data: dict = {"kind": self.kind, "name": self.label, "detail": self.detail, "fixable": self.fixable}
        if self.component:
            data["component"] = self.component
        if self.old:
            data["old"] = self.old.describe()
        if self.new:
            data["new"] = self.new.describe()
        if self.matches is not None:
            data["matches"] = self.matches
        if self.optional:
            data["optional"], data["present_in"] = True, self.present_in
        return data


@dataclass
class PageReport:
    site: str
    page: str
    url: str
    locator_file: Path
    page_object: Path | None = None
    page_object_class: str | None = None
    page_object_locs: frozenset[str] = frozenset()  # names the page object passes to self.loc()
    # component name -> (its class in the page module, names that class passes to self.loc())
    component_classes: dict[str, tuple[str, frozenset[str]]] = field(default_factory=dict)
    findings: list[Finding] = field(default_factory=list)
    error: str | None = None  # the page couldn't be verified (e.g. redirected to a login page)
    applied: list[Finding] = field(default_factory=list)  # findings --fix wrote to the locator file

    def drift(self, strict: bool = False) -> list[Finding]:
        kinds = DRIFT_KINDS + (STRICT_KINDS if strict else ())
        return [f for f in self.findings if f.kind in kinds]

    def info(self, strict: bool = False) -> list[Finding]:
        drift = self.drift(strict)
        return [f for f in self.findings if f not in drift]

    def to_dict(self, strict: bool = False) -> dict:
        return {
            "site": self.site,
            "page": self.page,
            "url": self.url,
            "locator_file": str(self.locator_file),
            "page_object": str(self.page_object) if self.page_object else None,
            "error": self.error,
            "drift": bool(self.error) or bool(self.drift(strict)),
            "findings": [{**f.to_dict(), "drift": f in drift, "fixed": f in self.applied}
                         for f in self.findings for drift in [self.drift(strict)]],
        }


def load_ignore(path: Path) -> list[LocatorSpec]:
    """The locator file's top-level `ignore:` list. Plain strings are CSS selectors."""
    return parse_ignore((yaml.safe_load(path.read_text()) or {}).get("ignore"))


def _scan_ids(page: Page, spec: LocatorSpec, with_descendants: bool = False) -> tuple[int, set[str]]:
    locator = spec.resolve(page)
    return locator.count(), set(locator.evaluate_all(_SCAN_IDS_JS, [SCAN_ATTR, with_descendants]))


def _rank(spec: LocatorSpec) -> int:
    return STRATEGIES.index(spec.strategy)


def _working_fallback(page: Page, entry: LocatorEntry) -> tuple[LocatorSpec, list[LocatorSpec]] | None:
    """The first fallback that matches exactly one element, plus the remaining fallbacks."""
    for i, spec in enumerate(entry.fallbacks):
        if spec.resolve(page).count() == 1:
            return spec, entry.fallbacks[:i] + entry.fallbacks[i + 1 :]
    return None


@dataclass
class StateReplay:
    """What verify needs to replay a page's states: a way to open pages in fresh contexts (logging in as
    needed, like pom-scan's PageOpener.open), the site config with the states, and the locator files
    (state steps use locator names from their start page's file)."""

    open_page: Callable[[str], Page]
    site: SiteConfig
    page_name: str
    locator_dir: Path


def verify_page(page: Page, entries: dict[str, LocatorEntry], ignore: list[LocatorSpec] = (),
                components: dict[str, ComponentDef] | None = None,
                replay: StateReplay | None = None) -> list[Finding]:
    """Compare locator entries (and components) with the page in its current state. With `replay`,
    dynamic entries that name a configured `state` are then checked by replaying that state.
    Returns findings in entry order, then components, new elements, and state results last."""
    components = components or {}
    elements = collect_elements(page)
    try:
        findings = _verify(page, elements, entries, ignore, components)
    finally:
        clear_marks(page)
    if replay is None:
        return findings
    return _with_replayed_states(findings, entries, components, replay)


def _verify(page: Page, elements: list[ElementInfo], entries: dict[str, LocatorEntry],
            ignore: list[LocatorSpec], components: dict[str, ComponentDef]) -> list[Finding]:
    by_id = {el.scan_id: el for el in elements}
    covered: set[str] = set()
    for spec in ignore:
        covered |= _scan_ids(page, spec, with_descendants=True)[1]
    component_findings: list[Finding] = []
    for name, component in components.items():
        component_findings += _verify_component(page, name, component, covered, by_id)

    findings: list[Finding] = []
    unresolved: list[Finding] = []  # broken with no fallback fix yet
    for name, entry in entries.items():
        count, ids = _scan_ids(page, entry.spec, with_descendants=not entry.unique)
        covered |= ids
        old = entry.spec
        if count == 0:
            if entry.dynamic:
                findings.append(Finding("dynamic_absent", name, "dynamic, not on the page right now", old=old))
                continue
            if not entry.unique:
                findings.append(Finding("broken", name, "list matches no elements", old=old))
                continue
            finding = Finding("broken", name, "matches no elements", old=old)
        elif entry.unique and count > 1:
            finding = Finding("ambiguous", name, f"should be unique but matches {count} elements", old=old)
        else:
            if not entry.unique and entry.matches is not None and count != entry.matches:
                findings.append(Finding("list_count", name, f"list matches {count} (was {entry.matches})",
                                        old=old, matches=count))
            elif entry.unique and len(ids) == 1:
                findings += _better_locator(page, name, entry, by_id[next(iter(ids))])
            continue
        # Broken or ambiguous: a saved fallback that still finds one element is the cleanest fix.
        rescue = _working_fallback(page, entry)
        if rescue:
            finding.new, finding.fallbacks = rescue
            finding.detail += "; a fallback still finds it"
            ids = _scan_ids(page, finding.new)[1]
            covered |= ids
            # The fallback located the element; offer the best locator for it today, so one --fix settles.
            choice = choose_locator(page, by_id[next(iter(ids))]) if len(ids) == 1 else None
            if choice and choice[1]:
                finding.new, _, finding.fallbacks = choice
        elif finding.kind == "broken":
            unresolved.append(finding)
        findings.append(finding)

    new = _new_elements(page, [el for el in elements if el.scan_id not in covered])
    # A broken locator whose element came back under a different selector, e.g. a renamed test id:
    # the scanner derives the same name for it, so pair them up as a change instead of broken + new.
    # (Ambiguous entries aren't paired: their elements are covered, so a same-named new one is another element.)
    for finding in unresolved:
        match = next((f for f in new if f.name == finding.name and f.new is not None), None)
        if match:
            finding.new, finding.fallbacks = match.new, match.fallbacks
            finding.detail += "; the scanner found the same element under a new locator"
            new.remove(match)
    taken = set(entries) | {f.name for f in new}
    for f in new:
        if f.name in entries:  # same name as an entry that still works: a different element
            f.name = _free_name(f.name, taken)
            taken.add(f.name)
    return findings + component_findings + new


def _verify_component(page: Page, name: str, component: ComponentDef, covered: set[str],
                      by_id: dict[str, ElementInfo]) -> list[Finding]:
    """Root and per-instance locator checks, then new locators for elements no entry finds.
    Adds every element inside an instance to `covered`."""
    root = component.root
    count, ids = _scan_ids(page, root.spec, with_descendants=True)
    covered |= ids
    if count == 0:
        return [Finding("broken", "", "component root matches no elements", old=root.spec, component=name)]
    findings = []
    if root.matches is not None and count != root.matches:
        findings.append(Finding("list_count", "", f"{count} instances (was {root.matches})",
                                old=root.spec, matches=count, component=name))
    roots = root.spec.resolve(page)
    marks = [f"{name}:{i}" for i in range(count)]
    roots.evaluate_all("(els, [a, n]) => els.forEach((e, i) => e.setAttribute(a, `${n}:${i}`))",
                       [COMPONENT_ATTR, name])
    for slot, entry in component.locators.items():
        finding = _check_slot(roots, marks, slot, entry)
        if finding:
            finding.component = name
            findings.append(finding)
    return findings + _new_slots(roots, marks, name, component, findings, by_id)


def _new_slots(roots: Locator, marks: list[str], name: str, component: ComponentDef, findings: list[Finding],
               by_id: dict[str, ElementInfo]) -> list[Finding]:
    """New component locators for elements no entry (or component `ignore:`) finds, by pom-scan's rules.

    A broken slot whose element is suggested under the same name (a renamed test id) becomes a fix for that
    slot instead of broken + new, as for page locators. Other name clashes with entries get a suffix.
    """
    # Elements an entry finds, or a fix for a broken/ambiguous entry (a working fallback) would find.
    specs = [entry.spec for entry in component.locators.values()] + [f.new for f in findings if f.name and f.new]
    claimed: set[str] = set()
    for spec in specs:
        claimed |= {hit for _, hit in instance_hits(roots, spec) if hit is not None}
    for spec in component.ignore:
        ignored = spec.resolve(roots)
        claimed |= set(ignored.evaluate_all(_SCAN_IDS_JS, [SCAN_ATTR, True]))
    instances, info = describe_instances(roots)
    suggestions, _ = build_slots(roots, marks, instances, info, by_id, name, claimed)
    new = [
        Finding("new", s.name, f"new in {s.present_in} of {len(marks)} instances (optional)" if s.optional
                else "new in every instance", new=s.spec, fallbacks=s.fallbacks, component=name,
                optional=s.optional, present_in=s.present_in)
        for s in suggestions
    ]
    for finding in findings:
        if finding.kind != "broken" or not finding.name or finding.new is not None:
            continue
        match = next((f for f in new if f.name == finding.name), None)
        if match:
            finding.new, finding.fallbacks = match.new, match.fallbacks
            finding.optional, finding.present_in = match.optional, match.present_in
            finding.detail += "; the scanner found the same element under a new locator"
            new.remove(match)
    taken = set(component.locators) | {f.name for f in new}
    for f in new:
        if f.name in component.locators:  # same name as a slot that still works: a different element
            f.name = _free_name(f.name, taken)
            taken.add(f.name)
    return new


def _check_slot(roots: Locator, marks: list[str], slot: str, entry: LocatorEntry) -> Finding | None:
    counts = hits_per_instance(roots, entry.spec, marks)
    missing = sum(c == 0 for c in counts)
    if missing == len(counts):
        if entry.dynamic:
            return Finding("dynamic_absent", slot, "dynamic, in no instance right now", old=entry.spec)
        finding = Finding("broken", slot, "matches nothing in any instance", old=entry.spec)
    elif missing and not (entry.dynamic or entry.optional):
        finding = Finding("broken", slot, f"missing in {missing} of {len(counts)} instances", old=entry.spec)
    elif entry.unique and any(c > 1 for c in counts):
        finding = Finding("ambiguous", slot, f"matches up to {max(counts)} elements in one instance", old=entry.spec)
    else:
        return None
    for i, spec in enumerate(entry.fallbacks):
        if _fallback_works(hits_per_instance(roots, spec, marks), entry.optional):
            finding.new, finding.fallbacks = spec, entry.fallbacks[:i] + entry.fallbacks[i + 1 :]
            finding.detail += "; a fallback works in every instance"
            break
    return finding


def _fallback_works(counts: list[int], optional: bool) -> bool:
    """Exactly one element in every instance; for an optional slot, at most one in every instance and
    one in at least MIN_SLOT_INSTANCES of them (the scanner's own rule)."""
    if not optional:
        return all(c == 1 for c in counts)
    return all(c <= 1 for c in counts) and sum(counts) >= min(MIN_SLOT_INSTANCES, len(counts))


def _better_locator(page: Page, name: str, entry: LocatorEntry, el: ElementInfo) -> list[Finding]:
    """A "changed" finding if the scanner would now pick a more resilient strategy for this element."""
    choice = choose_locator(page, el)
    if choice is None:
        return []
    best, unique, fallbacks = choice
    if not unique or _rank(best) >= _rank(entry.spec):
        return []
    detail = f"a more stable locator is available ({best.strategy} instead of {entry.spec.strategy})"
    return [Finding("changed", name, detail, old=entry.spec, new=best, fallbacks=fallbacks)]


def _new_elements(page: Page, uncovered: list[ElementInfo]) -> list[Finding]:
    """Suggestions for interactive elements no entry covers. Names are unique among themselves only:
    one may equal an existing entry's name, which is how a renamed element is paired with its broken entry."""
    findings = []
    names: set[str] = set()
    repeated: set[str] = set()  # non-unique locators already reported: one finding per group
    for el in uncovered:
        if not is_interactive(el):
            continue
        choice = choose_locator(page, el)
        if choice is None:
            continue
        spec, unique, fallbacks = choice
        if not unique:
            if repr(spec) in repeated:
                continue
            repeated.add(repr(spec))
        name = _free_name(element_name(el), names)
        names.add(name)
        if unique:
            findings.append(Finding("new", name, "new interactive element", new=spec, fallbacks=fallbacks))
        else:
            count = spec.resolve(page).count()
            findings.append(Finding("new", name, f"new, but {spec.describe()} matches {count} elements: "
                                                 "add a list entry or an `ignore:` by hand", old=spec))
    return findings


def _free_name(base: str, taken: set[str]) -> str:
    name, counter = base, 2
    while name in taken:
        name, counter = f"{base}_{counter}", counter + 1
    return name


# --- page objects: static check that every self.loc("name") exists in the locator file -------------


@dataclass
class ComponentClassInfo:
    class_name: str
    component: str  # its COMPONENT_NAME
    loc_names: dict[str, int]


@dataclass
class PageObjectInfo:
    path: Path
    class_name: str
    loc_names: dict[str, int]  # locator name -> first line it's used on
    component_roots: dict[str, int] = field(default_factory=dict)  # self.component_roots("x") calls
    component_classes: list[ComponentClassInfo] = field(default_factory=list)  # in the same module


def find_page_object(pages_dir: Path, page_name: str) -> PageObjectInfo | None:
    """The class in pages_dir/*.py whose PAGE_NAME is page_name, the names it passes to self.loc(),
    and the component classes (COMPONENT_NAME = ...) defined in the same module."""
    for path in sorted(pages_dir.glob("*.py")):
        tree = ast.parse(path.read_text(), filename=str(path))
        classes = [node for node in tree.body if isinstance(node, ast.ClassDef)]
        page_cls = next((c for c in classes if _class_constant(c, "PAGE_NAME") == page_name), None)
        if page_cls:
            return PageObjectInfo(
                path, page_cls.name, _string_calls(page_cls, "loc"), _string_calls(page_cls, "component_roots"),
                [ComponentClassInfo(c.name, _class_constant(c, "COMPONENT_NAME"), _string_calls(c, "loc"))
                 for c in classes if _class_constant(c, "COMPONENT_NAME")],
            )
    return None


def _class_constant(cls: ast.ClassDef, name: str) -> str | None:
    for stmt in cls.body:
        if (isinstance(stmt, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in stmt.targets)
                and isinstance(stmt.value, ast.Constant)):
            return stmt.value.value
    return None


def _string_calls(cls: ast.ClassDef, method: str) -> dict[str, int]:
    """First string argument of every `<x>.method("...")` call in the class -> first line it's on."""
    names: dict[str, int] = {}
    for node in ast.walk(cls):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == method
                and node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)):
            names.setdefault(node.args[0].value, node.lineno)
    return names


def check_page_object(info: PageObjectInfo, entries: dict[str, LocatorEntry], locator_file: Path,
                      components: dict[str, ComponentDef] | None = None) -> list[Finding]:
    components = components or {}
    file = locator_file.name
    findings = [
        Finding("missing_key", name, f'{info.class_name} uses self.loc("{name}") (line {line}) '
                                     f"but {file} has no such entry")
        for name, line in info.loc_names.items()
        if name not in entries
    ]
    findings += [
        Finding("missing_key", "", f'{info.class_name} uses component_roots("{name}") (line {line}) '
                                   f"but {file} has no such component", component=name)
        for name, line in info.component_roots.items()
        if name not in components
    ]
    for cls in info.component_classes:
        if cls.component not in components:
            findings.append(Finding("missing_key", "", f"{cls.class_name} has COMPONENT_NAME = "
                                    f'"{cls.component}" but {file} has no such component', component=cls.component))
            continue
        findings += [
            Finding("missing_key", name, f'{cls.class_name} uses self.loc("{name}") (line {line}) but component '
                                         f'"{cls.component}" in {file} has no such locator', component=cls.component)
            for name, line in cls.loc_names.items()
            if name not in components[cls.component].locators
        ]
    return findings


def verify_locator_file(page: Page, locator_file: Path, pages_dir: Path,
                        replay: StateReplay | None = None) -> tuple[list[Finding], PageObjectInfo | None]:
    """Everything for one page: live DOM checks (and state replays), plus the static page-object check."""
    entries = load_locators(locator_file)
    components = load_components(locator_file)
    findings = verify_page(page, entries, load_ignore(locator_file), components, replay)
    info = find_page_object(pages_dir, locator_file.stem)
    if info:
        findings += check_page_object(info, entries, locator_file, components)
    return findings, info


# --- page states: replay a state and check the dynamic entries that appear in it --------------------


def _with_replayed_states(findings: list[Finding], entries: dict[str, LocatorEntry],
                          components: dict[str, ComponentDef], replay: StateReplay) -> list[Finding]:
    """Replace "dynamic, not on the page right now" for entries whose state can be replayed with the result
    of replaying it. An entry naming a state the config doesn't have keeps the base check, as state_missing."""
    configured = replay.site.states.get(replay.page_name, {})
    by_state: dict[str, list[tuple[str | None, str, LocatorEntry]]] = {}
    missing: dict[tuple[str | None, str], str] = {}
    dynamic = [(None, name, entry) for name, entry in entries.items()] + [
        (component, slot, entry) for component, c in components.items() for slot, entry in c.locators.items()]
    for component, name, entry in dynamic:
        if not (entry.dynamic and entry.state):
            continue
        if entry.state in configured:
            by_state.setdefault(entry.state, []).append((component, name, entry))
        else:
            missing[(component, name)] = entry.state
    replayed = {(component, name) for items in by_state.values() for component, name, _ in items}
    kept: list[Finding] = []
    for f in findings:
        key = (f.component, f.name)
        if f.kind == "dynamic_absent" and key in replayed:
            continue  # checked in its state below
        if f.kind == "dynamic_absent" and key in missing:
            f.kind = "state_missing"
            f.detail = (f"state '{missing[key]}' isn't configured for page '{replay.page_name}' "
                        f"(known: {sorted(configured) or 'none'}); only checked as dynamic")
        kept.append(f)
    for state_name in [name for name in configured if name in by_state]:  # config order
        kept += _replay_state(replay, configured[state_name], by_state[state_name], components)
    return kept


def _replay_state(replay: StateReplay, state, items: list[tuple[str | None, str, LocatorEntry]],
                  components: dict[str, ComponentDef]) -> list[Finding]:
    labels = ", ".join(f"{c}.{n}" if c else n for c, n, _ in items)
    start = state.from_page or replay.page_name
    page = None
    try:
        page = replay.open_page(start)
        run_steps(page, state, replay.site, load_targets(replay.locator_dir, start))
        try:
            ensure_on_page(page, replay.site.url_for(replay.page_name))
        except RedirectedError as exc:
            raise StateError(f"state '{state.name}' must end on page '{replay.page_name}': {exc}") from None
        findings = []
        for component, name, entry in items:
            finding = (_check_in_state(page, state.name, name, entry) if component is None
                       else _check_slot_in_state(page, state.name, component, components[component], name, entry))
            if finding:
                finding.component = component
                findings.append(finding)
    except (StateError, RedirectedError) as exc:
        detail = str(exc).splitlines()[0]
        return [Finding("state_failed", state.name, f"{detail} (not checked: {labels})")]
    finally:
        if page is not None:
            page.context.close()
    count = len(items)
    findings.append(Finding("state_checked", state.name,
                            f"replayed; {count} dynamic {'entry' if count == 1 else 'entries'} checked: {labels}"))
    return findings


def _check_in_state(page: Page, state: str, name: str, entry: LocatorEntry) -> Finding | None:
    """A page-level dynamic entry must have a visible match in its state (exactly one if unique)."""
    count = visible_count(entry.spec.resolve(page))
    if count == 0:
        finding = Finding("broken", name, f"did not appear in state '{state}'", old=entry.spec)
    elif entry.unique and count > 1:
        finding = Finding("ambiguous", name, f"should be unique but matches {count} elements in state '{state}'",
                          old=entry.spec)
    else:
        return None
    for i, spec in enumerate(entry.fallbacks):
        found = visible_count(spec.resolve(page))
        if found == 1 or (found and not entry.unique):
            finding.new, finding.fallbacks = spec, entry.fallbacks[:i] + entry.fallbacks[i + 1 :]
            finding.detail += "; a fallback works in that state"
            break
    return finding


def _check_slot_in_state(page: Page, state: str, component: str, definition: ComponentDef, slot: str,
                         entry: LocatorEntry) -> Finding | None:
    """A dynamic component locator must be in at least one instance in its state (an action usually
    changes one card), and at most once per instance if unique."""
    roots = definition.root.spec.resolve(page)
    count = roots.count()
    if count == 0:
        return Finding("broken", slot, f"component root matches no elements in state '{state}'", old=entry.spec)
    name = f"replay-{component}"
    marks = [f"{name}:{i}" for i in range(count)]
    roots.evaluate_all("(els, [a, n]) => els.forEach((e, i) => e.setAttribute(a, `${n}:${i}`))",
                       [COMPONENT_ATTR, name])
    counts = hits_per_instance(roots, entry.spec, marks)
    if not any(counts):
        finding = Finding("broken", slot, f"did not appear in any instance in state '{state}'", old=entry.spec)
    elif entry.unique and any(c > 1 for c in counts):
        finding = Finding("ambiguous", slot, f"matches up to {max(counts)} elements in one instance "
                                             f"in state '{state}'", old=entry.spec)
    else:
        return None
    for i, spec in enumerate(entry.fallbacks):
        found = hits_per_instance(roots, spec, marks)
        if any(found) and all(c <= 1 for c in found):
            finding.new, finding.fallbacks = spec, entry.fallbacks[:i] + entry.fallbacks[i + 1 :]
            finding.detail += "; a fallback works in that state"
            break
    return finding
