"""Page object for the fintech "wallet" page.

Scaffolded by pom-generate, then edited by hand to add actions (freeze card, preferences, reset).
Locators live in ../locators/wallet.yaml. Run `pom-scan --site fintech --page wallet` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage

if TYPE_CHECKING:
    from sites.fintech.pages.activity_page import ActivityPage
    from sites.fintech.pages.dashboard_page import DashboardPage
    from sites.fintech.pages.login_page import LoginPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "wallet.yaml"


class WalletPage(BasePage):
    PAGE_NAME = "wallet"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def brand_link(self) -> Locator:
        return self.loc("brand_link")

    @property
    def nav_dashboard_link(self) -> Locator:
        return self.loc("nav_dashboard_link")

    @property
    def nav_activity_link(self) -> Locator:
        return self.loc("nav_activity_link")

    @property
    def nav_wallet_link(self) -> Locator:
        return self.loc("nav_wallet_link")

    @property
    def user_badge(self) -> Locator:
        return self.loc("user_badge")

    @property
    def user_avatar(self) -> Locator:
        return self.loc("user_avatar")

    @property
    def user_name(self) -> Locator:
        return self.loc("user_name")

    @property
    def currency_badge(self) -> Locator:
        return self.loc("currency_badge")

    @property
    def logout_button(self) -> Locator:
        return self.loc("logout_button")

    @property
    def wallet_balance(self) -> Locator:
        return self.loc("wallet_balance")

    @property
    def virtual_card(self) -> Locator:
        return self.loc("virtual_card")

    @property
    def card_status(self) -> Locator:
        return self.loc("card_status")

    @property
    def card_number(self) -> Locator:
        return self.loc("card_number")

    @property
    def card_holder(self) -> Locator:
        return self.loc("card_holder")

    @property
    def card_expiry(self) -> Locator:
        return self.loc("card_expiry")

    @property
    def freeze_toggle_button(self) -> Locator:
        return self.loc("freeze_toggle_button")

    @property
    def reset_demo_button(self) -> Locator:
        return self.loc("reset_demo_button")

    @property
    def preferences_form(self) -> Locator:
        return self.loc("preferences_form")

    @property
    def holder_name_input(self) -> Locator:
        return self.loc("holder_name_input")

    @property
    def currency_select(self) -> Locator:
        return self.loc("currency_select")

    @property
    def rate_note(self) -> Locator:
        return self.loc("rate_note")

    @property
    def limit_input(self) -> Locator:
        return self.loc("limit_input")

    @property
    def save_preferences_button(self) -> Locator:
        return self.loc("save_preferences_button")

    @property
    def card_message(self) -> Locator:
        return self.loc("card_message")

    @property
    def preferences_success(self) -> Locator:
        return self.loc("preferences_success")

    @property
    def preferences_error(self) -> Locator:
        return self.loc("preferences_error")

    # --- Actions -------------------------------------------------------------------------------
    def toggle_card_freeze(self) -> Self:
        """Freeze the card if it is active, unfreeze it if frozen. Shows card_message."""
        self.freeze_toggle_button.click()
        return self

    def update_preferences(self, *, holder_name: str | None = None, currency: str | None = None,
                           transfer_limit: str | None = None) -> Self:
        """Change the given fields (others stay as they are) and save.

        currency is a code (USD, EUR, ILS). Shows preferences_success, or preferences_error when rejected.
        """
        if holder_name is not None:
            self.holder_name_input.fill(holder_name)
        if currency is not None:
            self.currency_select.select_option(currency)
        if transfer_limit is not None:
            self.limit_input.fill(transfer_limit)
        self.save_preferences_button.click()
        return self

    def reset_demo_data(self) -> Self:
        """Restore the seed wallet (balance, transactions, card and preferences). Stays signed in."""
        self.reset_demo_button.click()
        return self

    def go_to_dashboard(self) -> DashboardPage:
        from sites.fintech.pages.dashboard_page import DashboardPage

        self.nav_dashboard_link.click()
        return DashboardPage(self.page, self.site).wait_until_loaded()

    def go_to_activity(self) -> ActivityPage:
        from sites.fintech.pages.activity_page import ActivityPage

        self.nav_activity_link.click()
        return ActivityPage(self.page, self.site).wait_until_loaded()

    def log_out(self) -> LoginPage:
        from sites.fintech.pages.login_page import LoginPage

        self.logout_button.click()
        return LoginPage(self.page, self.site).wait_until_loaded()
