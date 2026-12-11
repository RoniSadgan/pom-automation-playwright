"""Page object for the saucedemo "checkout_overview" page.

Scaffolded by pom-generate, then edited by hand to add actions.
Locators live in ../locators/checkout_overview.yaml. Run `pom-scan --site saucedemo --page checkout_overview` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_page import BasePage
from sites.saucedemo.pages.checkout_complete_page import CheckoutCompletePage

if TYPE_CHECKING:
    from sites.saucedemo.pages.inventory_page import InventoryPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "checkout_overview.yaml"


class CheckoutOverviewPage(BasePage):
    PAGE_NAME = "checkout_overview"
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
    def payment_info(self) -> Locator:
        return self.loc("payment_info")

    @property
    def shipping_info(self) -> Locator:
        return self.loc("shipping_info")

    @property
    def subtotal_label(self) -> Locator:
        return self.loc("subtotal_label")

    @property
    def tax_label(self) -> Locator:
        return self.loc("tax_label")

    @property
    def total_label(self) -> Locator:
        return self.loc("total_label")

    @property
    def cancel_button(self) -> Locator:
        return self.loc("cancel_button")

    @property
    def finish_button(self) -> Locator:
        return self.loc("finish_button")

    # --- Actions -------------------------------------------------------------------------------
    def wait_until_loaded(self) -> Self:
        super().wait_until_loaded()
        self.finish_button.wait_for()  # client-side navigation: the URL changes before the summary renders
        return self

    def finish(self) -> CheckoutCompletePage:
        self.finish_button.click()
        return CheckoutCompletePage(self.page, self.site).wait_until_loaded()

    def cancel(self) -> InventoryPage:
        from sites.saucedemo.pages.inventory_page import InventoryPage  # inventory_page imports this chain

        self.cancel_button.click()
        return InventoryPage(self.page, self.site).wait_until_loaded()

    # --- Data for assertions --------------------------------------------------------------------

    def item_names(self) -> list[str]:
        return self.cart_item_names.all_inner_texts()

    def item_prices(self) -> list[float]:
        return [float(text.lstrip("$")) for text in self.cart_item_prices.all_inner_texts()]

    def subtotal(self) -> float:
        """From "Item total: $29.99"."""
        return _amount(self.subtotal_label.inner_text())

    def tax(self) -> float:
        return _amount(self.tax_label.inner_text())

    def total(self) -> float:
        return _amount(self.total_label.inner_text())


def _amount(label: str) -> float:
    return float(label.rsplit("$", 1)[1])
