"""Keyboard use of the feed: Enter submits comments, Tab/Enter posts, and focus lands somewhere sensible."""

import pytest
from playwright.sync_api import expect

from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local

POST = "Prefer roles and test ids"  # a seed post with two seed comments


def test_enter_sends_a_comment_and_keeps_focus_for_the_next(feed_page: FeedPage) -> None:
    card = feed_page.post_card(POST)
    card.comment_input.focus()
    feed_page.page.keyboard.type("First via Enter")
    feed_page.page.keyboard.press("Enter")
    expect(card.comments).to_have_count(3)
    card = feed_page.post_card(POST)  # the list re-renders after each comment
    expect(card.comment_input).to_be_focused()  # same post's input, ready for another comment
    expect(card.comment_input).to_have_value("")
    feed_page.page.keyboard.type("Second via Enter")
    feed_page.page.keyboard.press("Enter")
    expect(card.comments).to_have_count(4)
    expect(card.latest_comment().comment_body).to_have_text("Second via Enter")
    expect(card.comment_input).to_be_focused()


def test_enter_on_an_empty_comment_shows_the_error_and_keeps_focus(feed_page: FeedPage) -> None:
    card = feed_page.post_card(POST)
    card.comment_input.focus()
    feed_page.page.keyboard.press("Enter")
    expect(card.comment_error).to_have_text("Write a comment before sending.")
    expect(card.comment_input).to_be_focused()
    expect(card.comments).to_have_count(2)


def test_post_with_keyboard_only(feed_page: FeedPage) -> None:
    count = feed_page.post_cards.count()
    feed_page.post_input.focus()
    feed_page.page.keyboard.type("Posted without a mouse")
    feed_page.page.keyboard.press("Tab")
    expect(feed_page.post_button).to_be_focused()
    feed_page.page.keyboard.press("Enter")
    expect(feed_page.post_cards).to_have_count(count + 1)
    expect(feed_page.latest_post().post_body).to_have_text("Posted without a mouse")
    expect(feed_page.post_button).to_be_focused()  # focus stays put, the composer is cleared
    feed_page.page.keyboard.press("Shift+Tab")
    expect(feed_page.post_input).to_be_focused()
    expect(feed_page.post_input).to_have_value("")


def test_enter_in_the_composer_adds_a_line_instead_of_posting(feed_page: FeedPage) -> None:
    count = feed_page.post_cards.count()
    feed_page.post_input.focus()
    feed_page.page.keyboard.type("line one")
    feed_page.page.keyboard.press("Enter")
    feed_page.page.keyboard.type("line two")
    expect(feed_page.post_cards).to_have_count(count)
    expect(feed_page.post_input).to_have_value("line one\nline two")
    expect(feed_page.post_char_count).to_have_text("17/280")  # the newline counts
    feed_page.post_button.click()
    assert feed_page.latest_post().post_body.inner_text() == "line one\nline two"


def test_like_by_keyboard_keeps_focus_and_tab_reaches_the_comment_box(feed_page: FeedPage) -> None:
    card = feed_page.post_card(POST)
    card.like_button.focus()
    feed_page.page.keyboard.press("Space")
    expect(card.like_button).to_have_attribute("aria-pressed", "true")
    expect(card.like_button).to_be_focused()  # not lost when the card re-renders
    feed_page.page.keyboard.press("Enter")
    expect(card.like_button).to_have_attribute("aria-pressed", "false")
    expect(card.like_count).to_have_text("7 likes")
    feed_page.page.keyboard.press("Tab")
    expect(card.comment_input).to_be_focused()
    feed_page.page.keyboard.press("Tab")
    expect(card.comment_button).to_be_focused()
