"""Send Money, Add Funds and Quick Contacts on the PayFlow dashboard, with their financial validation."""

import pytest
from playwright.sync_api import expect

from sites.fintech.pages.dashboard_page import DashboardPage

pytestmark = pytest.mark.local

SEED_BALANCE, SEED_RECEIVED, SEED_SENT = "$2,450.00", "$1,875.00", "$263.60"
NEWEST_SEED_PARTY = "Acme Studio"  # newest seeded transaction: still first when nothing was added


def expect_wallet_unchanged(dashboard: DashboardPage) -> None:
    expect(dashboard.balance_amount).to_have_text(SEED_BALANCE)
    expect(dashboard.total_sent).to_have_text(SEED_SENT)
    expect(dashboard.activity_items.first).to_contain_text(NEWEST_SEED_PARTY)


def test_quick_contact_fills_the_recipient(dashboard_page: DashboardPage) -> None:
    expect(dashboard_page.quick_contacts).to_have_count(4)
    dashboard_page.pick_contact("Sofia Rossi")
    expect(dashboard_page.recipient_input).to_have_value("Sofia Rossi")
    expect(dashboard_page.amount_input).to_be_focused()


def test_transfer_updates_balance_totals_and_feed(dashboard_page: DashboardPage) -> None:
    dashboard_page.pick_contact("Maya Chen").send_money(None, "25.00", note="Coffee")
    expect(dashboard_page.send_success).to_have_text("You sent $25.00 to Maya Chen.")
    expect(dashboard_page.balance_amount).to_have_text("$2,425.00")
    expect(dashboard_page.total_sent).to_have_text("$288.60")
    expect(dashboard_page.total_received).to_have_text(SEED_RECEIVED)
    latest = dashboard_page.activity_item_list()[0]
    expect(latest.activity_counterparty).to_have_text("Maya Chen")
    expect(latest.activity_amount).to_have_text("-$25.00")
    expect(latest.activity_status).to_have_text("Completed")
    expect(latest.activity_note).to_have_text("“Coffee”")
    expect(dashboard_page.activity_items).to_have_count(5)  # the feed shows the latest five
    expect(dashboard_page.recipient_input).to_have_value("")  # the form is cleared for the next transfer
    expect(dashboard_page.amount_input).to_have_value("")


def test_add_funds_tops_up_the_balance(dashboard_page: DashboardPage) -> None:
    dashboard_page.add_funds("100")
    expect(dashboard_page.add_funds_success).to_have_text("$100.00 added to your balance.")
    expect(dashboard_page.balance_amount).to_have_text("$2,550.00")
    expect(dashboard_page.total_received).to_have_text("$1,975.00")
    latest = dashboard_page.activity_item_list()[0]
    expect(latest.activity_counterparty).to_have_text("Linked bank •••• 7310")
    expect(latest.activity_amount).to_have_text("+$100.00")


def test_add_funds_requires_a_positive_amount(dashboard_page: DashboardPage) -> None:
    dashboard_page.add_funds("0")
    expect(dashboard_page.add_funds_error).to_have_text("Enter an amount greater than zero.")
    dashboard_page.add_funds("ten dollars")
    expect(dashboard_page.add_funds_error).to_have_text("Enter a valid amount, like 25.00.")
    expect(dashboard_page.add_funds_success).to_be_hidden()
    expect(dashboard_page.balance_amount).to_have_text(SEED_BALANCE)


@pytest.mark.parametrize(("recipient", "amount", "error"), [
    ("", "10", "Enter a recipient."),
    ("Maya Chen", "0", "Enter an amount greater than zero."),
    ("Maya Chen", "-15", "Enter an amount greater than zero."),
    ("Maya Chen", "abc", "Enter a valid amount, like 25.00."),
], ids=["empty_recipient", "zero", "negative", "non_numeric"])
def test_invalid_transfer_is_rejected(dashboard_page: DashboardPage, recipient: str, amount: str,
                                      error: str) -> None:
    dashboard_page.send_money(recipient, amount)
    expect(dashboard_page.send_error).to_have_text(error)
    expect(dashboard_page.send_success).to_be_hidden()
    expect_wallet_unchanged(dashboard_page)


def test_overdraft_is_prevented(dashboard_page: DashboardPage) -> None:
    dashboard_page.send_money("Daniel Levi", "2450.01")
    expect(dashboard_page.send_error).to_have_text("Insufficient funds. Your available balance is $2,450.00.")
    expect_wallet_unchanged(dashboard_page)


def test_spending_limit_is_enforced(dashboard_page: DashboardPage) -> None:
    expect(dashboard_page.limit_hint).to_have_text("Max per transfer: $1,000.00")
    dashboard_page.send_money("Omar Haddad", "1000.01")
    expect(dashboard_page.send_error).to_have_text("This transfer exceeds your limit of $1,000.00 per transfer.")
    expect_wallet_unchanged(dashboard_page)
    dashboard_page.send_money("Omar Haddad", "1000")  # exactly the limit is allowed
    expect(dashboard_page.send_success).to_have_text("You sent $1,000.00 to Omar Haddad.")
    expect(dashboard_page.send_error).to_be_hidden()
    expect(dashboard_page.balance_amount).to_have_text("$1,450.00")


def test_frozen_card_blocks_transfers(dashboard_page: DashboardPage) -> None:
    dashboard = dashboard_page.go_to_wallet().toggle_card_freeze().go_to_dashboard()
    expect(dashboard.hero_card_status).to_have_text("Frozen")
    dashboard.send_money("Maya Chen", "10")
    expect(dashboard.send_error).to_have_text(
        "Your card is frozen. Unfreeze it in Cards & Settings to send money.")
    expect_wallet_unchanged(dashboard)
