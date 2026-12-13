"""Activity history (search, filter, sort, reset) and payment requests (create, pay, decline) in PayFlow."""

import pytest
from playwright.sync_api import expect

from sites.fintech.pages.activity_page import ActivityPage

pytestmark = pytest.mark.local

NEWEST_FIRST = ["Acme Studio", "Maya Chen", "Daniel Levi", "City Power Co.", "Sofia Rossi", "Omar Haddad",
                "FreshMart", "Maya Chen"]
HIGH_TO_LOW = ["+$1,200.00", "+$650.00", "-$134.90", "-$86.20", "-$75.00", "-$42.50", "+$25.00", "-$18.75"]


def test_search_matches_counterparty_title_category_and_note(activity_page: ActivityPage) -> None:
    activity_page.search("maya")  # counterparty, case-insensitive
    expect(activity_page.activity_count).to_have_text("Showing 2 of 8 transactions")
    assert activity_page.counterparties() == ["Maya Chen", "Maya Chen"]
    for text, party in [("Electricity", "City Power Co."), ("entertainment", "Daniel Levi"),
                        ("weekly groceries", "FreshMart")]:  # title, category, note
        activity_page.search(text)
        expect(activity_page.activity_items).to_have_count(1)
        expect(activity_page.activity_items.first).to_contain_text(party)


@pytest.mark.parametrize(("label", "parties"), [
    ("Sent", ["Maya Chen", "City Power Co.", "FreshMart"]),
    ("Received", ["Acme Studio", "Sofia Rossi", "Maya Chen"]),
    ("Requests", ["Daniel Levi", "Omar Haddad"]),
])
def test_type_filter_shows_only_that_type(activity_page: ActivityPage, label: str, parties: list[str]) -> None:
    activity_page.filter_by_type(label)
    expect(activity_page.activity_items).to_have_count(len(parties))
    assert activity_page.counterparties() == parties


def test_sort_by_amount_both_ways(activity_page: ActivityPage) -> None:
    assert activity_page.counterparties() == NEWEST_FIRST  # the default order
    activity_page.sort_by("Amount: High to Low")
    expect(activity_page.activity_items.first).to_contain_text("+$1,200.00")
    assert activity_page.amounts() == HIGH_TO_LOW
    activity_page.sort_by("Amount: Low to High")
    expect(activity_page.activity_items.first).to_contain_text("-$18.75")
    assert activity_page.amounts() == HIGH_TO_LOW[::-1]


def test_no_match_shows_empty_state_and_reset_restores_everything(activity_page: ActivityPage) -> None:
    activity_page.filter_by_type("Received").sort_by("Amount: Low to High").search("no such payment")
    expect(activity_page.activity_items).to_have_count(0)
    expect(activity_page.activity_empty).to_have_text("No transactions match your filters.")
    expect(activity_page.activity_count).to_have_text("Showing 0 of 8 transactions")
    activity_page.reset_filters()
    expect(activity_page.activity_empty).to_be_hidden()
    expect(activity_page.activity_search_input).to_have_value("")
    expect(activity_page.activity_type_filter_select).to_have_value("all")
    expect(activity_page.activity_sort_select).to_have_value("newest")
    expect(activity_page.activity_items).to_have_count(8)
    assert activity_page.counterparties() == NEWEST_FIRST


def test_request_money_creates_a_pending_request(activity_page: ActivityPage) -> None:
    activity_page.request_money("Sofia Rossi", "30", note="Movie night")
    expect(activity_page.request_success).to_have_text("Requested $30.00 from Sofia Rossi.")
    request = activity_page.activity_item_list()[0]
    expect(request.activity_counterparty).to_have_text("Sofia Rossi")
    expect(request.activity_type).to_have_text("You requested")
    expect(request.activity_amount).to_have_text("+$30.00")
    expect(request.activity_status).to_have_text("Pending")
    expect(request.activity_note).to_have_text("“Movie night”")
    expect(request.pay_request_button).to_have_count(0)  # you can't pay your own request, only cancel it
    expect(request.decline_request_button).to_have_text("Cancel Request")
    expect(activity_page.activity_balance).to_have_text("$2,450.00")  # nothing moves until they pay
    activity_page.filter_by_type("Requests")
    expect(activity_page.activity_items).to_have_count(3)


def test_request_money_validates_its_fields(activity_page: ActivityPage) -> None:
    activity_page.request_money("", "30")
    expect(activity_page.request_error).to_have_text("Enter who you're requesting money from.")
    activity_page.request_money("Sofia Rossi", "-5")
    expect(activity_page.request_error).to_have_text("Enter an amount greater than zero.")
    expect(activity_page.request_success).to_be_hidden()
    expect(activity_page.activity_items).to_have_count(8)


def test_paying_a_request_deducts_funds_and_completes_it(activity_page: ActivityPage) -> None:
    request = activity_page.activity_item("Daniel Levi")
    expect(request.activity_type).to_have_text("Request to you")
    request.pay()
    expect(activity_page.activity_message).to_have_text("You paid $75.00 to Daniel Levi.")
    expect(request.activity_status).to_have_text("Completed")
    expect(request.activity_type).to_have_text("Request paid")
    expect(request.pay_request_button).to_have_count(0)
    expect(activity_page.activity_balance).to_have_text("$2,375.00")
    dashboard = activity_page.go_to_dashboard()
    expect(dashboard.total_sent).to_have_text("$338.60")  # 263.60 + 75.00


def test_paying_a_request_needs_enough_balance(activity_page: ActivityPage) -> None:
    dashboard = activity_page.go_to_dashboard()
    for amount in ("1000", "1000", "380"):  # three transfers within the limit leave $70.00
        dashboard.send_money("FreshMart", amount)
        expect(dashboard.send_success).to_contain_text("You sent")
    activity = dashboard.go_to_activity()
    request = activity.activity_item("Daniel Levi")
    request.pay()
    expect(activity.activity_error).to_have_text(
        "Insufficient funds to pay Daniel Levi. Your available balance is $70.00.")
    expect(request.activity_status).to_have_text("Pending")
    expect(activity.activity_balance).to_have_text("$70.00")


def test_frozen_card_blocks_paying_requests(activity_page: ActivityPage) -> None:
    activity = activity_page.go_to_wallet().toggle_card_freeze().go_to_activity()
    request = activity.activity_item("Omar Haddad")
    request.pay()
    expect(activity.activity_error).to_have_text(
        "Your card is frozen. Unfreeze it in Cards & Settings to pay requests.")
    expect(request.activity_status).to_have_text("Pending")
    expect(activity.activity_balance).to_have_text("$2,450.00")


def test_declining_a_request_removes_it(activity_page: ActivityPage) -> None:
    activity_page.activity_item("Omar Haddad").decline()
    expect(activity_page.activity_message).to_have_text("Declined Omar Haddad's request for $18.75.")
    expect(activity_page.activity_items).to_have_count(7)
    expect(activity_page.activity_item("Omar Haddad").root).to_have_count(0)
    expect(activity_page.activity_balance).to_have_text("$2,450.00")
    activity_page.filter_by_type("Requests")
    assert activity_page.counterparties() == ["Daniel Levi"]
