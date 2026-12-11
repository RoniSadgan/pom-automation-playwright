# Graph Report - pom_automation_playwright  (2026-12-11)

## Corpus Check
- 74 files · ~33,918 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 1237 nodes · 2704 edges · 63 communities (45 shown, 18 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 214 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1bdacb0e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_components.py
- test_states.py
- test_drift.py
- login_button
- login_button
- render.py
- InventoryPage
- heading
- pathlib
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
- Locator
- states.py
- naming.py
- locators
- cart_badge
- cart_link
- image
- CLAUDE.md
- locators
- steps
- scanner/cli.py
- description
- test_users.py
- menu_button
- remove_button
- add_to_cart_button
- name
- price
- playwright_sync_api
- steps
- test_verify.py
- title
- test_scanner.py
- scanner/__init__.py
- models.py

## God Nodes (most connected - your core abstractions)
1. `LocatorSpec` - 76 edges
2. `SiteConfig` - 60 edges
3. `InventoryPage` - 38 edges
4. `Finding` - 33 edges
5. `load_locators()` - 28 edges
6. `load_components()` - 28 edges
7. `BasePage` - 27 edges
8. `scan_page()` - 27 edges
9. `ElementInfo` - 26 edges
10. `load_site()` - 25 edges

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

## Communities (63 total, 18 thin omitted)

### Community 0 - "test_components.py"
Cohesion: 0.05
Nodes (56): _entry(), load_components(), load_locators(), LocatorSpec, _read(), apply_fixes(), _flow(), _new_entry() (+48 more)

### Community 1 - "test_states.py"
Cohesion: 0.07
Nodes (44): State, write_locator_file(), content_based(), fake_site(), _kinds(), _load_site(), login_page(), open_page() (+36 more)

### Community 3 - "test_drift.py"
Cohesion: 0.06
Nodes (48): Action, decide(), Gh, GhError, Issue, issue_body(), load_reports(), main() (+40 more)

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (32): attribute, dynamic, state, strategy, unique, value, name, strategy (+24 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (31): strategy, value, dynamic, state, strategy, unique, value, ignore (+23 more)

### Community 6 - "render.py"
Cohesion: 0.09
Nodes (21): component_class_name(), main(), class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators() (+13 more)

### Community 7 - "InventoryPage"
Cohesion: 0.14
Nodes (4): InventoryPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge()

### Community 8 - "heading"
Cohesion: 0.08
Nodes (23): strategy, value, dynamic, state, strategy, unique, value, name (+15 more)

### Community 9 - "pathlib"
Cohesion: 0.18
Nodes (4): BaseComponent, _cached_components(), _cached_locators(), component_def()

### Community 11 - "site_config"
Cohesion: 0.07
Nodes (22): Environment, logged_in_page(), login_as(), open_as(), site_config(), _site_from_path(), storage_state_for(), get() (+14 more)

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
Cohesion: 0.11
Nodes (13): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), test_inventory_page_loads(), config_dir(), test_credentials_repr_hides_password() (+5 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.20
Nodes (4): create_storage_state(), login_hook(), main(), state_path()

### Community 30 - "CheckboxesPage"
Cohesion: 0.23
Nodes (4): CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+26 more)

### Community 32 - "SiteConfig"
Cohesion: 0.11
Nodes (12): SiteConfig, log_in(), inventory_page(), login_page(), LoginPage, test_login_page_loads(), test_invalid_login_shows_error(), test_locked_out_user_sees_error() (+4 more)

### Community 33 - "sort_select"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.09
Nodes (19): _belongs(), build_slots(), hits(), cluster_siblings(), _component_name(), describe_instances(), _features(), find_components() (+11 more)

### Community 35 - "verify.py"
Cohesion: 0.06
Nodes (38): ComponentDef, LocatorEntry, parse_ignore(), hits_per_instance(), instance_hits(), ElementInfo, choose_locator(), element_name() (+30 more)

### Community 37 - "states.py"
Cohesion: 0.13
Nodes (12): resolve_value(), ScanResult, _free(), load_targets(), locate(), run_steps(), scan_states(), StateError (+4 more)

### Community 39 - "locators"
Cohesion: 0.18
Nodes (11): inventory_item, ignore, locators, matches, root, root_fallbacks, attribute, strategy (+3 more)

### Community 40 - "cart_badge"
Cohesion: 0.29
Nodes (7): attribute, dynamic, state, strategy, unique, value, cart_badge

### Community 41 - "cart_link"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, cart_link

### Community 42 - "image"
Cohesion: 0.24
Nodes (10): fallbacks, name, strategy, value, fallbacks, strategy, unique, value (+2 more)

### Community 44 - "CLAUDE.md"
Cohesion: 0.29
Nodes (5): Commands, Conventions, graphify, Hooks, Project overview

### Community 45 - "locators"
Cohesion: 0.22
Nodes (8): components, ignore, attribute, strategy, value, locators, page, url

### Community 46 - "steps"
Cohesion: 0.05
Nodes (47): name, outputs, permissions, runs-on, steps, concurrency, cancel-in-progress, group (+39 more)

### Community 47 - "scanner/cli.py"
Cohesion: 0.13
Nodes (7): LoginError, main(), PageOpener, run_scan(), run_verify(), verify_targets(), test_failed_login_is_a_login_error_and_not_retried()

### Community 48 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 50 - "test_users.py"
Cohesion: 0.21
Nodes (9): inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast(), test_sort_by_name_z_to_a(), test_sort_by_price_low_to_high(), test_user_can_log_in() (+1 more)

### Community 51 - "menu_button"
Cohesion: 0.40
Nodes (5): menu_button, name, strategy, unique, value

### Community 52 - "remove_button"
Cohesion: 0.29
Nodes (7): remove_button, dynamic, name, state, strategy, unique, value

### Community 53 - "add_to_cart_button"
Cohesion: 0.40
Nodes (5): name, strategy, unique, value, add_to_cart_button

### Community 54 - "name"
Cohesion: 0.40
Nodes (5): name, attribute, strategy, unique, value

### Community 55 - "price"
Cohesion: 0.40
Nodes (5): price, attribute, strategy, unique, value

### Community 56 - "playwright_sync_api"
Cohesion: 0.12
Nodes (8): BasePage, log_in(), checkboxes_page(), login_page(), LoginPage, SecurePage, test_login_page_loads(), test_secure_page_loads()

### Community 62 - "steps"
Cohesion: 0.10
Nodes (20): description, inputs, python-version, name, default, description, runs, steps (+12 more)

### Community 63 - "test_verify.py"
Cohesion: 0.13
Nodes (18): property_stubs(), render_text(), _stub(), PageReport, drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments() (+10 more)

### Community 66 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 67 - "test_scanner.py"
Cohesion: 0.09
Nodes (19): clear_marks(), collect_elements(), _role_and_name(), scan_page(), build_candidates(), clean_name(), to_snake(), suggestions() (+11 more)

### Community 69 - "scanner/__init__.py"
Cohesion: 0.20
Nodes (5): ensure_on_page(), _normalise(), RedirectedError, test_redirect_to_login_raises(), test_same_page_passes_ignoring_query_and_trailing_slash()

### Community 77 - "models.py"
Cohesion: 0.17
Nodes (5): ComponentSuggestion, LocatorSuggestion, suggest_locators(), _component_slots(), _scan_state_page()

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 530 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `test_components.py`, `verify.py`, `states.py`, `pathlib`, `site_config`, `scanner/cli.py`, `test_users.py`, `playwright_sync_api`, `config.py`, `framework/auth.py`, `CheckboxesPage`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 22 inferred relationships involving `LocatorSpec` (e.g. with `build_slots()` and `hits_per_instance()`) actually correct?**
  _`LocatorSpec` has 22 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_components.py` be split into smaller, more focused modules?**
  _Cohesion score 0.054212454212454214 - nodes in this community are weakly interconnected._
- **Why does `InventoryPage` connect `InventoryPage` to `SiteConfig`, `.loc`, `pathlib`, `.attempt_login`, `site_config`, `CLAUDE.md`, `.component_roots`, `.wait_until_loaded`, `test_users.py`, `playwright_sync_api`, `config.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_states.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0689484126984127 - nodes in this community are weakly interconnected._