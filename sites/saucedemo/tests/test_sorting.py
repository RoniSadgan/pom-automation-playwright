"""Sorting (hand-written): orders not covered by the user matrix in test_users.py (price low-high, name Z-A), and sorting with items in the cart."""

import pytest
from playwright.sync_api import expect

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live

BACKPACK = "Sauce Labs Backpack"
ONESIE = "Sauce Labs Onesie"


def test_sort_by_price_high_to_low(inventory_page: InventoryPage) -> None:
    prices = inventory_page.sort_by("Price (high to low)").product_prices()
    assert prices == sorted(prices, reverse=True)


def test_sort_by_name_a_to_z_restores_the_default_order(inventory_page: InventoryPage) -> None:
    default = inventory_page.product_names()
    assert default == sorted(default)
    inventory_page.sort_by("Name (Z to A)")
    assert inventory_page.sort_by("Name (A to Z)").product_names() == default


def test_sorting_keeps_items_in_the_cart(inventory_page: InventoryPage) -> None:
    inventory_page.add_to_cart(BACKPACK).add_to_cart(ONESIE).sort_by("Price (low to high)")
    expect(inventory_page.cart_badge).to_have_text("2")
    for name in (BACKPACK, ONESIE):
        expect(inventory_page.product(name).remove_button).to_be_visible()
    assert inventory_page.go_to_cart().item_names() == [BACKPACK, ONESIE]


def test_adding_after_sorting_adds_the_product_shown(inventory_page: InventoryPage) -> None:
    inventory_page.sort_by("Price (high to low)")
    most_expensive = inventory_page.products()[0]
    name, price = most_expensive.name.inner_text(), most_expensive.price.inner_text()
    most_expensive.add_to_cart()
    cart = inventory_page.go_to_cart()
    assert cart.item_names() == [name]
    assert cart.item_prices() == [float(price.lstrip("$"))]
