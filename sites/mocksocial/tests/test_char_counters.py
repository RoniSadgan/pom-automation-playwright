"""Live character counters: the composer shows "n/280" and every comment form "n/200" while typing."""

import pytest
from playwright.sync_api import expect

from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local

POST = "Prefer roles and test ids"  # a seed post with two seed comments
OTHER_POST = "Flaky tests are just tests"


# --- posts (280) ---------------------------------------------------------------------------------

def test_post_counter_follows_typing_and_deleting(feed_page: FeedPage) -> None:
    expect(feed_page.post_char_count).to_have_text("0/280")
    feed_page.post_input.press_sequentially("Hello")
    expect(feed_page.post_char_count).to_have_text("5/280")
    feed_page.post_input.press("Backspace")
    feed_page.post_input.press("Backspace")
    expect(feed_page.post_char_count).to_have_text("3/280")
    feed_page.post_input.press("ControlOrMeta+a")
    feed_page.post_input.press("Delete")
    expect(feed_page.post_char_count).to_have_text("0/280")


@pytest.mark.parametrize("extra", ["", "!"], ids=["exactly_280", "typing_past_280"])
def test_post_at_the_280_limit(feed_page: FeedPage, extra: str) -> None:
    text = "a" * 279 + "Z"
    feed_page.post_input.fill(text)
    feed_page.post_input.press_sequentially(extra)  # the textarea's maxlength drops extra keystrokes
    expect(feed_page.post_input).to_have_value(text)
    expect(feed_page.post_char_count).to_have_text("280/280")
    feed_page.post_button.click()
    expect(feed_page.latest_post().post_body).to_have_text(text)
    expect(feed_page.post_char_count).to_have_text("0/280")


def test_post_counter_counts_whitespace_but_post_is_trimmed(feed_page: FeedPage) -> None:
    feed_page.post_input.fill("   ")
    expect(feed_page.post_char_count).to_have_text("3/280")
    feed_page.post_button.click()
    expect(feed_page.post_error).to_be_visible()
    expect(feed_page.post_char_count).to_have_text("3/280")  # a rejected post keeps the draft
    feed_page.post_input.fill("  hi  ")
    expect(feed_page.post_char_count).to_have_text("6/280")
    feed_page.post_button.click()
    expect(feed_page.latest_post().post_body).to_have_text("hi")
    expect(feed_page.post_error).to_be_hidden()


def test_unsent_draft_and_its_count_are_dropped_on_reload(feed_page: FeedPage) -> None:
    feed_page.post_input.fill("Draft I never sent")
    expect(feed_page.post_char_count).to_have_text("18/280")
    feed_page.open()
    expect(feed_page.post_input).to_have_value("")
    expect(feed_page.post_char_count).to_have_text("0/280")


# --- comments (200) ------------------------------------------------------------------------------

def test_every_comment_counter_starts_at_zero_and_counts_per_post(feed_page: FeedPage) -> None:
    for card in feed_page.post_card_list():
        expect(card.comment_char_count).to_have_text("0/200")
    card, other = feed_page.post_card(POST), feed_page.post_card(OTHER_POST)
    card.comment_input.press_sequentially("Nice")
    expect(card.comment_char_count).to_have_text("4/200")
    expect(other.comment_char_count).to_have_text("0/200")
    card.comment_input.press("Backspace")
    expect(card.comment_char_count).to_have_text("3/200")


@pytest.mark.parametrize("extra", ["", "!"], ids=["exactly_200", "typing_past_200"])
def test_comment_at_the_200_limit(feed_page: FeedPage, extra: str) -> None:
    text = "b" * 199 + "Z"
    card = feed_page.post_card(POST)
    card.comment_input.fill(text)
    card.comment_input.press_sequentially(extra)
    expect(card.comment_input).to_have_value(text)
    expect(card.comment_char_count).to_have_text("200/200")
    card.comment_button.click()
    expect(card.latest_comment().comment_body).to_have_text(text)
    expect(card.comment_char_count).to_have_text("0/200")


def test_comment_counter_keeps_a_rejected_draft_and_resets_after_sending(feed_page: FeedPage) -> None:
    card = feed_page.post_card(POST)
    card.add_comment("  ")
    expect(card.comment_error).to_be_visible()
    expect(card.comment_char_count).to_have_text("2/200")
    card.add_comment("  ok  ")
    expect(card.latest_comment().comment_body).to_have_text("ok")
    expect(card.comment_char_count).to_have_text("0/200")
    expect(card.comment_error).to_be_hidden()
