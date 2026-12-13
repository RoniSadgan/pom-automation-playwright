"""Keyboard-only use of PayFlow's forms, and layout checks on phone and desktop viewports."""

import pytest
from playwright.sync_api import Page, expect

from framework.config import SiteConfig
from sites.fintech.pages.activity_page import ActivityPage
from sites.fintech.pages.dashboard_page import DashboardPage
from sites.fintech.pages.login_page import LoginPage

pytestmark = pytest.mark.local

VIEWPORTS = {"phone_320": (320, 568), "phone_390": (390, 844), "desktop_1280": (1280, 800)}

# Visible elements whose box ends past the right edge of the viewport (clipped content is still overflow).
OVERFLOWING = """() => [...document.querySelectorAll('body *')].filter((el) => {
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && r.right > document.documentElement.clientWidth + 1;
}).map((el) => el.dataset.testid || el.className || el.tagName)"""


def expect_no_horizontal_overflow(page: Page) -> None:
    sizes = page.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
    assert sizes[0] <= sizes[1], f"{page.url} scrolls sideways: {sizes[0]}px wide in a {sizes[1]}px viewport"
    assert page.evaluate(OVERFLOWING) == [], f"{page.url} has elements past the right edge"


def test_log_in_with_the_keyboard(login_page: LoginPage, site_config: SiteConfig) -> None:
    user = site_config.user()
    keyboard = login_page.page.keyboard
    login_page.email_input.focus()
    keyboard.type(user.username)
    keyboard.press("Tab")
    expect(login_page.password_input).to_be_focused()
    keyboard.type(user.password)
    keyboard.press("Tab")
    expect(login_page.login_button).to_be_focused()
    keyboard.press("Enter")
    dashboard = DashboardPage(login_page.page, login_page.site).wait_until_loaded()
    expect(dashboard.balance_amount).to_have_text("$2,450.00")


def test_fill_demo_account_then_enter(login_page: LoginPage) -> None:
    login_page.fill_demo_account()
    expect(login_page.login_button).to_be_focused()  # so Enter logs straight in
    login_page.page.keyboard.press("Enter")
    DashboardPage(login_page.page, login_page.site).wait_until_loaded()


def test_send_money_with_the_keyboard(dashboard_page: DashboardPage) -> None:
    keyboard = dashboard_page.page.keyboard
    dashboard_page.recipient_input.focus()
    keyboard.type("Sofia Rossi")
    keyboard.press("Tab")
    expect(dashboard_page.amount_input).to_be_focused()
    keyboard.type("42.10")
    keyboard.press("Tab")
    expect(dashboard_page.note_input).to_be_focused()
    keyboard.type("Books")
    keyboard.press("Tab")
    expect(dashboard_page.send_button).to_be_focused()
    keyboard.press("Enter")
    expect(dashboard_page.send_success).to_have_text("You sent $42.10 to Sofia Rossi.")
    expect(dashboard_page.balance_amount).to_have_text("$2,407.90")


def test_quick_contact_and_enter_from_the_amount_field(dashboard_page: DashboardPage) -> None:
    keyboard = dashboard_page.page.keyboard
    dashboard_page.quick_contact("Omar Haddad").contact_chip_button.focus()
    keyboard.press("Enter")
    expect(dashboard_page.recipient_input).to_have_value("Omar Haddad")
    expect(dashboard_page.amount_input).to_be_focused()
    keyboard.type("15")
    keyboard.press("Enter")  # Enter in any field submits the form
    expect(dashboard_page.send_success).to_have_text("You sent $15.00 to Omar Haddad.")


def test_request_money_with_the_keyboard(activity_page: ActivityPage) -> None:
    keyboard = activity_page.page.keyboard
    activity_page.request_from_input.focus()
    keyboard.type("Maya Chen")
    keyboard.press("Tab")
    expect(activity_page.request_amount_input).to_be_focused()
    keyboard.type("12.75")
    keyboard.press("Tab")
    expect(activity_page.request_note_input).to_be_focused()
    keyboard.type("Taxi")
    keyboard.press("Enter")
    expect(activity_page.request_success).to_have_text("Requested $12.75 from Maya Chen.")
    expect(activity_page.activity_item_list()[0].activity_status).to_have_text("Pending")
    expect(activity_page.request_from_input).to_have_value("")


@pytest.mark.parametrize("viewport", VIEWPORTS.values(), ids=VIEWPORTS.keys())
def test_every_page_fits_and_navigation_stays_reachable(clean_page: Page, site_config: SiteConfig,
                                                        viewport: tuple[int, int]) -> None:
    width, height = viewport
    clean_page.set_viewport_size({"width": width, "height": height})
    login = LoginPage(clean_page, site_config).open()
    expect_no_horizontal_overflow(clean_page)
    dashboard = login.fill_demo_account().submit()
    expect_no_horizontal_overflow(clean_page)
    for link in (dashboard.nav_dashboard_link, dashboard.nav_activity_link, dashboard.nav_wallet_link,
                 dashboard.logout_button):
        expect(link).to_be_in_viewport()
    activity = dashboard.go_to_activity()  # real nav clicks, at this viewport
    expect(activity.activity_items).to_have_count(8)
    expect_no_horizontal_overflow(clean_page)
    wallet = activity.go_to_wallet()
    expect(wallet.virtual_card).to_be_visible()
    expect_no_horizontal_overflow(clean_page)
    wallet.go_to_dashboard().log_out()
