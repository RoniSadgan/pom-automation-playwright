"""Generated smoke test for the mocksocial "settings" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.mocksocial.pages.settings_page import SettingsPage

pytestmark = [pytest.mark.smoke, pytest.mark.local]


# This page needs a login: `logged_in_page` reuses a saved session for the site's default user.
def test_settings_page_loads(logged_in_page: Page, site_config: SiteConfig) -> None:
    settings_page = SettingsPage(logged_in_page, site_config).open()
    expect(settings_page.nav_feed_link).to_be_visible()
    expect(settings_page.nav_settings_link).to_be_visible()
    expect(settings_page.sign_out_button).to_be_visible()
    expect(settings_page.display_name_input).to_be_visible()
    expect(settings_page.bio_input).to_be_visible()
    expect(settings_page.theme_select).to_be_visible()
    expect(settings_page.email_notifications_checkbox).to_be_visible()
    expect(settings_page.save_settings_button).to_be_visible()
