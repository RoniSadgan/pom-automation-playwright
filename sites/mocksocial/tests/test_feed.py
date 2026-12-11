"""Behaviour tests for the MockSocial feed: posting and liking."""

import pytest
from playwright.sync_api import expect

from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local


def test_new_post_appears_first(feed_page: FeedPage) -> None:
    count = feed_page.post_cards.count()
    feed_page.create_post("Hello from Playwright")
    expect(feed_page.post_cards).to_have_count(count + 1)
    assert feed_page.post_bodies()[0] == "Hello from Playwright"
    expect(feed_page.post_card_list()[0].post_author).to_have_text("Demo User")
    expect(feed_page.post_input).to_have_value("")


def test_empty_post_is_rejected(feed_page: FeedPage) -> None:
    count = feed_page.post_cards.count()
    feed_page.create_post("   ")
    expect(feed_page.post_error).to_have_text("Write something before posting.")
    expect(feed_page.post_cards).to_have_count(count)


def test_like_toggles_and_updates_count(feed_page: FeedPage) -> None:
    card = feed_page.post_card("Prefer roles and test ids")
    expect(card.like_count).to_have_text("7 likes")
    card.toggle_like()
    expect(card.like_button).to_have_attribute("aria-pressed", "true")
    expect(card.like_count).to_have_text("8 likes")
    card.toggle_like()
    expect(card.like_button).to_have_attribute("aria-pressed", "false")
    expect(card.like_count).to_have_text("7 likes")


def test_posts_and_likes_survive_reload(feed_page: FeedPage) -> None:
    feed_page.create_post("Still here after reload")
    feed_page.post_card("Hello, MockSocial!").toggle_like()
    feed_page.open()
    assert feed_page.post_bodies()[0] == "Still here after reload"
    expect(feed_page.post_card("Hello, MockSocial!").like_count).to_have_text("2 likes")


def test_seed_posts_come_from_several_users(feed_page: FeedPage) -> None:
    authors = {card.post_author.inner_text() for card in feed_page.post_card_list()}
    assert {"Ada Tester", "Grace Locator", "Linus Pipeline", "Maya Pixel", "Demo User"} <= authors
    card = feed_page.post_card("Prefer roles and test ids")
    expect(card.post_author_badge).to_have_text("Automation")
    expect(card.post_handle).to_have_text("@gracel")
    expect(card.post_avatar).to_have_text("GL")
    expect(card.post_time).to_have_attribute("datetime", "2026-12-09T14:30:00Z")
    expect(card.tags).to_have_text(["#playwright", "#locators"])
    expect(feed_page.post_card("Hello, MockSocial!").post_author_badge).to_have_text("You")


def test_new_post_gets_badges_and_updates_sidebars(feed_page: FeedPage) -> None:
    expect(feed_page.profile_post_count).to_have_text("1")
    feed_page.post_input.fill("Green build #CI")
    expect(feed_page.post_char_count).to_have_text("15/280")
    feed_page.post_button.click()
    post = feed_page.latest_post()
    expect(post.post_author_badge).to_have_text("You")
    expect(post.post_time).to_have_text("just now")
    expect(post.tags).to_have_text(["#ci"])
    expect(post.comment_count).to_have_text("0 comments")
    expect(feed_page.post_char_count).to_have_text("0/280")
    expect(feed_page.profile_post_count).to_have_text("2")
    assert feed_page.trending_tag_names()[0] == "#ci"  # now used twice
