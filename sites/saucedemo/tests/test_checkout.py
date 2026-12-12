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


def test_checkout_with_an_empty_cart_completes_with_zero_totals(inventory_page: InventoryPage) -> None:
    """Edge case: SauceDemo lets an empty cart through checkout (observed on the live site)."""
    overview = inventory_page.go_to_cart().checkout().continue_to_overview(*BUYER)
    expect(overview.cart_items).to_have_count(0)
    assert (overview.subtotal(), overview.tax(), overview.total()) == (0, 0, 0)
    complete = overview.finish()
    expect(complete.complete_header).to_have_text("Thank you for your order!")


def test_tax_is_eight_percent_of_the_item_total(inventory_page: InventoryPage) -> None:
    overview = (inventory_page.add_to_cart(BACKPACK).add_to_cart(FLEECE)
                .go_to_cart().checkout().continue_to_overview(*BUYER))
    assert overview.subtotal() == pytest.approx(sum(overview.item_prices()))
    assert overview.tax() == pytest.approx(round(overview.subtotal() * 0.08, 2))


def test_cancel_on_checkout_info_returns_to_the_cart(inventory_page: InventoryPage) -> None:
    cart = inventory_page.add_to_cart(BACKPACK).add_to_cart(FLEECE).go_to_cart().checkout().cancel()
    assert cart.item_names() == [BACKPACK, FLEECE]
    expect(cart.cart_badge).to_have_text("2")


def test_checkout_error_can_be_dismissed(inventory_page: InventoryPage) -> None:
    info = inventory_page.add_to_cart(BACKPACK).go_to_cart().checkout().attempt_continue()
    expect(info.error_message).to_have_text("Error: First Name is required")
    info.error_close_button.click()
    expect(info.error_message).to_be_hidden()
    overview = info.continue_to_overview(*BUYER)  # the form still works after dismissing the error
    assert overview.item_names() == [BACKPACK]
