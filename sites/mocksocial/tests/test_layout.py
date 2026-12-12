"""Layout and navigation: desktop shows both sidebars, mobile one column; long text, empty states, nav."""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local

DESKTOP = {"width": 1280, "height": 900}
MOBILE = {"width": 390, "height": 844}
POSTS_KEY = "mocksocial.posts.v2"  # app.js localStorage key, used only to set up an empty feed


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


def test_long_unbroken_text_wraps_on_mobile(feed_page: FeedPage) -> None:
    feed_page.page.set_viewport_size(MOBILE)
    feed_page.post_input.fill("x" * 300)
    expect(feed_page.post_char_count).to_have_text("280/280")  # the composer stops at 280 characters
    feed_page.post_button.click()
    post = feed_page.latest_post()
    expect(post.post_body).to_have_text("x" * 280)
    post.add_comment("y" * 200)
    expect(post.latest_comment().comment_body).to_have_text("y" * 200)
    body, card = post.post_body.bounding_box(), post.root.bounding_box()
    assert body["x"] + body["width"] <= card["x"] + card["width"]
    assert not has_horizontal_scroll(feed_page.page)


def test_empty_feed_shows_no_posts_or_trending(feed_page: FeedPage) -> None:
    feed_page.page.evaluate(f"localStorage.setItem('{POSTS_KEY}', '[]')")
    feed_page.page.reload()
    expect(feed_page.profile_post_count).to_have_text("0")
    expect(feed_page.post_cards).to_have_count(0)
    expect(feed_page.trending_tags).to_have_count(0)
    feed_page.create_post("First post on an empty feed #fresh")
    expect(feed_page.post_cards).to_have_count(1)
    assert feed_page.trending_tag_names() == ["#fresh"]


def test_navigation_marks_the_current_page(feed_page: FeedPage) -> None:
    expect(feed_page.nav_feed_link).to_have_attribute("aria-current", "page")
    expect(feed_page.nav_settings_link).not_to_have_attribute("aria-current", "page")
    settings = feed_page.go_to_settings()
    expect(settings.nav_settings_link).to_have_attribute("aria-current", "page")
    expect(settings.nav_feed_link).not_to_have_attribute("aria-current", "page")
    settings.brand_link.click()  # the logo also leads to the feed
    feed = FeedPage(settings.page, settings.site).wait_until_loaded()
    expect(feed.nav_feed_link).to_have_attribute("aria-current", "page")


def test_sign_out_from_settings_locks_every_page(feed_page: FeedPage, site_config: SiteConfig) -> None:
    login = feed_page.go_to_settings().sign_out()
    for page_name in ("feed", "settings"):
        login.page.goto(site_config.url_for(page_name))
        expect(login.page).to_have_url(login.url)
    expect(login.sign_in_button).to_be_visible()
