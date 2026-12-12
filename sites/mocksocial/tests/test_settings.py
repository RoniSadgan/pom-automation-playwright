"""Behaviour tests for MockSocial settings, which persist in localStorage."""

import pytest
from playwright.sync_api import Page, expect

from sites.mocksocial.pages.settings_page import SettingsPage

pytestmark = pytest.mark.local

LIGHT_BG = "rgb(246, 244, 255)"  # --bg in style.css
DARK_BG = "rgb(18, 15, 31)"


def theme(page: Page) -> str:
    """The theme the page is drawn with (<html data-theme>) and its background colour."""
    return page.evaluate("document.documentElement.dataset.theme")


def background(page: Page) -> str:
    return page.evaluate("getComputedStyle(document.documentElement).backgroundColor")


def test_settings_persist_after_reload(settings_page: SettingsPage) -> None:
    settings_page.update_settings(display_name="QA Tester", bio="I break things.", theme="dark",
                                  email_notifications=False)
    expect(settings_page.settings_status).to_have_text("Settings saved.")
    settings_page.open()
    expect(settings_page.display_name_input).to_have_value("QA Tester")
    expect(settings_page.bio_input).to_have_value("I break things.")
    expect(settings_page.theme_select).to_have_value("dark")
    expect(settings_page.email_notifications_checkbox).not_to_be_checked()


def test_preview_follows_the_display_name(settings_page: SettingsPage) -> None:
    settings_page.display_name_input.fill("Quinn Assert")
    expect(settings_page.settings_preview_name).to_have_text("Quinn Assert")
    expect(settings_page.settings_avatar).to_have_text("QA")
    settings_page.update_settings()
    expect(settings_page.current_user_avatar).to_have_text("QA")


def test_display_name_is_used_for_new_posts(settings_page: SettingsPage) -> None:
    settings_page.update_settings(display_name="Renamed User")
    feed = settings_page.go_to_feed()
    expect(feed.current_user).to_have_text("Renamed User")
    feed.create_post("Posted under my new name")
    expect(feed.post_card_list()[0].post_author).to_have_text("Renamed User")


def test_dark_theme_applies_on_save_and_on_other_pages(settings_page: SettingsPage) -> None:
    assert (theme(settings_page.page), background(settings_page.page)) == ("light", LIGHT_BG)
    settings_page.update_settings(theme="dark")
    expect(settings_page.settings_status).to_have_text("Settings saved.")
    assert (theme(settings_page.page), background(settings_page.page)) == ("dark", DARK_BG)
    feed = settings_page.go_to_feed()
    assert (theme(feed.page), background(feed.page)) == ("dark", DARK_BG)


def test_switching_back_to_light_persists(settings_page: SettingsPage) -> None:
    settings_page.update_settings(theme="dark")
    settings_page.update_settings(theme="light")
    settings_page.open()
    expect(settings_page.theme_select).to_have_value("light")
    assert (theme(settings_page.page), background(settings_page.page)) == ("light", LIGHT_BG)


def test_unsaved_changes_are_discarded_on_reload(settings_page: SettingsPage) -> None:
    settings_page.theme_select.select_option("dark")
    settings_page.display_name_input.fill("Never Saved")
    assert theme(settings_page.page) == "light"  # nothing applies until Save
    settings_page.open()
    expect(settings_page.theme_select).to_have_value("light")
    expect(settings_page.display_name_input).to_have_value("Demo User")


def test_blank_display_name_falls_back_to_the_default(settings_page: SettingsPage) -> None:
    settings_page.update_settings(display_name="Temporary Name")
    settings_page.display_name_input.fill("   ")
    expect(settings_page.settings_preview_name).to_have_text("Demo User")
    settings_page.update_settings()
    expect(settings_page.current_user).to_have_text("Demo User")
    settings_page.open()
    expect(settings_page.display_name_input).to_have_value("Demo User")


def test_bio_shows_on_the_feed_profile_card(settings_page: SettingsPage) -> None:
    settings_page.update_settings(bio="  Locator whisperer.  ")
    feed = settings_page.go_to_feed()
    expect(feed.profile_bio).to_have_text("Locator whisperer.")  # trimmed on save
    feed.go_to_settings().update_settings(bio="")
    expect(settings_page.go_to_feed().profile_bio).to_have_text("No bio yet.")  # empty state
