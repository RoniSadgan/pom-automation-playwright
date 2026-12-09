"""Generated smoke test for the the_internet "secure" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.the_internet.pages.secure_page import SecurePage

pytestmark = [pytest.mark.smoke, pytest.mark.live]


# This page needs a login: `logged_in_page` reuses a saved session for the site's default user.
def test_secure_page_loads(logged_in_page: Page, site_config: SiteConfig) -> None:
    secure_page = SecurePage(logged_in_page, site_config).open()
    expect(secure_page.logout_link).to_be_visible()
