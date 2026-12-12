"""Page object for the mocksocial "feed" page.

Scaffolded by pom-generate, then edited by hand to add actions and the nested Comment component.
Locators live in ../locators/feed.yaml. Run `pom-scan --site mocksocial --page feed` to refresh them.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Self

from playwright.sync_api import Locator

from framework.base_component import BaseComponent
from framework.base_page import BasePage

if TYPE_CHECKING:
    from sites.mocksocial.pages.login_page import LoginPage
    from sites.mocksocial.pages.settings_page import SettingsPage

LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "feed.yaml"


class Comment(BaseComponent):
    """One comment under a post (data-testid="comment"). Get them from PostCard.comment_list()."""

    COMPONENT_NAME = "comment"
    LOCATORS_FILE = LOCATORS_FILE

    @property
    def comment_avatar(self) -> Locator:
        return self.loc("comment_avatar")

    @property
    def comment_author(self) -> Locator:
        return self.loc("comment_author")

    @property
    def comment_time(self) -> Locator:
        return self.loc("comment_time")

    @property
    def comment_body(self) -> Locator:
        return self.loc("comment_body")


class PostCard(BaseComponent):
    """One "post_card" (data-testid="post-card"). Locators resolve inside this instance only."""

    COMPONENT_NAME = "post_card"
    LOCATORS_FILE = LOCATORS_FILE

    @property
    def post_avatar(self) -> Locator:
        return self.loc("post_avatar")

    @property
    def post_author(self) -> Locator:
        return self.loc("post_author")

    @property
    def post_author_badge(self) -> Locator:
        return self.loc("post_author_badge")

    @property
    def post_handle(self) -> Locator:
        return self.loc("post_handle")

    @property
    def post_time(self) -> Locator:
        return self.loc("post_time")

    @property
    def post_body(self) -> Locator:
        return self.loc("post_body")

    @property
    def tags(self) -> Locator:
        """Every #hashtag badge on this post (none for posts without hashtags)."""
        return self.loc("tags")

    @property
    def like_button(self) -> Locator:
        return self.loc("like_button")

    @property
    def like_label(self) -> Locator:
        return self.loc("like_label")

    @property
    def like_count(self) -> Locator:
        return self.loc("like_count")

    @property
    def comment_count(self) -> Locator:
        return self.loc("comment_count")

    @property
    def comment_list(self) -> Locator:
        return self.loc("comment_list")

    @property
    def comments(self) -> Locator:
        """The root of every comment on this post, e.g. for expect(...).to_have_count(n)."""
        return self.loc("comments")

    @property
    def comment_input(self) -> Locator:
        return self.loc("comment_input")

    @property
    def comment_button(self) -> Locator:
        return self.loc("comment_button")

    @property
    def comment_char_count(self) -> Locator:
        """Live "n/200" counter for this post's comment input."""
        return self.loc("comment_char_count")

    @property
    def comment_error(self) -> Locator:
        return self.loc("comment_error")

    def comment_items(self) -> list[Comment]:
        """This post's comments, oldest first. Like all(), this doesn't wait."""
        return [Comment(root, self.page_object) for root in self.comments.all()]

    def latest_comment(self) -> Comment:
        return Comment(self.comments.last, self.page_object)

    def toggle_like(self) -> Self:
        """Like the post, or unlike it if already liked (the button's aria-pressed shows which)."""
        self.like_button.click()
        return self

    def add_comment(self, text: str) -> Self:
        """Send a comment on this post (an empty one shows comment_error instead)."""
        self.comment_input.fill(text)
        self.comment_button.click()
        return self


class TrendingTag(BaseComponent):
    """One "trending_tag" (data-testid="trending-tag"). Locators resolve inside this instance only."""

    COMPONENT_NAME = "trending_tag"
    LOCATORS_FILE = LOCATORS_FILE

    @property
    def name(self) -> Locator:
        return self.loc("name")

    @property
    def count(self) -> Locator:
        return self.loc("count")


class FeedPage(BasePage):
    PAGE_NAME = "feed"
    LOCATORS_FILE = LOCATORS_FILE

    # --- Locators ------------------------------------------------------------------------------

    @property
    def brand_link(self) -> Locator:
        return self.loc("brand_link")

    @property
    def nav_feed_link(self) -> Locator:
        return self.loc("nav_feed_link")

    @property
    def nav_settings_link(self) -> Locator:
        return self.loc("nav_settings_link")

    @property
    def current_user_avatar(self) -> Locator:
        return self.loc("current_user_avatar")

    @property
    def current_user(self) -> Locator:
        return self.loc("current_user")

    @property
    def sign_out_button(self) -> Locator:
        return self.loc("sign_out_button")

    @property
    def profile_card(self) -> Locator:
        return self.loc("profile_card")

    @property
    def profile_avatar(self) -> Locator:
        return self.loc("profile_avatar")

    @property
    def profile_name_heading(self) -> Locator:
        return self.loc("profile_name_heading")

    @property
    def profile_bio(self) -> Locator:
        return self.loc("profile_bio")

    @property
    def profile_post_count(self) -> Locator:
        return self.loc("profile_post_count")

    @property
    def profile_like_count(self) -> Locator:
        return self.loc("profile_like_count")

    @property
    def composer_avatar(self) -> Locator:
        return self.loc("composer_avatar")

    @property
    def new_post_form(self) -> Locator:
        return self.loc("new_post_form")

    @property
    def post_input(self) -> Locator:
        return self.loc("post_input")

    @property
    def post_char_count(self) -> Locator:
        return self.loc("post_char_count")

    @property
    def post_button(self) -> Locator:
        return self.loc("post_button")

    @property
    def post_error(self) -> Locator:
        return self.loc("post_error")

    @property
    def post_list(self) -> Locator:
        return self.loc("post_list")

    @property
    def trending_card(self) -> Locator:
        return self.loc("trending_card")

    @property
    def trending_list(self) -> Locator:
        return self.loc("trending_list")

    # --- PostCard components (5 when scanned) --------------------------------------------------

    @property
    def post_cards(self) -> Locator:
        """The root of every post_card, e.g. for expect(...).to_have_count(n)."""
        return self.component_roots("post_card")

    def post_card_list(self) -> list[PostCard]:
        return self.components(PostCard)

    def post_card(self, has_text: str) -> PostCard:
        """The post_card containing has_text, e.g. part of its body."""
        return self.component(PostCard, has_text=has_text)

    def latest_post(self) -> PostCard:
        """The newest post (the feed is newest first)."""
        return PostCard(self.post_cards.first, self)

    # --- TrendingTag components (5 when scanned) -----------------------------------------------

    @property
    def trending_tags(self) -> Locator:
        return self.component_roots("trending_tag")

    def trending_tag_list(self) -> list[TrendingTag]:
        return self.components(TrendingTag)

    # --- Actions -------------------------------------------------------------------------------

    def open(self) -> Self:
        super().open()
        return self.wait_until_loaded()

    def wait_until_loaded(self) -> Self:
        """Posts render from localStorage after the page loads: wait for the cards too.

        Without this, list reads like post_bodies() can run against an empty list and return [].
        """
        super().wait_until_loaded()
        self.post_cards.first.wait_for()
        return self

    def create_post(self, text: str) -> Self:
        """Submit the new-post form (an empty text shows post_error instead of posting)."""
        self.post_input.fill(text)
        self.post_button.click()
        return self

    def post_bodies(self) -> list[str]:
        """The text of every post, newest first."""
        return [card.post_body.inner_text() for card in self.post_card_list()]

    def trending_tag_names(self) -> list[str]:
        return [tag.name.inner_text() for tag in self.trending_tag_list()]

    def sign_out(self) -> LoginPage:
        from sites.mocksocial.pages.login_page import LoginPage  # login_page imports this module

        self.sign_out_button.click()
        return LoginPage(self.page, self.site).wait_until_loaded()

    def go_to_settings(self) -> SettingsPage:
        from sites.mocksocial.pages.settings_page import SettingsPage

        self.nav_settings_link.click()
        return SettingsPage(self.page, self.site).wait_until_loaded()
