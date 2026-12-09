"""The Internet-specific fixtures."""

import pytest
from playwright.sync_api import Page

from framework.config import SiteConfig
from sites.the_internet.pages.checkboxes_page import CheckboxesPage
from sites.the_internet.pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page, site_config: SiteConfig) -> LoginPage:
    return LoginPage(page, site_config).open()


@pytest.fixture
def checkboxes_page(page: Page, site_config: SiteConfig) -> CheckboxesPage:
    return CheckboxesPage(page, site_config).open()
