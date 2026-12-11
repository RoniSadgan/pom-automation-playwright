"""Page object for the mocksocial "login" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/login.yaml. Run `pom-scan --site mocksocial --page login` to refresh them.
"""

from pathlib import Path
from typing import Self

from playwright.sync_api import Locator

from framework.base_page import BasePage
from sites.mocksocial.pages.feed_page import FeedPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "login.yaml"


class LoginPage(BasePage):
    PAGE_NAME = "login"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def demo_credentials(self) -> Locator:
        return self.loc("demo_credentials")

    @property
    def use_demo_button(self) -> Locator:
        return self.loc("use_demo_button")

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
    def sign_in_button(self) -> Locator:
        return self.loc("sign_in_button")

    @property
    def login_error(self) -> Locator:
        return self.loc("login_error")

    # --- Actions -------------------------------------------------------------------------------
    def use_demo_account(self) -> Self:
        """Fill the form with the documented demo account (shown on the page)."""
        self.use_demo_button.click()
        return self

    def submit(self) -> FeedPage:
        """Submit the already-filled form and land on the feed."""
        self.sign_in_button.click()
        return FeedPage(self.page, self.site).wait_until_loaded()

    def attempt_sign_in(self, email: str, password: str) -> Self:
        """Submit the form and stay on this page (use for rejected sign-ins)."""
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.sign_in_button.click()
        return self

    def sign_in(self, email: str, password: str) -> FeedPage:
        """Sign in successfully and land on the feed."""
        self.attempt_sign_in(email, password)
        return FeedPage(self.page, self.site).wait_until_loaded()
