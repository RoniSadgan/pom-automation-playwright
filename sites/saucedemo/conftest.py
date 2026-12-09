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
def inventory_page(login_page: LoginPage, site_config: SiteConfig) -> InventoryPage:
    """Start a test already logged in as the standard user."""
    user = site_config.user()
    return login_page.login(user.username, user.password)
