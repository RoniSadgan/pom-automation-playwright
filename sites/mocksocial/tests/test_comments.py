"""Behaviour tests for comments under posts on the MockSocial feed."""

import pytest
from playwright.sync_api import expect

from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local

POST = "Prefer roles and test ids"  # a seed post with two seed comments


def test_seed_comments_show_author_time_and_text(feed_page: FeedPage) -> None:
    card = feed_page.post_card(POST)
    expect(card.comment_count).to_have_text("2 comments")
    expect(card.comments).to_have_count(2)
    first = card.comment_items()[0]
    expect(first.comment_author).to_have_text("Ada Tester")
    expect(first.comment_body).to_have_text("data-testid gang 💜")
    expect(first.comment_time).to_have_text("Dec 9 · 14:51")
    expect(first.comment_time).to_have_attribute("datetime", "2026-12-09T14:51:00Z")
    expect(first.comment_avatar).to_have_text("AT")


def test_add_comment(feed_page: FeedPage) -> None:
    card = feed_page.post_card(POST).add_comment("Test ids for the win")
    expect(card.comments).to_have_count(3)
    expect(card.comment_count).to_have_text("3 comments")
    latest = card.latest_comment()
    expect(latest.comment_author).to_have_text("Demo User")
    expect(latest.comment_body).to_have_text("Test ids for the win")
    expect(latest.comment_time).to_have_text("just now")
    expect(card.comment_input).to_have_value("")
    expect(card.comment_error).to_be_hidden()


def test_empty_comment_is_rejected(feed_page: FeedPage) -> None:
    card = feed_page.post_card(POST).add_comment("   ")
    expect(card.comment_error).to_have_text("Write a comment before sending.")
    expect(card.comments).to_have_count(2)
    expect(card.comment_count).to_have_text("2 comments")


def test_comments_survive_reload(feed_page: FeedPage) -> None:
    feed_page.post_card(POST).add_comment("Still here after reload")
    feed_page.open()
    card = feed_page.post_card(POST)
    expect(card.comment_count).to_have_text("3 comments")
    expect(card.latest_comment().comment_body).to_have_text("Still here after reload")


def test_first_comment_on_a_new_post(feed_page: FeedPage) -> None:
    post = feed_page.create_post("Who wants to pair on page objects?").latest_post()
    expect(post.comment_count).to_have_text("0 comments")
    post.add_comment("Me!")
    expect(post.comment_count).to_have_text("1 comment")
    expect(post.latest_comment().comment_body).to_have_text("Me!")
