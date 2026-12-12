"""Responsive edge cases around the CSS breakpoints (<=760px one column, <=1080px no Trending), long text,
and resizing mid-task. No viewport may scroll sideways."""

import pytest
from playwright.sync_api import Page, expect

from sites.mocksocial.pages.feed_page import FeedPage
from sites.mocksocial.pages.settings_page import SettingsPage

pytestmark = pytest.mark.local

LONG_WORD_NAME = "W" * 40  # longest unbroken display name


def has_horizontal_scroll(page: Page) -> bool:
    return page.evaluate("document.documentElement.scrollWidth > window.innerWidth")


@pytest.mark.parametrize(("width", "trending", "profile_details"), [
    (320, False, False),   # smallest phone: one column, profile stats and bio hidden
    (761, False, True),    # first two-column width
    (1080, False, True),   # last width without Trending
    (1081, True, True),    # three columns
], ids=["320px", "761px", "1080px", "1081px"])
def test_feed_columns_at_breakpoints(feed_page: FeedPage, width: int, trending: bool,
                                     profile_details: bool) -> None:
    feed_page.page.set_viewport_size({"width": width, "height": 900})
    expect(feed_page.profile_card).to_be_visible()
    expect(feed_page.trending_card).to_be_visible(visible=trending)
    expect(feed_page.profile_bio).to_be_visible(visible=profile_details)
    expect(feed_page.post_input).to_be_visible()
    expect(feed_page.latest_post().comment_char_count).to_be_visible()
    assert not has_horizontal_scroll(feed_page.page)


def test_mobile_header_keeps_avatar_nav_and_sign_out(feed_page: FeedPage) -> None:
    feed_page.page.set_viewport_size({"width": 390, "height": 844})
    expect(feed_page.current_user).to_be_hidden()  # the name is dropped to save room
    for element in (feed_page.current_user_avatar, feed_page.nav_feed_link, feed_page.nav_settings_link,
                    feed_page.sign_out_button, feed_page.brand_link):
        expect(element).to_be_visible()
        expect(element).to_be_in_viewport()
    assert not has_horizontal_scroll(feed_page.page)


@pytest.mark.parametrize("width", [320, 1280], ids=["mobile", "desktop"])
def test_longest_unbroken_name_does_not_overflow(settings_page: SettingsPage, width: int) -> None:
    settings_page.page.set_viewport_size({"width": width, "height": 900})
    settings_page.update_settings(display_name=LONG_WORD_NAME)
    assert not has_horizontal_scroll(settings_page.page)
    feed = settings_page.go_to_feed()
    feed.create_post("Long name check").latest_post().add_comment("And a comment")
    expect(feed.latest_post().post_author).to_have_text(LONG_WORD_NAME)
    assert not has_horizontal_scroll(feed.page)


def test_settings_form_fits_small_and_large_screens(settings_page: SettingsPage) -> None:
    for size in ({"width": 320, "height": 640}, {"width": 1920, "height": 1080}):
        settings_page.page.set_viewport_size(size)
        expect(settings_page.save_settings_button).to_be_visible()
        settings_page.save_settings_button.scroll_into_view_if_needed()
        expect(settings_page.save_settings_button).to_be_in_viewport()
        assert not has_horizontal_scroll(settings_page.page)


def test_resizing_keeps_drafts_and_counters(feed_page: FeedPage) -> None:
    feed_page.page.set_viewport_size({"width": 1280, "height": 900})
    feed_page.post_input.fill("Started on desktop")
    card = feed_page.post_card("Prefer roles and test ids")
    card.comment_input.fill("Half a thought")
    feed_page.page.set_viewport_size({"width": 375, "height": 667})
    expect(feed_page.post_input).to_have_value("Started on desktop")
    expect(feed_page.post_char_count).to_have_text("18/280")
    expect(card.comment_char_count).to_have_text("14/200")
    feed_page.post_button.click()
    expect(feed_page.latest_post().post_body).to_have_text("Started on desktop")
    assert not has_horizontal_scroll(feed_page.page)
