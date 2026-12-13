"""Page object for the fintech "activity" page.

Scaffolded by pom-generate, then edited by hand to add actions (search, filter, sort, requests).
Locators live in ../locators/activity.yaml. Run `pom-scan --site fintech --page activity` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_component import BaseComponent
from framework.base_page import BasePage

if TYPE_CHECKING:
    from sites.fintech.pages.dashboard_page import DashboardPage
    from sites.fintech.pages.login_page import LoginPage
    from sites.fintech.pages.wallet_page import WalletPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "activity.yaml"


class ActivityItem(BaseComponent):
    """One "activity_item" (data-testid="activity-item"). Locators resolve inside this instance only."""

    COMPONENT_NAME = "activity_item"
    LOCATORS_FILE = LOCATORS_FILE

    @property
    def activity_counterparty(self) -> Locator:
        return self.loc("activity_counterparty")

    @property
    def activity_type(self) -> Locator:
        return self.loc("activity_type")

    @property
    def activity_title(self) -> Locator:
        return self.loc("activity_title")

    @property
    def activity_category(self) -> Locator:
        return self.loc("activity_category")

    @property
    def activity_note(self) -> Locator:
        return self.loc("activity_note")

    @property
    def activity_amount(self) -> Locator:
        return self.loc("activity_amount")

    @property
    def activity_status(self) -> Locator:
        return self.loc("activity_status")

    @property
    def activity_date(self) -> Locator:
        return self.loc("activity_date")

    @property
    def pay_request_button(self) -> Locator:
        """Optional: not in every activity_item (in 2 of 8 when scanned)."""
        return self.loc("pay_request_button")

    @property
    def decline_request_button(self) -> Locator:
        """Optional: not in every activity_item (in 2 of 8 when scanned)."""
        return self.loc("decline_request_button")

    def pay(self) -> None:
        """Pay this pending request (only requests sent to you have the button)."""
        self.pay_request_button.click()

    def decline(self) -> None:
        """Decline a request to you, or cancel one you sent: either way it leaves the list."""
        self.decline_request_button.click()

class ActivityPage(BasePage):
    PAGE_NAME = "activity"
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
    def activity_balance(self) -> Locator:
        return self.loc("activity_balance")

    @property
    def activity_toolbar(self) -> Locator:
        return self.loc("activity_toolbar")

    @property
    def activity_search_input(self) -> Locator:
        return self.loc("activity_search_input")

    @property
    def activity_type_filter_select(self) -> Locator:
        return self.loc("activity_type_filter_select")

    @property
    def activity_sort_select(self) -> Locator:
        return self.loc("activity_sort_select")

    @property
    def activity_reset_button(self) -> Locator:
        return self.loc("activity_reset_button")

    @property
    def activity_count(self) -> Locator:
        return self.loc("activity_count")

    @property
    def activity_list(self) -> Locator:
        return self.loc("activity_list")

    @property
    def request_form(self) -> Locator:
        return self.loc("request_form")

    @property
    def request_from_input(self) -> Locator:
        return self.loc("request_from_input")

    @property
    def request_symbol(self) -> Locator:
        return self.loc("request_symbol")

    @property
    def request_amount_input(self) -> Locator:
        return self.loc("request_amount_input")

    @property
    def request_note_input(self) -> Locator:
        return self.loc("request_note_input")

    @property
    def request_button(self) -> Locator:
        return self.loc("request_button")

    @property
    def activity_empty(self) -> Locator:
        return self.loc("activity_empty")

    @property
    def activity_message(self) -> Locator:
        return self.loc("activity_message")

    @property
    def activity_error(self) -> Locator:
        return self.loc("activity_error")

    @property
    def request_error(self) -> Locator:
        return self.loc("request_error")

    @property
    def request_success(self) -> Locator:
        return self.loc("request_success")

    # --- ActivityItem components (8 when scanned) --------------------------

    @property
    def activity_items(self) -> Locator:
        """The root of every activity_item, e.g. for expect(...).to_have_count(n)."""
        return self.component_roots("activity_item")

    def activity_item_list(self) -> list[ActivityItem]:
        return self.components(ActivityItem)

    def activity_item(self, has_text: str) -> ActivityItem:
        """The activity_item containing has_text, e.g. its title."""
        return self.component(ActivityItem, has_text=has_text)

    # --- Actions -------------------------------------------------------------------------------
    TYPES = ("All", "Sent", "Received", "Requests")
    SORTS = ("Newest First", "Amount: High to Low", "Amount: Low to High")

    def wait_until_loaded(self) -> Self:
        """On the activity URL with the list rendered (activity_count is filled in by the same render)."""
        super().wait_until_loaded()
        self.activity_count.wait_for()
        return self

    def open(self) -> Self:
        return super().open().wait_until_loaded()

    def search(self, text: str) -> Self:
        """Type into Search: the list filters live, by counterparty, title, category or note."""
        self.activity_search_input.fill(text)
        return self

    def filter_by_type(self, label: str) -> Self:
        """One of TYPES (the option labels)."""
        self.activity_type_filter_select.select_option(label=label)
        return self

    def sort_by(self, label: str) -> Self:
        """One of SORTS (the option labels)."""
        self.activity_sort_select.select_option(label=label)
        return self

    def reset_filters(self) -> Self:
        self.activity_reset_button.click()
        return self

    def request_money(self, from_whom: str, amount: str, note: str | None = None) -> Self:
        """Create a Pending request. Shows request_success, or request_error when rejected."""
        self.request_from_input.fill(from_whom)
        self.request_amount_input.fill(amount)
        if note is not None:
            self.request_note_input.fill(note)
        self.request_button.click()
        return self

    def counterparties(self) -> list[str]:
        """Counterparty names of the rows shown, in list order."""
        return [item.activity_counterparty.inner_text() for item in self.activity_item_list()]

    def amounts(self) -> list[str]:
        """Signed amounts of the rows shown, in list order, e.g. "+$1,200.00"."""
        return [item.activity_amount.inner_text() for item in self.activity_item_list()]

    def go_to_dashboard(self) -> DashboardPage:
        from sites.fintech.pages.dashboard_page import DashboardPage

        self.nav_dashboard_link.click()
        return DashboardPage(self.page, self.site).wait_until_loaded()

    def go_to_wallet(self) -> WalletPage:
        from sites.fintech.pages.wallet_page import WalletPage

        self.nav_wallet_link.click()
        return WalletPage(self.page, self.site).wait_until_loaded()

    def log_out(self) -> LoginPage:
        from sites.fintech.pages.login_page import LoginPage

        self.logout_button.click()
        return LoginPage(self.page, self.site).wait_until_loaded()
