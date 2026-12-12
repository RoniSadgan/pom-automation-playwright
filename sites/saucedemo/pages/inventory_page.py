"""Page object for the saucedemo "inventory" (product list) page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/inventory.yaml (scanned while logged in, then reviewed). The product cards
are an `inventory_item` component there, wrapped by InventoryItem below.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_component import BaseComponent
from framework.base_page import BasePage
from sites.saucedemo.pages.cart_page import CartPage
from sites.saucedemo.pages.product_page import ProductPage

if TYPE_CHECKING:
    from sites.saucedemo.pages.login_page import LoginPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "inventory.yaml"


class InventoryItem(BaseComponent):
    """One product card. Locators resolve inside this card only.

    Wrapping the root of *every* card also works, and gives list locators, e.g. all product names.
    """

    COMPONENT_NAME = "inventory_item"
    LOCATORS_FILE = LOCATORS_FILE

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
    def image(self) -> Locator:
        return self.loc("image")

    @property
    def add_to_cart_button(self) -> Locator:
        return self.loc("add_to_cart_button")

    @property
    def remove_button(self) -> Locator:
        return self.loc("remove_button")

    def add_to_cart(self) -> Self:
        self.add_to_cart_button.click()
        return self

    def remove_from_cart(self) -> Self:
        self.remove_button.click()
        return self


class InventoryPage(BasePage):
    PAGE_NAME = "inventory"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def title(self) -> Locator:
        return self.loc("title")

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
    def sort_select(self) -> Locator:
        return self.loc("sort_select")

    # Burger menu links: only visible while the menu is open (open_menu()).

    @property
    def all_items_link(self) -> Locator:
        return self.loc("all_items_link")

    @property
    def about_link(self) -> Locator:
        return self.loc("about_link")

    @property
    def logout_link(self) -> Locator:
        return self.loc("logout_link")

    @property
    def reset_app_state_link(self) -> Locator:
        return self.loc("reset_app_state_link")

    @property
    def close_menu_button(self) -> Locator:
        return self.loc("close_menu_button")

    # --- Product cards (the inventory_item component) ------------------------------------------

    @property
    def inventory_items(self) -> Locator:
        """The root of every product card."""
        return self.component_roots("inventory_item")

    @property
    def _all_items(self) -> InventoryItem:
        """Every card at once: its locators match one element per card (lists, in page order)."""
        return InventoryItem(self.inventory_items, self)

    @property
    def item_names(self) -> Locator:
        return self._all_items.name

    @property
    def item_prices(self) -> Locator:
        return self._all_items.price

    @property
    def item_images(self) -> Locator:
        return self._all_items.image

    def product(self, product_name: str) -> InventoryItem:
        """The card whose name is exactly product_name (so tests don't depend on order)."""
        return self.component(InventoryItem, has=self.page.get_by_text(product_name, exact=True))

    def products(self) -> list[InventoryItem]:
        return self.components(InventoryItem)

    def item(self, product_name: str) -> Locator:
        """The root of one card. Prefer product(), which gives the card's own locators and actions."""
        return self.product(product_name).root

    def wait_until_loaded(self) -> Self:
        """The URL changes before the product list renders: wait for the cards too.

        Without this, list reads like product_names() can run against an empty page and return [].
        The details page also has an `inventory-item` container, so after Back to products wait for the
        sort dropdown (list page only) before the cards.
        """
        super().wait_until_loaded()
        self.sort_select.wait_for()
        self.inventory_items.first.wait_for()
        return self

    def open(self) -> Self:
        super().open()
        return self.wait_until_loaded()

    # --- Actions -------------------------------------------------------------------------------

    def add_to_cart(self, product_name: str) -> Self:
        self.product(product_name).add_to_cart()
        return self

    def remove_from_cart(self, product_name: str) -> Self:
        self.product(product_name).remove_from_cart()
        return self

    def open_product(self, product_name: str) -> ProductPage:
        """Click the product's name to open its details page."""
        self.product(product_name).name.click()
        return ProductPage(self.page, self.site).wait_until_loaded()

    def go_to_cart(self) -> CartPage:
        self.cart_link.click()
        return CartPage(self.page, self.site).wait_until_loaded()

    # --- Burger menu ---------------------------------------------------------------------------

    def open_menu(self) -> Self:
        self.menu_button.click()
        self.close_menu_button.wait_for()  # the menu slides in
        return self

    def close_menu(self) -> Self:
        self.close_menu_button.click()
        self.logout_link.wait_for(state="hidden")
        return self

    def logout(self) -> LoginPage:
        from sites.saucedemo.pages.login_page import LoginPage  # login_page imports this module

        self.open_menu().logout_link.click()
        return LoginPage(self.page, self.site).wait_until_loaded()

    def reset_app_state(self) -> Self:
        """Empty the cart (Menu > Reset App State). The menu stays open; close_menu() if needed."""
        self.open_menu().reset_app_state_link.click()
        return self

    def sort_by(self, option_label: str) -> Self:
        """e.g. sort_by("Price (low to high)")."""
        self.sort_select.select_option(label=option_label)
        return self

    # --- Data for assertions (tests decide what is correct) -------------------------------------

    def product_names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def product_prices(self) -> list[float]:
        return [float(text.lstrip("$")) for text in self.item_prices.all_inner_texts()]

    def image_sources(self) -> dict[str, str]:
        """Product name -> image src."""
        return {item.name.inner_text(): item.image.get_attribute("src") or "" for item in self.products()}
