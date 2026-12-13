"""Page object for the fintech "dashboard" page.

Scaffolded by pom-generate, then edited by hand to add actions (send money, add funds, quick contacts).
Locators live in ../locators/dashboard.yaml. Run `pom-scan --site fintech --page dashboard` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_component import BaseComponent
from framework.base_page import BasePage

if TYPE_CHECKING:
    from sites.fintech.pages.activity_page import ActivityPage
    from sites.fintech.pages.login_page import LoginPage
    from sites.fintech.pages.wallet_page import WalletPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "dashboard.yaml"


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


class QuickContact(BaseComponent):
    """One "quick_contact" (data-testid="quick-contact"). Locators resolve inside this instance only."""

    COMPONENT_NAME = "quick_contact"
    LOCATORS_FILE = LOCATORS_FILE

    @property
    def contact_chip_button(self) -> Locator:
        return self.loc("contact_chip_button")

    @property
    def contact_avatar(self) -> Locator:
        return self.loc("contact_avatar")

    @property
    def contact_name(self) -> Locator:
        return self.loc("contact_name")

    def pick(self) -> None:
        """Click the chip: it fills the Send Money recipient with this contact's name."""
        self.contact_chip_button.click()

class DashboardPage(BasePage):
    PAGE_NAME = "dashboard"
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
    def greeting(self) -> Locator:
        return self.loc("greeting")

    @property
    def balance_card(self) -> Locator:
        return self.loc("balance_card")

    @property
    def hero_card_status(self) -> Locator:
        return self.loc("hero_card_status")

    @property
    def balance_amount(self) -> Locator:
        return self.loc("balance_amount")

    @property
    def balance_currency(self) -> Locator:
        return self.loc("balance_currency")

    @property
    def quick_link_activity_link(self) -> Locator:
        return self.loc("quick_link_activity_link")

    @property
    def quick_link_wallet_link(self) -> Locator:
        return self.loc("quick_link_wallet_link")

    @property
    def limit_hint(self) -> Locator:
        return self.loc("limit_hint")

    @property
    def send_money_form(self) -> Locator:
        return self.loc("send_money_form")

    @property
    def recipient_input(self) -> Locator:
        return self.loc("recipient_input")

    @property
    def amount_symbol(self) -> Locator:
        return self.loc("amount_symbol")

    @property
    def amount_input(self) -> Locator:
        return self.loc("amount_input")

    @property
    def note_input(self) -> Locator:
        return self.loc("note_input")

    @property
    def send_button(self) -> Locator:
        return self.loc("send_button")

    @property
    def view_all_activity_link(self) -> Locator:
        return self.loc("view_all_activity_link")

    @property
    def recent_activity(self) -> Locator:
        return self.loc("recent_activity")

    @property
    def total_received_card(self) -> Locator:
        return self.loc("total_received_card")

    @property
    def total_received(self) -> Locator:
        return self.loc("total_received")

    @property
    def total_sent_card(self) -> Locator:
        return self.loc("total_sent_card")

    @property
    def total_sent(self) -> Locator:
        return self.loc("total_sent")

    @property
    def contact_list(self) -> Locator:
        return self.loc("contact_list")

    @property
    def add_funds_form(self) -> Locator:
        return self.loc("add_funds_form")

    @property
    def funds_symbol(self) -> Locator:
        return self.loc("funds_symbol")

    @property
    def add_funds_input(self) -> Locator:
        return self.loc("add_funds_input")

    @property
    def add_funds_button(self) -> Locator:
        return self.loc("add_funds_button")

    @property
    def send_error(self) -> Locator:
        return self.loc("send_error")

    @property
    def send_success(self) -> Locator:
        return self.loc("send_success")

    @property
    def add_funds_error(self) -> Locator:
        return self.loc("add_funds_error")

    @property
    def add_funds_success(self) -> Locator:
        return self.loc("add_funds_success")

    # --- ActivityItem components (5 when scanned) --------------------------

    @property
    def activity_items(self) -> Locator:
        """The root of every activity_item, e.g. for expect(...).to_have_count(n)."""
        return self.component_roots("activity_item")

    def activity_item_list(self) -> list[ActivityItem]:
        return self.components(ActivityItem)

    def activity_item(self, has_text: str) -> ActivityItem:
        """The activity_item containing has_text, e.g. its title."""
        return self.component(ActivityItem, has_text=has_text)

    # --- QuickContact components (4 when scanned) --------------------------

    @property
    def quick_contacts(self) -> Locator:
        """The root of every quick_contact, e.g. for expect(...).to_have_count(n)."""
        return self.component_roots("quick_contact")

    def quick_contact_list(self) -> list[QuickContact]:
        return self.components(QuickContact)

    def quick_contact(self, has_text: str) -> QuickContact:
        """The quick_contact containing has_text, e.g. its title."""
        return self.component(QuickContact, has_text=has_text)

    # --- Actions -------------------------------------------------------------------------------
    def wait_until_loaded(self) -> Self:
        """On the dashboard URL with the recent-activity feed rendered (list reads don't auto-wait)."""
        super().wait_until_loaded()
        self.activity_items.first.wait_for()
        return self

    def open(self) -> Self:
        return super().open().wait_until_loaded()

    def pick_contact(self, name: str) -> Self:
        """Click a Quick Contacts chip, which fills the recipient field."""
        self.quick_contact(name).pick()
        return self

    def send_money(self, recipient: str | None, amount: str, note: str | None = None) -> Self:
        """Fill and submit Send Money. recipient=None keeps what is already there (e.g. from a contact chip).

        Shows send_success when the transfer went through, send_error when it was rejected.
        """
        if recipient is not None:
            self.recipient_input.fill(recipient)
        self.amount_input.fill(amount)
        if note is not None:
            self.note_input.fill(note)
        self.send_button.click()
        return self

    def add_funds(self, amount: str) -> Self:
        """Top up from the linked bank. Shows add_funds_success or add_funds_error."""
        self.add_funds_input.fill(amount)
        self.add_funds_button.click()
        return self

    def recent_counterparties(self) -> list[str]:
        """Counterparty names in the Recent Activity feed, newest first."""
        return [item.activity_counterparty.inner_text() for item in self.activity_item_list()]

    def go_to_activity(self) -> ActivityPage:
        from sites.fintech.pages.activity_page import ActivityPage

        self.nav_activity_link.click()
        return ActivityPage(self.page, self.site).wait_until_loaded()

    def go_to_wallet(self) -> WalletPage:
        from sites.fintech.pages.wallet_page import WalletPage

        self.nav_wallet_link.click()
        return WalletPage(self.page, self.site).wait_until_loaded()

    def log_out(self) -> LoginPage:
        from sites.fintech.pages.login_page import LoginPage

        self.logout_button.click()
        return LoginPage(self.page, self.site).wait_until_loaded()
