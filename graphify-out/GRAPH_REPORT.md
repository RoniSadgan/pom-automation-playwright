# Graph Report - pom_automation_playwright  (2026-12-13)

## Corpus Check
- 101 files · ~45,595 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 1, .css 1)

## Summary
- 2461 nodes · 5006 edges · 185 communities (160 shown, 25 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 412 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1bdacb0e`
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
- InventoryPage
- heading
- .loc
- .attempt_login
- site_config
- users
- pages
- checkboxes.yaml
- pom-automation-playwright
- config.py
- locators
- ActivityPage
- CheckboxesPage
- with
- SiteConfig
- locators
- components.py
- verify.py
- locators
- states.py
- .loc
- locators
- cart_badge
- locators
- image
- WalletPage
- locators
- locators
- steps
- ._state_for
- description
- test_users.py
- .loc
- remove_button
- locators
- name
- price
- playwright_sync_api
- .component_roots
- locators
- test_verify.py
- pytest
- steps
- contact_avatar
- app.js
- title
- LocatorSpec
- locators
- LoginPage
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
- .send_money
- .activity_items
- apply_fixes
- rank.py
- load_locators
- test_drift.py
- ensure_on_page
- scanner/__init__.py
- server.py
- drift_issue.py
- POM Automation with Playwright + pytest
- test_activity.py
- decide
- test_keyboard_and_responsive.py
- scan_page
- report.py
- test_financial_edge_cases.py
- test_cross_page_flows.py

## God Nodes (most connected - your core abstractions)
1. `DashboardPage` - 98 edges
2. `SiteConfig` - 85 edges
3. `ActivityPage` - 82 edges
4. `LocatorSpec` - 72 edges
5. `WalletPage` - 62 edges
6. `strategy` - 41 edges
7. `value` - 41 edges
8. `locators` - 39 edges
9. `InventoryPage` - 38 edges
10. `LoginPage` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Components (repeated cards and rows)` --references--> `BasePage`  [INFERRED]
  README.md → framework/base_page.py
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `BaseComponent`  [INFERRED]
  CLAUDE.md → framework/base_component.py
- `Conventions` --references--> `InventoryItem`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py

## Import Cycles
- None detected.

## Communities (185 total, 25 thin omitted)

### Community 0 - "test_components.py"
Cohesion: 0.10
Nodes (34): load_components(), write_locator_file(), property_stubs(), _classes(), generated(), locator_file(), scan(), test_component_drift_is_reported_per_instance_and_fixed() (+26 more)

### Community 1 - "test_states.py"
Cohesion: 0.10
Nodes (29): State, _kinds(), _load_site(), login_page(), open_page(), _opener(), open_(), _scan_to_file() (+21 more)

### Community 2 - "FeedPage"
Cohesion: 0.13
Nodes (4): LoginPage, SecurePage, test_login_page_loads(), test_secure_page_loads()

### Community 3 - "Gh"
Cohesion: 0.14
Nodes (18): Action, Gh, GhError, Issue, sync(), failing_gh(), fake_gh(), calls() (+10 more)

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (32): attribute, dynamic, state, strategy, unique, value, name, strategy (+24 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (31): strategy, value, dynamic, state, strategy, unique, value, ignore (+23 more)

### Community 6 - "render.py"
Cohesion: 0.08
Nodes (23): component_class_name(), plural(), main(), class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile (+15 more)

### Community 7 - "InventoryPage"
Cohesion: 0.06
Nodes (10): Commands, Conventions, graphify, Hooks, Project overview, InventoryItem, InventoryPage, test_adding_a_product_updates_cart_badge() (+2 more)

### Community 8 - "heading"
Cohesion: 0.08
Nodes (23): strategy, value, dynamic, state, strategy, unique, value, name (+15 more)

### Community 10 - ".attempt_login"
Cohesion: 0.14
Nodes (4): inventory_page(), login_page(), LoginPage, test_login_page_loads()

### Community 11 - "site_config"
Cohesion: 0.09
Nodes (13): Environment, logged_in_page(), login_as(), open_as(), site_config(), _site_from_path(), storage_state_for(), get() (+5 more)

### Community 12 - "users"
Cohesion: 0.06
Nodes (32): base_url, component, target, default_user, click, username, auth, path (+24 more)

### Community 13 - "pages"
Cohesion: 0.07
Nodes (29): from, steps, click, fill, base_url, default_user, target, value (+21 more)

### Community 14 - "checkboxes.yaml"
Cohesion: 0.20
Nodes (9): strategy, unique, value, ignore, locators, checkboxes, page, scanned_at (+1 more)

### Community 27 - "config.py"
Cohesion: 0.10
Nodes (14): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), resolve_value(), log_in(), log_in() (+6 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "ActivityPage"
Cohesion: 0.12
Nodes (7): ActivityPage, test_activity_page_loads(), test_frozen_card_blocks_paying_requests(), test_request_money_validates_its_fields(), test_pending_request_shows_in_the_dashboard_feed(), test_totals_count_completed_money_only(), test_request_money_with_the_keyboard()

### Community 30 - "CheckboxesPage"
Cohesion: 0.17
Nodes (6): checkboxes_page(), login_page(), CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+26 more)

### Community 32 - "SiteConfig"
Cohesion: 0.10
Nodes (15): SiteConfig, log_in(), test_demo_user_logs_in_to_the_dashboard(), test_fill_demo_account_fills_the_form(), test_invalid_credentials_are_rejected(), test_log_out_ends_the_session(), test_missing_credentials_show_an_error(), test_signed_in_user_skips_the_login_page() (+7 more)

### Community 33 - "locators"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.06
Nodes (31): _belongs(), build_slots(), hits(), cluster_siblings(), _component_name(), _features(), find_components(), _find_groups() (+23 more)

### Community 35 - "verify.py"
Cohesion: 0.10
Nodes (25): ComponentDef, LocatorEntry, _line(), _better_locator(), _check_in_state(), check_page_object(), _check_slot(), _check_slot_in_state() (+17 more)

### Community 36 - "locators"
Cohesion: 0.05
Nodes (50): attribute, strategy, unique, value, attribute, fallbacks, strategy, unique (+42 more)

### Community 37 - "states.py"
Cohesion: 0.10
Nodes (17): component_members(), describe_instances(), ScanResult, _component_slots(), _free(), load_targets(), locate(), run_steps() (+9 more)

### Community 39 - "locators"
Cohesion: 0.18
Nodes (11): inventory_item, ignore, locators, matches, root, root_fallbacks, attribute, strategy (+3 more)

### Community 40 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 41 - "locators"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 42 - "image"
Cohesion: 0.24
Nodes (10): fallbacks, name, strategy, value, fallbacks, strategy, unique, value (+2 more)

### Community 43 - "WalletPage"
Cohesion: 0.10
Nodes (12): WalletPage, test_display_currency_reaches_every_form_and_list(), test_holder_name_shows_in_every_header(), test_exact_limit_in_euros(), test_sending_the_exact_balance_leaves_zero(), test_display_currency_converts_amounts_everywhere(), test_freeze_and_unfreeze_the_card(), test_holder_name_updates_header_card_and_greeting() (+4 more)

### Community 44 - "locators"
Cohesion: 0.06
Nodes (34): attribute, strategy, unique, value, locators, matches, root, root_fallbacks (+26 more)

### Community 45 - "locators"
Cohesion: 0.22
Nodes (8): components, ignore, attribute, strategy, value, locators, page, url

### Community 46 - "steps"
Cohesion: 0.05
Nodes (47): name, outputs, permissions, runs-on, steps, concurrency, cancel-in-progress, group (+39 more)

### Community 47 - "._state_for"
Cohesion: 0.13
Nodes (12): main(), PageOpener, run_scan(), run_verify(), verify_targets(), render_json(), render_text(), PageReport (+4 more)

### Community 48 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 50 - "test_users.py"
Cohesion: 0.26
Nodes (8): inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast(), test_sort_by_name_z_to_a(), test_sort_by_price_low_to_high(), test_user_can_log_in()

### Community 51 - ".loc"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 52 - "remove_button"
Cohesion: 0.29
Nodes (7): remove_button, dynamic, name, state, strategy, unique, value

### Community 53 - "locators"
Cohesion: 0.40
Nodes (5): name, strategy, unique, value, add_to_cart_button

### Community 54 - "name"
Cohesion: 0.40
Nodes (5): name, attribute, strategy, unique, value

### Community 55 - "price"
Cohesion: 0.40
Nodes (5): price, attribute, strategy, unique, value

### Community 56 - "playwright_sync_api"
Cohesion: 0.14
Nodes (5): BaseComponent, BasePage, _cached_components(), _cached_locators(), component_def()

### Community 59 - "locators"
Cohesion: 0.06
Nodes (34): attribute, strategy, unique, value, attribute, fallbacks, strategy, unique (+26 more)

### Community 60 - "test_verify.py"
Cohesion: 0.20
Nodes (12): drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments(), test_fix_without_changes_leaves_file_untouched(), test_more_stable_locator_is_reported_as_changed(), test_new_interactive_element_is_reported(), test_page_object_using_unknown_locator_is_drift() (+4 more)

### Community 61 - "pytest"
Cohesion: 0.12
Nodes (4): test_dashboard_page_loads(), test_wallet_page_loads(), test_inventory_page_loads(), users()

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

### Community 67 - "LocatorSpec"
Cohesion: 0.10
Nodes (17): LocatorSpec, clean_name(), content_based(), test_cards_become_one_component_with_a_shared_root(), test_cards_with_extra_or_missing_elements_stay_one_component(), test_cards_without_test_ids_group_by_similar_structure(), test_component_locators_are_shared_by_every_instance(), test_slots_are_aggregated_across_every_card() (+9 more)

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
Cohesion: 0.18
Nodes (7): activity_page(), clean_page(), dashboard_page(), fintech_server(), login_page(), wallet_page(), product()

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

### Community 164 - ".send_money"
Cohesion: 0.13
Nodes (17): test_repeat_transfers_with_quick_contacts(), test_reset_demo_data_restores_every_page(), test_top_up_send_freeze_and_pay_journey(), test_add_funds_is_capped_per_top_up(), test_amount_formats_that_are_rejected(), test_cents_stay_exact_over_many_operations(), test_quick_contact_and_enter_from_the_amount_field(), test_send_money_with_the_keyboard() (+9 more)

### Community 165 - ".activity_items"
Cohesion: 0.14
Nodes (10): test_empty_state_clears_when_a_filter_changes(), test_equal_amounts_sort_newest_first(), test_filters_stay_after_paying_a_request(), test_pay_one_request_and_decline_another(), test_search_ignores_case_and_surrounding_spaces(), test_search_type_and_sort_combine(), test_no_match_shows_empty_state_and_reset_restores_everything(), test_search_matches_counterparty_title_category_and_note() (+2 more)

### Community 168 - "apply_fixes"
Cohesion: 0.17
Nodes (8): apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_optional(), _set_spec(), _target(), _yaml()

### Community 169 - "rank.py"
Cohesion: 0.14
Nodes (6): LocatorSuggestion, choose_locator(), element_name(), _matches_only(), suggest_locators(), test_element_name_does_not_repeat_suffix()

### Community 170 - "load_locators"
Cohesion: 0.17
Nodes (8): _entry(), load_locators(), parse_ignore(), _read(), load_ignore(), test_dynamic_entry_that_does_not_appear_is_broken_and_a_fallback_fixes_it(), test_without_replay_dynamic_entries_are_only_excused(), _verify()

### Community 171 - "test_drift.py"
Cohesion: 0.23
Nodes (13): markdown_summary(), render_markdown(), _report(), report_files(), test_json_marks_drift_per_finding_and_honours_strict(), test_json_marks_fixed_findings(), test_markdown_after_fix(), test_markdown_escapes_pipes_and_line_breaks() (+5 more)

### Community 172 - "ensure_on_page"
Cohesion: 0.15
Nodes (8): ensure_on_page(), _normalise(), RedirectedError, fake_site(), test_redirect_to_login_raises(), test_same_page_passes_ignoring_query_and_trailing_slash(), test_dynamic_component_locator_must_appear_in_an_instance(), test_dynamic_entry_with_no_working_fallback_stays_broken()

### Community 173 - "scanner/__init__.py"
Cohesion: 0.18
Nodes (4): clear_marks(), collect_elements(), _role_and_name(), ComponentSuggestion

### Community 174 - "server.py"
Cohesion: 0.15
Nodes (3): Handler, main(), start()

### Community 175 - "drift_issue.py"
Cohesion: 0.19
Nodes (7): load_reports(), main(), Status, status_of(), test_reports_from_several_files_are_combined(), test_status_command(), test_summary_command()

### Community 176 - "POM Automation with Playwright + pytest"
Cohesion: 0.14
Nodes (13): Components (repeated cards and rows), Design decisions, Drift detection (`pom-scan --verify`), Drift monitoring (scheduled), How it works, Limitations / next steps, Locator priority, Multi-user bug detection (SauceDemo) (+5 more)

### Community 177 - "test_activity.py"
Cohesion: 0.26
Nodes (5): test_cancelling_your_own_request(), test_declining_a_request_removes_it(), test_paying_a_request_deducts_funds_and_completes_it(), test_paying_a_request_needs_enough_balance(), test_request_money_creates_a_pending_request()

### Community 178 - "decide"
Cohesion: 0.22
Nodes (7): decide(), issue_body(), report_in(), test_decide(), test_decide_messages(), test_issue_body_keeps_the_report_between_markers(), test_pom_scan_markdown_flag_validation()

### Community 179 - "test_keyboard_and_responsive.py"
Cohesion: 0.31
Nodes (4): expect_no_horizontal_overflow(), test_every_page_fits_and_navigation_stays_reachable(), test_fill_demo_account_then_enter(), test_log_in_with_the_keyboard()

### Community 180 - "scan_page"
Cohesion: 0.32
Nodes (5): scan_page(), suggestions(), test_every_unique_suggestion_resolves_to_one_element(), test_scan_cleans_up_its_marker_attribute(), targets()

### Community 181 - "report.py"
Cohesion: 0.40
Nodes (3): _cell(), _code(), _stub()

### Community 182 - "test_financial_edge_cases.py"
Cohesion: 0.47
Nodes (3): test_amount_formats_that_are_accepted(), test_new_transfer_converts_consistently_across_pages(), test_paying_a_request_respects_the_limit()

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1150 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BasePage` connect `playwright_sync_api` to `SiteConfig`, `test_components.py`, `FeedPage`, `LoginPage`, `InventoryPage`, `.loc`, `.attempt_login`, `WalletPage`, `POM Automation with Playwright + pytest`, `.component_roots`, `ActivityPage`, `CheckboxesPage`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `DashboardPage` (e.g. with `dashboard_page()` and `ActivityPage`) actually correct?**
  _`DashboardPage` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_components.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10374149659863946 - nodes in this community are weakly interconnected._
- **Why does `SiteConfig` connect `SiteConfig` to `test_components.py`, `FeedPage`, `verify.py`, `states.py`, `LoginPage`, `.attempt_login`, `site_config`, `fintech/conftest.py`, `._state_for`, `ActivityPage`, `test_keyboard_and_responsive.py`, `test_users.py`, `test_cross_page_flows.py`, `playwright_sync_api`, `config.py`, `pytest`, `CheckboxesPage`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_states.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1024390243902439 - nodes in this community are weakly interconnected._