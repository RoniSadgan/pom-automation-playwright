"""Page object for the saucedemo "inventory" (product list) page.

Scaffolded by pom-generate from hand-written locators, then edited by hand to add actions.
Locators live in ../locators/inventory.yaml.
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
    def inventory_items(self) -> Locator:
        # A list on purpose: narrow it with item(name) instead of nth(), so tests don't depend on order.
        return self.loc("inventory_items")

    @property
    def cart_badge(self) -> Locator:
        return self.loc("cart_badge")

    def item(self, product_name: str) -> Locator:
        return self.inventory_items.filter(has_text=product_name)

    # --- Actions -------------------------------------------------------------------------------

    def add_to_cart(self, product_name: str) -> Self:
        self.item(product_name).get_by_role("button", name="Add to cart").click()
        return self

    def remove_from_cart(self, product_name: str) -> Self:
        self.item(product_name).get_by_role("button", name="Remove").click()
        return self
