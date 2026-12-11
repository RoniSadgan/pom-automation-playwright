# Graph Report - pom_automation_playwright  (2026-12-11)

## Corpus Check
- 73 files · ~33,420 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 1227 nodes · 2663 edges · 71 communities (44 shown, 27 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 137 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c01fb45d`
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
- InventoryPage
- heading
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
- component_def
- states.py
- Locator
- locators
- cart_badge
- cart_link
- image
- saucedemo/conftest.py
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
- ElementInfo
- apply_fixes
- test_inventory_smoke.py
- steps
- test_secure_smoke.py
- title
- test_scanner.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `LocatorSpec` - 72 edges
2. `SiteConfig` - 57 edges
3. `InventoryPage` - 38 edges
4. `Finding` - 32 edges
5. `load_components()` - 28 edges
6. `load_locators()` - 28 edges
7. `ElementInfo` - 26 edges
8. `scan_page()` - 26 edges
9. `BasePage` - 25 edges
10. `load_site()` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Components (repeated cards and rows)` --references--> `BasePage`  [INFERRED]
  README.md → framework/base_page.py
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `InventoryItem`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `BaseComponent`  [INFERRED]
  CLAUDE.md → framework/base_component.py
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py

## Import Cycles
- None detected.

## Communities (71 total, 27 thin omitted)

### Community 0 - "test_components.py"
Cohesion: 0.08
Nodes (42): _belongs(), cluster_siblings(), _features(), similarity(), scan_page(), _classes(), generated(), locator_file() (+34 more)

### Community 1 - "test_states.py"
Cohesion: 0.05
Nodes (47): State, write_locator_file(), _free(), load_targets(), locate(), run_steps(), scan_states(), StateError (+39 more)

### Community 3 - "test_drift.py"
Cohesion: 0.07
Nodes (46): Action, decide(), Gh, GhError, Issue, issue_body(), load_reports(), main() (+38 more)

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (32): attribute, dynamic, state, strategy, unique, value, name, strategy (+24 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (31): strategy, value, dynamic, state, strategy, unique, value, ignore (+23 more)

### Community 6 - "render.py"
Cohesion: 0.05
Nodes (39): _entry(), load_components(), load_locators(), parse_ignore(), _read(), component_class_name(), plural(), main() (+31 more)

### Community 7 - "InventoryPage"
Cohesion: 0.17
Nodes (4): InventoryPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge()

### Community 8 - "heading"
Cohesion: 0.08
Nodes (23): strategy, value, dynamic, state, strategy, unique, value, name (+15 more)

### Community 10 - ".loc"
Cohesion: 0.17
Nodes (3): log_in(), LoginPage, test_login_page_loads()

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
Cohesion: 0.10
Nodes (13): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), resolve_value(), log_in(), config_dir() (+5 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.24
Nodes (4): create_storage_state(), login_hook(), main(), state_path()

### Community 30 - "CheckboxesPage"
Cohesion: 0.16
Nodes (6): checkboxes_page(), login_page(), CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+26 more)

### Community 32 - "SiteConfig"
Cohesion: 0.14
Nodes (9): SiteConfig, _value(), test_invalid_login_shows_error(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), test_login_page_loads(), test_invalid_login_shows_error(), test_logout_returns_to_login() (+1 more)

### Community 33 - "sort_select"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.13
Nodes (13): build_slots(), hits(), _component_name(), find_components(), _find_groups(), _free(), _is_group(), _matches_exactly() (+5 more)

### Community 35 - "verify.py"
Cohesion: 0.10
Nodes (23): ComponentDef, LocatorEntry, describe_instances(), hits_per_instance(), instance_hits(), _line(), visible_count(), _better_locator() (+15 more)

### Community 36 - "component_def"
Cohesion: 0.67
Nodes (3): _cached_components(), _cached_locators(), component_def()

### Community 37 - "states.py"
Cohesion: 0.12
Nodes (10): component_members(), clear_marks(), collect_elements(), _role_and_name(), RedirectedError, ComponentSuggestion, LocatorSuggestion, ScanResult (+2 more)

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

### Community 45 - "locators"
Cohesion: 0.22
Nodes (8): components, ignore, attribute, strategy, value, locators, page, url

### Community 46 - "steps"
Cohesion: 0.05
Nodes (47): name, outputs, permissions, runs-on, steps, concurrency, cancel-in-progress, group (+39 more)

### Community 47 - "scanner/cli.py"
Cohesion: 0.08
Nodes (18): main(), PageOpener, run_scan(), run_verify(), verify_targets(), ensure_on_page(), _normalise(), property_stubs() (+10 more)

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

### Community 59 - "ElementInfo"
Cohesion: 0.16
Nodes (11): _slot_candidates(), ElementInfo, build_candidates(), choose_locator(), element_name(), is_interactive(), _matches_only(), suggest_locators() (+3 more)

### Community 60 - "apply_fixes"
Cohesion: 0.10
Nodes (20): apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_optional(), _set_spec(), _target(), _yaml() (+12 more)

### Community 62 - "steps"
Cohesion: 0.10
Nodes (20): description, inputs, python-version, name, default, description, runs, steps (+12 more)

### Community 66 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 67 - "test_scanner.py"
Cohesion: 0.09
Nodes (18): LocatorSpec, clean_name(), content_based(), test_cards_become_one_component_with_a_shared_root(), test_cards_with_extra_or_missing_elements_stay_one_component(), test_cards_without_test_ids_group_by_similar_structure(), test_component_locators_are_shared_by_every_instance(), test_slots_are_aggregated_across_every_card() (+10 more)

### Community 71 - "CLAUDE.md"
Cohesion: 0.29
Nodes (5): Commands, Conventions, graphify, Hooks, Project overview

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 528 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `test_components.py`, `test_states.py`, `verify.py`, `states.py`, `.loc`, `site_config`, `saucedemo/conftest.py`, `scanner/cli.py`, `test_users.py`, `test_inventory_smoke.py`, `playwright_sync_api`, `config.py`, `framework/auth.py`, `CheckboxesPage`, `test_secure_smoke.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `LocatorSpec` (e.g. with `_flow()` and `_set_spec()`) actually correct?**
  _`LocatorSpec` has 6 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_components.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07796610169491526 - nodes in this community are weakly interconnected._
- **Why does `LocatorSpec` connect `test_scanner.py` to `test_components.py`, `test_states.py`, `components.py`, `verify.py`, `test_drift.py`, `states.py`, `render.py`, `.resolve`, `ElementInfo`, `apply_fixes`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_states.py` be split into smaller, more focused modules?**
  _Cohesion score 0.054945054945054944 - nodes in this community are weakly interconnected._