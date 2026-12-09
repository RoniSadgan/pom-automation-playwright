"""BasePage: shared behaviour for every page object, with no knowledge of any specific site."""

from __future__ import annotations

from functools import cache
from pathlib import Path
from typing import TYPE_CHECKING, ClassVar, Self, TypeVar

from playwright.sync_api import Locator, Page

from framework.config import SiteConfig
from framework.locator_spec import ComponentDef, LocatorEntry, load_components, load_locators

if TYPE_CHECKING:
    from framework.base_component import BaseComponent

C = TypeVar("C", bound="BaseComponent")


@cache
def _cached_locators(path: Path) -> dict[str, LocatorEntry]:
    return load_locators(path)


@cache
def _cached_components(path: Path) -> dict[str, ComponentDef]:
    return load_components(path)


def component_def(path: Path, name: str) -> ComponentDef:
    components = _cached_components(path)
    try:
        return components[name]
    except KeyError:
        raise KeyError(
            f"No component named '{name}' in {path.name}. Available: {sorted(components)}"
        ) from None


class BasePage:
    """Subclasses set PAGE_NAME (a key in the site config's `pages`) and LOCATORS_FILE.

    Page objects expose locators and *actions*. Assertions belong in tests, not here.
    """

    PAGE_NAME: ClassVar[str]
    LOCATORS_FILE: ClassVar[Path]

    def __init__(self, page: Page, site: SiteConfig) -> None:
        self.page = page
        self.site = site

    @property
    def url(self) -> str:
        return self.site.url_for(self.PAGE_NAME)

    def open(self) -> Self:
        self.page.goto(self.url)
        return self

    def wait_until_loaded(self) -> Self:
        """Wait until the browser is on this page's URL (useful after a navigation action)."""
        self.page.wait_for_url(self.url)
        return self

    def loc(self, name: str) -> Locator:
        """Resolve a named locator from this page's locator file."""
        locators = _cached_locators(self.LOCATORS_FILE)
        try:
            entry = locators[name]
        except KeyError:
            raise KeyError(
                f"No locator named '{name}' in {self.LOCATORS_FILE.name}. "
                f"Available: {sorted(locators)}. Was it renamed by a rescan?"
            ) from None
        return entry.spec.resolve(self.page)

    # --- components (repeated structures such as product cards) --------------------------------

    def component_roots(self, name: str) -> Locator:
        """One locator matching the root of every instance of a component, e.g. all product cards."""
        return component_def(self.LOCATORS_FILE, name).root.spec.resolve(self.page)

    def components(self, cls: type[C]) -> list[C]:
        """Every instance currently on the page, in page order. Like all(), this doesn't wait."""
        return [cls(root, self) for root in self.component_roots(cls.COMPONENT_NAME).all()]

    def component(self, cls: type[C], *, has_text: str | None = None, has: Locator | None = None) -> C:
        """The instance that contains `has_text` (substring) or the element `has`, e.g. one product card."""
        return cls(self.component_roots(cls.COMPONENT_NAME).filter(has_text=has_text, has=has), self)
