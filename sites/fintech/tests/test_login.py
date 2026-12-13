"""Behaviour tests for PayFlow login, logout and route guards."""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.fintech.pages.dashboard_page import DashboardPage
from sites.fintech.pages.login_page import LoginPage

pytestmark = pytest.mark.local

PROTECTED_PAGES = ("dashboard", "activity", "wallet")


def test_demo_user_logs_in_to_the_dashboard(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    dashboard = login_page.log_in(user.username, user.password)
    expect(dashboard.page).to_have_url(dashboard.url)
    expect(dashboard.user_name).to_have_text("Alex Morgan")
    expect(dashboard.greeting).to_have_text("Good to see you, Alex")
    expect(dashboard.balance_amount).to_have_text("$2,450.00")


def test_fill_demo_account_fills_the_form(login_page: LoginPage, site_config: SiteConfig) -> None:
    login_page.fill_demo_account()
    expect(login_page.email_input).to_have_value(site_config.user().username)
    expect(login_page.password_input).to_have_value(site_config.user().password)
    dashboard = login_page.submit()
    expect(dashboard.nav_dashboard_link).to_have_attribute("aria-current", "page")


@pytest.mark.parametrize("blank", ["email", "password", "whitespace_email"])
def test_missing_credentials_show_an_error(login_page: LoginPage, site_config: SiteConfig, blank: str) -> None:
    user = site_config.user()
    email = {"email": "", "whitespace_email": "   "}.get(blank, user.username)
    password = "" if blank == "password" else user.password
    login_page.attempt_log_in(email, password)
    expect(login_page.login_error).to_have_text("Enter your email and password.")
    expect(login_page.page).to_have_url(login_page.url)


@pytest.mark.parametrize("wrong", ["password", "email"])
def test_invalid_credentials_are_rejected(login_page: LoginPage, site_config: SiteConfig, wrong: str) -> None:
    user = site_config.user()
    email = "nobody@payflow.test" if wrong == "email" else user.username
    password = "wrong-password" if wrong == "password" else user.password
    login_page.attempt_log_in(email, password)
    expect(login_page.login_error).to_have_text("Incorrect email or password. Please try again.")
    expect(login_page.page).to_have_url(login_page.url)


def test_log_out_ends_the_session(dashboard_page: DashboardPage, site_config: SiteConfig) -> None:
    login = dashboard_page.log_out()
    expect(login.login_button).to_be_visible()
    login.page.goto(site_config.url_for("dashboard"))  # the session is gone: the guard sends us back
    expect(login.page).to_have_url(login.url)


def test_signed_out_visitor_is_sent_to_login(login_page: LoginPage, site_config: SiteConfig) -> None:
    for name in PROTECTED_PAGES:
        login_page.page.goto(site_config.url_for(name))
        expect(login_page.page).to_have_url(login_page.url)
        expect(login_page.login_button).to_be_visible()


def test_signed_in_user_skips_the_login_page(logged_in_page: Page, site_config: SiteConfig) -> None:
    logged_in_page.goto(site_config.url_for("login"))
    dashboard = DashboardPage(logged_in_page, site_config).wait_until_loaded()
    expect(dashboard.balance_amount).to_be_visible()
