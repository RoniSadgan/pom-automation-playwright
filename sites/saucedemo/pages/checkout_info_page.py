"""Page object for the saucedemo "checkout_info" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/checkout_info.yaml. Run `pom-scan --site saucedemo --page checkout_info` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage
from sites.saucedemo.pages.checkout_overview_page import CheckoutOverviewPage

if TYPE_CHECKING:
    from sites.saucedemo.pages.cart_page import CartPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "checkout_info.yaml"


class CheckoutInfoPage(BasePage):
    PAGE_NAME = "checkout_info"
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
    def first_name_input(self) -> Locator:
        return self.loc("first_name_input")

    @property
    def last_name_input(self) -> Locator:
        return self.loc("last_name_input")

    @property
    def postal_code_input(self) -> Locator:
        return self.loc("postal_code_input")

    @property
    def cancel_button(self) -> Locator:
        return self.loc("cancel_button")

    @property
    def continue_button(self) -> Locator:
        return self.loc("continue_button")

    @property
    def error_message(self) -> Locator:
        return self.loc("error_message")

    @property
    def error_close_button(self) -> Locator:
        return self.loc("error_close_button")

    # --- Actions -------------------------------------------------------------------------------
    def fill_info(self, first_name: str, last_name: str, postal_code: str) -> Self:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        return self

    def attempt_continue(self, first_name: str = "", last_name: str = "", postal_code: str = "") -> Self:
        """Submit the form and stay on this page (use for validation tests)."""
        self.fill_info(first_name, last_name, postal_code)
        self.continue_button.click()
        return self

    def continue_to_overview(self, first_name: str, last_name: str, postal_code: str) -> CheckoutOverviewPage:
        self.attempt_continue(first_name, last_name, postal_code)
        return CheckoutOverviewPage(self.page, self.site).wait_until_loaded()

    def cancel(self) -> CartPage:
        from sites.saucedemo.pages.cart_page import CartPage  # cart_page imports this module

        self.cancel_button.click()
        return CartPage(self.page, self.site).wait_until_loaded()
