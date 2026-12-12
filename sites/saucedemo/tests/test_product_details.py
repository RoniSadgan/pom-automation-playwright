"""Product details page (hand-written). Starts logged in on the inventory page."""

import pytest
from playwright.sync_api import expect

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def test_details_match_the_inventory_card(inventory_page: InventoryPage) -> None:
    card = inventory_page.product(BIKE_LIGHT)
    description, price = card.description.inner_text(), card.price.inner_text()
    details = inventory_page.open_product(BIKE_LIGHT)
    expect(details.name).to_have_text(BIKE_LIGHT)
    expect(details.description).to_have_text(description)
    expect(details.price).to_have_text(price)


def test_add_to_cart_from_details(inventory_page: InventoryPage) -> None:
    details = inventory_page.open_product(BIKE_LIGHT).add_to_cart()
    expect(details.cart_badge).to_have_text("1")
    expect(details.remove_button).to_be_visible()
    inventory = details.back_to_products()
    expect(inventory.product(BIKE_LIGHT).remove_button).to_be_visible()
    expect(inventory.cart_badge).to_have_text("1")


def test_remove_from_details_for_a_product_added_on_inventory(inventory_page: InventoryPage) -> None:
    details = inventory_page.add_to_cart(BIKE_LIGHT).open_product(BIKE_LIGHT)
    expect(details.remove_button).to_be_visible()  # the details page knows the product is in the cart
    expect(details.cart_badge).to_have_text("1")
    details.remove_from_cart()
    expect(details.add_to_cart_button).to_be_visible()
    expect(details.cart_badge).to_be_hidden()
    inventory = details.back_to_products()
    expect(inventory.product(BIKE_LIGHT).add_to_cart_button).to_be_visible()


def test_cart_link_on_details_opens_the_cart(inventory_page: InventoryPage) -> None:
    cart = inventory_page.add_to_cart(BACKPACK).open_product(BIKE_LIGHT).add_to_cart().go_to_cart()
    assert cart.item_names() == [BACKPACK, BIKE_LIGHT]


def test_returning_from_details_resets_the_sort_order(inventory_page: InventoryPage) -> None:
    """The sort is not remembered: Back to products shows the default A-Z order (observed on the live site)."""
    default = inventory_page.product_names()
    sorted_page = inventory_page.sort_by("Price (high to low)")
    inventory = sorted_page.open_product(sorted_page.product_names()[0]).back_to_products()
    assert inventory.product_names() == default
