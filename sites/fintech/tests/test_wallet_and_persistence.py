"""Cards & Settings in PayFlow: card freeze, currency, preferences, localStorage persistence and demo reset."""

import pytest
from playwright.sync_api import expect

from sites.fintech.pages.wallet_page import WalletPage

pytestmark = pytest.mark.local


def test_freeze_and_unfreeze_the_card(wallet_page: WalletPage) -> None:
    expect(wallet_page.card_status).to_have_text("Active")
    expect(wallet_page.card_number).to_have_text("•••• •••• •••• 4821")
    wallet_page.toggle_card_freeze()
    expect(wallet_page.card_status).to_have_text("Frozen")
    expect(wallet_page.freeze_toggle_button).to_have_text("Unfreeze Card")
    expect(wallet_page.freeze_toggle_button).to_have_attribute("aria-pressed", "true")
    expect(wallet_page.card_message).to_contain_text("Card frozen.")
    wallet_page.toggle_card_freeze()
    expect(wallet_page.card_status).to_have_text("Active")
    expect(wallet_page.freeze_toggle_button).to_have_text("Freeze Card")
    expect(wallet_page.card_message).to_contain_text("Card unfrozen.")


@pytest.mark.parametrize(("currency", "rate_note", "balance", "received", "sent", "limit"), [
    ("EUR", "1 USD = 0.92 EUR", "€2,254.00", "€1,725.00", "€242.51", "€920.00"),
    ("ILS", "1 USD = 3.65 ILS", "₪8,942.50", "₪6,843.75", "₪962.14", "₪3,650.00"),
])
def test_display_currency_converts_amounts_everywhere(wallet_page: WalletPage, currency: str, rate_note: str,
                                                      balance: str, received: str, sent: str, limit: str) -> None:
    wallet_page.update_preferences(currency=currency)
    expect(wallet_page.preferences_success).to_have_text("Preferences saved.")
    expect(wallet_page.currency_badge).to_have_text(currency)
    expect(wallet_page.rate_note).to_have_text(rate_note)
    expect(wallet_page.wallet_balance).to_have_text(balance)
    dashboard = wallet_page.go_to_dashboard()
    expect(dashboard.balance_amount).to_have_text(balance)
    expect(dashboard.balance_currency).to_have_text(currency)
    expect(dashboard.total_received).to_have_text(received)
    expect(dashboard.total_sent).to_have_text(sent)
    expect(dashboard.limit_hint).to_have_text(f"Max per transfer: {limit}")


def test_holder_name_updates_header_card_and_greeting(wallet_page: WalletPage) -> None:
    wallet_page.update_preferences(holder_name="  Jordan   Lee ")  # trimmed, inner spaces collapsed
    expect(wallet_page.holder_name_input).to_have_value("Jordan Lee")
    expect(wallet_page.user_name).to_have_text("Jordan Lee")
    expect(wallet_page.user_avatar).to_have_text("JL")
    expect(wallet_page.card_holder).to_have_text("JORDAN LEE")
    dashboard = wallet_page.go_to_dashboard()
    expect(dashboard.greeting).to_have_text("Good to see you, Jordan")


def test_lower_transfer_limit_is_enforced(wallet_page: WalletPage) -> None:
    wallet_page.update_preferences(transfer_limit="50")
    expect(wallet_page.limit_input).to_have_value("50.00")
    dashboard = wallet_page.go_to_dashboard()
    expect(dashboard.limit_hint).to_have_text("Max per transfer: $50.00")
    dashboard.send_money("Maya Chen", "50.01")
    expect(dashboard.send_error).to_have_text("This transfer exceeds your limit of $50.00 per transfer.")
    dashboard.send_money("Maya Chen", "50")
    expect(dashboard.send_success).to_have_text("You sent $50.00 to Maya Chen.")


def test_invalid_preferences_are_not_saved(wallet_page: WalletPage) -> None:
    wallet_page.update_preferences(holder_name="   ")
    expect(wallet_page.preferences_error).to_have_text("Enter the account holder's name.")
    wallet_page.update_preferences(holder_name="Jordan Lee", transfer_limit="0")
    expect(wallet_page.preferences_error).to_have_text("Transfer limit: Enter an amount greater than zero.")
    expect(wallet_page.preferences_success).to_be_hidden()
    wallet_page.open()  # nothing was saved
    expect(wallet_page.holder_name_input).to_have_value("Alex Morgan")
    expect(wallet_page.limit_input).to_have_value("1000.00")


def test_wallet_state_survives_reloads(wallet_page: WalletPage) -> None:
    dashboard = wallet_page.update_preferences(currency="EUR").go_to_dashboard()
    dashboard.send_money("Maya Chen", "100", note="Concert")  # €100 at 0.92 EUR per USD
    expect(dashboard.balance_amount).to_have_text("€2,154.00")
    wallet = dashboard.go_to_wallet().toggle_card_freeze()
    wallet.page.reload()
    expect(wallet.card_status).to_have_text("Frozen")
    expect(wallet.currency_select).to_have_value("EUR")
    expect(wallet.wallet_balance).to_have_text("€2,154.00")
    dashboard = wallet.go_to_dashboard()
    dashboard.page.reload()
    expect(dashboard.hero_card_status).to_have_text("Frozen")
    latest = dashboard.activity_item_list()[0]
    expect(latest.activity_counterparty).to_have_text("Maya Chen")
    expect(latest.activity_amount).to_have_text("-€100.00")
    wallet = dashboard.go_to_wallet().update_preferences(currency="USD")  # kept in USD underneath
    expect(wallet.wallet_balance).to_have_text("$2,341.30")


def test_reset_demo_data_restores_the_seed_wallet(wallet_page: WalletPage) -> None:
    dashboard = wallet_page.update_preferences(holder_name="Jordan Lee", currency="ILS", transfer_limit="50") \
        .go_to_dashboard()
    dashboard.send_money("Maya Chen", "20")
    expect(dashboard.send_success).to_be_visible()
    activity = dashboard.go_to_activity()
    activity.activity_item("Omar Haddad").decline()
    wallet = activity.go_to_wallet().toggle_card_freeze().reset_demo_data()
    expect(wallet.card_message).to_have_text("Demo data reset. Your wallet is back to its starting balance.")
    expect(wallet.card_status).to_have_text("Active")
    expect(wallet.wallet_balance).to_have_text("$2,450.00")
    expect(wallet.holder_name_input).to_have_value("Alex Morgan")
    expect(wallet.currency_select).to_have_value("USD")
    expect(wallet.limit_input).to_have_value("1000.00")
    expect(wallet.user_name).to_have_text("Alex Morgan")
    expect(wallet.currency_badge).to_have_text("USD")
    wallet.page.reload()  # the reset is stored, not just shown
    expect(wallet.wallet_balance).to_have_text("$2,450.00")
    activity = wallet.go_to_activity()
    expect(activity.activity_items).to_have_count(8)
    expect(activity.activity_item("Omar Haddad").activity_status).to_have_text("Pending")
