"""Behaviour tests for MockSocial settings, which persist in localStorage."""

import pytest
from playwright.sync_api import expect

from sites.mocksocial.pages.settings_page import SettingsPage

pytestmark = pytest.mark.local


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
