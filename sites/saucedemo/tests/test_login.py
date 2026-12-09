"""Login behaviour tests (hand-written)."""

import pytest
from playwright.sync_api import expect

from framework.config import SiteConfig
from sites.saucedemo.pages.login_page import LoginPage

pytestmark = pytest.mark.live


def test_standard_user_can_log_in(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    inventory = login_page.login(user.username, user.password)
    expect(inventory.title).to_have_text("Products")


def test_locked_out_user_sees_error(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user("locked_out")
    login_page.attempt_login(user.username, user.password)
    expect(login_page.error_message).to_contain_text("this user has been locked out")


@pytest.mark.parametrize(
    ("username", "password", "error"),
    [
        ("", "", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("standard_user", "wrong-password", "Username and password do not match"),
    ],
    ids=["no-username", "no-password", "wrong-password"],
)
def test_invalid_login_shows_error(login_page: LoginPage, username: str, password: str, error: str) -> None:
    login_page.attempt_login(username, password)
    expect(login_page.error_message).to_contain_text(error)
