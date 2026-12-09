"""Cart behaviour on the inventory page (hand-written). Uses the logged-in `inventory_page` fixture."""

import pytest
from playwright.sync_api import expect

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def test_inventory_lists_products(inventory_page: InventoryPage) -> None:
    expect(inventory_page.inventory_items).to_have_count(6)


def test_adding_a_product_updates_cart_badge(inventory_page: InventoryPage) -> None:
    expect(inventory_page.cart_badge).to_be_hidden()
    inventory_page.add_to_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")


def test_removing_a_product_updates_cart_badge(inventory_page: InventoryPage) -> None:
    inventory_page.add_to_cart(BACKPACK).add_to_cart(BIKE_LIGHT)
    expect(inventory_page.cart_badge).to_have_text("2")
    inventory_page.remove_from_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")
