"""Root pytest fixtures. Browser, context and `page` come from pytest-playwright."""

from __future__ import annotations

from pathlib import Path

import pytest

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
