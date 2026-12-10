"""Data the scanner passes between its extraction and ranking steps."""

from __future__ import annotations

from dataclasses import dataclass, field

from framework.locator_spec import LocatorSpec
from framework.naming import component_class_name


@dataclass
class ElementInfo:
    """Raw facts about one element on the page, collected in the browser."""

    scan_id: str  # temporary marker attribute value, used to check a locator hits *this* element
    tag: str
    role: str | None  # computed ARIA role (from Playwright's aria snapshot)
    accessible_name: str | None
    input_type: str | None = None
    element_id: str | None = None
    name_attr: str | None = None
    label: str | None = None
    placeholder: str | None = None
    text: str | None = None
    test_ids: dict[str, str] = field(default_factory=dict)  # attribute -> value
    classes: list[str] = field(default_factory=list)


@dataclass
class LocatorSuggestion:
    """The scanner's recommendation for one element."""

    name: str  # python-friendly name, e.g. "login_button"
    spec: LocatorSpec  # best locator found
    unique: bool  # False means no strategy matched exactly this one element
    fallbacks: list[LocatorSpec] = field(default_factory=list)  # other unique options, best first
    matches: int = 1  # how many elements the locator matches (>1 for lists and flagged duplicates)
    optional: bool = False  # component locators only: not in every instance (a badge, a missing button)
    present_in: int | None = None  # with optional: how many instances had the element when scanned
    dynamic: bool = False  # found only in a state reached by actions (pom-scan states), not on page load
    state: str | None = None  # with dynamic: the state it was found in

    def to_dict(self) -> dict:
        data = self.spec.to_dict()
        data["unique"] = self.unique
        if self.dynamic:
            data["dynamic"] = True
            if self.state:
                data["state"] = self.state
        if self.optional:
            data["optional"] = True
            data["present_in"] = self.present_in
        if self.matches > 1:
            data["matches"] = self.matches
        if self.fallbacks:
            data["fallbacks"] = [f.to_dict() for f in self.fallbacks]
        return data


@dataclass
class ComponentSuggestion:
    """A repeated structure (e.g. product cards): one root locator plus locators scoped to an instance."""

    name: str  # e.g. "inventory_item"
    root: LocatorSpec  # matches every instance's root, and nothing else
    matches: int  # number of instances
    locators: list[LocatorSuggestion] = field(default_factory=list)  # resolved inside one instance
    root_fallbacks: list[LocatorSpec] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)  # elements with no locator shared by MIN_SLOT_INSTANCES instances

    @property
    def class_name(self) -> str:
        return component_class_name(self.name)

    def to_dict(self) -> dict:
        data: dict = {"root": self.root.to_dict()}
        if self.root_fallbacks:
            data["root_fallbacks"] = [f.to_dict() for f in self.root_fallbacks]
        data["matches"] = self.matches
        data["locators"] = {s.name: s.to_dict() for s in self.locators}
        return data


@dataclass
class ScanResult:
    suggestions: list[LocatorSuggestion]  # page-level elements
    components: list[ComponentSuggestion] = field(default_factory=list)
