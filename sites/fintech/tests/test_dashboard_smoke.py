"""Generated smoke test for the fintech "dashboard" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.fintech.pages.dashboard_page import DashboardPage

pytestmark = [pytest.mark.smoke, pytest.mark.local]


# This page needs a login: `logged_in_page` reuses a saved session for the site's default user.
def test_dashboard_page_loads(logged_in_page: Page, site_config: SiteConfig) -> None:
    dashboard_page = DashboardPage(logged_in_page, site_config).open()
    expect(dashboard_page.brand_link).to_be_visible()
    expect(dashboard_page.nav_dashboard_link).to_be_visible()
    expect(dashboard_page.nav_activity_link).to_be_visible()
    expect(dashboard_page.nav_wallet_link).to_be_visible()
    expect(dashboard_page.logout_button).to_be_visible()
    expect(dashboard_page.activity_items.first).to_be_visible()
    expect(dashboard_page.quick_contacts.first).to_be_visible()
