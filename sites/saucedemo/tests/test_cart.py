"""Cart page behaviour (hand-written). Starts logged in on the inventory page (`inventory_page` fixture)."""

import pytest
from playwright.sync_api import expect

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
ONESIE = "Sauce Labs Onesie"


def test_cart_lists_added_products_with_price_and_quantity(inventory_page: InventoryPage) -> None:
    prices = dict(zip(inventory_page.product_names(), inventory_page.product_prices()))
    cart = inventory_page.add_to_cart(BACKPACK).add_to_cart(BIKE_LIGHT).go_to_cart()
    assert cart.item_names() == [BACKPACK, BIKE_LIGHT]  # in the order they were added
    assert cart.item_prices() == [prices[BACKPACK], prices[BIKE_LIGHT]]
    expect(cart.cart_item_quantities).to_have_text(["1", "1"])
    expect(cart.cart_badge).to_have_text("2")


def test_removing_from_the_cart_page(inventory_page: InventoryPage) -> None:
    cart = inventory_page.add_to_cart(BACKPACK).add_to_cart(ONESIE).go_to_cart()
    cart.remove(BACKPACK)
    assert cart.item_names() == [ONESIE]
    expect(cart.cart_badge).to_have_text("1")
    cart.remove(ONESIE)
    expect(cart.cart_items).to_have_count(0)
    expect(cart.cart_badge).to_be_hidden()


def test_continue_shopping_keeps_the_cart(inventory_page: InventoryPage) -> None:
    inventory = inventory_page.add_to_cart(BACKPACK).go_to_cart().continue_shopping()
    expect(inventory.cart_badge).to_have_text("1")
    expect(inventory.product(BACKPACK).remove_button).to_be_visible()


def test_empty_cart_has_no_items_or_badge(inventory_page: InventoryPage) -> None:
    cart = inventory_page.go_to_cart()
    expect(cart.cart_items).to_have_count(0)
    expect(cart.cart_badge).to_be_hidden()
    expect(cart.checkout_button).to_be_enabled()  # SauceDemo does not block checkout with an empty cart


def test_cart_survives_a_page_reload(inventory_page: InventoryPage) -> None:
    cart = inventory_page.add_to_cart(BACKPACK).add_to_cart(ONESIE).go_to_cart()
    cart.page.reload()  # the cart lives in localStorage
    cart.wait_until_loaded()
    assert cart.item_names() == [BACKPACK, ONESIE]
    expect(cart.cart_badge).to_have_text("2")


def test_removing_in_the_cart_restores_add_to_cart_on_inventory(inventory_page: InventoryPage) -> None:
    cart = inventory_page.add_to_cart(BACKPACK).add_to_cart(BIKE_LIGHT).go_to_cart()
    inventory = cart.remove(BACKPACK).continue_shopping()
    expect(inventory.product(BACKPACK).add_to_cart_button).to_be_visible()
    expect(inventory.product(BIKE_LIGHT).remove_button).to_be_visible()
    expect(inventory.cart_badge).to_have_text("1")
