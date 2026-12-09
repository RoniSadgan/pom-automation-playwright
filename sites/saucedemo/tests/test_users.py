"""The same checks run for every SauceDemo user that can log in.

Some users have deliberate bugs. Those combinations are marked xfail(strict=True):
- the suite stays green while the known bugs are there, and
- if a "known bug" stops happening, the test XPASSes, strict mode turns that into a failure, and we notice.

Every xfail below was confirmed by running against the live site, not taken from documentation.
Run just this matrix with:  pytest -m users -rxX
"""

import time

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.saucedemo.pages.inventory_page import InventoryPage
from sites.saucedemo.pages.login_page import LoginPage

LOGGED_IN_USERS = ["standard", "problem", "performance_glitch", "error", "visual"]

# The catalogue as standard_user sees it: the reference every other user is compared to.
EXPECTED_CATALOGUE = {
    "Sauce Labs Backpack": 29.99,
    "Sauce Labs Bike Light": 9.99,
    "Sauce Labs Bolt T-Shirt": 15.99,
    "Sauce Labs Fleece Jacket": 49.99,
    "Sauce Labs Onesie": 7.99,
    "Test.allTheThings() T-Shirt (Red)": 15.99,
}
LOGIN_TIME_BUDGET_S = 3.0

pytestmark = [pytest.mark.live, pytest.mark.users]


def users(known_bugs: dict[str, str]) -> list:
    """Parametrize over LOGGED_IN_USERS; users in known_bugs get a strict xfail with that reason."""
    return [
        pytest.param(user, marks=pytest.mark.xfail(strict=True, reason=known_bugs[user]))
        if user in known_bugs
        else user
        for user in LOGGED_IN_USERS
    ]


@pytest.fixture
def inventory_as(login_as, site_config: SiteConfig):
    """inventory_as("problem") -> InventoryPage, logged in as that user via a saved session."""
    return lambda user: InventoryPage(login_as(user), site_config).open()


@pytest.mark.parametrize("user", users({}))
def test_user_can_log_in(page: Page, site_config: SiteConfig, user: str) -> None:
    creds = site_config.user(user)
    inventory = LoginPage(page, site_config).open().login(creds.username, creds.password)
    expect(inventory.title).to_have_text("Products")


@pytest.mark.parametrize(
    "user", users({"performance_glitch": "login takes ~5-6s (standard user: <1s)"})
)
def test_login_is_fast(page: Page, site_config: SiteConfig, user: str) -> None:
    creds = site_config.user(user)
    login = LoginPage(page, site_config).open()
    start = time.perf_counter()
    login.login(creds.username, creds.password)  # returns once the product list has rendered
    elapsed = time.perf_counter() - start
    assert elapsed < LOGIN_TIME_BUDGET_S, f"login took {elapsed:.1f}s (budget {LOGIN_TIME_BUDGET_S}s)"


@pytest.mark.parametrize("user", users({"visual": "prices are randomised on every page load"}))
def test_catalogue_matches_standard_user(inventory_as, user: str) -> None:
    inventory = inventory_as(user)
    catalogue = dict(zip(inventory.product_names(), inventory.product_prices(), strict=True))
    assert catalogue == EXPECTED_CATALOGUE


@pytest.mark.parametrize(
    "user",
    users({
        "problem": "every product shows the same 404 placeholder image",
        "visual": "the Backpack shows the 404 placeholder image",
    }),
)
def test_each_product_has_its_own_image(inventory_as, user: str) -> None:
    images = inventory_as(user).image_sources()
    assert len(set(images.values())) == len(images), f"duplicate images: {images}"
    assert not any("404" in src for src in images.values()), f"placeholder images: {images}"


@pytest.mark.parametrize(
    "user",
    users({
        "problem": "add-to-cart silently fails for some products and remove does nothing",
        "error": "add-to-cart throws 'Failed to add item to the cart' for some products; remove fails",
    }),
)
def test_add_and_remove_every_product(inventory_as, user: str) -> None:
    inventory = inventory_as(user)
    for count, name in enumerate(EXPECTED_CATALOGUE, start=1):
        inventory.add_to_cart(name)
        expect(inventory.cart_badge).to_have_text(str(count), timeout=2000)
    for name in EXPECTED_CATALOGUE:
        inventory.remove_from_cart(name)
    expect(inventory.cart_badge).to_be_hidden(timeout=2000)


@pytest.mark.parametrize(
    "user",
    users({
        "problem": "sorting does nothing",
        "error": "sorting shows a 'Sorting is broken!' alert and does nothing",
        "visual": "prices are random, so the sorted order is wrong",
    }),
)
def test_sort_by_price_low_to_high(inventory_as, user: str) -> None:
    inventory = inventory_as(user).sort_by("Price (low to high)")
    prices = inventory.product_prices()
    assert prices == sorted(prices)
    assert prices == sorted(EXPECTED_CATALOGUE.values())


@pytest.mark.parametrize(
    "user",
    users({
        "problem": "sorting does nothing",
        "error": "sorting shows a 'Sorting is broken!' alert and does nothing",
    }),
)
def test_sort_by_name_z_to_a(inventory_as, user: str) -> None:
    inventory = inventory_as(user).sort_by("Name (Z to A)")
    assert inventory.product_names() == sorted(EXPECTED_CATALOGUE, reverse=True)
