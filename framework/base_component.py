"""BaseComponent: a repeated structure inside a page (a product card, a table row), with no site knowledge.

A component wraps the root Locator of one instance (or of all instances, for list-style reads) and
resolves its own named locators *inside* that root, from the page's locator file `components:` section.
Like page objects, components expose locators and actions; assertions belong in tests.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, ClassVar

from playwright.sync_api import Locator, Page

from framework.base_page import component_def

if TYPE_CHECKING:
    from framework.base_page import BasePage


class BaseComponent:
    """Subclasses set COMPONENT_NAME (a key under `components:`) and LOCATORS_FILE (the page's YAML)."""

    COMPONENT_NAME: ClassVar[str]
    LOCATORS_FILE: ClassVar[Path]

    def __init__(self, root: Locator, page_object: BasePage | None = None) -> None:
        self.root = root
        self.page_object = page_object  # the page it belongs to, for actions that navigate

    @property
    def page(self) -> Page:
        return self.root.page

    def loc(self, name: str) -> Locator:
        """Resolve a named locator inside this component's root."""
        component = component_def(self.LOCATORS_FILE, self.COMPONENT_NAME)
        try:
            entry = component.locators[name]
        except KeyError:
            raise KeyError(
                f"No locator named '{name}' in component '{self.COMPONENT_NAME}' of {self.LOCATORS_FILE.name}. "
                f"Available: {sorted(component.locators)}. Was it renamed by a rescan?"
            ) from None
        return entry.spec.resolve(self.root)
