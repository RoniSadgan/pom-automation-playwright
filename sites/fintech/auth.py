"""Login hook used by framework.auth (pom-auth, pom-scan and the logged_in_page fixture)."""

from playwright.sync_api import Page

from framework.config import Credentials, SiteConfig
from sites.fintech.pages.login_page import LoginPage


def log_in(page: Page, site: SiteConfig, user: Credentials) -> None:
    # Waits for the dashboard URL rather than DashboardPage, so it also works before that page object exists.
    LoginPage(page, site).open().attempt_log_in(user.username, user.password)
    page.wait_for_url(site.url_for("dashboard"))
