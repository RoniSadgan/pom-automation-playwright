"""Money edge cases in PayFlow: exact boundaries, cent precision, amount formats and currency conversion.

The wallet keeps money in USD underneath; the display currency changes how amounts are shown and typed.
Seed wallet: balance $2,450.00, received $1,875.00, sent $263.60, limit $1,000.00, two pending requests.
"""

import pytest
from playwright.sync_api import expect

from sites.fintech.pages.activity_page import ActivityPage
from sites.fintech.pages.dashboard_page import DashboardPage
from sites.fintech.pages.wallet_page import WalletPage

pytestmark = pytest.mark.local


def test_sending_the_exact_balance_leaves_zero(wallet_page: WalletPage) -> None:
    dashboard = wallet_page.update_preferences(transfer_limit="5000").go_to_dashboard()
    dashboard.send_money("Sofia Rossi", "2450")
    expect(dashboard.send_success).to_have_text("You sent $2,450.00 to Sofia Rossi.")
    expect(dashboard.balance_amount).to_have_text("$0.00")
    expect(dashboard.total_sent).to_have_text("$2,713.60")
    dashboard.send_money("Sofia Rossi", "0.01")  # not even a cent is left
    expect(dashboard.send_error).to_have_text("Insufficient funds. Your available balance is $0.00.")
    expect(dashboard.balance_amount).to_have_text("$0.00")


def test_exact_limit_in_euros(wallet_page: WalletPage) -> None:
    dashboard = wallet_page.update_preferences(currency="EUR").go_to_dashboard()  # $1,000 limit = €920.00
    expect(dashboard.limit_hint).to_have_text("Max per transfer: €920.00")
    expect(dashboard.amount_symbol).to_have_text("€")
    dashboard.send_money("Maya Chen", "920.01")
    expect(dashboard.send_error).to_have_text("This transfer exceeds your limit of €920.00 per transfer.")
    expect(dashboard.balance_amount).to_have_text("€2,254.00")
    dashboard.send_money("Maya Chen", "920")
    expect(dashboard.send_success).to_have_text("You sent €920.00 to Maya Chen.")
    expect(dashboard.balance_amount).to_have_text("€1,334.00")  # $1,450.00
    expect(dashboard.total_sent).to_have_text("€1,162.51")  # $1,263.60


@pytest.mark.parametrize(("limit", "allowed"), [("75", True), ("74.99", False)], ids=["at_limit", "one_cent_over"])
def test_paying_a_request_respects_the_limit(wallet_page: WalletPage, limit: str, allowed: bool) -> None:
    activity = wallet_page.update_preferences(transfer_limit=limit).go_to_activity()
    request = activity.activity_item("Daniel Levi")  # asks for $75.00
    request.pay()
    if allowed:
        expect(activity.activity_message).to_have_text("You paid $75.00 to Daniel Levi.")
        expect(request.activity_status).to_have_text("Completed")
        expect(activity.activity_balance).to_have_text("$2,375.00")
    else:
        expect(activity.activity_error).to_have_text("This payment exceeds your limit of $74.99 per transfer.")
        expect(request.activity_status).to_have_text("Pending")
        expect(activity.activity_balance).to_have_text("$2,450.00")


def test_cents_stay_exact_over_many_operations(dashboard_page: DashboardPage) -> None:
    for _ in range(3):
        dashboard_page.send_money("FreshMart", "19.99")
        expect(dashboard_page.send_success).to_have_text("You sent $19.99 to FreshMart.")
    for amount in ("0.10", "0.20"):  # 0.1 + 0.2 is 0.30000000000000004 in floating point
        dashboard_page.add_funds(amount)
        expect(dashboard_page.add_funds_success).to_have_text(f"${amount} added to your balance.")
    expect(dashboard_page.balance_amount).to_have_text("$2,390.33")
    expect(dashboard_page.total_sent).to_have_text("$323.57")
    expect(dashboard_page.total_received).to_have_text("$1,875.30")
    assert [item.activity_amount.inner_text() for item in dashboard_page.activity_item_list()] == [
        "+$0.20", "+$0.10", "-$19.99", "-$19.99", "-$19.99"]
    activity = dashboard_page.go_to_activity()
    expect(activity.activity_balance).to_have_text("$2,390.33")
    activity.search("freshmart")
    assert activity.amounts() == ["-$19.99", "-$19.99", "-$19.99", "-$134.90"]


@pytest.mark.parametrize(("typed", "shown", "balance"), [
    (".5", "$0.50", "$2,449.50"),
    ("1,000", "$1,000.00", "$1,450.00"),
], ids=["leading_decimal_point", "thousands_separator"])
def test_amount_formats_that_are_accepted(dashboard_page: DashboardPage, typed: str, shown: str,
                                          balance: str) -> None:
    dashboard_page.send_money("Maya Chen", typed)
    expect(dashboard_page.send_success).to_have_text(f"You sent {shown} to Maya Chen.")
    expect(dashboard_page.balance_amount).to_have_text(balance)


def test_amount_formats_that_are_rejected(dashboard_page: DashboardPage) -> None:
    for typed in ("10.005", "1e3", "$5", "5.5.5"):  # sub-cent, exponent, symbol, two decimal points
        dashboard_page.send_money("Maya Chen", typed)
        expect(dashboard_page.send_error).to_have_text("Enter a valid amount, like 25.00.")
    expect(dashboard_page.send_success).to_be_hidden()
    expect(dashboard_page.balance_amount).to_have_text("$2,450.00")


@pytest.mark.parametrize(("currency", "typed", "shown", "balance", "sent", "received", "usd", "usd_balance",
                          "usd_sent"), [
    ("EUR", "46", "€46.00", "€2,208.00", "€288.51", "€1,725.00", "$50.00", "$2,400.00", "$313.60"),
    ("ILS", "36.50", "₪36.50", "₪8,906.00", "₪998.64", "₪6,843.75", "$10.00", "$2,440.00", "$273.60"),
])
def test_new_transfer_converts_consistently_across_pages(
        wallet_page: WalletPage, currency: str, typed: str, shown: str, balance: str, sent: str, received: str,
        usd: str, usd_balance: str, usd_sent: str) -> None:
    dashboard = wallet_page.update_preferences(currency=currency).go_to_dashboard()
    dashboard.send_money("Daniel Levi", typed)
    expect(dashboard.send_success).to_have_text(f"You sent {shown} to Daniel Levi.")
    expect(dashboard.balance_amount).to_have_text(balance)
    expect(dashboard.total_sent).to_have_text(sent)
    expect(dashboard.total_received).to_have_text(received)
    expect(dashboard.activity_item_list()[0].activity_amount).to_have_text(f"-{shown}")
    activity = dashboard.go_to_activity()
    expect(activity.activity_balance).to_have_text(balance)
    expect(activity.activity_item_list()[0].activity_amount).to_have_text(f"-{shown}")
    wallet = activity.go_to_wallet().update_preferences(currency="USD")  # the same money, shown in dollars
    expect(wallet.wallet_balance).to_have_text(usd_balance)
    dashboard = wallet.go_to_dashboard()
    expect(dashboard.total_sent).to_have_text(usd_sent)
    expect(dashboard.activity_item_list()[0].activity_amount).to_have_text(f"-{usd}")


def test_totals_count_completed_money_only(activity_page: ActivityPage) -> None:
    activity_page.request_money("Sofia Rossi", "500")  # a pending request: no money has moved yet
    expect(activity_page.request_success).to_have_text("Requested $500.00 from Sofia Rossi.")
    dashboard = activity_page.go_to_dashboard()
    expect(dashboard.total_received).to_have_text("$1,875.00")
    expect(dashboard.total_sent).to_have_text("$263.60")
    dashboard.add_funds("200").send_money("Maya Chen", "50").add_funds("0.75").send_money("Omar Haddad", "25.25")
    expect(dashboard.send_success).to_have_text("You sent $25.25 to Omar Haddad.")
    expect(dashboard.total_received).to_have_text("$2,075.75")
    expect(dashboard.total_sent).to_have_text("$338.85")
    expect(dashboard.balance_amount).to_have_text("$2,575.50")
    activity = dashboard.go_to_activity()
    activity.activity_item("Team lunch").pay()  # paying a request completes it: it now counts as sent
    expect(activity.activity_message).to_have_text("You paid $18.75 to Omar Haddad.")
    dashboard = activity.go_to_dashboard()
    expect(dashboard.total_sent).to_have_text("$357.60")
    expect(dashboard.total_received).to_have_text("$2,075.75")  # Sofia's $500 request is still pending
    expect(dashboard.balance_amount).to_have_text("$2,556.75")


def test_add_funds_is_capped_per_top_up(dashboard_page: DashboardPage) -> None:
    dashboard_page.add_funds("10000.01")
    expect(dashboard_page.add_funds_error).to_have_text("You can add up to $10,000.00 at a time.")
    expect(dashboard_page.balance_amount).to_have_text("$2,450.00")
    dashboard_page.add_funds("10000")
    expect(dashboard_page.add_funds_success).to_have_text("$10,000.00 added to your balance.")
    expect(dashboard_page.add_funds_error).to_be_hidden()
    expect(dashboard_page.balance_amount).to_have_text("$12,450.00")
