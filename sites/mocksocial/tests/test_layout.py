"""Responsive layout of the MockSocial feed: desktop shows both sidebars, mobile one column."""

import pytest
from playwright.sync_api import Page, expect

from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local

DESKTOP = {"width": 1280, "height": 900}
MOBILE = {"width": 390, "height": 844}


def has_horizontal_scroll(page: Page) -> bool:
    return page.evaluate("document.documentElement.scrollWidth > window.innerWidth")


def test_desktop_shows_profile_and_trending(feed_page: FeedPage) -> None:
    feed_page.page.set_viewport_size(DESKTOP)
    expect(feed_page.profile_card).to_be_visible()
    expect(feed_page.trending_card).to_be_visible()
    expect(feed_page.trending_tags).to_have_count(5)
    assert not has_horizontal_scroll(feed_page.page)


def test_mobile_is_one_column_and_usable(feed_page: FeedPage) -> None:
    feed_page.page.set_viewport_size(MOBILE)
    expect(feed_page.trending_card).to_be_hidden()
    post = feed_page.post_card("Hello, MockSocial!")
    post.toggle_like()
    expect(post.like_button).to_have_attribute("aria-pressed", "true")
    post.add_comment("Posting from my phone")
    expect(post.latest_comment().comment_body).to_have_text("Posting from my phone")
    assert not has_horizontal_scroll(feed_page.page)
