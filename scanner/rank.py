"""Step 2 of a scan: build locator candidates per element, best first, and keep the unique ones.

Priority (most to least resilient to UI changes):
  1. test id         - added for testing on purpose; survives copy and layout changes
  2. role + name     - what users and screen readers see; survives markup refactors
  3. label           - form fields tied to a visible <label>
  4. placeholder     - weaker: placeholders are copy and often change
  5. text            - for buttons/links without better hooks; breaks on copy edits or translation
  6. css #id         - fine if hand-written, but frameworks often generate ids
  7. css [name=...]  - last resort for form fields
XPath and nth() are never generated: they encode page structure, which is what changes most.
"""

from __future__ import annotations

import re

from playwright.sync_api import Page

from framework.locator_spec import LocatorSpec
from scanner.extract import SCAN_ATTR
from scanner.models import ElementInfo, LocatorSuggestion

MAX_TEXT_LENGTH = 60
MAX_FALLBACKS = 2
ROLES_WITHOUT_MEANING = {"generic", "none", "presentation", "paragraph", "group"}
ROLE_SUFFIX = {
    "textbox": "input",
    "searchbox": "input",
    "spinbutton": "input",
    "button": "button",
    "link": "link",
    "checkbox": "checkbox",
    "radio": "radio",
    "combobox": "select",
    "switch": "switch",
    "tab": "tab",
    "heading": "heading",
}
INTERACTIVE_TAGS = {"a", "button", "input", "select", "textarea"}
INTERACTIVE_ROLES = (set(ROLE_SUFFIX) - {"heading"}) | {"menuitem"}
# Ids that look machine-generated (long digit runs, hex hashes, framework prefixes) are unstable.
_GENERATED_ID = re.compile(r"\d{3,}|[a-f0-9]{8,}|^(ember|react|mui|ng-|:r)", re.IGNORECASE)
_SIMPLE_ID = re.compile(r"^[A-Za-z][\w-]*$")


def is_interactive(el: ElementInfo) -> bool:
    """Something a user acts on (as opposed to a test-id carrying container or text)."""
    return el.tag in INTERACTIVE_TAGS or (el.role or "") in INTERACTIVE_ROLES


def build_candidates(el: ElementInfo, static_text: bool = True) -> list[LocatorSpec]:
    """All plausible locators for an element, in priority order (not yet checked on the page).
    static_text=False: no text locator for non-interactive elements, whose text is often the part that
    varies (a message: "Username is required" vs "Password is required")."""
    candidates = [
        LocatorSpec("test_id", value, attribute=attr) for attr, value in el.test_ids.items() if value
    ]
    meaningful_role = el.role and el.role not in ROLES_WITHOUT_MEANING
    if meaningful_role and el.accessible_name:
        clean = clean_name(el.accessible_name)
        if clean == el.accessible_name:
            candidates.append(LocatorSpec("role", el.role, name=clean))
        elif clean:
            # The name contains icon-font glyphs or odd whitespace: match the readable part loosely.
            candidates.append(LocatorSpec("role", el.role, name=clean, exact=False))
    if el.label:
        candidates.append(LocatorSpec("label", el.label))
    if el.placeholder:
        candidates.append(LocatorSpec("placeholder", el.placeholder))
    if el.text and len(el.text) <= MAX_TEXT_LENGTH and (static_text or is_interactive(el)):
        candidates.append(LocatorSpec("text", el.text))
    if el.element_id and _SIMPLE_ID.match(el.element_id) and not _GENERATED_ID.search(el.element_id):
        candidates.append(LocatorSpec("css", f"#{el.element_id}"))
    if el.name_attr and el.tag in {"input", "select", "textarea"}:
        candidates.append(LocatorSpec("css", f'{el.tag}[name="{el.name_attr}"]'))
    if meaningful_role and not el.accessible_name:
        # Role alone: fine if it's the only one of its kind, otherwise reported as not unique.
        candidates.append(LocatorSpec("role", el.role))
    return candidates


def clean_name(name: str) -> str:
    """Drop private-use characters (icon fonts like Font Awesome) and collapse whitespace."""
    visible = "".join(ch for ch in name if not 0xE000 <= ord(ch) <= 0xF8FF)
    return " ".join(visible.split())


def _matches_only(page: Page, spec: LocatorSpec, scan_id: str) -> bool:
    """True if the locator matches exactly one element and it is the element we scanned."""
    locator = spec.resolve(page)
    return locator.count() == 1 and locator.get_attribute(SCAN_ATTR) == scan_id


def choose_locator(page: Page, el: ElementInfo,
                   static_text: bool = True) -> tuple[LocatorSpec, bool, list[LocatorSpec]] | None:
    """Pick the best unique candidate. Returns (best, unique, fallbacks), or None if no candidates."""
    candidates = build_candidates(el, static_text)
    if not candidates:
        return None
    unique = [spec for spec in candidates if _matches_only(page, spec, el.scan_id)]
    if unique:
        return unique[0], True, unique[1 : 1 + MAX_FALLBACKS]
    # Nothing unique: keep the highest-priority candidate but flag it for a human to fix.
    return candidates[0], False, []


def to_snake(text: str, max_words: int = 8) -> str:
    words = re.findall(r"[a-z0-9]+", re.sub(r"([a-z])([A-Z])", r"\1 \2", text).lower())
    name = "_".join(words[:max_words])
    return f"el_{name}" if name and name[0].isdigit() else name


def element_name(el: ElementInfo) -> str:
    """A readable python identifier, e.g. 'login_button', from the most meaningful source available."""
    source = next(
        (
            s
            for s in (
                *el.test_ids.values(),
                el.label,
                el.accessible_name,
                el.placeholder,
                el.name_attr,
                el.element_id,
                el.text,
            )
            if s and to_snake(s)
        ),
        el.tag,
    )
    base = to_snake(source) or el.tag
    suffix = ROLE_SUFFIX.get(el.role or "")
    if suffix and not base.endswith(suffix):
        base = f"{base}_{suffix}"
    return base


def suggest_locators(page: Page, elements: list[ElementInfo], reserved: set[str] = frozenset(),
                     static_text: bool = True) -> list[LocatorSuggestion]:
    """One suggestion per element (repeats of one non-unique locator become one list entry).
    `reserved` names are avoided, e.g. the page-object members generated for components.
    static_text: see build_candidates."""
    suggestions: list[LocatorSuggestion] = []
    used_names: set[str] = set(reserved)
    lists: dict[str, LocatorSuggestion] = {}  # repeated elements (e.g. product cards) -> one list entry
    for el in elements:
        choice = choose_locator(page, el, static_text)
        if choice is None:
            continue
        spec, unique, fallbacks = choice
        if not unique:
            key = repr(spec)
            if key in lists:
                continue  # same locator as an element we already listed: it's one more match of that list
            matches = spec.resolve(page).count()
        name = base = element_name(el)
        counter = 2
        while name in used_names:
            name, counter = f"{base}_{counter}", counter + 1
        used_names.add(name)
        suggestion = LocatorSuggestion(name=name, spec=spec, unique=unique, fallbacks=fallbacks)
        if not unique:
            suggestion.matches = matches
            lists[repr(spec)] = suggestion
        suggestions.append(suggestion)
    return suggestions
