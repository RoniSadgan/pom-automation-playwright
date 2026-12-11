"""Product details page (hand-written). Starts logged in on the inventory page."""

import pytest
from playwright.sync_api import expect

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live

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
