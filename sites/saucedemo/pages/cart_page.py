"""Page object for the saucedemo "cart" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/cart.yaml. Run `pom-scan --site saucedemo --page cart` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage
from sites.saucedemo.pages.checkout_info_page import CheckoutInfoPage

if TYPE_CHECKING:
    from sites.saucedemo.pages.inventory_page import InventoryPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "cart.yaml"


class CartPage(BasePage):
    PAGE_NAME = "cart"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def menu_button(self) -> Locator:
        return self.loc("menu_button")

    @property
    def cart_link(self) -> Locator:
        return self.loc("cart_link")

    @property
    def title(self) -> Locator:
        return self.loc("title")

    @property
    def cart_badge(self) -> Locator:
        return self.loc("cart_badge")

    @property
    def cart_items(self) -> Locator:
        # TODO: not unique (data-test="inventory-item" matches several elements). Narrow it in the YAML,
        # or pick one here, e.g. self.loc("cart_items").nth(0), with a comment explaining why.
        return self.loc("cart_items")

    @property
    def cart_item_names(self) -> Locator:
        # TODO: not unique (data-test="inventory-item-name" matches several elements). Narrow it in the YAML,
        # or pick one here, e.g. self.loc("cart_item_names").nth(0), with a comment explaining why.
        return self.loc("cart_item_names")

    @property
    def cart_item_prices(self) -> Locator:
        # TODO: not unique (data-test="inventory-item-price" matches several elements). Narrow it in the YAML,
        # or pick one here, e.g. self.loc("cart_item_prices").nth(0), with a comment explaining why.
        return self.loc("cart_item_prices")

    @property
    def cart_item_quantities(self) -> Locator:
        # TODO: not unique (data-test="item-quantity" matches several elements). Narrow it in the YAML,
        # or pick one here, e.g. self.loc("cart_item_quantities").nth(0), with a comment explaining why.
        return self.loc("cart_item_quantities")

    @property
    def remove_buttons(self) -> Locator:
        # TODO: not unique (role=button[name="Remove"] matches several elements). Narrow it in the YAML,
        # or pick one here, e.g. self.loc("remove_buttons").nth(0), with a comment explaining why.
        return self.loc("remove_buttons")

    @property
    def continue_shopping_button(self) -> Locator:
        return self.loc("continue_shopping_button")

    @property
    def checkout_button(self) -> Locator:
        return self.loc("checkout_button")

    # --- Actions -------------------------------------------------------------------------------
    def wait_until_loaded(self) -> Self:
        super().wait_until_loaded()
        self.checkout_button.wait_for()  # client-side navigation: the URL changes before the cart renders
        return self

    def open(self) -> Self:
        super().open()
        return self.wait_until_loaded()

    def item(self, product_name: str) -> Locator:
        """The cart row whose product name is exactly product_name."""
        return self.cart_items.filter(has=self.page.get_by_text(product_name, exact=True))

    def remove(self, product_name: str) -> Self:
        self.item(product_name).locator(self.remove_buttons).click()
        return self

    def continue_shopping(self) -> InventoryPage:
        from sites.saucedemo.pages.inventory_page import InventoryPage  # inventory_page imports this module

        self.continue_shopping_button.click()
        return InventoryPage(self.page, self.site).wait_until_loaded()

    def checkout(self) -> CheckoutInfoPage:
        self.checkout_button.click()
        return CheckoutInfoPage(self.page, self.site).wait_until_loaded()

    # --- Data for assertions --------------------------------------------------------------------

    def item_names(self) -> list[str]:
        return self.cart_item_names.all_inner_texts()

    def item_prices(self) -> list[float]:
        return [float(text.lstrip("$")) for text in self.cart_item_prices.all_inner_texts()]
