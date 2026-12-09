"""Saucedemo-specific fixtures."""

import pytest
from playwright.sync_api import Page

from framework.config import SiteConfig
from sites.saucedemo.pages.inventory_page import InventoryPage
from sites.saucedemo.pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page, site_config: SiteConfig) -> LoginPage:
    return LoginPage(page, site_config).open()


@pytest.fixture
def inventory_page(logged_in_page: Page, site_config: SiteConfig) -> InventoryPage:
    """Start on the inventory page, already logged in as the default user (no login form)."""
    return InventoryPage(logged_in_page, site_config).open()
