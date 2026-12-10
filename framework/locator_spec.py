"""LocatorSpec: a locator described as data (strategy + value) that resolves to a Playwright Locator.

Keeping locators as data (YAML) instead of code means a rescan of the site shows up as a small,
reviewable diff, and page objects never contain raw selector strings.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path

import yaml
from playwright.sync_api import Locator, Page

# Ordered from most to least stable. The scanner tries strategies in this order.
STRATEGIES = ("test_id", "role", "label", "placeholder", "text", "css")


@dataclass
class LocatorSpec:
    strategy: str
    value: str
    name: str | None = None  # accessible name, only used by the "role" strategy
    attribute: str | None = None  # test-id attribute, only used by the "test_id" strategy
    exact: bool = True

    def __post_init__(self) -> None:
        if self.strategy not in STRATEGIES:
            raise ValueError(f"Unknown strategy '{self.strategy}'. Expected one of {STRATEGIES}")

    def resolve(self, page: Page | Locator) -> Locator:
        """Resolve against a page, or within a Locator (a component's root): both have the same get_by_* API."""
        match self.strategy:
            case "test_id":
                attribute = self.attribute or "data-testid"
                if attribute == "data-testid":
                    return page.get_by_test_id(self.value)
                # Sites use different test-id attributes (data-test, data-qa, ...). An attribute
                # selector keeps each locator self-describing, so several sites can run in one session.
                return page.locator(f'[{attribute}="{self.value}"]')
            case "role":
                return page.get_by_role(self.value, name=self.name, exact=self.exact)  # type: ignore[arg-type]
            case "label":
                return page.get_by_label(self.value, exact=self.exact)
            case "placeholder":
                return page.get_by_placeholder(self.value, exact=self.exact)
            case "text":
                return page.get_by_text(self.value, exact=self.exact)
            case _:
                return page.locator(self.value)

    def describe(self) -> str:
        """Human-readable form, e.g. role=button[name="Login"]."""
        if self.strategy == "role":
            if not self.name:
                return f"role={self.value}"
            return f'role={self.value}[name="{self.name}"{"" if self.exact else "i"}]'
        if self.strategy == "test_id":
            return f'{self.attribute or "data-testid"}="{self.value}"'
        return f'{self.strategy}="{self.value}"'

    def to_dict(self) -> dict:
        """Compact dict for YAML: drop fields that are None or at their default."""
        data = {k: v for k, v in asdict(self).items() if v is not None}
        if data.get("exact") is True:
            data.pop("exact")
        return data

    @classmethod
    def from_dict(cls, data: dict) -> LocatorSpec:
        fields = {k: data[k] for k in ("strategy", "value", "name", "attribute", "exact") if k in data}
        return cls(**fields)


@dataclass
class LocatorEntry:
    """One named element in a locator file: the chosen locator plus scanner metadata."""

    spec: LocatorSpec
    unique: bool = True
    fallbacks: list[LocatorSpec] = field(default_factory=list)
    dynamic: bool = False  # only present after a user action (e.g. an error message); verify allows it missing
    state: str | None = None  # with dynamic: the configured page state (config/sites) it appears in
    matches: int | None = None  # element count the scanner saw, recorded for lists (unique: false)
    optional: bool = False  # component locators only: missing from some instances by design (a "Sale" badge)
    present_in: int | None = None  # with optional: instances that had the element when scanned


@dataclass
class ComponentDef:
    """A repeated structure (e.g. a product card): a root locator matching every instance, plus locators
    resolved *inside* one instance. `unique` on those means unique within an instance."""

    root: LocatorEntry
    locators: dict[str, LocatorEntry] = field(default_factory=dict)
    ignore: list[LocatorSpec] = field(default_factory=list)  # elements inside an instance left out on purpose


def _read(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(f"Locator file not found: {path}. Run pom-scan to create it.")
    return yaml.safe_load(path.read_text()) or {}


def _entry(raw: dict) -> LocatorEntry:
    return LocatorEntry(
        spec=LocatorSpec.from_dict(raw),
        unique=raw.get("unique", True),
        fallbacks=[LocatorSpec.from_dict(f) for f in raw.get("fallbacks", [])],
        dynamic=raw.get("dynamic", False),
        state=raw.get("state"),
        matches=raw.get("matches"),
        optional=raw.get("optional", False),
        present_in=raw.get("present_in"),
    )


def parse_ignore(items: list | None) -> list[LocatorSpec]:
    """An `ignore:` list: plain strings are CSS selectors, mappings are full locator specs."""
    return [LocatorSpec("css", item) if isinstance(item, str) else LocatorSpec.from_dict(item) for item in items or []]


def load_locators(path: Path) -> dict[str, LocatorEntry]:
    """Load a locators YAML file (as written by pom-scan, or by hand) into named entries."""
    return {name: _entry(raw) for name, raw in (_read(path).get("locators") or {}).items()}


def load_components(path: Path) -> dict[str, ComponentDef]:
    """Load the `components:` section of a locators YAML file."""
    components = {}
    for name, raw in (_read(path).get("components") or {}).items():
        root = _entry({**raw["root"], "unique": False, "matches": raw.get("matches"),
                       "fallbacks": raw.get("root_fallbacks", [])})
        components[name] = ComponentDef(root, {n: _entry(r) for n, r in (raw.get("locators") or {}).items()},
                                        parse_ignore(raw.get("ignore")))
    return components
