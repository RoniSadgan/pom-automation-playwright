"""Burger menu actions (hand-written). Starts logged in on the inventory page."""

import pytest
from playwright.sync_api import expect

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live

BACKPACK = "Sauce Labs Backpack"


def test_logout_returns_to_login_and_locks_the_shop(inventory_page: InventoryPage) -> None:
    login = inventory_page.logout()
    expect(login.login_button).to_be_visible()
    login.page.goto(login.site.url_for("inventory"))
    expect(login.error_message).to_contain_text("You can only access '/inventory.html' when you are logged in")


def test_reset_app_state_empties_the_cart(inventory_page: InventoryPage) -> None:
    inventory_page.add_to_cart(BACKPACK).add_to_cart("Sauce Labs Bike Light")
    expect(inventory_page.cart_badge).to_have_text("2")
    cart = inventory_page.reset_app_state().close_menu().go_to_cart()
    expect(cart.cart_badge).to_be_hidden()
    expect(cart.cart_items).to_have_count(0)


def test_about_links_to_sauce_labs(inventory_page: InventoryPage) -> None:
    inventory_page.open_menu()
    expect(inventory_page.about_link).to_have_attribute("href", "https://saucelabs.com/")


def test_menu_opens_and_closes(inventory_page: InventoryPage) -> None:
    expect(inventory_page.logout_link).to_be_hidden()
    inventory_page.open_menu()
    for link in (inventory_page.all_items_link, inventory_page.about_link,
                 inventory_page.logout_link, inventory_page.reset_app_state_link):
        expect(link).to_be_visible()
    inventory_page.close_menu()
    expect(inventory_page.logout_link).to_be_hidden()


def test_reset_app_state_after_sorting_keeps_the_sort(inventory_page: InventoryPage) -> None:
    inventory_page.sort_by("Price (high to low)").add_to_cart(BACKPACK).add_to_cart("Sauce Labs Onesie")
    inventory_page.reset_app_state().close_menu()
    expect(inventory_page.cart_badge).to_be_hidden()
    prices = inventory_page.product_prices()
    assert prices == sorted(prices, reverse=True)  # reset clears the cart, not the sort
    expect(inventory_page.go_to_cart().cart_items).to_have_count(0)


def test_reset_app_state_restores_add_buttons_after_reload(inventory_page: InventoryPage) -> None:
    """Reset leaves the cards' Remove buttons stale until the page is reloaded (observed on the live site)."""
    inventory_page.add_to_cart(BACKPACK).reset_app_state()
    inventory = inventory_page.open()
    expect(inventory.cart_badge).to_be_hidden()
    for product in inventory.products():
        expect(product.add_to_cart_button).to_be_visible()
