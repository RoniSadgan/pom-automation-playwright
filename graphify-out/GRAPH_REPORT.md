# Graph Report - pom_automation_playwright  (2026-12-12)

## Corpus Check
- 117 files · ~45,410 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 1, .css 1)

## Summary
- 2542 nodes · 5060 edges · 196 communities (172 shown, 24 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 554 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cbf54d7f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_components.py
- test_states.py
- FeedPage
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
- .post_card
- locators
- cart_badge
- locators
- image
- .create_post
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
- value
- steps
- test_verify.py
- SettingsPage
- CheckoutOverviewPage
- title
- LocatorSpec
- name
- scanner/__init__.py
- CartPage
- test_layout.py
- InventoryPage
- locators
- name
- test_sorting.py
- .component_roots
- states.py
- test_drift.py
- ProductPage
- Gh
- CheckoutInfoPage
- server.py
- app.js
- strategy
- nav_feed_link
- mocksocial/conftest.py
- .product
- item_in_cart
- locators
- failing_gh
- pages
- post_char_count
- tags
- ._all_items
- test_char_counters.py
- comment_error
- post_error
- locators
- locators
- locators
- comment_list
- current_user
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
- post_avatar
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
- trending_card
- post_time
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
- cart
- product
- playwright_sync_api
- image
- locators
- ignore

## God Nodes (most connected - your core abstractions)
1. `FeedPage` - 99 edges
2. `InventoryPage` - 95 edges
3. `SiteConfig` - 86 edges
4. `LocatorSpec` - 76 edges
5. `BasePage` - 43 edges
6. `SettingsPage` - 41 edges
7. `Finding` - 33 edges
8. `CartPage` - 30 edges
9. `CheckoutOverviewPage` - 29 edges
10. `load_components()` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `Components (repeated cards and rows)` --references--> `BasePage`  [INFERRED]
  README.md → framework/base_page.py
- `Conventions` --references--> `InventoryItem`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `BaseComponent`  [INFERRED]
  CLAUDE.md → framework/base_component.py
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py

## Import Cycles
- None detected.

## Communities (196 total, 24 thin omitted)

### Community 0 - "test_components.py"
Cohesion: 0.05
Nodes (55): load_components(), _read(), _belongs(), cluster_siblings(), _features(), similarity(), apply_fixes(), _flow() (+47 more)

### Community 1 - "test_states.py"
Cohesion: 0.07
Nodes (43): State, run_scan(), write_locator_file(), run_steps(), StateError, _value(), fake_site(), _kinds() (+35 more)

### Community 2 - "FeedPage"
Cohesion: 0.16
Nodes (11): FeedPage, test_a_tag_enters_trending_once_it_leads(), test_post_without_hashtags_has_no_tags(), test_seed_trending_is_ordered_by_count_then_name(), test_tags_are_parsed_from_the_post(), test_empty_feed_shows_no_posts_or_trending(), test_navigation_marks_the_current_page(), test_sign_out_from_settings_locks_every_page() (+3 more)

### Community 3 - "test_drift.py"
Cohesion: 0.18
Nodes (13): _cell(), _code(), markdown_summary(), render_markdown(), _report(), test_json_marks_drift_per_finding_and_honours_strict(), test_json_marks_fixed_findings(), test_markdown_after_fix() (+5 more)

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (32): attribute, dynamic, state, strategy, unique, value, name, strategy (+24 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (31): strategy, value, dynamic, state, strategy, unique, value, ignore (+23 more)

### Community 6 - "render.py"
Cohesion: 0.09
Nodes (21): component_class_name(), main(), class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators() (+13 more)

### Community 7 - ".cart_badge"
Cohesion: 0.24
Nodes (4): test_adding_a_product_updates_cart_badge(), test_removing_a_product_updates_cart_badge(), test_reset_app_state_after_sorting_keeps_the_sort(), test_reset_app_state_empties_the_cart()

### Community 8 - "heading"
Cohesion: 0.08
Nodes (23): strategy, value, dynamic, state, strategy, unique, value, name (+15 more)

### Community 9 - "playwright_sync_api"
Cohesion: 0.10
Nodes (5): BaseComponent, BasePage, _cached_components(), _cached_locators(), component_def()

### Community 10 - ".attempt_login"
Cohesion: 0.13
Nodes (5): inventory_page(), login_page(), LoginPage, test_login_page_loads(), test_invalid_login_shows_error()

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
Nodes (15): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), resolve_value(), log_in(), log_in() (+7 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.22
Nodes (4): create_storage_state(), login_hook(), main(), state_path()

### Community 30 - "CheckboxesPage"
Cohesion: 0.16
Nodes (6): checkboxes_page(), login_page(), CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+26 more)

### Community 32 - "SiteConfig"
Cohesion: 0.12
Nodes (16): SiteConfig, verify_targets(), test_demo_user_lands_on_feed(), test_email_is_trimmed_before_sign_in(), test_missing_credentials_are_required(), test_password_is_not_trimmed(), test_sign_out_returns_to_login(), test_signed_in_user_skips_the_login_page() (+8 more)

### Community 33 - "locators"
Cohesion: 0.12
Nodes (16): attribute, strategy, unique, value, locators, cart_link, menu_button, sort_select (+8 more)

### Community 34 - "components.py"
Cohesion: 0.06
Nodes (27): build_slots(), hits(), _component_name(), describe_instances(), find_components(), _find_groups(), _free(), hits_per_instance() (+19 more)

### Community 35 - "verify.py"
Cohesion: 0.08
Nodes (29): ComponentDef, LocatorEntry, parse_ignore(), _better_locator(), _check_in_state(), check_page_object(), _check_slot(), _check_slot_in_state() (+21 more)

### Community 36 - "Locator"
Cohesion: 0.16
Nodes (3): InventoryItem, test_about_links_to_sauce_labs(), test_menu_opens_and_closes()

### Community 37 - ".post_card"
Cohesion: 0.12
Nodes (12): test_unsent_draft_and_its_count_are_dropped_on_reload(), test_add_comment(), test_comments_survive_reload(), test_empty_comment_is_rejected(), test_first_comment_on_a_new_post(), test_seed_comments_show_author_time_and_text(), test_likes_and_comment_tags_do_not_change_trending(), test_enter_on_an_empty_comment_shows_the_error_and_keeps_focus() (+4 more)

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

### Community 43 - ".create_post"
Cohesion: 0.13
Nodes (14): test_post_counter_counts_whitespace_but_post_is_trimmed(), test_post_counter_follows_typing_and_deleting(), test_empty_post_is_rejected(), test_new_post_appears_first(), test_new_post_gets_badges_and_updates_sidebars(), test_posts_and_likes_survive_reload(), test_seed_posts_come_from_several_users(), test_enter_in_the_composer_adds_a_line_instead_of_posting() (+6 more)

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
Cohesion: 0.09
Nodes (4): Comment, PostCard, TrendingTag, test_like_toggles_and_updates_count()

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
Cohesion: 0.12
Nodes (5): LoginPage, SecurePage, test_login_page_loads(), test_invalid_login_shows_error(), test_secure_page_loads()

### Community 57 - "mocksocial.yaml"
Cohesion: 0.06
Nodes (36): click, fill, base_url, strategy, value, default_user, click, click (+28 more)

### Community 58 - "locators"
Cohesion: 0.07
Nodes (29): attribute, strategy, unique, value, attribute, strategy, unique, value (+21 more)

### Community 59 - "locators"
Cohesion: 0.07
Nodes (29): attribute, strategy, unique, value, attribute, strategy, unique, value (+21 more)

### Community 60 - "scanner/cli.py"
Cohesion: 0.17
Nodes (12): main(), PageOpener, run_verify(), _line(), property_stubs(), render_json(), render_text(), _stub() (+4 more)

### Community 61 - "value"
Cohesion: 0.15
Nodes (13): value, attribute, fallbacks, strategy, unique, value, like_label, new_post_form (+5 more)

### Community 62 - "steps"
Cohesion: 0.10
Nodes (20): description, inputs, python-version, name, default, description, runs, steps (+12 more)

### Community 63 - "test_verify.py"
Cohesion: 0.18
Nodes (13): load_locators(), drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments(), test_fix_without_changes_leaves_file_untouched(), test_more_stable_locator_is_reported_as_changed(), test_new_interactive_element_is_reported() (+5 more)

### Community 64 - "SettingsPage"
Cohesion: 0.14
Nodes (14): SettingsPage, test_longest_name_and_bio_are_capped_saved_and_shown(), test_longest_unbroken_name_does_not_overflow(), test_settings_form_fits_small_and_large_screens(), background(), test_bio_shows_on_the_feed_profile_card(), test_blank_display_name_falls_back_to_the_default(), test_dark_theme_applies_on_save_and_on_other_pages() (+6 more)

### Community 66 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 67 - "LocatorSpec"
Cohesion: 0.09
Nodes (17): LocatorSpec, scan_page(), clean_name(), content_based(), suggestions(), test_clean_name_strips_icon_glyphs(), test_every_unique_suggestion_resolves_to_one_element(), test_label_is_a_fallback_and_generated_ids_are_skipped() (+9 more)

### Community 68 - "name"
Cohesion: 0.10
Nodes (21): components, trending_tag, attribute, fallbacks, strategy, unique, value, strategy (+13 more)

### Community 69 - "scanner/__init__.py"
Cohesion: 0.23
Nodes (5): ensure_on_page(), _normalise(), RedirectedError, test_redirect_to_login_raises(), test_same_page_passes_ignoring_query_and_trailing_slash()

### Community 71 - "test_layout.py"
Cohesion: 0.26
Nodes (5): has_horizontal_scroll(), test_desktop_shows_profile_and_trending(), test_long_unbroken_text_wraps_on_mobile(), test_mobile_is_one_column_and_usable(), test_feed_columns_at_breakpoints()

### Community 72 - "InventoryPage"
Cohesion: 0.22
Nodes (13): InventoryPage, test_cart_lists_added_products_with_price_and_quantity(), test_cart_survives_a_page_reload(), test_continue_shopping_keeps_the_cart(), test_empty_cart_has_no_items_or_badge(), test_removing_from_the_cart_page(), test_removing_in_the_cart_restores_add_to_cart_on_inventory(), test_cancel_on_checkout_info_returns_to_the_cart() (+5 more)

### Community 73 - "locators"
Cohesion: 0.08
Nodes (29): attribute, strategy, unique, value, attribute, strategy, unique, value (+21 more)

### Community 74 - "name"
Cohesion: 0.11
Nodes (19): attribute, fallbacks, strategy, unique, value, name, brand_link, nav_settings_link (+11 more)

### Community 75 - "test_sorting.py"
Cohesion: 0.13
Nodes (6): test_checkout_with_an_empty_cart_completes_with_zero_totals(), test_returning_from_details_resets_the_sort_order(), test_adding_after_sorting_adds_the_product_shown(), test_sort_by_name_a_to_z_restores_the_default_order(), test_sort_by_price_high_to_low(), test_sorting_keeps_items_in_the_cart()

### Community 77 - "states.py"
Cohesion: 0.07
Nodes (21): _entry(), component_members(), plural(), clear_marks(), collect_elements(), _role_and_name(), ComponentSuggestion, LocatorSuggestion (+13 more)

### Community 78 - "test_drift.py"
Cohesion: 0.11
Nodes (17): decide(), GhError, issue_body(), load_reports(), main(), report_in(), Status, status_of() (+9 more)

### Community 80 - "Gh"
Cohesion: 0.23
Nodes (13): Action, Gh, Issue, sync(), calls(), set_issues(), test_gh_actions(), test_gh_create_makes_sure_the_label_exists_and_sends_the_body_on_stdin() (+5 more)

### Community 82 - "server.py"
Cohesion: 0.15
Nodes (3): Handler, main(), start()

### Community 83 - "app.js"
Cohesion: 0.38
Nodes (13): initFeed(), render(), renderComment(), renderPost(), renderSidebars(), initHeader(), initials(), initLogin() (+5 more)

### Community 84 - "strategy"
Cohesion: 0.34
Nodes (14): fallbacks, fallbacks, fallbacks, fallbacks, name, strategy, value, fallbacks (+6 more)

### Community 85 - "nav_feed_link"
Cohesion: 0.33
Nodes (6): nav_feed_link, attribute, fallbacks, strategy, unique, value

### Community 86 - "mocksocial/conftest.py"
Cohesion: 0.22
Nodes (4): feed_page(), login_page(), mocksocial_server(), settings_page()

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
Cohesion: 0.28
Nodes (4): failing_gh(), fake_gh(), report_files(), test_gh_errors_carry_what_gh_printed()

### Community 91 - "pages"
Cohesion: 0.22
Nodes (9): auth, path, click, path, states, pages, checkout_complete, login (+1 more)

### Community 92 - "post_char_count"
Cohesion: 0.33
Nodes (6): post_char_count, attribute, fallbacks, strategy, unique, value

### Community 93 - "tags"
Cohesion: 0.33
Nodes (6): tags, attribute, optional, strategy, unique, value

### Community 95 - "test_char_counters.py"
Cohesion: 0.40
Nodes (3): test_comment_at_the_200_limit(), test_comment_counter_keeps_a_rejected_draft_and_resets_after_sending(), test_post_at_the_280_limit()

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

### Community 101 - "comment_list"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, comment_list

### Community 102 - "current_user"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, current_user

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

### Community 130 - "post_avatar"
Cohesion: 0.40
Nodes (5): post_avatar, attribute, strategy, unique, value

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

### Community 142 - "trending_card"
Cohesion: 0.40
Nodes (5): trending_card, attribute, strategy, unique, value

### Community 145 - "post_time"
Cohesion: 0.40
Nodes (5): post_time, attribute, strategy, unique, value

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

### Community 194 - "playwright_sync_api"
Cohesion: 0.10
Nodes (6): log_in(), LoginPage, test_feed_page_loads(), test_login_page_loads(), test_settings_page_loads(), test_inventory_page_loads()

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1219 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BasePage` connect `playwright_sync_api` to `SiteConfig`, `SettingsPage`, `playwright_sync_api`, `FeedPage`, `CheckoutOverviewPage`, `test_components.py`, `CartPage`, `InventoryPage`, `.attempt_login`, `site_config`, `.component_roots`, `ProductPage`, `CheckoutInfoPage`, `CheckoutCompletePage`, `playwright_sync_api`, `CheckboxesPage`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 44 inferred relationships involving `FeedPage` (e.g. with `feed_page()` and `SettingsPage`) actually correct?**
  _`FeedPage` has 44 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_components.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05238095238095238 - nodes in this community are weakly interconnected._
- **Why does `SiteConfig` connect `SiteConfig` to `test_components.py`, `test_states.py`, `playwright_sync_api`, `verify.py`, `FeedPage`, `test_layout.py`, `playwright_sync_api`, `.attempt_login`, `site_config`, `states.py`, `._state_for`, `test_users.py`, `mocksocial/conftest.py`, `playwright_sync_api`, `config.py`, `scanner/cli.py`, `framework/auth.py`, `CheckboxesPage`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `InventoryPage` (e.g. with `Conventions` and `Design decisions`) actually correct?**
  _`InventoryPage` has 41 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_states.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07192460317460317 - nodes in this community are weakly interconnected._