"""Advanced Activity behaviour in PayFlow: combined filters, search edge cases and several requests at once."""

import pytest
from playwright.sync_api import expect

from sites.fintech.pages.activity_page import ActivityPage

pytestmark = pytest.mark.local

NEWEST_FIRST = ["Acme Studio", "Maya Chen", "Daniel Levi", "City Power Co.", "Sofia Rossi", "Omar Haddad",
                "FreshMart", "Maya Chen"]


def test_search_type_and_sort_combine(activity_page: ActivityPage) -> None:
    # "a" matches every seed row except City Power Co. (no "a" in its name, title, category or note).
    activity_page.search("a").filter_by_type("Sent").sort_by("Amount: High to Low")
    expect(activity_page.activity_count).to_have_text("Showing 2 of 8 transactions")
    assert activity_page.counterparties() == ["FreshMart", "Maya Chen"]
    activity_page.sort_by("Amount: Low to High")
    expect(activity_page.activity_items.first).to_contain_text("Maya Chen")
    assert activity_page.amounts() == ["-$42.50", "-$134.90"]
    activity_page.filter_by_type("All")  # the search and the sort stay
    expect(activity_page.activity_items).to_have_count(7)
    assert activity_page.amounts() == ["-$18.75", "+$25.00", "-$42.50", "-$75.00", "-$134.90", "+$650.00",
                                       "+$1,200.00"]
    activity_page.reset_filters()
    expect(activity_page.activity_items).to_have_count(8)
    assert activity_page.counterparties() == NEWEST_FIRST


def test_search_ignores_case_and_surrounding_spaces(activity_page: ActivityPage) -> None:
    for text, party in [("ACME STUDIO", "Acme Studio"),  # counterparty
                        ("dInNeR sPlIt", "Maya Chen"),  # title
                        ("UTILITIES", "City Power Co."),  # category
                        ("   ROW 12   ", "Daniel Levi")]:  # note
        activity_page.search(text)
        expect(activity_page.activity_items).to_have_count(1)
        expect(activity_page.activity_item_list()[0].activity_counterparty).to_have_text(party)


def test_empty_state_clears_when_a_filter_changes(activity_page: ActivityPage) -> None:
    activity_page.search("Acme").filter_by_type("Sent")  # Acme only ever paid you
    expect(activity_page.activity_empty).to_have_text("No transactions match your filters.")
    expect(activity_page.activity_count).to_have_text("Showing 0 of 8 transactions")
    activity_page.filter_by_type("Received")
    expect(activity_page.activity_empty).to_be_hidden()
    expect(activity_page.activity_items).to_have_count(1)
    expect(activity_page.activity_search_input).to_have_value("Acme")


def test_pay_one_request_and_decline_another(activity_page: ActivityPage) -> None:
    activity_page.activity_item("Daniel Levi").pay()
    expect(activity_page.activity_message).to_have_text("You paid $75.00 to Daniel Levi.")
    activity_page.activity_item("Omar Haddad").decline()
    expect(activity_page.activity_message).to_have_text("Declined Omar Haddad's request for $18.75.")
    expect(activity_page.activity_balance).to_have_text("$2,375.00")
    expect(activity_page.activity_count).to_have_text("Showing 7 of 7 transactions")
    activity_page.filter_by_type("Requests")
    assert activity_page.counterparties() == ["Daniel Levi"]
    paid = activity_page.activity_item_list()[0]
    expect(paid.activity_status).to_have_text("Completed")
    expect(paid.pay_request_button).to_have_count(0)
    expect(paid.decline_request_button).to_have_count(0)
    dashboard = activity_page.go_to_dashboard()
    expect(dashboard.total_sent).to_have_text("$338.60")
    expect(dashboard.balance_amount).to_have_text("$2,375.00")


def test_filters_stay_after_paying_a_request(activity_page: ActivityPage) -> None:
    activity_page.filter_by_type("Requests").search("lunch")
    activity_page.activity_item("Omar Haddad").pay()
    expect(activity_page.activity_message).to_have_text("You paid $18.75 to Omar Haddad.")
    expect(activity_page.activity_type_filter_select).to_have_value("requests")
    expect(activity_page.activity_search_input).to_have_value("lunch")
    expect(activity_page.activity_items).to_have_count(1)
    expect(activity_page.activity_item_list()[0].activity_status).to_have_text("Completed")


def test_cancelling_your_own_request(activity_page: ActivityPage) -> None:
    activity_page.request_money("Sofia Rossi", "30")
    expect(activity_page.activity_count).to_have_text("Showing 9 of 9 transactions")
    activity_page.activity_item("Money request").decline()  # labelled "Cancel Request" on your own requests
    expect(activity_page.activity_message).to_have_text("Cancelled your request to Sofia Rossi.")
    expect(activity_page.activity_count).to_have_text("Showing 8 of 8 transactions")
    expect(activity_page.activity_item("Money request").root).to_have_count(0)
    expect(activity_page.activity_balance).to_have_text("$2,450.00")


def test_equal_amounts_sort_newest_first(activity_page: ActivityPage) -> None:
    activity_page.request_money("Noa Ben-David", "42.50")  # the same amount as Maya's dinner split
    activity_page.sort_by("Amount: High to Low")
    expect(activity_page.activity_items.first).to_contain_text("+$1,200.00")
    assert activity_page.counterparties()[5:7] == ["Noa Ben-David", "Maya Chen"]
    activity_page.sort_by("Amount: Low to High")
    expect(activity_page.activity_items.first).to_contain_text("-$18.75")
    assert activity_page.counterparties()[2:4] == ["Noa Ben-David", "Maya Chen"]
