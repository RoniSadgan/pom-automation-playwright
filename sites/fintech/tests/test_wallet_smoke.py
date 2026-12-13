"""Generated smoke test for the fintech "wallet" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.fintech.pages.wallet_page import WalletPage

pytestmark = [pytest.mark.smoke, pytest.mark.local]


# This page needs a login: `logged_in_page` reuses a saved session for the site's default user.
def test_wallet_page_loads(logged_in_page: Page, site_config: SiteConfig) -> None:
    wallet_page = WalletPage(logged_in_page, site_config).open()
    expect(wallet_page.brand_link).to_be_visible()
    expect(wallet_page.nav_dashboard_link).to_be_visible()
    expect(wallet_page.nav_activity_link).to_be_visible()
    expect(wallet_page.nav_wallet_link).to_be_visible()
    expect(wallet_page.logout_button).to_be_visible()
