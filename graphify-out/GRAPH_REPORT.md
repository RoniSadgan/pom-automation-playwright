# Graph Report - pom_automation_playwright  (2026-12-10)

## Corpus Check
- 67 files · ~23,660 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 961 nodes · 1968 edges · 63 communities (39 shown, 24 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 137 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6e8f7956`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- LocatorSpec
- similarity
- playwright_sync_api
- login_button
- login_button
- render.py
- InventoryPage
- heading
- LoginPage
- .loc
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
- sort_select
- components.py
- verify.py
- test_components.py
- scanner/__init__.py
- Locator
- locators
- cart_badge
- locators
- image
- saucedemo/conftest.py
- SecurePage
- locators
- ElementInfo
- scanner/cli.py
- description
- test_users.py
- menu_button
- remove_button
- add_to_cart_button
- name
- price
- CLAUDE.md
- pytest

## God Nodes (most connected - your core abstractions)
1. `LocatorSpec` - 60 edges
2. `SiteConfig` - 52 edges
3. `InventoryPage` - 38 edges
4. `Finding` - 27 edges
5. `BasePage` - 25 edges
6. `ElementInfo` - 24 edges
7. `load_components()` - 22 edges
8. `apply_fixes()` - 21 edges
9. `load_locators()` - 20 edges
10. `scan_page()` - 20 edges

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

## Communities (63 total, 24 thin omitted)

### Community 0 - "LocatorSpec"
Cohesion: 0.11
Nodes (13): build_candidates(), clean_name(), suggestions(), test_candidates_are_in_priority_order(), test_clean_name_strips_icon_glyphs(), test_every_unique_suggestion_resolves_to_one_element(), test_label_is_a_fallback_and_generated_ids_are_skipped(), test_repeated_elements_become_one_flagged_list_entry() (+5 more)

### Community 1 - "similarity"
Cohesion: 0.28
Nodes (7): _belongs(), cluster_siblings(), _features(), similarity(), _sibling(), test_cluster_siblings(), test_similarity_is_jaccard_of_paths_and_root_classes()

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (31): attribute, dynamic, strategy, unique, value, name, strategy, value (+23 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (30): strategy, value, dynamic, strategy, unique, value, ignore, locators (+22 more)

### Community 6 - "render.py"
Cohesion: 0.10
Nodes (19): main(), class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators(), _write() (+11 more)

### Community 7 - "InventoryPage"
Cohesion: 0.14
Nodes (4): InventoryPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge()

### Community 8 - "heading"
Cohesion: 0.09
Nodes (22): strategy, value, dynamic, strategy, unique, value, name, strategy (+14 more)

### Community 9 - "LoginPage"
Cohesion: 0.25
Nodes (4): checkboxes_page(), login_page(), LoginPage, test_login_page_loads()

### Community 11 - "site_config"
Cohesion: 0.08
Nodes (20): Environment, logged_in_page(), login_as(), open_as(), site_config(), _site_from_path(), storage_state_for(), get() (+12 more)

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
Cohesion: 0.11
Nodes (13): Credentials, load_site(), _parse_pages(), _parse_users(), _resolve(), log_in(), log_in(), config_dir() (+5 more)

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

### Community 32 - "SiteConfig"
Cohesion: 0.16
Nodes (7): SiteConfig, test_invalid_login_shows_error(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), test_invalid_login_shows_error(), test_logout_returns_to_login(), test_valid_login_reaches_secure_area()

### Community 33 - "sort_select"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.12
Nodes (14): build_slots(), hits(), _component_name(), find_components(), _find_groups(), _free(), _is_group(), _matches_exactly() (+6 more)

### Community 35 - "verify.py"
Cohesion: 0.05
Nodes (46): _cached_components(), _cached_locators(), component_def(), ComponentDef, _entry(), load_components(), load_locators(), LocatorEntry (+38 more)

### Community 36 - "test_components.py"
Cohesion: 0.06
Nodes (48): LocatorSpec, component_members(), plural(), apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_optional() (+40 more)

### Community 37 - "scanner/__init__.py"
Cohesion: 0.11
Nodes (8): component_class_name(), clear_marks(), collect_elements(), _role_and_name(), ComponentSuggestion, LocatorSuggestion, ScanResult, suggest_locators()

### Community 39 - "locators"
Cohesion: 0.18
Nodes (11): inventory_item, ignore, locators, matches, root, root_fallbacks, attribute, strategy (+3 more)

### Community 40 - "cart_badge"
Cohesion: 0.33
Nodes (6): attribute, dynamic, strategy, unique, value, cart_badge

### Community 41 - "locators"
Cohesion: 0.18
Nodes (11): attribute, strategy, unique, value, locators, cart_link, title, attribute (+3 more)

### Community 42 - "image"
Cohesion: 0.24
Nodes (10): fallbacks, name, strategy, value, fallbacks, strategy, unique, value (+2 more)

### Community 45 - "locators"
Cohesion: 0.25
Nodes (7): components, ignore, attribute, strategy, value, page, url

### Community 46 - "ElementInfo"
Cohesion: 0.20
Nodes (7): ElementInfo, choose_locator(), element_name(), is_interactive(), _matches_only(), _new_elements(), test_element_name_does_not_repeat_suffix()

### Community 47 - "scanner/cli.py"
Cohesion: 0.07
Nodes (21): main(), PageOpener, run_scan(), run_verify(), verify_targets(), ensure_on_page(), _normalise(), RedirectedError (+13 more)

### Community 48 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 50 - "test_users.py"
Cohesion: 0.26
Nodes (8): inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast(), test_sort_by_name_z_to_a(), test_sort_by_price_low_to_high(), test_user_can_log_in()

### Community 51 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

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

### Community 59 - "CLAUDE.md"
Cohesion: 0.29
Nodes (5): Commands, Conventions, graphify, Hooks, Project overview

### Community 61 - "pytest"
Cohesion: 0.18
Nodes (3): test_inventory_page_loads(), test_login_page_loads(), users()

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 430 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `playwright_sync_api`, `test_components.py`, `LoginPage`, `site_config`, `saucedemo/conftest.py`, `SecurePage`, `scanner/cli.py`, `test_users.py`, `pytest`, `config.py`, `framework/auth.py`, `CheckboxesPage`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `LocatorSpec` (e.g. with `build_slots()` and `hits_per_instance()`) actually correct?**
  _`LocatorSpec` has 19 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `LocatorSpec` be split into smaller, more focused modules?**
  _Cohesion score 0.1067193675889328 - nodes in this community are weakly interconnected._
- **Why does `BasePage` connect `playwright_sync_api` to `SiteConfig`, `.loc`, `test_components.py`, `InventoryPage`, `LoginPage`, `.loc`, `site_config`, `SecurePage`, `.component_roots`, `.wait_until_loaded`, `CheckboxesPage`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `login_button` be split into smaller, more focused modules?**
  _Cohesion score 0.07459677419354839 - nodes in this community are weakly interconnected._