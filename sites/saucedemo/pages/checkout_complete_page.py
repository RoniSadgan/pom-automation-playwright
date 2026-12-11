"""Page object for the saucedemo "checkout_complete" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/checkout_complete.yaml. Run `pom-scan --site saucedemo --page checkout_complete` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage

if TYPE_CHECKING:
    from sites.saucedemo.pages.inventory_page import InventoryPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "checkout_complete.yaml"


class CheckoutCompletePage(BasePage):
    PAGE_NAME = "checkout_complete"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def menu_button(self) -> Locator:
        return self.loc("menu_button")

    @property
    def cart_link(self) -> Locator:
        return self.loc("cart_link")

    @property
    def title(self) -> Locator:
        return self.loc("title")

    @property
    def complete_header(self) -> Locator:
        return self.loc("complete_header")

    @property
    def complete_text(self) -> Locator:
        return self.loc("complete_text")

    @property
    def back_home_button(self) -> Locator:
        return self.loc("back_home_button")

    # --- Actions -------------------------------------------------------------------------------
    def wait_until_loaded(self) -> Self:
        super().wait_until_loaded()
        self.complete_header.wait_for()
        return self

    def back_home(self) -> InventoryPage:
        from sites.saucedemo.pages.inventory_page import InventoryPage

        self.back_home_button.click()
        return InventoryPage(self.page, self.site).wait_until_loaded()
