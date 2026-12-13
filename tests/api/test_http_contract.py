"""HTTP contract of the local app servers (sites/<site>/server.py): routes, health, headers and error handling.

Uses Playwright's APIRequestContext (no browser), except for the path-traversal check, which needs the raw
request line that an HTTP client would normalise away.
"""

from __future__ import annotations

import http.client
import re

import pytest
from playwright.sync_api import APIRequestContext

from framework.config import load_site
from tests.api.conftest import APP_NAMES, LocalApp

pytestmark = [pytest.mark.api, pytest.mark.local]

# Every page of every local app, from config/sites/<site>.yaml: a new page gets a route test automatically.
APP_PAGES = [(name, page) for name in APP_NAMES for page in load_site(name).pages]


def data_page(html: str) -> str | None:
    """The page name the app's script dispatches on: <body data-page="...">."""
    match = re.search(r'<body[^>]*\bdata-page="([^"]+)"', html)
    return match.group(1) if match else None


def test_health_reports_ok_and_every_configured_route(app: LocalApp, api: APIRequestContext) -> None:
    response = api.get("/health")
    assert response.status == 200
    assert response.headers["content-type"] == "application/json"
    assert response.headers["cache-control"] == "no-store"
    body = response.json()
    assert body["status"] == "ok"
    assert body["app"] == app.spec.brand
    assert set(app.site.pages.values()) <= set(body["routes"]), "a configured page has no server route"


@pytest.mark.parametrize(("site_name", "page_name"), APP_PAGES, ids=[f"{s}-{p}" for s, p in APP_PAGES])
def test_page_route_serves_its_html(
    site_name: str, page_name: str, local_apps: dict[str, LocalApp], api_contexts: dict[str, APIRequestContext]
) -> None:
    app = local_apps[site_name]
    response = api_contexts[site_name].get(app.site.pages[page_name])
    assert response.status == 200
    assert response.headers["content-type"].startswith("text/html")
    assert response.headers["cache-control"] == "no-store"
    html = response.text()
    assert data_page(html) == page_name
    assert re.search(rf"<title>[^<]*· {app.spec.brand}</title>", html)
    assert '<script src="/app.js"></script>' in html


def test_root_trailing_slash_and_query_string_resolve_to_login(api: APIRequestContext) -> None:
    for path in ("/", "/login/", "/login?next=/home", "/?utm_source=test"):
        response = api.get(path)
        assert response.status == 200, path
        assert data_page(response.text()) == "login", path


def test_static_assets_have_correct_content_types(api: APIRequestContext) -> None:
    expected = {"/app.js": "javascript", "/style.css": "text/css", "/favicon.svg": "image/svg+xml"}
    for path, content_type in expected.items():
        response = api.get(path)
        assert response.status == 200, path
        assert content_type in response.headers["content-type"], path
        assert response.headers["cache-control"] == "no-store", path
        assert int(response.headers["content-length"]) == len(response.body()) > 0, path


def test_unknown_paths_return_404_and_files_outside_the_app_stay_private(app: LocalApp, api: APIRequestContext) -> None:
    for path in ("/does-not-exist", "/feed.htm", "/api/users/1", "/login.html/extra"):
        assert api.get(path).status == 404, path
    # Raw request lines, sent as-is: the server must not resolve them to sites/<site>/server.py.
    host, port = app.base_url.removeprefix("http://").split(":")
    for raw_path in ("/../server.py", "/%2e%2e/server.py", "/..%2fserver.py"):
        connection = http.client.HTTPConnection(host, int(port), timeout=5)
        try:
            connection.request("GET", raw_path)
            response = connection.getresponse()
            body = response.read().decode(errors="replace")
        finally:
            connection.close()
        assert response.status == 404, raw_path
        assert "ThreadingHTTPServer" not in body, raw_path


def test_head_matches_get_and_write_methods_are_rejected(app: LocalApp, api: APIRequestContext) -> None:
    for path in ("/", *app.site.pages.values(), "/health"):
        get, head = api.get(path), api.head(path)
        assert head.status == get.status == 200, path
        assert head.body() == b"", path
        assert head.headers["content-length"] == get.headers["content-length"], path
    for method in ("POST", "PUT", "DELETE", "PATCH"):
        response = api.fetch("/login", method=method, data="email=x")
        assert response.status == 501, method  # static server: no write endpoints at all

