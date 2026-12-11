"""Sort orders not covered by the user matrix in test_users.py (which has price low-high and name Z-A)."""

import pytest

from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = pytest.mark.live


def test_sort_by_price_high_to_low(inventory_page: InventoryPage) -> None:
    prices = inventory_page.sort_by("Price (high to low)").product_prices()
    assert prices == sorted(prices, reverse=True)


def test_sort_by_name_a_to_z_restores_the_default_order(inventory_page: InventoryPage) -> None:
    default = inventory_page.product_names()
    assert default == sorted(default)
    inventory_page.sort_by("Name (Z to A)")
    assert inventory_page.sort_by("Name (A to Z)").product_names() == default
