"""Generated smoke test for the fintech "login" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.fintech.pages.login_page import LoginPage

pytestmark = [pytest.mark.smoke, pytest.mark.local]


def test_login_page_loads(page: Page, site_config: SiteConfig) -> None:
    login_page = LoginPage(page, site_config).open()
    expect(login_page.fill_demo_button).to_be_visible()
    expect(login_page.email_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.login_button).to_be_visible()
