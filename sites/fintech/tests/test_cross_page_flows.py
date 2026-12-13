"""Journeys across PayFlow's pages: wallet state set on one page must show up correctly on the others."""

import pytest
from playwright.sync_api import expect

from framework.config import SiteConfig
from sites.fintech.pages.activity_page import ActivityPage
from sites.fintech.pages.dashboard_page import DashboardPage
from sites.fintech.pages.wallet_page import WalletPage

pytestmark = pytest.mark.local

NEWEST_FIRST = ["Acme Studio", "Maya Chen", "Daniel Levi", "City Power Co.", "Sofia Rossi", "Omar Haddad",
                "FreshMart", "Maya Chen"]


def test_top_up_send_freeze_and_pay_journey(dashboard_page: DashboardPage) -> None:
    dashboard_page.add_funds("500")
    expect(dashboard_page.balance_amount).to_have_text("$2,950.00")
    dashboard_page.send_money("Sofia Rossi", "120", note="Flowers")
    expect(dashboard_page.balance_amount).to_have_text("$2,830.00")

    activity = dashboard_page.go_to_activity()
    activity.filter_by_type("Sent")
    expect(activity.activity_items).to_have_count(4)
    expect(activity.activity_items.first).to_contain_text("Sofia Rossi")
    activity.search("flowers")
    expect(activity.activity_items).to_have_count(1)
    expect(activity.activity_item_list()[0].activity_amount).to_have_text("-$120.00")
    activity.reset_filters()

    activity = activity.go_to_wallet().toggle_card_freeze().go_to_activity()
    request = activity.activity_item("Daniel Levi")
    request.pay()
    expect(activity.activity_error).to_contain_text("Your card is frozen.")
    expect(request.activity_status).to_have_text("Pending")

    activity = activity.go_to_wallet().toggle_card_freeze().go_to_activity()
    request = activity.activity_item("Daniel Levi")
    request.pay()
    expect(activity.activity_message).to_have_text("You paid $75.00 to Daniel Levi.")
    expect(request.activity_status).to_have_text("Completed")

    dashboard = activity.go_to_dashboard()
    expect(dashboard.hero_card_status).to_have_text("Active")
    expect(dashboard.balance_amount).to_have_text("$2,755.00")
    expect(dashboard.total_received).to_have_text("$2,375.00")
    expect(dashboard.total_sent).to_have_text("$458.60")


def test_repeat_transfers_with_quick_contacts(dashboard_page: DashboardPage) -> None:
    for name, amount in [("Maya Chen", "10"), ("Daniel Levi", "5.25"), ("Maya Chen", "2.50")]:
        dashboard_page.pick_contact(name)
        expect(dashboard_page.recipient_input).to_have_value(name)
        dashboard_page.send_money(None, amount)
        expect(dashboard_page.send_success).to_contain_text(f"to {name}.")
        expect(dashboard_page.recipient_input).to_have_value("")  # cleared, ready for the next chip
    expect(dashboard_page.balance_amount).to_have_text("$2,432.25")
    assert dashboard_page.recent_counterparties()[:3] == ["Maya Chen", "Daniel Levi", "Maya Chen"]
    activity = dashboard_page.go_to_activity().search("Maya")
    expect(activity.activity_count).to_have_text("Showing 4 of 11 transactions")
    assert activity.amounts() == ["-$2.50", "-$10.00", "-$42.50", "+$25.00"]


def test_reset_demo_data_restores_every_page(dashboard_page: DashboardPage) -> None:
    dashboard_page.send_money("Omar Haddad", "300").add_funds("50")
    activity = dashboard_page.go_to_activity()
    activity.request_money("Sofia Rossi", "40")
    activity.activity_item("Daniel Levi").decline()
    wallet = activity.go_to_wallet().update_preferences(holder_name="Jordan Lee", currency="EUR")
    wallet.toggle_card_freeze().reset_demo_data()

    dashboard = wallet.go_to_dashboard()
    expect(dashboard.balance_amount).to_have_text("$2,450.00")
    expect(dashboard.total_received).to_have_text("$1,875.00")
    expect(dashboard.total_sent).to_have_text("$263.60")
    expect(dashboard.hero_card_status).to_have_text("Active")
    expect(dashboard.currency_badge).to_have_text("USD")
    expect(dashboard.greeting).to_have_text("Good to see you, Alex")
    assert dashboard.recent_counterparties() == NEWEST_FIRST[:5]

    activity = dashboard.go_to_activity()
    expect(activity.activity_count).to_have_text("Showing 8 of 8 transactions")
    assert activity.counterparties() == NEWEST_FIRST
    request = activity.activity_item("Daniel Levi")
    expect(request.activity_status).to_have_text("Pending")
    expect(request.pay_request_button).to_be_visible()


def test_display_currency_reaches_every_form_and_list(wallet_page: WalletPage) -> None:
    dashboard = wallet_page.update_preferences(currency="ILS").go_to_dashboard()
    expect(dashboard.currency_badge).to_have_text("ILS")
    expect(dashboard.amount_symbol).to_have_text("₪")
    expect(dashboard.funds_symbol).to_have_text("₪")
    activity = dashboard.go_to_activity()
    expect(activity.request_symbol).to_have_text("₪")
    expect(activity.activity_balance).to_have_text("₪8,942.50")
    expect(activity.activity_item_list()[0].activity_amount).to_have_text("+₪4,380.00")  # $1,200.00
    activity.request_money("Sofia Rossi", "73")  # typed in shekels: $20.00 underneath
    expect(activity.request_success).to_have_text("Requested ₪73.00 from Sofia Rossi.")
    activity = activity.go_to_wallet().update_preferences(currency="USD").go_to_activity()
    expect(activity.request_symbol).to_have_text("$")
    expect(activity.activity_item_list()[0].activity_amount).to_have_text("+$20.00")


def test_holder_name_shows_in_every_header(wallet_page: WalletPage) -> None:
    wallet = wallet_page.update_preferences(holder_name="Priya Natarajan")
    activity = wallet.go_to_activity()
    expect(activity.user_name).to_have_text("Priya Natarajan")
    expect(activity.user_avatar).to_have_text("PN")
    dashboard = activity.go_to_dashboard()
    dashboard.page.reload()
    expect(dashboard.user_avatar).to_have_text("PN")
    expect(dashboard.greeting).to_have_text("Good to see you, Priya")


def test_pending_request_shows_in_the_dashboard_feed(activity_page: ActivityPage) -> None:
    activity_page.request_money("Omar Haddad", "60", note="Concert")
    dashboard = activity_page.go_to_dashboard()
    latest = dashboard.activity_item_list()[0]
    expect(latest.activity_counterparty).to_have_text("Omar Haddad")
    expect(latest.activity_type).to_have_text("You requested")
    expect(latest.activity_amount).to_have_text("+$60.00")
    expect(latest.activity_status).to_have_text("Pending")
    expect(latest.activity_note).to_have_text("“Concert”")
    expect(dashboard.balance_amount).to_have_text("$2,450.00")
    expect(dashboard.total_received).to_have_text("$1,875.00")


def test_wallet_survives_logging_out_and_back_in(dashboard_page: DashboardPage, site_config: SiteConfig) -> None:
    dashboard_page.send_money("Maya Chen", "100")
    dashboard = dashboard_page.go_to_wallet().toggle_card_freeze().go_to_dashboard()
    user = site_config.user()
    dashboard = dashboard.log_out().log_in(user.username, user.password)
    expect(dashboard.balance_amount).to_have_text("$2,350.00")
    expect(dashboard.hero_card_status).to_have_text("Frozen")
    expect(dashboard.activity_item_list()[0].activity_amount).to_have_text("-$100.00")


def test_links_between_pages_and_active_nav(dashboard_page: DashboardPage) -> None:
    page, site = dashboard_page.page, dashboard_page.site
    expect(dashboard_page.nav_dashboard_link).to_have_attribute("aria-current", "page")
    dashboard_page.quick_link_activity_link.click()
    activity = ActivityPage(page, site).wait_until_loaded()
    expect(activity.nav_activity_link).to_have_attribute("aria-current", "page")
    expect(activity.nav_dashboard_link).not_to_have_attribute("aria-current", "page")
    activity.brand_link.click()
    dashboard = DashboardPage(page, site).wait_until_loaded()
    dashboard.quick_link_wallet_link.click()
    wallet = WalletPage(page, site).wait_until_loaded()
    expect(wallet.nav_wallet_link).to_have_attribute("aria-current", "page")
    dashboard = wallet.go_to_dashboard()
    dashboard.view_all_activity_link.click()
    ActivityPage(page, site).wait_until_loaded()
