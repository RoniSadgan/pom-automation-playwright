"""Page object for the saucedemo "inventory" (product list) page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/inventory.yaml (scanned while logged in, then reviewed).
"""

from pathlib import Path
from typing import Self

from playwright.sync_api import Locator

from framework.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_NAME = "inventory"
    LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "inventory.yaml"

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

    # Lists on purpose: narrow them by product name with item(), so tests don't depend on order.
    @property
    def inventory_items(self) -> Locator:
        return self.loc("inventory_items")

    @property
    def item_names(self) -> Locator:
        return self.loc("item_names")

    @property
    def item_prices(self) -> Locator:
        return self.loc("item_prices")

    @property
    def item_images(self) -> Locator:
        return self.loc("item_images")

    def wait_until_loaded(self) -> Self:
        """The URL changes before the product list renders: wait for the cards too.

        Without this, list reads like product_names() can run against an empty page and return [].
        """
        super().wait_until_loaded()
        self.inventory_items.first.wait_for()
        return self

    def open(self) -> Self:
        super().open()
        return self.wait_until_loaded()

    def item(self, product_name: str) -> Locator:
        return self.inventory_items.filter(has=self.page.get_by_text(product_name, exact=True))

    # --- Actions -------------------------------------------------------------------------------

    def add_to_cart(self, product_name: str) -> Self:
        self.item(product_name).get_by_role("button", name="Add to cart").click()
        return self

    def remove_from_cart(self, product_name: str) -> Self:
        self.item(product_name).get_by_role("button", name="Remove").click()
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
        return {
            item.locator(self.item_names).inner_text(): item.locator(self.item_images).get_attribute("src") or ""
            for item in self.inventory_items.all()
        }
