"""Generated smoke test for the mocksocial "feed" page: it loads and its key elements are visible.

Write behaviour tests (what should happen when a user does something) by hand in a separate file.
"""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = [pytest.mark.smoke, pytest.mark.local]


# This page needs a login: `logged_in_page` reuses a saved session for the site's default user.
def test_feed_page_loads(logged_in_page: Page, site_config: SiteConfig) -> None:
    feed_page = FeedPage(logged_in_page, site_config).open()
    expect(feed_page.nav_feed_link).to_be_visible()
    expect(feed_page.nav_settings_link).to_be_visible()
    expect(feed_page.sign_out_button).to_be_visible()
    expect(feed_page.post_input).to_be_visible()
    expect(feed_page.post_button).to_be_visible()
    expect(feed_page.post_cards.first).to_be_visible()
    expect(feed_page.profile_card).to_be_visible()
    first = feed_page.latest_post()
    expect(first.like_button).to_be_visible()
    expect(first.comment_input).to_be_visible()
    expect(first.comments.first).to_be_visible()
