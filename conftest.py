"""Root pytest fixtures. Browser, context and `page` come from pytest-playwright."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest
from playwright.sync_api import Browser, BrowserContext, Page

from framework.auth import create_storage_state
from framework.config import SITES_DIR, SiteConfig, load_site


def _site_from_path(path: Path) -> str | None:
    """sites/<site>/tests/test_x.py -> "<site>"."""
    try:
        return path.resolve().relative_to(SITES_DIR).parts[0]
    except ValueError:
        return None


@pytest.fixture
def site_config(request: pytest.FixtureRequest) -> SiteConfig:
    """Config for the site whose folder the test lives in."""
    name = _site_from_path(request.path)
    if name is None:
        raise pytest.UsageError(
            f"site_config is only available to tests under {SITES_DIR}/<site>/ (got {request.path})"
        )
    return load_site(name)


@pytest.fixture(scope="session")
def storage_state_for(browser: Browser, tmp_path_factory: pytest.TempPathFactory) -> Callable[..., Path]:
    """Log in through the UI once per (site, user) per test session, then reuse the saved session."""
    cache: dict[tuple[str, str], Path] = {}

    def get(site: SiteConfig, user: str | None = None) -> Path:
        key = (site.name, user or site.default_user or "")
        if key not in cache:
            path = tmp_path_factory.mktemp("auth") / f"{key[0]}-{key[1]}.json"
            cache[key] = create_storage_state(browser, site, user, path=path)
        return cache[key]

    return get


@pytest.fixture
def login_as(
    new_context: Callable[..., BrowserContext],
    site_config: SiteConfig,
    storage_state_for: Callable[..., Path],
) -> Callable[..., Page]:
    """login_as("problem") -> a page that is already logged in as that user.

    Uses pytest-playwright's `new_context`, so screenshots and traces on failure still work.
    """

    def open_as(user: str | None = None) -> Page:
        context = new_context(storage_state=storage_state_for(site_config, user))
        return context.new_page()

    return open_as


@pytest.fixture
def logged_in_page(login_as: Callable[..., Page]) -> Page:
    """A page logged in as the site's default user. Navigate with a page object's open()."""
    return login_as()
