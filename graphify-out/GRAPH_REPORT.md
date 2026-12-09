# Graph Report - pom_automation_playwright  (2026-12-10)

## Corpus Check
- 67 files · ~20,030 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 909 nodes · 1808 edges · 59 communities (40 shown, 19 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 141 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b567a3f6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- LocatorSpec
- LoginPage
- playwright_sync_api
- login_button
- login_button
- render.py
- InventoryPage
- heading
- scanner/__init__.py
- LoginPage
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
- Locator
- sort_select
- components.py
- verify.py
- test_components.py
- scanner/__init__.py
- locators
- cart_badge
- locators
- image
- saucedemo/conftest.py
- title
- locators
- ElementInfo
- scanner/cli.py
- .resolve
- SiteConfig
- extract.py
- remove_button
- add_to_cart_button
- name
- price
- root

## God Nodes (most connected - your core abstractions)
1. `SiteConfig` - 52 edges
2. `LocatorSpec` - 50 edges
3. `InventoryPage` - 38 edges
4. `BasePage` - 26 edges
5. `Finding` - 23 edges
6. `ElementInfo` - 21 edges
7. `load_site()` - 20 edges
8. `load_locators()` - 19 edges
9. `LoginPage` - 19 edges
10. `scan_page()` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Components (repeated cards and rows)` --references--> `BasePage`  [INFERRED]
  README.md → framework/base_page.py
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `BaseComponent`  [INFERRED]
  CLAUDE.md → framework/base_component.py
- `Conventions` --references--> `InventoryItem`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py

## Import Cycles
- None detected.

## Communities (59 total, 19 thin omitted)

### Community 0 - "LocatorSpec"
Cohesion: 0.08
Nodes (19): LocatorSpec, build_candidates(), clean_name(), test_cards_become_one_component_with_a_shared_root(), test_component_locators_are_shared_by_every_instance(), suggestions(), test_candidates_are_in_priority_order(), test_clean_name_strips_icon_glyphs() (+11 more)

### Community 1 - "LoginPage"
Cohesion: 0.18
Nodes (5): log_in(), checkboxes_page(), login_page(), LoginPage, test_login_page_loads()

### Community 3 - "playwright_sync_api"
Cohesion: 0.17
Nodes (3): BasePage, SecurePage, test_secure_page_loads()

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (31): attribute, dynamic, strategy, unique, value, name, strategy, value (+23 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (30): strategy, value, dynamic, strategy, unique, value, ignore, locators (+22 more)

### Community 6 - "render.py"
Cohesion: 0.17
Nodes (12): class_name(), generate(), sites_dir(), test_class_name(), test_existing_files_are_not_overwritten_without_force(), test_generates_valid_python(), test_key_locators_fall_back_to_first_unique(), test_page_object_has_a_property_per_locator_and_flags_non_unique() (+4 more)

### Community 7 - "InventoryPage"
Cohesion: 0.15
Nodes (4): InventoryPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge()

### Community 8 - "heading"
Cohesion: 0.09
Nodes (22): strategy, value, dynamic, strategy, unique, value, name, strategy (+14 more)

### Community 9 - "scanner/__init__.py"
Cohesion: 0.18
Nodes (6): ensure_on_page(), _normalise(), RedirectedError, fake_site(), test_redirect_to_login_raises(), test_same_page_passes_ignoring_query_and_trailing_slash()

### Community 10 - "LoginPage"
Cohesion: 0.10
Nodes (13): LoginPage, test_invalid_login_shows_error(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image() (+5 more)

### Community 11 - "site_config"
Cohesion: 0.06
Nodes (24): Commands, Environment, graphify, Hooks, Project overview, logged_in_page(), login_as(), open_as() (+16 more)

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
Cohesion: 0.13
Nodes (11): Credentials, load_site(), _parse_pages(), _parse_users(), _resolve(), log_in(), config_dir(), test_default_user_and_shared_password() (+3 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.20
Nodes (4): create_storage_state(), login_hook(), main(), state_path()

### Community 30 - "CheckboxesPage"
Cohesion: 0.25
Nodes (4): CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+27 more)

### Community 32 - "Locator"
Cohesion: 0.18
Nodes (3): Conventions, BaseComponent, InventoryItem

### Community 33 - "sort_select"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.17
Nodes (9): _component_name(), find_components(), _free(), _matches_exactly(), _root_candidates(), _slot_candidates(), _slot_name(), to_snake() (+1 more)

### Community 35 - "verify.py"
Cohesion: 0.06
Nodes (42): _cached_components(), _cached_locators(), component_def(), ComponentDef, _entry(), load_components(), load_locators(), LocatorEntry (+34 more)

### Community 36 - "test_components.py"
Cohesion: 0.12
Nodes (21): component_members(), plural(), scan_page(), write_locator_file(), _classes(), generated(), locator_file(), product() (+13 more)

### Community 37 - "scanner/__init__.py"
Cohesion: 0.15
Nodes (4): component_class_name(), ComponentSuggestion, LocatorSuggestion, ScanResult

### Community 39 - "locators"
Cohesion: 0.18
Nodes (11): inventory_item, attribute, strategy, unique, value, locators, matches, root_fallbacks (+3 more)

### Community 40 - "cart_badge"
Cohesion: 0.33
Nodes (6): attribute, dynamic, strategy, unique, value, cart_badge

### Community 41 - "locators"
Cohesion: 0.18
Nodes (11): attribute, strategy, unique, value, locators, cart_link, menu_button, name (+3 more)

### Community 42 - "image"
Cohesion: 0.24
Nodes (10): fallbacks, name, strategy, value, fallbacks, strategy, unique, value (+2 more)

### Community 44 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 45 - "locators"
Cohesion: 0.25
Nodes (7): components, ignore, attribute, strategy, value, page, url

### Community 46 - "ElementInfo"
Cohesion: 0.20
Nodes (8): ElementInfo, choose_locator(), element_name(), is_interactive(), _matches_only(), suggest_locators(), _new_elements(), test_element_name_does_not_repeat_suffix()

### Community 47 - "scanner/cli.py"
Cohesion: 0.06
Nodes (21): main(), main(), PageOpener, run_scan(), run_verify(), verify_targets(), apply_fixes(), _flow() (+13 more)

### Community 48 - ".resolve"
Cohesion: 0.22
Nodes (3): hits_per_instance(), instance_hits(), _valid_slot()

### Community 50 - "SiteConfig"
Cohesion: 0.13
Nodes (7): SiteConfig, test_inventory_page_loads(), test_login_page_loads(), test_invalid_login_shows_error(), test_logout_returns_to_login(), test_valid_login_reaches_secure_area(), test_unknown_user_and_page_list_the_options()

### Community 52 - "remove_button"
Cohesion: 0.33
Nodes (6): remove_button, dynamic, name, strategy, unique, value

### Community 53 - "add_to_cart_button"
Cohesion: 0.40
Nodes (5): name, strategy, unique, value, add_to_cart_button

### Community 54 - "name"
Cohesion: 0.40
Nodes (5): name, attribute, strategy, unique, value

### Community 55 - "price"
Cohesion: 0.40
Nodes (5): price, attribute, strategy, unique, value

### Community 56 - "root"
Cohesion: 0.50
Nodes (4): root, attribute, strategy, value

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 414 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `LoginPage`, `playwright_sync_api`, `test_components.py`, `LoginPage`, `site_config`, `saucedemo/conftest.py`, `scanner/cli.py`, `config.py`, `framework/auth.py`, `CheckboxesPage`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 24 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `LocatorSpec` be split into smaller, more focused modules?**
  _Cohesion score 0.0846774193548387 - nodes in this community are weakly interconnected._
- **Why does `InventoryPage` connect `InventoryPage` to `Locator`, `.loc`, `playwright_sync_api`, `.component_roots`, `LoginPage`, `saucedemo/conftest.py`, `site_config`, `.wait_until_loaded`, `SiteConfig`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `LocatorSpec` (e.g. with `hits_per_instance()` and `instance_hits()`) actually correct?**
  _`LocatorSpec` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `.loc` be split into smaller, more focused modules?**
  _Cohesion score 0.1368421052631579 - nodes in this community are weakly interconnected._