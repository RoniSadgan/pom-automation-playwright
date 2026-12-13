"""HTTP checks against the public sites this framework also tests. Marked `live`: `-m "not live"` skips them.

the-internet.herokuapp.com/status_codes/<code> answers with exactly that status, which makes it a stable
public target for status-code assertions.
"""

from __future__ import annotations

from collections.abc import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

pytestmark = [pytest.mark.api, pytest.mark.live]

THE_INTERNET = "https://the-internet.herokuapp.com"
SAUCEDEMO = "https://www.saucedemo.com"


@pytest.fixture(scope="module")
def http(playwright: Playwright) -> Iterator[APIRequestContext]:
    context = playwright.request.new_context(timeout=30_000)
    yield context
    context.dispose()


@pytest.mark.parametrize("status", [200, 404, 500])
def test_the_internet_status_code_endpoints(http: APIRequestContext, status: int) -> None:
    response = http.get(f"{THE_INTERNET}/status_codes/{status}", max_retries=2)
    assert response.status == status
    assert response.headers["content-type"].startswith("text/html")
    assert f"This page returned a {status} status code" in response.text()


def test_saucedemo_serves_its_app_shell(http: APIRequestContext) -> None:
    response = http.get(SAUCEDEMO, max_retries=2)
    assert response.ok
    assert response.headers["content-type"].startswith("text/html")
    assert "<title>Swag Labs</title>" in response.text()
