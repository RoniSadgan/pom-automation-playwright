"""MockSocial-specific fixtures: serve the local app for the whole test session."""

from collections.abc import Iterator
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import urlopen

import pytest
from playwright.sync_api import Page

from framework.config import SiteConfig, load_site
from sites.mocksocial import server
from sites.mocksocial.pages.feed_page import FeedPage
from sites.mocksocial.pages.login_page import LoginPage
from sites.mocksocial.pages.settings_page import SettingsPage


@pytest.fixture(scope="session", autouse=True)
def mocksocial_server() -> Iterator[None]:
    """Start the app unless something (e.g. `python -m sites.mocksocial.server`) already serves base_url."""
    base_url = load_site("mocksocial").base_url
    try:
        urlopen(base_url, timeout=1).close()
        yield
        return
    except (URLError, OSError):
        pass
    url = urlsplit(base_url)
    httpd = server.start(port=url.port or 80, host=url.hostname or "127.0.0.1")
    yield
    httpd.shutdown()


@pytest.fixture
def login_page(page: Page, site_config: SiteConfig) -> LoginPage:
    return LoginPage(page, site_config).open()


@pytest.fixture
def feed_page(logged_in_page: Page, site_config: SiteConfig) -> FeedPage:
    return FeedPage(logged_in_page, site_config).open()


@pytest.fixture
def settings_page(logged_in_page: Page, site_config: SiteConfig) -> SettingsPage:
    return SettingsPage(logged_in_page, site_config).open()
