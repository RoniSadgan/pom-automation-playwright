"""Login hook used by framework.auth (pom-auth, pom-scan and the logged_in_page fixture)."""

from playwright.sync_api import Page

from framework.config import Credentials, SiteConfig
from sites.mocksocial.pages.login_page import LoginPage


def log_in(page: Page, site: SiteConfig, user: Credentials) -> None:
    LoginPage(page, site).open().sign_in(user.username, user.password)
