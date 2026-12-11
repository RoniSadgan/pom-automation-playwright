"""Behaviour tests for the MockSocial login page."""

import pytest
from playwright.sync_api import expect

from framework.config import SiteConfig
from sites.mocksocial.pages.login_page import LoginPage

pytestmark = pytest.mark.local


def test_demo_user_lands_on_feed(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    feed = login_page.sign_in(user.username, user.password)
    expect(feed.current_user).to_have_text("Demo User")


def test_use_demo_account_fills_the_form(login_page: LoginPage, site_config: SiteConfig) -> None:
    login_page.use_demo_account()
    expect(login_page.email_input).to_have_value(site_config.user().username)
    expect(login_page.password_input).to_have_value(site_config.user().password)
    feed = login_page.submit()
    expect(feed.current_user).to_have_text("Demo User")


def test_wrong_password_shows_error(login_page: LoginPage, site_config: SiteConfig) -> None:
    login_page.attempt_sign_in(site_config.user().username, "wrong-password")
    expect(login_page.login_error).to_have_text("Invalid email or password.")
    expect(login_page.page).to_have_url(login_page.url)


def test_sign_out_returns_to_login(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    login = login_page.sign_in(user.username, user.password).sign_out()
    expect(login.sign_in_button).to_be_visible()
