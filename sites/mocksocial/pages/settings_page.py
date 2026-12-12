"""Page object for the mocksocial "settings" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/settings.yaml. Run `pom-scan --site mocksocial --page settings` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage

if TYPE_CHECKING:
    from sites.mocksocial.pages.feed_page import FeedPage
    from sites.mocksocial.pages.login_page import LoginPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "settings.yaml"


class SettingsPage(BasePage):
    PAGE_NAME = "settings"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def brand_link(self) -> Locator:
        return self.loc("brand_link")

    @property
    def nav_feed_link(self) -> Locator:
        return self.loc("nav_feed_link")

    @property
    def nav_settings_link(self) -> Locator:
        return self.loc("nav_settings_link")

    @property
    def current_user_avatar(self) -> Locator:
        return self.loc("current_user_avatar")

    @property
    def current_user(self) -> Locator:
        return self.loc("current_user")

    @property
    def sign_out_button(self) -> Locator:
        return self.loc("sign_out_button")

    @property
    def settings_avatar(self) -> Locator:
        return self.loc("settings_avatar")

    @property
    def settings_preview_name(self) -> Locator:
        return self.loc("settings_preview_name")

    @property
    def settings_form(self) -> Locator:
        return self.loc("settings_form")

    @property
    def display_name_input(self) -> Locator:
        return self.loc("display_name_input")

    @property
    def bio_input(self) -> Locator:
        return self.loc("bio_input")

    @property
    def theme_select(self) -> Locator:
        return self.loc("theme_select")

    @property
    def email_notifications_checkbox(self) -> Locator:
        return self.loc("email_notifications_checkbox")

    @property
    def save_settings_button(self) -> Locator:
        return self.loc("save_settings_button")

    @property
    def settings_status(self) -> Locator:
        return self.loc("settings_status")

    # --- Actions -------------------------------------------------------------------------------
    def update_settings(self, *, display_name: str | None = None, bio: str | None = None,
                        theme: str | None = None, email_notifications: bool | None = None) -> Self:
        """Change the given fields (others stay as they are) and save. Shows settings_status when saved."""
        if display_name is not None:
            self.display_name_input.fill(display_name)
        if bio is not None:
            self.bio_input.fill(bio)
        if theme is not None:
            self.theme_select.select_option(theme)
        if email_notifications is not None:
            self.email_notifications_checkbox.set_checked(email_notifications)
        self.save_settings_button.click()
        return self

    def go_to_feed(self) -> FeedPage:
        from sites.mocksocial.pages.feed_page import FeedPage

        self.nav_feed_link.click()
        return FeedPage(self.page, self.site).wait_until_loaded()

    def sign_out(self) -> LoginPage:
        from sites.mocksocial.pages.login_page import LoginPage  # login_page imports feed_page

        self.sign_out_button.click()
        return LoginPage(self.page, self.site).wait_until_loaded()
