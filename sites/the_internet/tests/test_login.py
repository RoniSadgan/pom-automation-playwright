"""Login and logout behaviour tests (hand-written)."""

import pytest
from playwright.sync_api import expect

from framework.config import SiteConfig
from sites.the_internet.pages.login_page import LoginPage

pytestmark = pytest.mark.live


def test_valid_login_reaches_secure_area(login_page: LoginPage, site_config: SiteConfig) -> None:
    creds = site_config.credentials
    secure = login_page.login(creds["username"], creds["password"])
    expect(secure.heading).to_be_visible()
    expect(secure.flash_message).to_contain_text("You logged into a secure area!")


def test_logout_returns_to_login(login_page: LoginPage, site_config: SiteConfig) -> None:
    creds = site_config.credentials
    login_again = login_page.login(creds["username"], creds["password"]).logout()
    expect(login_again.flash_message).to_contain_text("You logged out of the secure area!")


@pytest.mark.parametrize(
    ("username", "password", "error"),
    [
        ("nobody", "SuperSecretPassword!", "Your username is invalid!"),
        ("tomsmith", "wrong-password", "Your password is invalid!"),
    ],
    ids=["bad-username", "bad-password"],
)
def test_invalid_login_shows_error(login_page: LoginPage, username: str, password: str, error: str) -> None:
    login_page.attempt_login(username, password)
    expect(login_page.flash_message).to_contain_text(error)
