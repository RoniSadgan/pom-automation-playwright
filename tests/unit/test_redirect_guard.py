"""ensure_on_page: scanning a protected page must fail loudly, not silently scan the login page."""

import pytest
from playwright.sync_api import Page, Route

from scanner import RedirectedError, ensure_on_page

PAGES = {
    "/account": "<script>location.replace('/login?next=account')</script>",  # client-side bounce, like a SPA
    "/login": "<h1>Log in</h1>",
    "/open": "<h1>Public</h1>",
}


@pytest.fixture
def fake_site(page: Page) -> Page:
    def serve(route: Route) -> None:
        path = "/" + route.request.url.split("/", 3)[-1].split("?")[0]
        route.fulfill(status=200, content_type="text/html", body=PAGES.get(path, "not found"))

    page.route("https://shop.test/**", serve)
    return page


def test_redirect_to_login_raises(fake_site: Page):
    fake_site.goto("https://shop.test/account")
    fake_site.wait_for_url("**/login*")
    with pytest.raises(RedirectedError, match="ended up on https://shop.test/login"):
        ensure_on_page(fake_site, "https://shop.test/account")


def test_same_page_passes_ignoring_query_and_trailing_slash(fake_site: Page):
    fake_site.goto("https://shop.test/open/?tab=1#top")
    ensure_on_page(fake_site, "https://shop.test/open")
