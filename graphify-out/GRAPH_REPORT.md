# Graph Report - pom_automation_playwright  (2026-12-13)

## Corpus Check
- 152 files · ~61,247 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: .css 2, (none) 1)

## Summary
- 3881 nodes · 7629 edges · 309 communities (276 shown, 33 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 808 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4e923861`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_components.py
- test_states.py
- FeedPage
- Gh
- login_button
- login_button
- render.py
- test_cross_page_flows.py
- heading
- .loc
- test_verify.py
- site_config
- users
- pages
- checkboxes.yaml
- pom-automation-playwright
- pytest
- locators
- ActivityPage
- CheckboxesPage
- tests.yml
- SiteConfig
- locators
- states.py
- verify.py
- locators
- states.py
- .loc
- locators
- cart_badge
- FeedPage
- image
- WalletPage
- locators
- locators
- steps
- scanner/cli.py
- description
- locators
- LoginPage
- strategy
- remove_button
- locators
- name
- price
- playwright_sync_api
- QuickContact
- mocksocial.yaml
- locators
- SettingsPage
- locators
- steps
- contact_avatar
- app.js
- title
- locators
- locators
- strategy
- name
- strategy
- name
- fintech/conftest.py
- locators
- strategy
- value
- value
- name
- fintech.yaml
- target
- locators
- states
- pages
- activity_error
- activity_message
- pay_request_button
- request_error
- request_success
- add_funds_error
- add_funds_success
- send_error
- send_success
- card_message
- preferences_error
- preferences_success
- states
- activity_empty
- strategy
- value
- activity_note
- activity_reset_button
- activity_search_input
- activity_sort_select
- activity_status
- activity_type_filter_select
- brand_link
- logout_button
- nav_activity_link
- nav_dashboard_link
- request_amount_input
- request_button
- request_from_input
- request_note_input
- request_symbol
- user_avatar
- user_badge
- user_name
- activity_note
- add_funds_button
- add_funds_input
- amount_input
- balance_amount
- balance_card
- brand_link
- contact_list
- greeting
- limit_hint
- nav_activity_link
- nav_dashboard_link
- nav_wallet_link
- note_input
- quick_link_activity_link
- quick_link_wallet_link
- recent_activity
- recipient_input
- send_money_form
- total_received_card
- total_sent
- user_avatar
- user_badge
- user_name
- view_all_activity_link
- card_status
- currency_badge
- currency_select
- freeze_toggle_button
- holder_name_input
- limit_input
- logout_button
- nav_activity_link
- nav_wallet_link
- preferences_form
- rate_note
- reset_demo_button
- save_preferences_button
- user_avatar
- user_badge
- user_name
- virtual_card
- wallet_balance
- DashboardPage
- name
- apply_fixes
- CartPage
- ProductPage
- test_drift.py
- locators
- name
- argparse
- decide
- InventoryPage
- .post_input
- LoginPage
- CheckoutInfoPage
- CheckoutCompletePage
- drift_issue.py
- mocksocial/app/app.js
- strategy
- ActivityItem
- item_in_cart
- locators
- pages
- similarity
- Handler
- comment_error
- post_error
- locators
- locators
- locators
- CLAUDE.md
- settings_status
- cart_badge
- cart_item_names
- cart_item_prices
- cart_item_quantities
- cart_items
- remove_buttons
- error_close_button
- error_message
- cart_item_names
- cart_item_prices
- cart_item_quantities
- cart_items
- about_link
- all_items_link
- close_menu_button
- logout_link
- reset_app_state_link
- cart_badge
- remove_button
- api/conftest.py
- saucedemo.yaml
- click
- inventory
- comments
- like_button
- nav_feed_link
- nav_settings_link
- new_post_form
- post_author_badge
- post_button
- post_char_count
- post_input
- post_list
- profile_name_heading
- sign_out_button
- tags
- LocalApp
- .post_card
- checkout_info
- comment_count
- current_user
- profile_avatar
- trending_list
- bio_input
- brand_link
- current_user_avatar
- display_name_input
- email_notifications_checkbox
- nav_feed_link
- nav_settings_link
- save_settings_button
- settings_avatar
- settings_form
- settings_preview_name
- sign_out_button
- theme_select
- cart_link
- checkout_button
- continue_shopping_button
- menu_button
- title
- cancel_button
- cart_link
- continue_button
- strategy
- first_name_input
- last_name_input
- menu_button
- postal_code_input
- title
- cancel_button
- cart_link
- finish_button
- menu_button
- payment_info
- shipping_info
- subtotal_label
- tax_label
- title
- total_label
- add_to_cart_button
- back_to_products_button
- cart_link
- description
- menu_button
- name
- price
- ci.yml
- cart
- product
- framework/auth.py
- image
- locators
- ignore
- POM Automation with Playwright + pytest
- test_feed.py
- test_layout.py
- signed_in_state
- steps
- steps
- test_locator_contract.py
- Handler
- test_new_post_updates_the_ui_while_the_server_stays_stateless
- unit
- How it works
- on
- on

## God Nodes (most connected - your core abstractions)
1. `SiteConfig` - 113 edges
2. `FeedPage` - 103 edges
3. `DashboardPage` - 101 edges
4. `InventoryPage` - 95 edges
5. `ActivityPage` - 82 edges
6. `LocatorSpec` - 73 edges
7. `WalletPage` - 62 edges
8. `BasePage` - 50 edges
9. `SettingsPage` - 42 edges
10. `strategy` - 41 edges

## Surprising Connections (you probably didn't know these)
- `Architecture` --references--> `BaseComponent`  [INFERRED]
  README.md → framework/base_component.py
- `Components (repeated cards and rows)` --references--> `BasePage`  [INFERRED]
  README.md → framework/base_page.py
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `signed_in_state()`  [INFERRED]
  CLAUDE.md → tests/api/conftest.py
- `Conventions` --references--> `BaseComponent`  [INFERRED]
  CLAUDE.md → framework/base_component.py

## Import Cycles
- None detected.

## Communities (309 total, 33 thin omitted)

### Community 0 - "test_components.py"
Cohesion: 0.08
Nodes (44): load_components(), LocatorSpec, parse_ignore(), scan_page(), load_ignore(), _classes(), generated(), locator_file() (+36 more)

### Community 1 - "test_states.py"
Cohesion: 0.07
Nodes (44): State, write_locator_file(), content_based(), run_steps(), StateError, _value(), fake_site(), _kinds() (+36 more)

### Community 2 - "FeedPage"
Cohesion: 0.15
Nodes (4): LoginPage, SecurePage, test_login_page_loads(), test_secure_page_loads()

### Community 3 - "Gh"
Cohesion: 0.15
Nodes (14): Action, Gh, GhError, sync(), failing_gh(), fake_gh(), calls(), set_issues() (+6 more)

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (32): attribute, dynamic, state, strategy, unique, value, name, strategy (+24 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (31): strategy, value, dynamic, state, strategy, unique, value, ignore (+23 more)

### Community 6 - "render.py"
Cohesion: 0.10
Nodes (21): component_class_name(), main(), class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators() (+13 more)

### Community 7 - "test_cross_page_flows.py"
Cohesion: 0.11
Nodes (16): test_repeat_transfers_with_quick_contacts(), test_reset_demo_data_restores_every_page(), test_top_up_send_freeze_and_pay_journey(), test_wallet_survives_logging_out_and_back_in(), test_add_funds_is_capped_per_top_up(), test_amount_formats_that_are_accepted(), test_amount_formats_that_are_rejected(), test_cents_stay_exact_over_many_operations() (+8 more)

### Community 8 - "heading"
Cohesion: 0.08
Nodes (23): strategy, value, dynamic, state, strategy, unique, value, name (+15 more)

### Community 10 - "test_verify.py"
Cohesion: 0.14
Nodes (15): _entry(), load_locators(), _read(), drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments(), test_fix_without_changes_leaves_file_untouched() (+7 more)

### Community 11 - "site_config"
Cohesion: 0.16
Nodes (8): Environment, logged_in_page(), login_as(), open_as(), site_config(), _site_from_path(), storage_state_for(), get()

### Community 12 - "users"
Cohesion: 0.15
Nodes (13): username, username, username, username, username, users, error, locked_out (+5 more)

### Community 13 - "pages"
Cohesion: 0.07
Nodes (29): from, steps, click, fill, base_url, default_user, target, value (+21 more)

### Community 14 - "checkboxes.yaml"
Cohesion: 0.20
Nodes (9): strategy, unique, value, ignore, locators, checkboxes, page, scanned_at (+1 more)

### Community 27 - "pytest"
Cohesion: 0.05
Nodes (18): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), resolve_value(), log_in(), log_in() (+10 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "ActivityPage"
Cohesion: 0.06
Nodes (22): ActivityPage, test_cancelling_your_own_request(), test_empty_state_clears_when_a_filter_changes(), test_equal_amounts_sort_newest_first(), test_filters_stay_after_paying_a_request(), test_pay_one_request_and_decline_another(), test_search_ignores_case_and_surrounding_spaces(), test_search_type_and_sort_combine() (+14 more)

### Community 30 - "CheckboxesPage"
Cohesion: 0.16
Nodes (6): checkboxes_page(), login_page(), CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "tests.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, jobs, live, name, needs, runs-on (+3 more)

### Community 32 - "SiteConfig"
Cohesion: 0.07
Nodes (28): SiteConfig, verify_targets(), test_dashboard_page_loads(), test_fill_demo_account_then_enter(), test_log_in_with_the_keyboard(), test_demo_user_logs_in_to_the_dashboard(), test_fill_demo_account_fills_the_form(), test_invalid_credentials_are_rejected() (+20 more)

### Community 33 - "locators"
Cohesion: 0.12
Nodes (16): attribute, strategy, unique, value, locators, cart_link, menu_button, sort_select (+8 more)

### Community 34 - "states.py"
Cohesion: 0.05
Nodes (44): component_members(), plural(), build_slots(), hits(), _component_name(), find_components(), _find_groups(), _free() (+36 more)

### Community 35 - "verify.py"
Cohesion: 0.06
Nodes (34): ComponentDef, LocatorEntry, describe_instances(), hits_per_instance(), instance_hits(), choose_locator(), _matches_only(), _line() (+26 more)

### Community 36 - "locators"
Cohesion: 0.05
Nodes (50): attribute, strategy, unique, value, attribute, fallbacks, strategy, unique (+42 more)

### Community 37 - "states.py"
Cohesion: 0.13
Nodes (8): ScanResult, _free(), load_targets(), locate(), scan_states(), StateFindings, Targets, targets()

### Community 38 - ".loc"
Cohesion: 0.11
Nodes (3): Comment, PostCard, TrendingTag

### Community 39 - "locators"
Cohesion: 0.12
Nodes (16): name, strategy, unique, value, inventory_item, ignore, locators, matches (+8 more)

### Community 40 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 41 - "FeedPage"
Cohesion: 0.08
Nodes (18): FeedPage, test_first_comment_on_a_new_post(), test_feed_page_loads(), test_a_tag_enters_trending_once_it_leads(), test_likes_and_comment_tags_do_not_change_trending(), test_post_without_hashtags_has_no_tags(), test_seed_trending_is_ordered_by_count_then_name(), test_tags_are_parsed_from_the_post() (+10 more)

### Community 42 - "image"
Cohesion: 0.42
Nodes (10): fallbacks, fallbacks, fallbacks, name, strategy, value, fallbacks, fallbacks (+2 more)

### Community 43 - "WalletPage"
Cohesion: 0.09
Nodes (14): WalletPage, test_display_currency_reaches_every_form_and_list(), test_holder_name_shows_in_every_header(), test_exact_limit_in_euros(), test_new_transfer_converts_consistently_across_pages(), test_paying_a_request_respects_the_limit(), test_sending_the_exact_balance_leaves_zero(), test_display_currency_converts_amounts_everywhere() (+6 more)

### Community 44 - "locators"
Cohesion: 0.06
Nodes (34): attribute, strategy, unique, value, locators, matches, root, root_fallbacks (+26 more)

### Community 45 - "locators"
Cohesion: 0.25
Nodes (7): components, ignore, attribute, strategy, value, page, url

### Community 46 - "steps"
Cohesion: 0.05
Nodes (47): name, outputs, permissions, runs-on, steps, concurrency, cancel-in-progress, group (+39 more)

### Community 47 - "scanner/cli.py"
Cohesion: 0.09
Nodes (18): LoginError, main(), PageOpener, run_scan(), run_verify(), ensure_on_page(), _normalise(), RedirectedError (+10 more)

### Community 48 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 49 - "locators"
Cohesion: 0.05
Nodes (50): attribute, strategy, unique, value, attribute, fallbacks, strategy, unique (+42 more)

### Community 50 - "LoginPage"
Cohesion: 0.09
Nodes (13): inventory_page(), login_page(), LoginPage, test_login_page_loads(), inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image() (+5 more)

### Community 51 - "strategy"
Cohesion: 0.06
Nodes (38): attribute, fallbacks, strategy, unique, value, strategy, value, attribute (+30 more)

### Community 52 - "remove_button"
Cohesion: 0.29
Nodes (7): remove_button, dynamic, name, state, strategy, unique, value

### Community 53 - "locators"
Cohesion: 0.05
Nodes (37): attribute, strategy, unique, value, attribute, strategy, unique, value (+29 more)

### Community 54 - "name"
Cohesion: 0.40
Nodes (5): name, attribute, strategy, unique, value

### Community 55 - "price"
Cohesion: 0.40
Nodes (5): price, attribute, strategy, unique, value

### Community 56 - "playwright_sync_api"
Cohesion: 0.06
Nodes (10): BaseComponent, BasePage, _cached_components(), _cached_locators(), component_def(), log_in(), LoginPage, expect_no_horizontal_overflow() (+2 more)

### Community 58 - "mocksocial.yaml"
Cohesion: 0.06
Nodes (36): click, fill, base_url, strategy, value, default_user, click, click (+28 more)

### Community 59 - "locators"
Cohesion: 0.06
Nodes (34): attribute, strategy, unique, value, attribute, fallbacks, strategy, unique (+26 more)

### Community 60 - "SettingsPage"
Cohesion: 0.14
Nodes (14): SettingsPage, test_longest_name_and_bio_are_capped_saved_and_shown(), test_longest_unbroken_name_does_not_overflow(), background(), test_settings_page_loads(), test_bio_shows_on_the_feed_profile_card(), test_blank_display_name_falls_back_to_the_default(), test_dark_theme_applies_on_save_and_on_other_pages() (+6 more)

### Community 61 - "locators"
Cohesion: 0.06
Nodes (33): attribute, strategy, unique, value, attribute, strategy, unique, value (+25 more)

### Community 62 - "steps"
Cohesion: 0.10
Nodes (20): description, inputs, python-version, name, default, description, runs, steps (+12 more)

### Community 63 - "contact_avatar"
Cohesion: 0.07
Nodes (29): root, components, quick_contact, attribute, fallbacks, strategy, unique, value (+21 more)

### Community 65 - "app.js"
Cohesion: 0.25
Nodes (19): clearMessages(), initActivity(), matchesSearch(), render(), initDashboard(), render(), initHeader(), initLogin() (+11 more)

### Community 66 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 67 - "locators"
Cohesion: 0.06
Nodes (30): attribute, strategy, unique, value, attribute, strategy, unique, value (+22 more)

### Community 68 - "locators"
Cohesion: 0.10
Nodes (21): attribute, strategy, unique, value, attribute, strategy, unique, value (+13 more)

### Community 70 - "strategy"
Cohesion: 0.11
Nodes (19): attribute, fallbacks, strategy, unique, value, attribute, fallbacks, strategy (+11 more)

### Community 71 - "name"
Cohesion: 0.11
Nodes (19): attribute, fallbacks, strategy, unique, value, name, activity_list, nav_wallet_link (+11 more)

### Community 72 - "strategy"
Cohesion: 0.11
Nodes (19): attribute, fallbacks, strategy, unique, value, strategy, activity_amount, total_received (+11 more)

### Community 75 - "name"
Cohesion: 0.11
Nodes (19): attribute, fallbacks, strategy, unique, value, name, add_funds_form, logout_button (+11 more)

### Community 76 - "fintech/conftest.py"
Cohesion: 0.08
Nodes (13): activity_page(), clean_page(), dashboard_page(), fintech_server(), login_page(), wallet_page(), feed_page(), login_page() (+5 more)

### Community 77 - "locators"
Cohesion: 0.12
Nodes (15): attribute, strategy, unique, value, attribute, fallbacks, strategy, unique (+7 more)

### Community 78 - "strategy"
Cohesion: 0.20
Nodes (15): strategy, value, click, click, click, fill, click, click (+7 more)

### Community 79 - "value"
Cohesion: 0.15
Nodes (13): attribute, fallbacks, strategy, unique, value, attribute, fallbacks, strategy (+5 more)

### Community 80 - "value"
Cohesion: 0.15
Nodes (13): attribute, fallbacks, strategy, unique, value, value, attribute, fallbacks (+5 more)

### Community 81 - "name"
Cohesion: 0.15
Nodes (13): attribute, fallbacks, strategy, unique, value, name, brand_link, nav_dashboard_link (+5 more)

### Community 82 - "fintech.yaml"
Cohesion: 0.17
Nodes (11): base_url, default_user, local, default, env, password, username, default (+3 more)

### Community 83 - "target"
Cohesion: 0.23
Nodes (12): fill, target, value, click, fill, fill, fill, click (+4 more)

### Community 84 - "locators"
Cohesion: 0.18
Nodes (10): attribute, fallbacks, strategy, unique, value, locators, card_number, page (+2 more)

### Community 85 - "states"
Cohesion: 0.20
Nodes (10): auth, path, states, activity, from, steps, click, pay_blocked (+2 more)

### Community 86 - "pages"
Cohesion: 0.22
Nodes (9): click, path, states, pages, login, wallet, bad_login, auth (+1 more)

### Community 87 - "activity_error"
Cohesion: 0.25
Nodes (8): attribute, dynamic, fallbacks, state, strategy, unique, value, activity_error

### Community 88 - "activity_message"
Cohesion: 0.25
Nodes (8): attribute, dynamic, fallbacks, state, strategy, unique, value, activity_message

### Community 89 - "pay_request_button"
Cohesion: 0.25
Nodes (8): pay_request_button, attribute, fallbacks, optional, present_in, strategy, unique, value

### Community 90 - "request_error"
Cohesion: 0.25
Nodes (8): request_error, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 91 - "request_success"
Cohesion: 0.25
Nodes (8): request_success, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 92 - "add_funds_error"
Cohesion: 0.25
Nodes (8): attribute, dynamic, fallbacks, state, strategy, unique, value, add_funds_error

### Community 93 - "add_funds_success"
Cohesion: 0.25
Nodes (8): attribute, dynamic, fallbacks, state, strategy, unique, value, add_funds_success

### Community 94 - "send_error"
Cohesion: 0.25
Nodes (8): send_error, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 95 - "send_success"
Cohesion: 0.25
Nodes (8): send_success, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 96 - "card_message"
Cohesion: 0.25
Nodes (8): attribute, dynamic, fallbacks, state, strategy, unique, value, card_message

### Community 97 - "preferences_error"
Cohesion: 0.25
Nodes (8): preferences_error, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 98 - "preferences_success"
Cohesion: 0.25
Nodes (8): preferences_success, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 99 - "states"
Cohesion: 0.29
Nodes (7): auth, path, states, dashboard, click, funds_rejected, send_rejected

### Community 100 - "activity_empty"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, activity_empty

### Community 101 - "strategy"
Cohesion: 0.29
Nodes (7): attribute, fallbacks, strategy, unique, value, strategy, card_expiry

### Community 102 - "value"
Cohesion: 0.29
Nodes (7): attribute, fallbacks, strategy, unique, value, value, card_holder

### Community 103 - "activity_note"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, activity_note

### Community 104 - "activity_reset_button"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, activity_reset_button

### Community 105 - "activity_search_input"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, activity_search_input

### Community 106 - "activity_sort_select"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, activity_sort_select

### Community 107 - "activity_status"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, activity_status

### Community 108 - "activity_type_filter_select"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, activity_type_filter_select

### Community 109 - "brand_link"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, brand_link

### Community 110 - "logout_button"
Cohesion: 0.33
Nodes (6): logout_button, attribute, fallbacks, strategy, unique, value

### Community 111 - "nav_activity_link"
Cohesion: 0.33
Nodes (6): nav_activity_link, attribute, fallbacks, strategy, unique, value

### Community 112 - "nav_dashboard_link"
Cohesion: 0.33
Nodes (6): nav_dashboard_link, attribute, fallbacks, strategy, unique, value

### Community 113 - "request_amount_input"
Cohesion: 0.33
Nodes (6): request_amount_input, attribute, fallbacks, strategy, unique, value

### Community 114 - "request_button"
Cohesion: 0.33
Nodes (6): request_button, attribute, fallbacks, strategy, unique, value

### Community 115 - "request_from_input"
Cohesion: 0.33
Nodes (6): request_from_input, attribute, fallbacks, strategy, unique, value

### Community 116 - "request_note_input"
Cohesion: 0.33
Nodes (6): request_note_input, attribute, fallbacks, strategy, unique, value

### Community 117 - "request_symbol"
Cohesion: 0.33
Nodes (6): request_symbol, attribute, fallbacks, strategy, unique, value

### Community 118 - "user_avatar"
Cohesion: 0.33
Nodes (6): user_avatar, attribute, fallbacks, strategy, unique, value

### Community 119 - "user_badge"
Cohesion: 0.33
Nodes (6): user_badge, attribute, fallbacks, strategy, unique, value

### Community 120 - "user_name"
Cohesion: 0.33
Nodes (6): user_name, attribute, fallbacks, strategy, unique, value

### Community 121 - "activity_note"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, activity_note

### Community 122 - "add_funds_button"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, add_funds_button

### Community 123 - "add_funds_input"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, add_funds_input

### Community 124 - "amount_input"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, amount_input

### Community 125 - "balance_amount"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, balance_amount

### Community 126 - "balance_card"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, balance_card

### Community 127 - "brand_link"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, brand_link

### Community 128 - "contact_list"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, contact_list

### Community 129 - "greeting"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, greeting

### Community 130 - "limit_hint"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, limit_hint

### Community 131 - "nav_activity_link"
Cohesion: 0.33
Nodes (6): nav_activity_link, attribute, fallbacks, strategy, unique, value

### Community 132 - "nav_dashboard_link"
Cohesion: 0.33
Nodes (6): nav_dashboard_link, attribute, fallbacks, strategy, unique, value

### Community 133 - "nav_wallet_link"
Cohesion: 0.33
Nodes (6): nav_wallet_link, attribute, fallbacks, strategy, unique, value

### Community 134 - "note_input"
Cohesion: 0.33
Nodes (6): note_input, attribute, fallbacks, strategy, unique, value

### Community 135 - "quick_link_activity_link"
Cohesion: 0.33
Nodes (6): quick_link_activity_link, attribute, fallbacks, strategy, unique, value

### Community 136 - "quick_link_wallet_link"
Cohesion: 0.33
Nodes (6): quick_link_wallet_link, attribute, fallbacks, strategy, unique, value

### Community 137 - "recent_activity"
Cohesion: 0.33
Nodes (6): recent_activity, attribute, fallbacks, strategy, unique, value

### Community 138 - "recipient_input"
Cohesion: 0.33
Nodes (6): recipient_input, attribute, fallbacks, strategy, unique, value

### Community 139 - "send_money_form"
Cohesion: 0.33
Nodes (6): send_money_form, attribute, fallbacks, strategy, unique, value

### Community 140 - "total_received_card"
Cohesion: 0.33
Nodes (6): total_received_card, attribute, fallbacks, strategy, unique, value

### Community 141 - "total_sent"
Cohesion: 0.33
Nodes (6): total_sent, attribute, fallbacks, strategy, unique, value

### Community 142 - "user_avatar"
Cohesion: 0.33
Nodes (6): user_avatar, attribute, fallbacks, strategy, unique, value

### Community 143 - "user_badge"
Cohesion: 0.33
Nodes (6): user_badge, attribute, fallbacks, strategy, unique, value

### Community 144 - "user_name"
Cohesion: 0.33
Nodes (6): user_name, attribute, fallbacks, strategy, unique, value

### Community 145 - "view_all_activity_link"
Cohesion: 0.33
Nodes (6): view_all_activity_link, attribute, fallbacks, strategy, unique, value

### Community 146 - "card_status"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, card_status

### Community 147 - "currency_badge"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, currency_badge

### Community 148 - "currency_select"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, currency_select

### Community 149 - "freeze_toggle_button"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, freeze_toggle_button

### Community 150 - "holder_name_input"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, holder_name_input

### Community 151 - "limit_input"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, limit_input

### Community 152 - "logout_button"
Cohesion: 0.33
Nodes (6): logout_button, attribute, fallbacks, strategy, unique, value

### Community 153 - "nav_activity_link"
Cohesion: 0.33
Nodes (6): nav_activity_link, attribute, fallbacks, strategy, unique, value

### Community 154 - "nav_wallet_link"
Cohesion: 0.33
Nodes (6): nav_wallet_link, attribute, fallbacks, strategy, unique, value

### Community 155 - "preferences_form"
Cohesion: 0.33
Nodes (6): preferences_form, attribute, fallbacks, strategy, unique, value

### Community 156 - "rate_note"
Cohesion: 0.33
Nodes (6): rate_note, attribute, fallbacks, strategy, unique, value

### Community 157 - "reset_demo_button"
Cohesion: 0.33
Nodes (6): reset_demo_button, attribute, fallbacks, strategy, unique, value

### Community 158 - "save_preferences_button"
Cohesion: 0.33
Nodes (6): save_preferences_button, attribute, fallbacks, strategy, unique, value

### Community 159 - "user_avatar"
Cohesion: 0.33
Nodes (6): user_avatar, attribute, fallbacks, strategy, unique, value

### Community 160 - "user_badge"
Cohesion: 0.33
Nodes (6): user_badge, attribute, fallbacks, strategy, unique, value

### Community 161 - "user_name"
Cohesion: 0.33
Nodes (6): user_name, attribute, fallbacks, strategy, unique, value

### Community 162 - "virtual_card"
Cohesion: 0.33
Nodes (6): virtual_card, attribute, fallbacks, strategy, unique, value

### Community 163 - "wallet_balance"
Cohesion: 0.33
Nodes (6): wallet_balance, attribute, fallbacks, strategy, unique, value

### Community 164 - "DashboardPage"
Cohesion: 0.09
Nodes (6): ActivityItem, DashboardPage, test_links_between_pages_and_active_nav(), test_quick_contact_and_enter_from_the_amount_field(), test_send_money_with_the_keyboard(), test_quick_contact_fills_the_recipient()

### Community 165 - "name"
Cohesion: 0.12
Nodes (22): matches, root, components, comment, trending_tag, name, attribute, fallbacks (+14 more)

### Community 168 - "apply_fixes"
Cohesion: 0.17
Nodes (8): apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_optional(), _set_spec(), _target(), _yaml()

### Community 171 - "test_drift.py"
Cohesion: 0.16
Nodes (20): main(), Status, status_of(), markdown_summary(), render_markdown(), _report(), report_files(), test_json_marks_drift_per_finding_and_honours_strict() (+12 more)

### Community 172 - "locators"
Cohesion: 0.10
Nodes (21): attribute, strategy, unique, value, attribute, strategy, unique, value (+13 more)

### Community 173 - "name"
Cohesion: 0.11
Nodes (19): attribute, fallbacks, strategy, unique, value, attribute, fallbacks, strategy (+11 more)

### Community 174 - "argparse"
Cohesion: 0.18
Nodes (4): main(), start(), main(), start()

### Community 175 - "decide"
Cohesion: 0.20
Nodes (9): decide(), Issue, issue_body(), report_in(), test_decide(), test_decide_messages(), test_gh_actions(), test_issue_body_keeps_the_report_between_markers() (+1 more)

### Community 176 - "InventoryPage"
Cohesion: 0.05
Nodes (33): InventoryItem, InventoryPage, test_cart_lists_added_products_with_price_and_quantity(), test_cart_survives_a_page_reload(), test_continue_shopping_keeps_the_cart(), test_empty_cart_has_no_items_or_badge(), test_removing_from_the_cart_page(), test_removing_in_the_cart_restores_add_to_cart_on_inventory() (+25 more)

### Community 177 - ".post_input"
Cohesion: 0.15
Nodes (12): test_comment_at_the_200_limit(), test_post_at_the_280_limit(), test_post_counter_counts_whitespace_but_post_is_trimmed(), test_post_counter_follows_typing_and_deleting(), test_unsent_draft_and_its_count_are_dropped_on_reload(), test_new_post_gets_badges_and_updates_sidebars(), test_enter_in_the_composer_adds_a_line_instead_of_posting(), test_post_with_keyboard_only() (+4 more)

### Community 178 - "LoginPage"
Cohesion: 0.15
Nodes (3): LoginPage, test_login_page_loads(), test_missing_credentials_are_required()

### Community 181 - "drift_issue.py"
Cohesion: 0.19
Nodes (5): load_reports(), _cell(), _code(), render_json(), test_reports_from_several_files_are_combined()

### Community 182 - "mocksocial/app/app.js"
Cohesion: 0.38
Nodes (13): initFeed(), render(), renderComment(), renderPost(), renderSidebars(), initHeader(), initials(), initLogin() (+5 more)

### Community 183 - "strategy"
Cohesion: 0.34
Nodes (14): fallbacks, fallbacks, fallbacks, fallbacks, name, strategy, value, fallbacks (+6 more)

### Community 185 - "item_in_cart"
Cohesion: 0.20
Nodes (10): auth, path, states, from, steps, checkout_overview, item_in_cart, click (+2 more)

### Community 186 - "locators"
Cohesion: 0.20
Nodes (9): attribute, strategy, unique, value, locators, current_user, page, scanned_at (+1 more)

### Community 187 - "pages"
Cohesion: 0.22
Nodes (9): auth, path, click, path, states, pages, checkout_complete, login (+1 more)

### Community 188 - "similarity"
Cohesion: 0.28
Nodes (7): _belongs(), cluster_siblings(), _features(), similarity(), _sibling(), test_cluster_siblings(), test_similarity_is_jaccard_of_paths_and_root_classes()

### Community 190 - "comment_error"
Cohesion: 0.25
Nodes (8): attribute, dynamic, fallbacks, state, strategy, unique, value, comment_error

### Community 191 - "post_error"
Cohesion: 0.25
Nodes (8): post_error, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 192 - "locators"
Cohesion: 0.25
Nodes (7): ignore, attribute, strategy, value, locators, page, url

### Community 193 - "locators"
Cohesion: 0.25
Nodes (7): ignore, attribute, strategy, value, locators, page, url

### Community 194 - "locators"
Cohesion: 0.25
Nodes (7): ignore, attribute, strategy, value, locators, page, url

### Community 195 - "CLAUDE.md"
Cohesion: 0.29
Nodes (5): Commands, Conventions, graphify, Hooks, Project overview

### Community 196 - "settings_status"
Cohesion: 0.29
Nodes (7): settings_status, attribute, dynamic, state, strategy, unique, value

### Community 197 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 198 - "cart_item_names"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_names

### Community 199 - "cart_item_prices"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_prices

### Community 200 - "cart_item_quantities"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_quantities

### Community 201 - "cart_items"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_items

### Community 202 - "remove_buttons"
Cohesion: 0.29
Nodes (7): remove_buttons, dynamic, name, state, strategy, unique, value

### Community 203 - "error_close_button"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, error_close_button

### Community 204 - "error_message"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, error_message

### Community 205 - "cart_item_names"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_names

### Community 206 - "cart_item_prices"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_prices

### Community 207 - "cart_item_quantities"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_quantities

### Community 208 - "cart_items"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_items

### Community 209 - "about_link"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, about_link

### Community 210 - "all_items_link"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, all_items_link

### Community 211 - "close_menu_button"
Cohesion: 0.29
Nodes (7): dynamic, name, state, strategy, unique, value, close_menu_button

### Community 212 - "logout_link"
Cohesion: 0.29
Nodes (7): logout_link, attribute, dynamic, state, strategy, unique, value

### Community 213 - "reset_app_state_link"
Cohesion: 0.29
Nodes (7): reset_app_state_link, attribute, dynamic, state, strategy, unique, value

### Community 214 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 215 - "remove_button"
Cohesion: 0.29
Nodes (7): remove_button, attribute, dynamic, state, strategy, unique, value

### Community 216 - "api/conftest.py"
Cohesion: 0.15
Nodes (5): api(), api_contexts(), app(), AppSpec, local_apps()

### Community 217 - "saucedemo.yaml"
Cohesion: 0.33
Nodes (5): base_url, default_user, password, default, env

### Community 218 - "click"
Cohesion: 0.40
Nodes (6): component, strategy, target, value, click, click

### Community 219 - "inventory"
Cohesion: 0.33
Nodes (6): auth, path, states, click, inventory, menu_open

### Community 220 - "comments"
Cohesion: 0.33
Nodes (6): attribute, optional, strategy, unique, value, comments

### Community 221 - "like_button"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, like_button

### Community 222 - "nav_feed_link"
Cohesion: 0.33
Nodes (6): nav_feed_link, attribute, fallbacks, strategy, unique, value

### Community 223 - "nav_settings_link"
Cohesion: 0.33
Nodes (6): nav_settings_link, attribute, fallbacks, strategy, unique, value

### Community 224 - "new_post_form"
Cohesion: 0.33
Nodes (6): new_post_form, attribute, fallbacks, strategy, unique, value

### Community 225 - "post_author_badge"
Cohesion: 0.33
Nodes (6): post_author_badge, attribute, fallbacks, strategy, unique, value

### Community 226 - "post_button"
Cohesion: 0.33
Nodes (6): post_button, attribute, fallbacks, strategy, unique, value

### Community 227 - "post_char_count"
Cohesion: 0.33
Nodes (6): post_char_count, attribute, fallbacks, strategy, unique, value

### Community 228 - "post_input"
Cohesion: 0.33
Nodes (6): post_input, attribute, fallbacks, strategy, unique, value

### Community 229 - "post_list"
Cohesion: 0.33
Nodes (6): post_list, attribute, fallbacks, strategy, unique, value

### Community 230 - "profile_name_heading"
Cohesion: 0.33
Nodes (6): profile_name_heading, attribute, fallbacks, strategy, unique, value

### Community 231 - "sign_out_button"
Cohesion: 0.33
Nodes (6): sign_out_button, attribute, fallbacks, strategy, unique, value

### Community 232 - "tags"
Cohesion: 0.33
Nodes (6): tags, attribute, optional, strategy, unique, value

### Community 233 - "LocalApp"
Cohesion: 0.21
Nodes (10): API tests (`tests/api/`), LocalApp, test_signed_in_page_load_makes_only_successful_same_origin_requests(), data_page(), test_head_matches_get_and_write_methods_are_rejected(), test_health_reports_ok_and_every_configured_route(), test_page_route_serves_its_html(), test_root_trailing_slash_and_query_string_resolve_to_login() (+2 more)

### Community 234 - ".post_card"
Cohesion: 0.17
Nodes (8): test_add_comment(), test_comments_survive_reload(), test_empty_comment_is_rejected(), test_seed_comments_show_author_time_and_text(), test_enter_on_an_empty_comment_shows_the_error_and_keeps_focus(), test_enter_sends_a_comment_and_keeps_focus_for_the_next(), test_like_by_keyboard_keeps_focus_and_tab_reaches_the_comment_box(), test_comments_on_several_posts_survive_reload_in_order()

### Community 235 - "checkout_info"
Cohesion: 0.40
Nodes (5): auth, path, states, checkout_info, missing_info

### Community 236 - "comment_count"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, comment_count

### Community 237 - "current_user"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, current_user

### Community 238 - "profile_avatar"
Cohesion: 0.40
Nodes (5): profile_avatar, attribute, strategy, unique, value

### Community 239 - "trending_list"
Cohesion: 0.40
Nodes (5): trending_list, attribute, strategy, unique, value

### Community 240 - "bio_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, bio_input

### Community 241 - "brand_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, brand_link

### Community 242 - "current_user_avatar"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, current_user_avatar

### Community 243 - "display_name_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, display_name_input

### Community 244 - "email_notifications_checkbox"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, email_notifications_checkbox

### Community 245 - "nav_feed_link"
Cohesion: 0.40
Nodes (5): nav_feed_link, attribute, strategy, unique, value

### Community 246 - "nav_settings_link"
Cohesion: 0.40
Nodes (5): nav_settings_link, attribute, strategy, unique, value

### Community 247 - "save_settings_button"
Cohesion: 0.40
Nodes (5): save_settings_button, attribute, strategy, unique, value

### Community 248 - "settings_avatar"
Cohesion: 0.40
Nodes (5): settings_avatar, attribute, strategy, unique, value

### Community 249 - "settings_form"
Cohesion: 0.40
Nodes (5): settings_form, attribute, strategy, unique, value

### Community 250 - "settings_preview_name"
Cohesion: 0.40
Nodes (5): settings_preview_name, attribute, strategy, unique, value

### Community 251 - "sign_out_button"
Cohesion: 0.40
Nodes (5): sign_out_button, attribute, strategy, unique, value

### Community 252 - "theme_select"
Cohesion: 0.40
Nodes (5): theme_select, attribute, strategy, unique, value

### Community 253 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 254 - "checkout_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, checkout_button

### Community 255 - "continue_shopping_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, continue_shopping_button

### Community 256 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 257 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 258 - "cancel_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cancel_button

### Community 259 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 260 - "continue_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, continue_button

### Community 261 - "strategy"
Cohesion: 0.60
Nodes (5): strategy, value, fallbacks, fallbacks, fallbacks

### Community 262 - "first_name_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, first_name_input

### Community 263 - "last_name_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, last_name_input

### Community 264 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 265 - "postal_code_input"
Cohesion: 0.40
Nodes (5): postal_code_input, attribute, strategy, unique, value

### Community 266 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 267 - "cancel_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cancel_button

### Community 268 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 269 - "finish_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, finish_button

### Community 270 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 271 - "payment_info"
Cohesion: 0.40
Nodes (5): payment_info, attribute, strategy, unique, value

### Community 272 - "shipping_info"
Cohesion: 0.40
Nodes (5): shipping_info, attribute, strategy, unique, value

### Community 273 - "subtotal_label"
Cohesion: 0.40
Nodes (5): subtotal_label, attribute, strategy, unique, value

### Community 274 - "tax_label"
Cohesion: 0.40
Nodes (5): tax_label, attribute, strategy, unique, value

### Community 275 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 276 - "total_label"
Cohesion: 0.40
Nodes (5): total_label, attribute, strategy, unique, value

### Community 277 - "add_to_cart_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, add_to_cart_button

### Community 278 - "back_to_products_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, back_to_products_button

### Community 279 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 280 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 281 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 282 - "name"
Cohesion: 0.40
Nodes (5): name, attribute, strategy, unique, value

### Community 283 - "price"
Cohesion: 0.40
Nodes (5): price, attribute, strategy, unique, value

### Community 284 - "ci.yml"
Cohesion: 0.15
Nodes (11): concurrency, cancel-in-progress, group, jobs, test, name, permissions, contents (+3 more)

### Community 285 - "cart"
Cohesion: 0.50
Nodes (4): auth, path, states, cart

### Community 286 - "product"
Cohesion: 0.50
Nodes (4): product, auth, path, states

### Community 287 - "framework/auth.py"
Cohesion: 0.24
Nodes (4): create_storage_state(), login_hook(), main(), state_path()

### Community 288 - "image"
Cohesion: 0.50
Nodes (4): strategy, unique, value, image

### Community 289 - "locators"
Cohesion: 0.50
Nodes (3): locators, page, url

### Community 290 - "ignore"
Cohesion: 0.50
Nodes (4): ignore, attribute, strategy, value

### Community 293 - "POM Automation with Playwright + pytest"
Cohesion: 0.17
Nodes (12): Architecture, Continuous integration, Design decisions, Highlights, Limitations / next steps, Multi-user bug detection (SauceDemo), POM Automation with Playwright + pytest, Project layout (+4 more)

### Community 294 - "test_feed.py"
Cohesion: 0.21
Nodes (6): test_every_comment_counter_starts_at_zero_and_counts_per_post(), test_empty_post_is_rejected(), test_like_toggles_and_updates_count(), test_new_post_appears_first(), test_posts_and_likes_survive_reload(), test_seed_posts_come_from_several_users()

### Community 295 - "test_layout.py"
Cohesion: 0.27
Nodes (5): test_comment_counter_keeps_a_rejected_draft_and_resets_after_sending(), has_horizontal_scroll(), test_desktop_shows_profile_and_trending(), test_long_unbroken_text_wraps_on_mobile(), test_mobile_is_one_column_and_usable()

### Community 297 - "steps"
Cohesion: 0.24
Nodes (11): steps, if, name, run, uses, with, steps, name (+3 more)

### Community 298 - "steps"
Cohesion: 0.20
Nodes (10): if, name, run, uses, with, steps, if-no-files-found, name (+2 more)

### Community 299 - "test_locator_contract.py"
Cohesion: 0.25
Nodes (3): get(), test_every_committed_test_id_is_served(), test_ids()

### Community 301 - "test_new_post_updates_the_ui_while_the_server_stays_stateless"
Cohesion: 0.43
Nodes (3): test_auth_guard_is_client_side(), test_new_post_updates_the_ui_while_the_server_stays_stateless(), test_transfer_updates_the_ui_while_the_server_stays_stateless()

### Community 302 - "unit"
Cohesion: 0.29
Nodes (7): unit, python-version, fail-fast, matrix, name, runs-on, strategy

### Community 303 - "How it works"
Cohesion: 0.29
Nodes (7): Components (repeated cards and rows), Drift detection (`pom-scan --verify`), Drift monitoring (scheduled), How it works, Locator priority, Page states (elements that appear after an action), Pages behind a login

### Community 304 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

### Community 305 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, push, workflow_dispatch, branches

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1876 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `test_components.py`, `test_states.py`, `FeedPage`, `test_cross_page_flows.py`, `site_config`, `pytest`, `ActivityPage`, `CheckboxesPage`, `framework/auth.py`, `states.py`, `verify.py`, `states.py`, `test_layout.py`, `signed_in_state`, `FeedPage`, `scanner/cli.py`, `LoginPage`, `LoginPage`, `playwright_sync_api`, `SettingsPage`, `fintech/conftest.py`, `api/conftest.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 46 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 46 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_components.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08035714285714286 - nodes in this community are weakly interconnected._
- **Why does `BasePage` connect `playwright_sync_api` to `test_components.py`, `FeedPage`, `.loc`, `ActivityPage`, `CheckboxesPage`, `SiteConfig`, `DashboardPage`, `FeedPage`, `CartPage`, `WalletPage`, `ProductPage`, `How it works`, `InventoryPage`, `LoginPage`, `CheckoutInfoPage`, `CheckoutCompletePage`, `LoginPage`, `SettingsPage`, `api/conftest.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 45 inferred relationships involving `FeedPage` (e.g. with `feed_page()` and `LoginPage`) actually correct?**
  _`FeedPage` has 45 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_states.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06912442396313365 - nodes in this community are weakly interconnected._