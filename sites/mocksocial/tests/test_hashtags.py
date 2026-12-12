"""Hashtags on posts and the Trending sidebar (top 5 tags by number of posts, then A-Z).

MockSocial has no feed filter: tags show as badges on each post and are counted in Trending.
"""

import pytest
from playwright.sync_api import expect

from sites.mocksocial.pages.feed_page import FeedPage

pytestmark = pytest.mark.local

# Every seed tag is used once, so the seed Trending list is the first five alphabetically.
SEED_TRENDING = ["#a11y", "#ci", "#design", "#flaky", "#hello"]


@pytest.mark.parametrize(("body", "tags"), [
    ("Release notes #Docs #docs #DOCS", ["#docs"]),  # lower-cased, then de-duplicated
    ("Ops log #café_ops #42 #v2_beta", ["#café_ops", "#42", "#v2_beta"]),  # letters, digits, underscores
    ("Punctuation ends a tag: #pairing! #tdd,", ["#pairing", "#tdd"]),
], ids=["case_and_duplicates", "unicode_digits_underscore", "punctuation"])
def test_tags_are_parsed_from_the_post(feed_page: FeedPage, body: str, tags: list[str]) -> None:
    post = feed_page.create_post(body).latest_post()
    expect(post.tags).to_have_text(tags)


def test_post_without_hashtags_has_no_tags(feed_page: FeedPage) -> None:
    post = feed_page.create_post("Just a plain update, no tags here. Not even a # on its own.").latest_post()
    expect(post.tags).to_have_count(0)


def test_seed_trending_is_ordered_by_count_then_name(feed_page: FeedPage) -> None:
    assert feed_page.trending_tag_names() == SEED_TRENDING
    for tag in feed_page.trending_tag_list():
        expect(tag.count).to_have_text("1 post")


def test_a_tag_enters_trending_once_it_leads(feed_page: FeedPage) -> None:
    feed_page.create_post("First zebra sighting #zebra")
    assert "#zebra" not in feed_page.trending_tag_names()  # one post: ties go A-Z, #zebra is last
    feed_page.create_post("Second zebra sighting #zebra")
    expect(feed_page.trending_tags.first).to_contain_text("#zebra")
    first = feed_page.trending_tag_list()[0]
    expect(first.count).to_have_text("2 posts")
    expect(feed_page.trending_tags).to_have_count(5)  # still capped at five


def test_likes_and_comment_tags_do_not_change_trending(feed_page: FeedPage) -> None:
    card = feed_page.post_card("Prefer roles and test ids")
    card.toggle_like()
    expect(feed_page.profile_like_count).to_have_text("1")
    card.add_comment("Agreed #zebra #zebra #zebra")  # tags in comments are not counted
    expect(card.comments).to_have_count(3)
    assert feed_page.trending_tag_names() == SEED_TRENDING
