"""Checkout flow and validation (hand-written). Starts logged in on the inventory page."""

import pytest
from playwright.sync_api import expect

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live

BACKPACK = "Sauce Labs Backpack"
FLEECE = "Sauce Labs Fleece Jacket"
BUYER = ("Ada", "Tester", "12345")


def test_complete_checkout(inventory_page: InventoryPage) -> None:
    prices = dict(zip(inventory_page.product_names(), inventory_page.product_prices()))
    overview = (inventory_page.add_to_cart(BACKPACK).add_to_cart(FLEECE)
                .go_to_cart().checkout().continue_to_overview(*BUYER))
    assert overview.item_names() == [BACKPACK, FLEECE]
    assert overview.subtotal() == pytest.approx(prices[BACKPACK] + prices[FLEECE])
    assert overview.tax() > 0
    assert overview.total() == pytest.approx(overview.subtotal() + overview.tax())
    expect(overview.payment_info).not_to_be_empty()
    expect(overview.shipping_info).not_to_be_empty()

    complete = overview.finish()
    expect(complete.complete_header).to_have_text("Thank you for your order!")
    expect(complete.cart_link).to_have_text("")  # the order empties the cart: no badge
    inventory = complete.back_home()
    expect(inventory.cart_badge).to_be_hidden()


@pytest.mark.parametrize(("first", "last", "postal", "error"), [
    ("", "Tester", "12345", "Error: First Name is required"),
    ("Ada", "", "12345", "Error: Last Name is required"),
    ("Ada", "Tester", "", "Error: Postal Code is required"),
], ids=["first_name", "last_name", "postal_code"])
def test_checkout_info_is_required(inventory_page: InventoryPage, first: str, last: str, postal: str,
                                   error: str) -> None:
    info = inventory_page.add_to_cart(BACKPACK).go_to_cart().checkout()
    info.attempt_continue(first, last, postal)
    expect(info.error_message).to_have_text(error)
    expect(info.page).to_have_url(info.url)


def test_cancel_on_overview_keeps_the_cart(inventory_page: InventoryPage) -> None:
    overview = inventory_page.add_to_cart(BACKPACK).go_to_cart().checkout().continue_to_overview(*BUYER)
    inventory = overview.cancel()
    expect(inventory.cart_badge).to_have_text("1")
