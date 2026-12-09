"""Page object for the the_internet "secure" page (shown after logging in).

Scaffolded by pom-generate from hand-written locators, then edited by hand to add actions.
Locators live in ../locators/secure.yaml.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from playwright.sync_api import Locator

from framework.base_page import BasePage

if TYPE_CHECKING:  # LoginPage imports SecurePage, so import it lazily to avoid a cycle
    from sites.the_internet.pages.login_page import LoginPage


class SecurePage(BasePage):
    PAGE_NAME = "secure"
    LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "secure.yaml"

    # --- Locators ------------------------------------------------------------------------------

    @property
    def heading(self) -> Locator:
        return self.loc("heading")

    @property
    def flash_message(self) -> Locator:
        return self.loc("flash_message")

    @property
    def logout_button(self) -> Locator:
        return self.loc("logout_button")

    # --- Actions -------------------------------------------------------------------------------

    def logout(self) -> LoginPage:
        from sites.the_internet.pages.login_page import LoginPage

        self.logout_button.click()
        return LoginPage(self.page, self.site).wait_until_loaded()
