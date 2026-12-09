"""Data the scanner passes between its extraction and ranking steps."""

from __future__ import annotations

from dataclasses import dataclass, field

from framework.locator_spec import LocatorSpec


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


@dataclass
class LocatorSuggestion:
    """The scanner's recommendation for one element."""

    name: str  # python-friendly name, e.g. "login_button"
    spec: LocatorSpec  # best locator found
    unique: bool  # False means no strategy matched exactly this one element
    fallbacks: list[LocatorSpec] = field(default_factory=list)  # other unique options, best first
    matches: int = 1  # how many elements the locator matches (>1 for lists and flagged duplicates)

    def to_dict(self) -> dict:
        data = self.spec.to_dict()
        data["unique"] = self.unique
        if self.matches > 1:
            data["matches"] = self.matches
        if self.fallbacks:
            data["fallbacks"] = [f.to_dict() for f in self.fallbacks]
        return data
