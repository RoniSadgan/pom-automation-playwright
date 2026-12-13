"""API + UI: what the server returns, checked side by side with what the browser shows.

Both apps are static servers whose state lives in the browser's localStorage. These tests pin that design
down from both sides: the auth guard is enforced by the client (the server serves every page to anyone),
a signed-in page load makes only successful same-origin requests, and UI changes persist in the browser
while the server's responses stay byte-for-byte the same.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path
from urllib.parse import urlsplit

import pytest
from playwright.sync_api import APIRequestContext, BrowserContext, Page, Response, expect

from sites.fintech.pages.dashboard_page import DashboardPage
from sites.mocksocial.pages.feed_page import FeedPage
from tests.api.conftest import LocalApp

pytestmark = [pytest.mark.api, pytest.mark.local]


def test_auth_guard_is_client_side(app: LocalApp, api: APIRequestContext, page: Page) -> None:
    protected = sorted(app.site.protected_pages)
    assert protected, "expected at least one auth: true page"
    for page_name in protected:
        # Over HTTP, a protected page is a plain 200 for anyone: there is no server-side session.
        response = api.get(app.site.pages[page_name])
        assert response.status == 200, page_name
        assert f'data-page="{page_name}"' in response.text(), page_name
        # In a signed-out browser, the app's script sends the user to the login page instead.
        page.goto(app.site.url_for(page_name))
        expect(page).to_have_url(re.compile(r"/login$"))
        expect(app.spec.login_page(page, app.site).login_form).to_be_visible()


def test_signed_in_page_load_makes_only_successful_same_origin_requests(app: LocalApp, signed_in_page: Page) -> None:
    responses: list[Response] = []
    failed: list[str] = []
    errors: list[str] = []
    signed_in_page.on("response", lambda response: responses.append(response))
    signed_in_page.on("requestfailed", lambda request: failed.append(request.url))
    signed_in_page.on("pageerror", lambda error: errors.append(str(error)))
    signed_in_page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)

    home = app.spec.home_page(signed_in_page, app.site).open()
    expect(home.page).to_have_url(re.compile(rf"/{app.spec.home_page_name}$"))
    signed_in_page.wait_for_load_state("networkidle")

    assert not failed, f"failed requests: {failed}"
    assert not errors, f"console/page errors: {errors}"
    origin = urlsplit(app.base_url).netloc
    for response in responses:
        assert urlsplit(response.url).netloc == origin, f"unexpected third-party request: {response.url}"
        assert response.status < 400, f"{response.status} {response.url}"
        assert response.headers.get("cache-control") == "no-store", response.url
    loaded = {urlsplit(r.url).path for r in responses}
    assert {f"/{app.spec.home_page_name}", "/app.js", "/style.css"} <= loaded


@pytest.mark.parametrize("app", ["fintech"], indirect=True)
def test_transfer_updates_the_ui_while_the_server_stays_stateless(
    app: LocalApp,
    api: APIRequestContext,
    signed_in_page: Page,
    new_context: Callable[..., BrowserContext],
    signed_in_state: Callable[[LocalApp], Path],
) -> None:
    dashboard_path = app.site.pages["dashboard"]
    served_before = api.get(dashboard_path).body()

    dashboard = DashboardPage(signed_in_page, app.site).open()
    expect(dashboard.balance_amount).to_have_text("$2,450.00")
    dashboard.pick_contact("Maya Chen").send_money(None, "25.00", note="API+UI check")
    expect(dashboard.send_success).to_have_text("You sent $25.00 to Maya Chen.")
    expect(dashboard.balance_amount).to_have_text("$2,425.00")

    # The server saw no write: the page it serves is unchanged, with the balance left for the script to fill.
    served_after = api.get(dashboard_path)
    assert served_after.status == 200
    assert served_after.body() == served_before
    assert '<p class="balance" data-testid="balance-amount"></p>' in served_after.text()

    # The new balance lives in this browser: it survives a reload, but another browser starts from the seed.
    signed_in_page.reload()
    expect(dashboard.wait_until_loaded().balance_amount).to_have_text("$2,425.00")
    other = DashboardPage(new_context(storage_state=signed_in_state(app)).new_page(), app.site).open()
    expect(other.balance_amount).to_have_text("$2,450.00")


@pytest.mark.parametrize("app", ["mocksocial"], indirect=True)
def test_new_post_updates_the_ui_while_the_server_stays_stateless(
    app: LocalApp,
    api: APIRequestContext,
    signed_in_page: Page,
    new_context: Callable[..., BrowserContext],
    signed_in_state: Callable[[LocalApp], Path],
) -> None:
    text = "Posted by the API+UI test #qa"
    feed_path = app.site.pages["feed"]
    served_before = api.get(feed_path).body()

    feed = FeedPage(signed_in_page, app.site).open()
    feed.create_post(text)
    expect(feed.latest_post().post_body).to_have_text(text)

    served_after = api.get(feed_path)
    assert served_after.status == 200
    assert served_after.body() == served_before
    assert text not in served_after.text()

    signed_in_page.reload()
    expect(feed.wait_until_loaded().latest_post().post_body).to_have_text(text)
    other = FeedPage(new_context(storage_state=signed_in_state(app)).new_page(), app.site).open()
    assert text not in other.post_bodies()
