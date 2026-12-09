"""Page object for the saucedemo "login" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/login.yaml.
"""

from pathlib import Path
from typing import Self

from playwright.sync_api import Locator

from framework.base_page import BasePage
from sites.saucedemo.pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    PAGE_NAME = "login"
    LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "login.yaml"

    # --- Locators ------------------------------------------------------------------------------

    @property
    def username_input(self) -> Locator:
        return self.loc("username_input")

    @property
    def password_input(self) -> Locator:
        return self.loc("password_input")

    @property
    def login_button(self) -> Locator:
        return self.loc("login_button")

    @property
    def error_message(self) -> Locator:
        return self.loc("error_message")

    # --- Actions -------------------------------------------------------------------------------

    def attempt_login(self, username: str, password: str) -> Self:
        """Submit the form and stay on this page (use for failed-login tests)."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return self

    def login(self, username: str, password: str) -> InventoryPage:
        """Log in successfully and land on the inventory page."""
        self.attempt_login(username, password)
        return InventoryPage(self.page, self.site).wait_until_loaded()
