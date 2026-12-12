"""Several actions in one session, then a reload, navigation or sign-out: all data stays in localStorage."""

import pytest
from playwright.sync_api import expect

from framework.config import SiteConfig
from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local

POST = "Pairing session notes #pairing"


def test_post_like_and_comment_all_survive_reload(feed_page: FeedPage) -> None:
    post = feed_page.create_post(POST).latest_post()
    post.toggle_like()
    post.add_comment("Great session!")
    feed_page.open()

    post = feed_page.latest_post()
    expect(post.post_body).to_have_text(POST)
    expect(post.like_button).to_have_attribute("aria-pressed", "true")
    expect(post.like_label).to_have_text("Unlike")
    expect(post.like_count).to_have_text("1 like")
    expect(post.comment_count).to_have_text("1 comment")
    expect(post.latest_comment().comment_body).to_have_text("Great session!")
    expect(feed_page.profile_post_count).to_have_text("2")
    expect(feed_page.profile_like_count).to_have_text("1")


def test_renaming_relabels_my_existing_posts_and_comments(feed_page: FeedPage) -> None:
    post = feed_page.create_post(POST).latest_post()
    post.add_comment("Notes are in the wiki.")
    feed = feed_page.go_to_settings().update_settings(display_name="Pat Pairer").go_to_feed()
    post = feed.post_card(POST)
    expect(post.post_author).to_have_text("Pat Pairer")
    expect(post.post_avatar).to_have_text("PP")
    expect(post.latest_comment().comment_author).to_have_text("Pat Pairer")
    expect(feed.post_card("Hello, MockSocial!").post_author).to_have_text("Pat Pairer")  # seed post too


def test_signing_out_and_back_in_keeps_the_data(feed_page: FeedPage, site_config: SiteConfig) -> None:
    feed_page.create_post(POST).latest_post().toggle_like()
    user = site_config.user()
    feed = feed_page.sign_out().sign_in(user.username, user.password)
    post = feed.latest_post()
    expect(post.post_body).to_have_text(POST)
    expect(post.like_count).to_have_text("1 like")
