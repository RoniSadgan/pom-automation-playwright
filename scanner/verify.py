"""Drift detection: compare a page's locator file (and its page object) against the live page.

`verify_page` works on a page that is already open, so it runs offline against static HTML too.
It reuses the scan's two steps: `collect_elements` marks every interactive element with a scan id,
then each YAML entry is resolved and the scan ids it hits tell us which elements are covered.

Locator file keys that only verify reads (load_locators ignores the rest):
  dynamic: true   on an entry: it only appears after a user action, so being absent is not drift.
  ignore: [...]   top-level list of locators (a plain string is CSS) for elements left out on purpose.
                  An ignored element's descendants are ignored too, e.g. `- footer` skips footer links.
Elements inside something a list entry (unique: false) matches belong to that list, not reported as new.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from playwright.sync_api import Page

from framework.locator_spec import STRATEGIES, LocatorEntry, LocatorSpec, load_locators
from scanner.extract import SCAN_ATTR, clear_marks, collect_elements
from scanner.models import ElementInfo
from scanner.rank import ROLE_SUFFIX, choose_locator, element_name

# Drift: the locator file no longer describes the page. Info: worth knowing, not a failure by default.
DRIFT_KINDS = ("broken", "ambiguous", "changed", "new", "missing_key")
INFO_KINDS = ("list_count", "dynamic_absent")
STRICT_KINDS = ("list_count",)  # info that --strict promotes to drift

INTERACTIVE_TAGS = {"a", "button", "input", "select", "textarea"}
INTERACTIVE_ROLES = (set(ROLE_SUFFIX) - {"heading"}) | {"menuitem"}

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
    name: str  # locator name (for "new": the suggested name)
    detail: str
    old: LocatorSpec | None = None
    new: LocatorSpec | None = None  # proposed replacement, or the suggestion for a new element
    fallbacks: list[LocatorSpec] = field(default_factory=list)  # go with `new`
    matches: int | None = None  # list_count: the live count

    @property
    def fixable(self) -> bool:
        return self.new is not None or self.kind == "list_count"

    def to_dict(self) -> dict:
        data: dict = {"kind": self.kind, "name": self.name, "detail": self.detail, "fixable": self.fixable}
        if self.old:
            data["old"] = self.old.describe()
        if self.new:
            data["new"] = self.new.describe()
        if self.matches is not None:
            data["matches"] = self.matches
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
    findings: list[Finding] = field(default_factory=list)
    error: str | None = None  # the page couldn't be verified (e.g. redirected to a login page)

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
            "findings": [f.to_dict() for f in self.findings],
        }


def load_ignore(path: Path) -> list[LocatorSpec]:
    """The locator file's top-level `ignore:` list. Plain strings are CSS selectors."""
    raw = (yaml.safe_load(path.read_text()) or {}).get("ignore") or []
    return [LocatorSpec("css", item) if isinstance(item, str) else LocatorSpec.from_dict(item) for item in raw]


def _scan_ids(page: Page, spec: LocatorSpec, with_descendants: bool = False) -> tuple[int, set[str]]:
    locator = spec.resolve(page)
    return locator.count(), set(locator.evaluate_all(_SCAN_IDS_JS, [SCAN_ATTR, with_descendants]))


def _is_interactive(el: ElementInfo) -> bool:
    return el.tag in INTERACTIVE_TAGS or (el.role or "") in INTERACTIVE_ROLES


def _rank(spec: LocatorSpec) -> int:
    return STRATEGIES.index(spec.strategy)


def _working_fallback(page: Page, entry: LocatorEntry) -> tuple[LocatorSpec, list[LocatorSpec]] | None:
    """The first fallback that matches exactly one element, plus the remaining fallbacks."""
    for i, spec in enumerate(entry.fallbacks):
        if spec.resolve(page).count() == 1:
            return spec, entry.fallbacks[:i] + entry.fallbacks[i + 1 :]
    return None


def verify_page(page: Page, entries: dict[str, LocatorEntry], ignore: list[LocatorSpec] = ()) -> list[Finding]:
    """Compare locator entries with the page in its current state. Returns findings in entry order, new last."""
    elements = collect_elements(page)
    try:
        return _verify(page, elements, entries, ignore)
    finally:
        clear_marks(page)


def _verify(page: Page, elements: list[ElementInfo], entries: dict[str, LocatorEntry],
            ignore: list[LocatorSpec]) -> list[Finding]:
    by_id = {el.scan_id: el for el in elements}
    covered: set[str] = set()
    for spec in ignore:
        covered |= _scan_ids(page, spec, with_descendants=True)[1]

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
    return findings + new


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
        if not _is_interactive(el):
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
class PageObjectInfo:
    path: Path
    class_name: str
    loc_names: dict[str, int]  # locator name -> first line it's used on


def find_page_object(pages_dir: Path, page_name: str) -> PageObjectInfo | None:
    """The class in pages_dir/*.py whose PAGE_NAME is page_name, and the names it passes to self.loc()."""
    for path in sorted(pages_dir.glob("*.py")):
        tree = ast.parse(path.read_text(), filename=str(path))
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and _page_name(node) == page_name:
                return PageObjectInfo(path, node.name, _loc_names(node))
    return None


def _page_name(cls: ast.ClassDef) -> str | None:
    for stmt in cls.body:
        if (isinstance(stmt, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "PAGE_NAME" for t in stmt.targets)
                and isinstance(stmt.value, ast.Constant)):
            return stmt.value.value
    return None


def _loc_names(cls: ast.ClassDef) -> dict[str, int]:
    names: dict[str, int] = {}
    for node in ast.walk(cls):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "loc"
                and node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)):
            names.setdefault(node.args[0].value, node.lineno)
    return names


def check_page_object(info: PageObjectInfo, entries: dict[str, LocatorEntry], locator_file: Path) -> list[Finding]:
    return [
        Finding("missing_key", name, f'{info.class_name} uses self.loc("{name}") (line {line}) '
                                     f"but {locator_file.name} has no such entry")
        for name, line in info.loc_names.items()
        if name not in entries
    ]


def verify_locator_file(page: Page, locator_file: Path, pages_dir: Path) -> tuple[list[Finding], PageObjectInfo | None]:
    """Everything for one page: live DOM checks plus the static page-object check."""
    entries = load_locators(locator_file)
    findings = verify_page(page, entries, load_ignore(locator_file))
    info = find_page_object(pages_dir, locator_file.stem)
    if info:
        findings += check_page_object(info, entries, locator_file)
    return findings, info
