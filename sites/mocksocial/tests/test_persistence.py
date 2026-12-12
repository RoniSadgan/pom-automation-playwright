"""Many posts, likes and comments across reloads and page changes; long names and bios at their limits."""

import pytest
from playwright.sync_api import expect

from sites.mocksocial.pages.feed_page import FeedPage
from sites.mocksocial.pages.settings_page import SettingsPage

pytestmark = pytest.mark.local

LONGEST_NAME = "Maximiliana Wilhelmina Featherstonehaugh"
LONGEST_BIO = ("I write page objects, review locators and chase flaky tests across browsers. "
               "Ask me about test ids, roles, traces and why retries hide the real bugs. Cheers!!!!")
assert len(LONGEST_NAME) == 40 and len(LONGEST_BIO) == 160  # the inputs' maxlength


def test_several_new_posts_keep_their_order_after_reload(feed_page: FeedPage) -> None:
    for text in ("Post one", "Post two", "Post three"):
        feed_page.create_post(text)
    feed_page.open()
    assert feed_page.post_bodies()[:4] == ["Post three", "Post two", "Post one",
                                          "Shipped a new color system today 🎨 Every button now has a visible "
                                          "focus ring. #design #a11y"]
    expect(feed_page.post_cards).to_have_count(8)
    expect(feed_page.profile_post_count).to_have_text("4")


def test_likes_on_several_posts_survive_reload(feed_page: FeedPage) -> None:
    liked = ["Shipped a new color system", "CI went green", "Hello, MockSocial!"]
    for text in liked:
        feed_page.post_card(text).toggle_like()
    feed_page.post_card("CI went green").toggle_like()  # changed my mind
    feed_page.open()
    expect(feed_page.profile_like_count).to_have_text("2")
    expected = {"Shipped a new color system": ("true", "13 likes"), "CI went green": ("false", "9 likes"),
                "Hello, MockSocial!": ("true", "2 likes"), "Flaky tests": ("false", "4 likes")}
    for text, (pressed, count) in expected.items():
        card = feed_page.post_card(text)
        expect(card.like_button).to_have_attribute("aria-pressed", pressed)
        expect(card.like_count).to_have_text(count)


def test_comments_on_several_posts_survive_reload_in_order(feed_page: FeedPage) -> None:
    feed_page.post_card("Flaky tests").add_comment("Trace viewer FTW")
    feed_page.post_card("Flaky tests").add_comment("Also: quarantine them")
    feed_page.post_card("CI went green").add_comment("🎉")
    feed_page.open()
    flaky = feed_page.post_card("Flaky tests")
    expect(flaky.comment_count).to_have_text("3 comments")
    assert [c.comment_body.inner_text() for c in flaky.comment_items()] == [
        "Retries hide secrets. Traces reveal them.", "Trace viewer FTW", "Also: quarantine them"]
    expect(feed_page.post_card("CI went green").latest_comment().comment_body).to_have_text("🎉")
    expect(feed_page.post_card("Hello, MockSocial!").comment_count).to_have_text("1 comment")  # untouched


def test_longest_name_and_bio_are_capped_saved_and_shown(settings_page: SettingsPage) -> None:
    settings_page.update_settings(display_name=LONGEST_NAME + " Jr.", bio=LONGEST_BIO + " Extra words.")
    expect(settings_page.display_name_input).to_have_value(LONGEST_NAME)  # maxlength 40
    expect(settings_page.bio_input).to_have_value(LONGEST_BIO)  # maxlength 160
    settings_page.open()
    expect(settings_page.display_name_input).to_have_value(LONGEST_NAME)
    expect(settings_page.bio_input).to_have_value(LONGEST_BIO)
    feed = settings_page.go_to_feed()
    expect(feed.current_user).to_have_text(LONGEST_NAME)
    expect(feed.profile_name_heading).to_have_text(LONGEST_NAME)
    expect(feed.profile_bio).to_have_text(LONGEST_BIO)
    expect(feed.profile_avatar).to_have_text("MW")  # initials from the first two words


def test_feed_activity_survives_a_trip_to_settings_and_back(feed_page: FeedPage) -> None:
    post = feed_page.create_post("Before visiting settings").latest_post()
    post.toggle_like()
    post.add_comment("Comment before leaving")
    feed_page.post_input.fill("An unsent draft")
    settings = feed_page.go_to_settings()
    settings.display_name_input.fill("Not Saved")  # left without saving
    settings.brand_link.click()
    feed = FeedPage(settings.page, settings.site).wait_until_loaded()
    post = feed.latest_post()
    expect(post.post_body).to_have_text("Before visiting settings")
    expect(post.post_author).to_have_text("Demo User")
    expect(post.like_count).to_have_text("1 like")
    expect(post.latest_comment().comment_body).to_have_text("Comment before leaving")
    expect(feed.post_input).to_have_value("")  # drafts are not kept
    expect(feed.profile_post_count).to_have_text("2")
    expect(feed.profile_like_count).to_have_text("1")
