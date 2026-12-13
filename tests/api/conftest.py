"""Fixtures for the API and API+UI tests: both local apps on free ports, plus Playwright request contexts.

These tests live outside sites/<site>/, so the site conftests (and the root `site_config`) don't apply. Each
app is served here on its own free port, and `LocalApp.site` is the app's site config pointed at that port,
so the existing page objects work unchanged. Nothing here touches the *_BASE_URL environment variables,
so a full `pytest` run can serve the site tests' copies of the apps at the same time.
"""

from __future__ import annotations

import dataclasses
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest
from playwright.sync_api import APIRequestContext, Browser, BrowserContext, Page, Playwright

from framework.auth import create_storage_state
from framework.base_page import BasePage
from framework.config import SiteConfig, load_site
from sites.fintech import server as fintech_server
from sites.fintech.pages.dashboard_page import DashboardPage
from sites.fintech.pages.login_page import LoginPage as FintechLoginPage
from sites.mocksocial import server as mocksocial_server
from sites.mocksocial.pages.feed_page import FeedPage
from sites.mocksocial.pages.login_page import LoginPage as MockSocialLoginPage


@dataclass(frozen=True)
class AppSpec:
    """What the tests need to know about one local app."""

    site_name: str
    brand: str                     # shown in every <title> and in /health
    start: Callable[..., ThreadingHTTPServer]
    login_page: type[BasePage]
    home_page: type[BasePage]      # where a signed-in user lands
    home_page_name: str


APP_SPECS = {
    "mocksocial": AppSpec("mocksocial", "MockSocial", mocksocial_server.start,
                          MockSocialLoginPage, FeedPage, "feed"),
    "fintech": AppSpec("fintech", "PayFlow", fintech_server.start,
                       FintechLoginPage, DashboardPage, "dashboard"),
}
APP_NAMES = list(APP_SPECS)


@dataclass(frozen=True)
class LocalApp:
    spec: AppSpec
    site: SiteConfig  # the site's config with base_url pointed at this test server

    @property
    def base_url(self) -> str:
        return self.site.base_url

    @property
    def name(self) -> str:
        return self.spec.site_name


@pytest.fixture(scope="session")
def local_apps() -> Iterator[dict[str, LocalApp]]:
    """Serve every local app on a free port for the whole session."""
    servers, apps = [], {}
    for name, spec in APP_SPECS.items():
        httpd = spec.start(port=0)
        servers.append(httpd)
        base_url = f"http://127.0.0.1:{httpd.server_address[1]}"
        apps[name] = LocalApp(spec, dataclasses.replace(load_site(name), base_url=base_url))
    try:
        yield apps
    finally:
        for httpd in servers:
            httpd.shutdown()
            httpd.server_close()


@pytest.fixture(scope="session")
def api_contexts(playwright: Playwright, local_apps: dict[str, LocalApp]) -> Iterator[dict[str, APIRequestContext]]:
    """One Playwright APIRequestContext per app, with base_url set, so tests call api.get("/login")."""
    contexts = {name: playwright.request.new_context(base_url=app.base_url) for name, app in local_apps.items()}
    yield contexts
    for context in contexts.values():
        context.dispose()


@pytest.fixture(params=APP_NAMES)
def app(request: pytest.FixtureRequest, local_apps: dict[str, LocalApp]) -> LocalApp:
    """Runs the test once per local app."""
    return local_apps[request.param]


@pytest.fixture
def api(app: LocalApp, api_contexts: dict[str, APIRequestContext]) -> APIRequestContext:
    """The HTTP client for the app under test."""
    return api_contexts[app.name]


@pytest.fixture(scope="session")
def signed_in_state(
    browser: Browser, local_apps: dict[str, LocalApp], tmp_path_factory: pytest.TempPathFactory
) -> Callable[[LocalApp], Path]:
    """Log in through the UI once per app per session (via sites/<site>/auth.py) and reuse the storage state.

    Kept separate from the root conftest's storage_state_for: that cache is keyed by site name, and these
    apps run on different origins than the site tests' servers.
    """
    cache: dict[str, Path] = {}

    def get(app: LocalApp) -> Path:
        if app.name not in cache:
            path = tmp_path_factory.mktemp("api-auth") / f"{app.name}.json"
            cache[app.name] = create_storage_state(browser, app.site, path=path)
        return cache[app.name]

    return get


@pytest.fixture
def signed_in_page(
    app: LocalApp, new_context: Callable[..., BrowserContext], signed_in_state: Callable[[LocalApp], Path]
) -> Page:
    """A fresh browser context signed in to the app under test (each one starts from the seed data)."""
    return new_context(storage_state=signed_in_state(app)).new_page()
