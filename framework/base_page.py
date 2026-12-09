"""BasePage: shared behaviour for every page object, with no knowledge of any specific site."""

from __future__ import annotations

from functools import cache
from pathlib import Path
from typing import ClassVar, Self

from playwright.sync_api import Locator, Page

from framework.config import SiteConfig
from framework.locator_spec import LocatorEntry, load_locators


@cache
def _cached_locators(path: Path) -> dict[str, LocatorEntry]:
    return load_locators(path)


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
