"""PayFlow-specific fixtures: serve the local app on a free port for the whole test session.

`logged_in_page` comes from the root conftest: it logs in once per session through sites/fintech/auth.py and
gives every test a fresh browser context with that session, so each test starts from the seed wallet.
"""

import os
from collections.abc import Iterator
from urllib.error import URLError
from urllib.request import urlopen

import pytest
from playwright.sync_api import Page

from framework.config import SiteConfig
from sites.fintech import server
from sites.fintech.pages.activity_page import ActivityPage
from sites.fintech.pages.dashboard_page import DashboardPage
from sites.fintech.pages.login_page import LoginPage
from sites.fintech.pages.wallet_page import WalletPage

BASE_URL_ENV = "FINTECH_BASE_URL"  # read by framework.config.load_site


@pytest.fixture(scope="session", autouse=True)
def fintech_server() -> Iterator[str]:
    """Serve the app on a free port and point the site config at it (via FINTECH_BASE_URL).

    A free port means a `python -m sites.fintech.server` left running on 8766 (or anything else there)
    never clashes with the tests. Set FINTECH_BASE_URL yourself to test an app that is already running.
    """
    preset = os.environ.get(BASE_URL_ENV)
    if preset:
        try:
            urlopen(preset, timeout=1).close()
            yield preset
            return
        except (URLError, OSError):
            pytest.exit(f"{BASE_URL_ENV}={preset} is set but nothing answers there", returncode=1)
    httpd = server.start(port=0)
    base_url = f"http://127.0.0.1:{httpd.server_address[1]}"
    os.environ[BASE_URL_ENV] = base_url
    try:
        yield base_url
    finally:
        os.environ.pop(BASE_URL_ENV, None)
        httpd.shutdown()


@pytest.fixture
def clean_page(page: Page) -> Page:
    """A signed-out page with empty localStorage (pytest-playwright gives each test a fresh context)."""
    return page


@pytest.fixture
def login_page(clean_page: Page, site_config: SiteConfig) -> LoginPage:
    return LoginPage(clean_page, site_config).open()


@pytest.fixture
def dashboard_page(logged_in_page: Page, site_config: SiteConfig) -> DashboardPage:
    return DashboardPage(logged_in_page, site_config).open()


@pytest.fixture
def activity_page(logged_in_page: Page, site_config: SiteConfig) -> ActivityPage:
    return ActivityPage(logged_in_page, site_config).open()


@pytest.fixture
def wallet_page(logged_in_page: Page, site_config: SiteConfig) -> WalletPage:
    return WalletPage(logged_in_page, site_config).open()
