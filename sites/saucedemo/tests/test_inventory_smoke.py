"""Generated smoke test for the saucedemo "inventory" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.saucedemo.pages.inventory_page import InventoryPage

pytestmark = [pytest.mark.smoke, pytest.mark.live]


# This page needs a login: `logged_in_page` reuses a saved session for the site's default user.
def test_inventory_page_loads(logged_in_page: Page, site_config: SiteConfig) -> None:
    inventory_page = InventoryPage(logged_in_page, site_config).open()
    expect(inventory_page.menu_button).to_be_visible()
    expect(inventory_page.cart_link).to_be_visible()
    expect(inventory_page.sort_select).to_be_visible()
