"""Page object for the saucedemo "product" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/product.yaml. Run `pom-scan --site saucedemo --page product` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage
from sites.saucedemo.pages.cart_page import CartPage

if TYPE_CHECKING:
    from sites.saucedemo.pages.inventory_page import InventoryPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "product.yaml"


class ProductPage(BasePage):
    PAGE_NAME = "product"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def menu_button(self) -> Locator:
        return self.loc("menu_button")

    @property
    def cart_link(self) -> Locator:
        return self.loc("cart_link")

    @property
    def cart_badge(self) -> Locator:
        return self.loc("cart_badge")

    @property
    def back_to_products_button(self) -> Locator:
        return self.loc("back_to_products_button")

    @property
    def name(self) -> Locator:
        return self.loc("name")

    @property
    def description(self) -> Locator:
        return self.loc("description")

    @property
    def price(self) -> Locator:
        return self.loc("price")

    @property
    def add_to_cart_button(self) -> Locator:
        return self.loc("add_to_cart_button")

    @property
    def remove_button(self) -> Locator:
        return self.loc("remove_button")

    # --- Actions -------------------------------------------------------------------------------
    def wait_until_loaded(self) -> Self:
        """Any product's details page (the config's path is one product, id=4)."""
        self.page.wait_for_url("**/inventory-item.html?id=*")
        # Client-side navigation: the URL changes while the product list is still rendered, so wait for
        # something only the details page has (`name` would still match all six inventory cards).
        self.back_to_products_button.wait_for()
        return self

    def open(self) -> Self:
        super().open()
        return self.wait_until_loaded()

    def add_to_cart(self) -> Self:
        self.add_to_cart_button.click()
        return self

    def remove_from_cart(self) -> Self:
        self.remove_button.click()
        return self

    def back_to_products(self) -> InventoryPage:
        from sites.saucedemo.pages.inventory_page import InventoryPage  # inventory_page imports this module

        self.back_to_products_button.click()
        return InventoryPage(self.page, self.site).wait_until_loaded()

    def go_to_cart(self) -> CartPage:
        self.cart_link.click()
        return CartPage(self.page, self.site).wait_until_loaded()
