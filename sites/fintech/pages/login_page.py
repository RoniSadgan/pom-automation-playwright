"""Page object for the fintech "login" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/login.yaml. Run `pom-scan --site fintech --page login` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage

if TYPE_CHECKING:
    from sites.fintech.pages.dashboard_page import DashboardPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "login.yaml"


class LoginPage(BasePage):
    PAGE_NAME = "login"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def demo_credentials(self) -> Locator:
        return self.loc("demo_credentials")

    @property
    def fill_demo_button(self) -> Locator:
        return self.loc("fill_demo_button")

    @property
    def login_form(self) -> Locator:
        return self.loc("login_form")

    @property
    def email_input(self) -> Locator:
        return self.loc("email_input")

    @property
    def password_input(self) -> Locator:
        return self.loc("password_input")

    @property
    def login_button(self) -> Locator:
        return self.loc("login_button")

    @property
    def login_error(self) -> Locator:
        return self.loc("login_error")

    # --- Actions -------------------------------------------------------------------------------
    def fill_demo_account(self) -> Self:
        """Fill the form with the demo account shown on the page (the "Fill Demo Account" button)."""
        self.fill_demo_button.click()
        return self

    def attempt_log_in(self, email: str, password: str) -> Self:
        """Submit the form and stay on this page (use for rejected logins)."""
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()
        return self

    def submit(self) -> DashboardPage:
        """Submit the already-filled form and land on the dashboard."""
        from sites.fintech.pages.dashboard_page import DashboardPage  # dashboard_page imports this module

        self.login_button.click()
        return DashboardPage(self.page, self.site).wait_until_loaded()

    def log_in(self, email: str, password: str) -> DashboardPage:
        """Log in successfully and land on the dashboard."""
        self.email_input.fill(email)
        self.password_input.fill(password)
        return self.submit()
