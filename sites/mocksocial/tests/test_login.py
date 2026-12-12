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


@pytest.mark.parametrize(("email", "password"), [
    ("", "Demo123!"),
    ("demo@mocksocial.test", ""),
    ("   ", "Demo123!"),  # the email is trimmed, so whitespace counts as empty
], ids=["empty_email", "empty_password", "whitespace_email"])
def test_missing_credentials_are_required(login_page: LoginPage, email: str, password: str) -> None:
    login_page.attempt_sign_in(email, password)
    expect(login_page.login_error).to_have_text("Email and password are required.")
    expect(login_page.page).to_have_url(login_page.url)


def test_unknown_user_is_rejected(login_page: LoginPage, site_config: SiteConfig) -> None:
    login_page.attempt_sign_in("nobody@mocksocial.test", site_config.user().password)
    expect(login_page.login_error).to_have_text("Invalid email or password.")


def test_email_is_trimmed_before_sign_in(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    feed = login_page.sign_in(f"  {user.username}  ", user.password)
    expect(feed.current_user).to_have_text("Demo User")


def test_password_is_not_trimmed(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    login_page.attempt_sign_in(user.username, f" {user.password} ")
    expect(login_page.login_error).to_have_text("Invalid email or password.")


def test_signed_out_visitor_is_sent_to_login(login_page: LoginPage, site_config: SiteConfig) -> None:
    login_page.page.goto(site_config.url_for("feed"))
    expect(login_page.page).to_have_url(login_page.url)
    expect(login_page.sign_in_button).to_be_visible()


def test_signed_in_user_skips_the_login_page(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    feed = login_page.sign_in(user.username, user.password)
    feed.page.goto(login_page.url)
    feed.wait_until_loaded()
    expect(feed.page).to_have_url(feed.url)
