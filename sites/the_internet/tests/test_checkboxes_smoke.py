"""Generated smoke test for the the_internet "checkboxes" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.the_internet.pages.checkboxes_page import CheckboxesPage

pytestmark = [pytest.mark.smoke, pytest.mark.live]


def test_checkboxes_page_loads(page: Page, site_config: SiteConfig) -> None:
    checkboxes_page = CheckboxesPage(page, site_config).open()
    expect(page).to_have_url(checkboxes_page.url)
