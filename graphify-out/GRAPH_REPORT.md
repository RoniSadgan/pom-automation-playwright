# Graph Report - pom_automation_playwright  (2026-12-12)

## Corpus Check
- 111 files · ~43,563 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 1, .css 1)

## Summary
- 2464 nodes · 4754 edges · 202 communities (174 shown, 28 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 390 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fb033739`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_components.py
- test_states.py
- .loc
- test_drift.py
- login_button
- login_button
- render.py
- .cart_badge
- heading
- playwright_sync_api
- .attempt_login
- site_config
- users
- pages
- checkboxes.yaml
- pom-automation-playwright
- config.py
- locators
- framework/auth.py
- CheckboxesPage
- with
- SiteConfig
- locators
- components.py
- verify.py
- Locator
- states.py
- render.py
- locators
- cart_badge
- locators
- image
- FeedPage
- CLAUDE.md
- locators
- steps
- ._state_for
- description
- CheckoutCompletePage
- test_users.py
- .loc
- remove_button
- locators
- name
- price
- playwright_sync_api
- mocksocial.yaml
- locators
- locators
- scanner/cli.py
- strategy
- steps
- test_verify.py
- SettingsPage
- CheckoutOverviewPage
- title
- LocatorSpec
- name
- scanner/__init__.py
- CartPage
- apply_fixes
- InventoryPage
- locators
- name
- test_sorting.py
- open_page
- states.py
- drift_issue.py
- ProductPage
- Gh
- CheckoutInfoPage
- server.py
- app.js
- strategy
- Path
- mocksocial/conftest.py
- .product
- item_in_cart
- locators
- failing_gh
- pages
- load_components
- similarity
- ._all_items
- load_ignore
- comment_error
- post_error
- locators
- locators
- locators
- .resolve
- scan_page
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
- test_menu.py
- saucedemo.yaml
- click
- inventory
- comment_button
- comment_input
- like_button
- nav_settings_link
- post_author_badge
- post_body
- post_handle
- post_input
- post_list
- profile_bio
- profile_like_count
- profile_name_heading
- profile_post_count
- sign_out_button
- checkout_info
- composer_avatar
- like_count
- post_author
- post_time
- profile_avatar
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
- inventory_page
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
- cart
- product
- test_feed_smoke.py
- test_settings_smoke.py
- image
- locators
- ignore
- test_inventory_smoke.py

## God Nodes (most connected - your core abstractions)
1. `InventoryPage` - 95 edges
2. `SiteConfig` - 77 edges
3. `LocatorSpec` - 76 edges
4. `FeedPage` - 63 edges
5. `BasePage` - 43 edges
6. `Finding` - 33 edges
7. `SettingsPage` - 30 edges
8. `CartPage` - 30 edges
9. `LoginPage` - 29 edges
10. `CheckoutOverviewPage` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `Components (repeated cards and rows)` --references--> `BasePage`  [INFERRED]
  README.md → framework/base_page.py
- `Conventions` --references--> `InventoryItem`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `BaseComponent`  [INFERRED]
  CLAUDE.md → framework/base_component.py

## Import Cycles
- None detected.

## Communities (202 total, 28 thin omitted)

### Community 0 - "test_components.py"
Cohesion: 0.12
Nodes (29): _classes(), generated(), locator_file(), product(), scan(), test_card_elements_leave_the_flat_list_and_small_repeats_stay(), test_component_drift_is_reported_per_instance_and_fixed(), test_component_ignore_stops_suggestions() (+21 more)

### Community 1 - "test_states.py"
Cohesion: 0.15
Nodes (15): State, fake_site(), _kinds(), test_a_failing_state_is_drift_and_names_what_was_not_checked(), test_a_state_ending_on_another_page_fails(), test_a_state_missing_from_the_config_warns_and_falls_back(), test_bad_state_config_is_rejected(), test_bad_steps_name_the_state_and_step() (+7 more)

### Community 3 - "test_drift.py"
Cohesion: 0.16
Nodes (20): Issue, markdown_summary(), render_markdown(), set_issues(), _report(), test_decide_messages(), test_gh_finds_the_open_issue(), test_json_marks_drift_per_finding_and_honours_strict() (+12 more)

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (32): attribute, dynamic, state, strategy, unique, value, name, strategy (+24 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (31): strategy, value, dynamic, state, strategy, unique, value, ignore (+23 more)

### Community 6 - "render.py"
Cohesion: 0.14
Nodes (14): class_name(), pick_key_locators(), generate(), sites_dir(), test_class_name(), test_existing_files_are_not_overwritten_without_force(), test_generates_valid_python(), test_key_locators_fall_back_to_first_unique() (+6 more)

### Community 7 - ".cart_badge"
Cohesion: 0.24
Nodes (4): test_adding_a_product_updates_cart_badge(), test_removing_a_product_updates_cart_badge(), test_reset_app_state_after_sorting_keeps_the_sort(), test_reset_app_state_empties_the_cart()

### Community 8 - "heading"
Cohesion: 0.08
Nodes (23): strategy, value, dynamic, state, strategy, unique, value, name (+15 more)

### Community 9 - "playwright_sync_api"
Cohesion: 0.11
Nodes (4): BasePage, _cached_components(), _cached_locators(), component_def()

### Community 10 - ".attempt_login"
Cohesion: 0.19
Nodes (3): LoginPage, test_login_page_loads(), test_invalid_login_shows_error()

### Community 11 - "site_config"
Cohesion: 0.07
Nodes (22): Environment, logged_in_page(), login_as(), open_as(), site_config(), _site_from_path(), storage_state_for(), get() (+14 more)

### Community 12 - "users"
Cohesion: 0.15
Nodes (13): username, username, username, username, username, users, error, locked_out (+5 more)

### Community 13 - "pages"
Cohesion: 0.07
Nodes (29): from, steps, click, fill, base_url, default_user, target, value (+21 more)

### Community 14 - "checkboxes.yaml"
Cohesion: 0.20
Nodes (9): strategy, unique, value, ignore, locators, checkboxes, page, scanned_at (+1 more)

### Community 27 - "config.py"
Cohesion: 0.10
Nodes (14): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), resolve_value(), log_in(), config_dir() (+6 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.18
Nodes (5): create_storage_state(), login_hook(), main(), state_path(), main()

### Community 30 - "CheckboxesPage"
Cohesion: 0.23
Nodes (4): CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+26 more)

### Community 32 - "SiteConfig"
Cohesion: 0.09
Nodes (11): SiteConfig, log_in(), login_page(), LoginPage, test_login_page_loads(), test_demo_user_lands_on_feed(), test_sign_out_returns_to_login(), test_use_demo_account_fills_the_form() (+3 more)

### Community 33 - "locators"
Cohesion: 0.12
Nodes (16): attribute, strategy, unique, value, locators, cart_link, menu_button, sort_select (+8 more)

### Community 34 - "components.py"
Cohesion: 0.10
Nodes (17): build_slots(), hits(), _component_name(), describe_instances(), find_components(), _find_groups(), _free(), hits_per_instance() (+9 more)

### Community 35 - "verify.py"
Cohesion: 0.09
Nodes (29): ComponentDef, LocatorEntry, choose_locator(), _line(), _better_locator(), _check_in_state(), check_page_object(), _check_slot() (+21 more)

### Community 36 - "Locator"
Cohesion: 0.16
Nodes (3): InventoryItem, test_about_links_to_sauce_labs(), test_menu_opens_and_closes()

### Community 37 - "states.py"
Cohesion: 0.13
Nodes (12): run_scan(), _free(), load_targets(), locate(), run_steps(), scan_states(), StateError, Targets (+4 more)

### Community 38 - "render.py"
Cohesion: 0.25
Nodes (8): plural(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, _write(), test_generated_component_documents_optional_properties(), test_plural()

### Community 39 - "locators"
Cohesion: 0.12
Nodes (16): name, strategy, unique, value, inventory_item, ignore, locators, matches (+8 more)

### Community 40 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 41 - "locators"
Cohesion: 0.05
Nodes (50): attribute, strategy, unique, value, attribute, fallbacks, strategy, unique (+42 more)

### Community 42 - "image"
Cohesion: 0.42
Nodes (10): fallbacks, fallbacks, fallbacks, name, strategy, value, fallbacks, fallbacks (+2 more)

### Community 43 - "FeedPage"
Cohesion: 0.10
Nodes (12): FeedPage, test_add_comment(), test_comments_survive_reload(), test_empty_comment_is_rejected(), test_first_comment_on_a_new_post(), test_seed_comments_show_author_time_and_text(), test_empty_post_is_rejected(), test_like_toggles_and_updates_count() (+4 more)

### Community 44 - "CLAUDE.md"
Cohesion: 0.29
Nodes (5): Commands, Conventions, graphify, Hooks, Project overview

### Community 45 - "locators"
Cohesion: 0.25
Nodes (7): components, ignore, attribute, strategy, value, page, url

### Community 46 - "steps"
Cohesion: 0.05
Nodes (47): name, outputs, permissions, runs-on, steps, concurrency, cancel-in-progress, group (+39 more)

### Community 48 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 50 - "test_users.py"
Cohesion: 0.21
Nodes (9): inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast(), test_sort_by_name_z_to_a(), test_sort_by_price_low_to_high(), test_user_can_log_in() (+1 more)

### Community 51 - ".loc"
Cohesion: 0.07
Nodes (6): BaseComponent, Comment, PostCard, TrendingTag, has_horizontal_scroll(), test_mobile_is_one_column_and_usable()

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
Cohesion: 0.08
Nodes (10): log_in(), checkboxes_page(), login_page(), LoginPage, SecurePage, test_login_page_loads(), test_invalid_login_shows_error(), test_logout_returns_to_login() (+2 more)

### Community 57 - "mocksocial.yaml"
Cohesion: 0.06
Nodes (36): click, fill, base_url, strategy, value, default_user, click, click (+28 more)

### Community 58 - "locators"
Cohesion: 0.07
Nodes (29): attribute, attribute, strategy, unique, value, strategy, unique, value (+21 more)

### Community 59 - "locators"
Cohesion: 0.07
Nodes (30): attribute, strategy, unique, value, attribute, strategy, unique, value (+22 more)

### Community 60 - "scanner/cli.py"
Cohesion: 0.14
Nodes (13): main(), PageOpener, run_verify(), verify_targets(), _cell(), _code(), property_stubs(), render_json() (+5 more)

### Community 61 - "strategy"
Cohesion: 0.09
Nodes (26): attribute, fallbacks, strategy, unique, value, strategy, value, attribute (+18 more)

### Community 62 - "steps"
Cohesion: 0.10
Nodes (20): description, inputs, python-version, name, default, description, runs, steps (+12 more)

### Community 63 - "test_verify.py"
Cohesion: 0.19
Nodes (12): drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments(), test_fix_without_changes_leaves_file_untouched(), test_more_stable_locator_is_reported_as_changed(), test_new_interactive_element_is_reported(), test_page_object_using_unknown_locator_is_drift() (+4 more)

### Community 64 - "SettingsPage"
Cohesion: 0.19
Nodes (4): SettingsPage, test_display_name_is_used_for_new_posts(), test_preview_follows_the_display_name(), test_settings_persist_after_reload()

### Community 66 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 67 - "LocatorSpec"
Cohesion: 0.07
Nodes (25): LocatorSpec, _slot_candidates(), ElementInfo, build_candidates(), clean_name(), element_name(), is_interactive(), content_based() (+17 more)

### Community 68 - "name"
Cohesion: 0.12
Nodes (22): matches, root, components, comment, trending_tag, name, attribute, fallbacks (+14 more)

### Community 69 - "scanner/__init__.py"
Cohesion: 0.18
Nodes (5): ensure_on_page(), _normalise(), RedirectedError, test_redirect_to_login_raises(), test_same_page_passes_ignoring_query_and_trailing_slash()

### Community 71 - "apply_fixes"
Cohesion: 0.17
Nodes (8): apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_optional(), _set_spec(), _target(), _yaml()

### Community 72 - "InventoryPage"
Cohesion: 0.22
Nodes (13): InventoryPage, test_cart_lists_added_products_with_price_and_quantity(), test_cart_survives_a_page_reload(), test_continue_shopping_keeps_the_cart(), test_empty_cart_has_no_items_or_badge(), test_removing_from_the_cart_page(), test_removing_in_the_cart_restores_add_to_cart_on_inventory(), test_cancel_on_checkout_info_returns_to_the_cart() (+5 more)

### Community 73 - "locators"
Cohesion: 0.10
Nodes (21): attribute, strategy, unique, value, attribute, strategy, unique, value (+13 more)

### Community 74 - "name"
Cohesion: 0.11
Nodes (19): attribute, fallbacks, strategy, unique, value, name, brand_link, nav_feed_link (+11 more)

### Community 75 - "test_sorting.py"
Cohesion: 0.13
Nodes (6): test_checkout_with_an_empty_cart_completes_with_zero_totals(), test_returning_from_details_resets_the_sort_order(), test_adding_after_sorting_adds_the_product_shown(), test_sort_by_name_a_to_z_restores_the_default_order(), test_sort_by_price_high_to_low(), test_sorting_keeps_items_in_the_cart()

### Community 76 - "open_page"
Cohesion: 0.16
Nodes (11): _load_site(), login_page(), open_page(), _opener(), open_(), _scan_to_file(), scanned(), scanned_once() (+3 more)

### Community 77 - "states.py"
Cohesion: 0.09
Nodes (14): component_class_name(), component_members(), clear_marks(), collect_elements(), _role_and_name(), ComponentSuggestion, LocatorSuggestion, ScanResult (+6 more)

### Community 78 - "drift_issue.py"
Cohesion: 0.19
Nodes (11): Action, decide(), issue_body(), load_reports(), main(), report_in(), Status, status_of() (+3 more)

### Community 80 - "Gh"
Cohesion: 0.16
Nodes (9): Gh, GhError, calls(), test_decide(), test_gh_actions(), test_gh_create_makes_sure_the_label_exists_and_sends_the_body_on_stdin(), test_pom_scan_markdown_flag_validation(), test_sync_dry_run_only_reads() (+1 more)

### Community 82 - "server.py"
Cohesion: 0.15
Nodes (3): Handler, main(), start()

### Community 83 - "app.js"
Cohesion: 0.38
Nodes (13): initFeed(), render(), renderComment(), renderPost(), renderSidebars(), initHeader(), initials(), initLogin() (+5 more)

### Community 84 - "strategy"
Cohesion: 0.34
Nodes (14): fallbacks, fallbacks, fallbacks, fallbacks, name, strategy, value, fallbacks (+6 more)

### Community 85 - "Path"
Cohesion: 0.28
Nodes (11): write_locator_file(), _scan_with_states(), test_dynamic_entries_round_trip_and_are_named_apart(), test_elements_revealed_in_a_state_are_dynamic(), test_every_state_runs_and_an_element_is_reported_once(), test_findings_are_added_to_the_scan_and_written(), test_from_state_without_a_locator_file_names_the_missing_locator(), test_state_after_a_full_page_reload() (+3 more)

### Community 86 - "mocksocial/conftest.py"
Cohesion: 0.21
Nodes (3): feed_page(), mocksocial_server(), settings_page()

### Community 87 - ".product"
Cohesion: 0.20
Nodes (4): test_add_to_cart_from_details(), test_cart_link_on_details_opens_the_cart(), test_details_match_the_inventory_card(), test_remove_from_details_for_a_product_added_on_inventory()

### Community 88 - "item_in_cart"
Cohesion: 0.20
Nodes (10): auth, path, states, from, steps, checkout_overview, item_in_cart, click (+2 more)

### Community 89 - "locators"
Cohesion: 0.20
Nodes (9): attribute, strategy, unique, value, locators, current_user, page, scanned_at (+1 more)

### Community 90 - "failing_gh"
Cohesion: 0.24
Nodes (5): failing_gh(), fake_gh(), report_files(), test_gh_errors_carry_what_gh_printed(), test_sync_command_reports_gh_errors_without_a_traceback()

### Community 91 - "pages"
Cohesion: 0.22
Nodes (9): auth, path, click, path, states, pages, checkout_complete, login (+1 more)

### Community 92 - "load_components"
Cohesion: 0.33
Nodes (6): load_components(), load_locators(), _read(), test_locator_file_round_trips_components(), test_optional_locators_round_trip(), test_page_object_component_classes_are_checked()

### Community 93 - "similarity"
Cohesion: 0.28
Nodes (7): _belongs(), cluster_siblings(), _features(), similarity(), _sibling(), test_cluster_siblings(), test_similarity_is_jaccard_of_paths_and_root_classes()

### Community 95 - "load_ignore"
Cohesion: 0.25
Nodes (4): _entry(), parse_ignore(), load_ignore(), test_without_replay_dynamic_entries_are_only_excused()

### Community 96 - "comment_error"
Cohesion: 0.25
Nodes (8): attribute, dynamic, fallbacks, state, strategy, unique, value, comment_error

### Community 97 - "post_error"
Cohesion: 0.25
Nodes (8): post_error, attribute, dynamic, fallbacks, state, strategy, unique, value

### Community 98 - "locators"
Cohesion: 0.25
Nodes (7): ignore, attribute, strategy, value, locators, page, url

### Community 99 - "locators"
Cohesion: 0.25
Nodes (7): ignore, attribute, strategy, value, locators, page, url

### Community 100 - "locators"
Cohesion: 0.25
Nodes (7): ignore, attribute, strategy, value, locators, page, url

### Community 102 - "scan_page"
Cohesion: 0.38
Nodes (4): scan_page(), suggestions(), test_every_unique_suggestion_resolves_to_one_element(), test_scan_cleans_up_its_marker_attribute()

### Community 103 - "settings_status"
Cohesion: 0.29
Nodes (7): settings_status, attribute, dynamic, state, strategy, unique, value

### Community 104 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 105 - "cart_item_names"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_names

### Community 106 - "cart_item_prices"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_prices

### Community 107 - "cart_item_quantities"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_quantities

### Community 108 - "cart_items"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_items

### Community 109 - "remove_buttons"
Cohesion: 0.29
Nodes (7): remove_buttons, dynamic, name, state, strategy, unique, value

### Community 110 - "error_close_button"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, error_close_button

### Community 111 - "error_message"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, error_message

### Community 112 - "cart_item_names"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_names

### Community 113 - "cart_item_prices"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_prices

### Community 114 - "cart_item_quantities"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_item_quantities

### Community 115 - "cart_items"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_items

### Community 116 - "about_link"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, about_link

### Community 117 - "all_items_link"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, all_items_link

### Community 118 - "close_menu_button"
Cohesion: 0.29
Nodes (7): dynamic, name, state, strategy, unique, value, close_menu_button

### Community 119 - "logout_link"
Cohesion: 0.29
Nodes (7): logout_link, attribute, dynamic, state, strategy, unique, value

### Community 120 - "reset_app_state_link"
Cohesion: 0.29
Nodes (7): reset_app_state_link, attribute, dynamic, state, strategy, unique, value

### Community 121 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 122 - "remove_button"
Cohesion: 0.29
Nodes (7): remove_button, attribute, dynamic, state, strategy, unique, value

### Community 124 - "saucedemo.yaml"
Cohesion: 0.33
Nodes (5): base_url, default_user, password, default, env

### Community 125 - "click"
Cohesion: 0.40
Nodes (6): component, strategy, target, value, click, click

### Community 126 - "inventory"
Cohesion: 0.33
Nodes (6): auth, path, states, click, inventory, menu_open

### Community 127 - "comment_button"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, comment_button

### Community 128 - "comment_input"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, comment_input

### Community 129 - "like_button"
Cohesion: 0.33
Nodes (6): attribute, fallbacks, strategy, unique, value, like_button

### Community 130 - "nav_settings_link"
Cohesion: 0.33
Nodes (6): nav_settings_link, attribute, fallbacks, strategy, unique, value

### Community 131 - "post_author_badge"
Cohesion: 0.33
Nodes (6): post_author_badge, attribute, fallbacks, strategy, unique, value

### Community 132 - "post_body"
Cohesion: 0.33
Nodes (6): post_body, attribute, fallbacks, strategy, unique, value

### Community 133 - "post_handle"
Cohesion: 0.33
Nodes (6): post_handle, attribute, fallbacks, strategy, unique, value

### Community 134 - "post_input"
Cohesion: 0.33
Nodes (6): post_input, attribute, fallbacks, strategy, unique, value

### Community 135 - "post_list"
Cohesion: 0.33
Nodes (6): post_list, attribute, fallbacks, strategy, unique, value

### Community 136 - "profile_bio"
Cohesion: 0.33
Nodes (6): profile_bio, attribute, fallbacks, strategy, unique, value

### Community 137 - "profile_like_count"
Cohesion: 0.33
Nodes (6): profile_like_count, attribute, fallbacks, strategy, unique, value

### Community 138 - "profile_name_heading"
Cohesion: 0.33
Nodes (6): profile_name_heading, attribute, fallbacks, strategy, unique, value

### Community 139 - "profile_post_count"
Cohesion: 0.33
Nodes (6): profile_post_count, attribute, fallbacks, strategy, unique, value

### Community 140 - "sign_out_button"
Cohesion: 0.33
Nodes (6): sign_out_button, attribute, fallbacks, strategy, unique, value

### Community 141 - "checkout_info"
Cohesion: 0.40
Nodes (5): auth, path, states, checkout_info, missing_info

### Community 142 - "composer_avatar"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, composer_avatar

### Community 143 - "like_count"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, like_count

### Community 144 - "post_author"
Cohesion: 0.40
Nodes (5): post_author, attribute, strategy, unique, value

### Community 145 - "post_time"
Cohesion: 0.40
Nodes (5): post_time, attribute, strategy, unique, value

### Community 146 - "profile_avatar"
Cohesion: 0.40
Nodes (5): profile_avatar, attribute, strategy, unique, value

### Community 147 - "bio_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, bio_input

### Community 148 - "brand_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, brand_link

### Community 149 - "current_user_avatar"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, current_user_avatar

### Community 150 - "display_name_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, display_name_input

### Community 151 - "email_notifications_checkbox"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, email_notifications_checkbox

### Community 152 - "nav_feed_link"
Cohesion: 0.40
Nodes (5): nav_feed_link, attribute, strategy, unique, value

### Community 153 - "nav_settings_link"
Cohesion: 0.40
Nodes (5): nav_settings_link, attribute, strategy, unique, value

### Community 154 - "save_settings_button"
Cohesion: 0.40
Nodes (5): save_settings_button, attribute, strategy, unique, value

### Community 155 - "settings_avatar"
Cohesion: 0.40
Nodes (5): settings_avatar, attribute, strategy, unique, value

### Community 156 - "settings_form"
Cohesion: 0.40
Nodes (5): settings_form, attribute, strategy, unique, value

### Community 157 - "settings_preview_name"
Cohesion: 0.40
Nodes (5): settings_preview_name, attribute, strategy, unique, value

### Community 158 - "sign_out_button"
Cohesion: 0.40
Nodes (5): sign_out_button, attribute, strategy, unique, value

### Community 159 - "theme_select"
Cohesion: 0.40
Nodes (5): theme_select, attribute, strategy, unique, value

### Community 161 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 162 - "checkout_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, checkout_button

### Community 163 - "continue_shopping_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, continue_shopping_button

### Community 164 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 165 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 166 - "cancel_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cancel_button

### Community 167 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 168 - "continue_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, continue_button

### Community 169 - "strategy"
Cohesion: 0.60
Nodes (5): strategy, value, fallbacks, fallbacks, fallbacks

### Community 170 - "first_name_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, first_name_input

### Community 171 - "last_name_input"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, last_name_input

### Community 172 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 173 - "postal_code_input"
Cohesion: 0.40
Nodes (5): postal_code_input, attribute, strategy, unique, value

### Community 174 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 175 - "cancel_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cancel_button

### Community 176 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 177 - "finish_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, finish_button

### Community 178 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 179 - "payment_info"
Cohesion: 0.40
Nodes (5): payment_info, attribute, strategy, unique, value

### Community 180 - "shipping_info"
Cohesion: 0.40
Nodes (5): shipping_info, attribute, strategy, unique, value

### Community 181 - "subtotal_label"
Cohesion: 0.40
Nodes (5): subtotal_label, attribute, strategy, unique, value

### Community 182 - "tax_label"
Cohesion: 0.40
Nodes (5): tax_label, attribute, strategy, unique, value

### Community 183 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 184 - "total_label"
Cohesion: 0.40
Nodes (5): total_label, attribute, strategy, unique, value

### Community 185 - "add_to_cart_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, add_to_cart_button

### Community 186 - "back_to_products_button"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, back_to_products_button

### Community 187 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 188 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 189 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 190 - "name"
Cohesion: 0.40
Nodes (5): name, attribute, strategy, unique, value

### Community 191 - "price"
Cohesion: 0.40
Nodes (5): price, attribute, strategy, unique, value

### Community 192 - "cart"
Cohesion: 0.50
Nodes (4): auth, path, states, cart

### Community 193 - "product"
Cohesion: 0.50
Nodes (4): product, auth, path, states

### Community 196 - "image"
Cohesion: 0.50
Nodes (4): strategy, unique, value, image

### Community 197 - "locators"
Cohesion: 0.50
Nodes (3): locators, page, url

### Community 198 - "ignore"
Cohesion: 0.50
Nodes (4): ignore, attribute, strategy, value

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1202 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BasePage` connect `playwright_sync_api` to `SiteConfig`, `SettingsPage`, `.loc`, `CheckoutOverviewPage`, `test_components.py`, `CartPage`, `InventoryPage`, `.attempt_login`, `FeedPage`, `site_config`, `ProductPage`, `CheckoutCompletePage`, `CheckoutInfoPage`, `.loc`, `playwright_sync_api`, `CheckboxesPage`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `InventoryPage` (e.g. with `Conventions` and `Design decisions`) actually correct?**
  _`InventoryPage` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_components.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12311265969802555 - nodes in this community are weakly interconnected._
- **Why does `SiteConfig` connect `SiteConfig` to `test_components.py`, `playwright_sync_api`, `.attempt_login`, `site_config`, `config.py`, `framework/auth.py`, `CheckboxesPage`, `inventory_page`, `verify.py`, `states.py`, `._state_for`, `test_users.py`, `playwright_sync_api`, `scanner/cli.py`, `test_feed_smoke.py`, `test_settings_smoke.py`, `test_inventory_smoke.py`, `states.py`, `mocksocial/conftest.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Should `login_button` be split into smaller, more focused modules?**
  _Cohesion score 0.07196969696969698 - nodes in this community are weakly interconnected._