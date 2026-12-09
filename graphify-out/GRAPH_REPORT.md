# Graph Report - pom_automation_playwright  (2026-12-09)

## Corpus Check
- 57 files · ~10,570 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 579 nodes · 1049 edges · 50 communities (30 shown, 20 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 76 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `44e553a1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_scanner.py
- SiteConfig
- .loc
- BasePage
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
- rank.py
- framework/auth.py
- CheckboxesPage
- playwright_sync_api
- pytest
- sort_select
- locator_spec.py
- extract.py
- saucedemo/conftest.py
- scan_page
- item_names
- item_prices
- cart_badge
- cart_link
- item_images
- menu_button
- title
- locators
- the_internet/auth.py
- the_internet/tests/test_login_smoke.py
- config_dir

## God Nodes (most connected - your core abstractions)
1. `SiteConfig` - 47 edges
2. `InventoryPage` - 35 edges
3. `load_site()` - 20 edges
4. `LoginPage` - 19 edges
5. `LoginPage` - 18 edges
6. `BasePage` - 18 edges
7. `LocatorSpec` - 17 edges
8. `create_storage_state()` - 13 edges
9. `scan_page()` - 13 edges
10. `ElementInfo` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `site_config()` --uses--> `SiteConfig`  [INFERRED]
  conftest.py → framework/config.py
- `storage_state_for()` --uses--> `SiteConfig`  [INFERRED]
  conftest.py → framework/config.py
- `get()` --calls--> `create_storage_state()`  [EXTRACTED]
  conftest.py → framework/auth.py

## Import Cycles
- None detected.

## Communities (50 total, 20 thin omitted)

### Community 0 - "test_scanner.py"
Cohesion: 0.13
Nodes (10): LocatorSpec, element_name(), to_snake(), test_element_name_does_not_repeat_suffix(), test_label_is_a_fallback_and_generated_ids_are_skipped(), test_repeated_elements_become_one_flagged_list_entry(), test_role_and_name_used_when_no_test_id(), test_test_id_beats_other_strategies() (+2 more)

### Community 1 - "SiteConfig"
Cohesion: 0.20
Nodes (4): SiteConfig, checkboxes_page(), login_page(), test_checkboxes_page_loads()

### Community 2 - ".loc"
Cohesion: 0.11
Nodes (5): InventoryPage, LoginPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge()

### Community 3 - "BasePage"
Cohesion: 0.09
Nodes (3): BasePage, LoginPage, SecurePage

### Community 4 - "login_button"
Cohesion: 0.08
Nodes (30): attribute, strategy, unique, value, name, strategy, value, locators (+22 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (28): strategy, value, strategy, unique, value, locators, flash_message, login_button (+20 more)

### Community 6 - "render.py"
Cohesion: 0.08
Nodes (22): _cached_locators(), load_locators(), LocatorEntry, main(), class_name(), _ensure_package(), generate_page(), generate_site() (+14 more)

### Community 7 - "inventory_items"
Cohesion: 0.33
Nodes (6): attribute, matches, strategy, unique, value, inventory_items

### Community 8 - "heading"
Cohesion: 0.10
Nodes (20): strategy, value, strategy, unique, value, name, strategy, unique (+12 more)

### Community 9 - "scanner/__init__.py"
Cohesion: 0.13
Nodes (8): main(), ensure_on_page(), _normalise(), RedirectedError, write_locator_file(), fake_site(), test_redirect_to_login_raises(), test_same_page_passes_ignoring_query_and_trailing_slash()

### Community 10 - "test_users.py"
Cohesion: 0.10
Nodes (15): test_invalid_login_shows_error(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast() (+7 more)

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
Cohesion: 0.22
Nodes (8): strategy, unique, value, locators, checkboxes, page, scanned_at, url

### Community 27 - "config.py"
Cohesion: 0.20
Nodes (10): Credentials, load_site(), _parse_pages(), _parse_users(), _resolve(), test_default_user_and_shared_password(), test_env_vars_override_defaults(), test_pages_accept_plain_and_protected_form() (+2 more)

### Community 28 - "rank.py"
Cohesion: 0.21
Nodes (8): ElementInfo, build_candidates(), choose_locator(), clean_name(), _matches_only(), suggest_locators(), test_candidates_are_in_priority_order(), test_clean_name_strips_icon_glyphs()

### Community 29 - "framework/auth.py"
Cohesion: 0.20
Nodes (4): create_storage_state(), login_hook(), main(), state_path()

### Community 30 - "CheckboxesPage"
Cohesion: 0.40
Nodes (3): CheckboxesPage, test_checkboxes_can_be_toggled(), test_initial_state()

### Community 33 - "sort_select"
Cohesion: 0.22
Nodes (9): name, strategy, value, sort_select, attribute, fallbacks, strategy, unique (+1 more)

### Community 35 - "extract.py"
Cohesion: 0.36
Nodes (3): clear_marks(), collect_elements(), _role_and_name()

### Community 37 - "scan_page"
Cohesion: 0.38
Nodes (4): scan_page(), suggestions(), test_every_unique_suggestion_resolves_to_one_element(), test_scan_cleans_up_its_marker_attribute()

### Community 38 - "item_names"
Cohesion: 0.33
Nodes (6): attribute, matches, strategy, unique, value, item_names

### Community 39 - "item_prices"
Cohesion: 0.33
Nodes (6): attribute, matches, strategy, unique, value, item_prices

### Community 40 - "cart_badge"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_badge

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
Cohesion: 0.50
Nodes (3): locators, page, url

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 274 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `pytest`, `BasePage`, `saucedemo/conftest.py`, `test_users.py`, `site_config`, `the_internet/auth.py`, `the_internet/tests/test_login_smoke.py`, `config.py`, `framework/auth.py`, `playwright_sync_api`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 25 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_scanner.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12554112554112554 - nodes in this community are weakly interconnected._
- **Why does `InventoryPage` connect `.loc` to `pytest`, `BasePage`, `saucedemo/conftest.py`, `test_users.py`, `site_config`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `InventoryPage` (e.g. with `Conventions` and `Design decisions`) actually correct?**
  _`InventoryPage` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `.loc` be split into smaller, more focused modules?**
  _Cohesion score 0.10853658536585366 - nodes in this community are weakly interconnected._