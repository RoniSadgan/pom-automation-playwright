# Graph Report - pom_automation_playwright  (2026-12-09)

## Corpus Check
- 63 files · ~15,257 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 767 nodes · 1436 edges · 54 communities (37 shown, 17 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 110 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b3111451`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_scanner.py
- the_internet/conftest.py
- .loc
- playwright_sync_api
- login_button
- login_button
- render.py
- inventory_items
- heading
- scanner/__init__.py
- test_users.py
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
- pytest
- sort_select
- base_page.py
- test_verify.py
- SiteConfig
- fix.py
- item_names
- item_prices
- cart_badge
- cart_link
- item_images
- menu_button
- title
- locators
- verify.py
- Finding
- config_dir
- .user
- verify_locator_file
- saucedemo/tests/test_login_smoke.py

## God Nodes (most connected - your core abstractions)
1. `SiteConfig` - 52 edges
2. `InventoryPage` - 35 edges
3. `LocatorSpec` - 34 edges
4. `load_site()` - 20 edges
5. `Finding` - 19 edges
6. `LoginPage` - 19 edges
7. `BasePage` - 18 edges
8. `LoginPage` - 18 edges
9. `ElementInfo` - 17 edges
10. `load_locators()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `_flow()` --uses--> `LocatorSpec`  [INFERRED]
  scanner/fix.py → framework/locator_spec.py
- `_set_spec()` --uses--> `LocatorSpec`  [INFERRED]
  scanner/fix.py → framework/locator_spec.py
- `Finding` --uses--> `LocatorSpec`  [INFERRED]
  scanner/verify.py → framework/locator_spec.py

## Import Cycles
- None detected.

## Communities (54 total, 17 thin omitted)

### Community 0 - "test_scanner.py"
Cohesion: 0.07
Nodes (26): clear_marks(), collect_elements(), _role_and_name(), scan_page(), ElementInfo, LocatorSuggestion, build_candidates(), choose_locator() (+18 more)

### Community 2 - ".loc"
Cohesion: 0.05
Nodes (10): BasePage, inventory_page(), login_page(), InventoryPage, LoginPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge() (+2 more)

### Community 3 - "playwright_sync_api"
Cohesion: 0.14
Nodes (3): log_in(), test_login_page_loads(), test_secure_page_loads()

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (31): attribute, dynamic, strategy, unique, value, name, strategy, value (+23 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (30): strategy, value, dynamic, strategy, unique, value, ignore, locators (+22 more)

### Community 6 - "render.py"
Cohesion: 0.12
Nodes (18): class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators(), _write(), generate() (+10 more)

### Community 7 - "inventory_items"
Cohesion: 0.33
Nodes (6): attribute, matches, strategy, unique, value, inventory_items

### Community 8 - "heading"
Cohesion: 0.09
Nodes (22): strategy, value, dynamic, strategy, unique, value, name, strategy (+14 more)

### Community 9 - "scanner/__init__.py"
Cohesion: 0.15
Nodes (6): ensure_on_page(), _normalise(), RedirectedError, fake_site(), test_redirect_to_login_raises(), test_same_page_passes_ignoring_query_and_trailing_slash()

### Community 10 - "test_users.py"
Cohesion: 0.21
Nodes (9): inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast(), test_sort_by_name_z_to_a(), test_sort_by_price_low_to_high(), test_user_can_log_in() (+1 more)

### Community 11 - "site_config"
Cohesion: 0.06
Nodes (23): Commands, Conventions, Environment, graphify, Hooks, Project overview, logged_in_page(), login_as() (+15 more)

### Community 12 - "users"
Cohesion: 0.08
Nodes (23): base_url, default_user, username, auth, path, username, pages, inventory (+15 more)

### Community 13 - "pages"
Cohesion: 0.12
Nodes (16): base_url, default_user, pages, checkboxes, login, secure, default, env (+8 more)

### Community 14 - "checkboxes.yaml"
Cohesion: 0.20
Nodes (9): strategy, unique, value, ignore, locators, checkboxes, page, scanned_at (+1 more)

### Community 27 - "config.py"
Cohesion: 0.16
Nodes (11): Credentials, load_site(), _parse_pages(), _parse_users(), _resolve(), log_in(), test_default_user_and_shared_password(), test_env_vars_override_defaults() (+3 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.18
Nodes (5): create_storage_state(), login_hook(), main(), state_path(), main()

### Community 30 - "CheckboxesPage"
Cohesion: 0.32
Nodes (3): CheckboxesPage, test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+27 more)

### Community 32 - "pytest"
Cohesion: 0.14
Nodes (3): site_config(), test_inventory_page_loads(), test_checkboxes_page_loads()

### Community 33 - "sort_select"
Cohesion: 0.22
Nodes (9): name, strategy, value, sort_select, attribute, fallbacks, strategy, unique (+1 more)

### Community 34 - "base_page.py"
Cohesion: 0.19
Nodes (3): _cached_locators(), load_locators(), load_ignore()

### Community 35 - "test_verify.py"
Cohesion: 0.17
Nodes (12): LocatorSpec, drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments(), test_fix_without_changes_leaves_file_untouched(), test_more_stable_locator_is_reported_as_changed(), test_new_interactive_element_is_reported() (+4 more)

### Community 36 - "SiteConfig"
Cohesion: 0.17
Nodes (7): SiteConfig, main(), PageOpener, run_scan(), run_verify(), verify_targets(), write_locator_file()

### Community 37 - "fix.py"
Cohesion: 0.20
Nodes (6): apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_spec(), _yaml()

### Community 38 - "item_names"
Cohesion: 0.33
Nodes (6): attribute, matches, strategy, unique, value, item_names

### Community 39 - "item_prices"
Cohesion: 0.33
Nodes (6): attribute, matches, strategy, unique, value, item_prices

### Community 40 - "cart_badge"
Cohesion: 0.33
Nodes (6): attribute, dynamic, strategy, unique, value, cart_badge

### Community 41 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 42 - "item_images"
Cohesion: 0.40
Nodes (5): matches, strategy, unique, value, item_images

### Community 43 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 44 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 45 - "locators"
Cohesion: 0.25
Nodes (7): ignore, attribute, strategy, value, locators, page, url

### Community 46 - "verify.py"
Cohesion: 0.24
Nodes (9): LocatorEntry, _better_locator(), _free_name(), _new_elements(), _rank(), _scan_ids(), _verify(), verify_page() (+1 more)

### Community 47 - "Finding"
Cohesion: 0.25
Nodes (8): _line(), property_stubs(), render_json(), render_text(), Finding, PageReport, test_list_size_change_and_absent_dynamic_entry_are_info_only(), test_report_text()

### Community 50 - ".user"
Cohesion: 0.17
Nodes (6): test_invalid_login_shows_error(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), test_invalid_login_shows_error(), test_logout_returns_to_login(), test_valid_login_reaches_secure_area()

### Community 51 - "verify_locator_file"
Cohesion: 0.27
Nodes (7): check_page_object(), find_page_object(), _loc_names(), _page_name(), PageObjectInfo, verify_locator_file(), test_page_object_using_unknown_locator_is_drift()

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 364 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `pytest`, `the_internet/conftest.py`, `.loc`, `base_page.py`, `playwright_sync_api`, `test_users.py`, `site_config`, `.user`, `saucedemo/tests/test_login_smoke.py`, `config.py`, `framework/auth.py`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 25 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_scanner.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06654567453115548 - nodes in this community are weakly interconnected._
- **Why does `InventoryPage` connect `.loc` to `pytest`, `test_users.py`, `site_config`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `InventoryPage` (e.g. with `Conventions` and `Design decisions`) actually correct?**
  _`InventoryPage` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `.loc` be split into smaller, more focused modules?**
  _Cohesion score 0.05387861084063616 - nodes in this community are weakly interconnected._