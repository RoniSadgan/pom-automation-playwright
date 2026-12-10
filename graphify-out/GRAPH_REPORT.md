# Graph Report - pom_automation_playwright  (2026-12-10)

## Corpus Check
- 69 files · ~26,708 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 1036 nodes · 2187 edges · 62 communities (40 shown, 22 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 160 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3df835b6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- LocatorSpec
- test_states.py
- playwright_sync_api
- login_button
- login_button
- render.py
- InventoryPage
- heading
- test_verify.py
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
- locator_spec.py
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
- test_inventory.py
- .component_roots

## God Nodes (most connected - your core abstractions)
1. `LocatorSpec` - 68 edges
2. `SiteConfig` - 57 edges
3. `InventoryPage` - 38 edges
4. `Finding` - 27 edges
5. `scan_page()` - 26 edges
6. `BasePage` - 25 edges
7. `load_locators()` - 24 edges
8. `load_components()` - 24 edges
9. `ElementInfo` - 24 edges
10. `load_site()` - 23 edges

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

## Communities (62 total, 22 thin omitted)

### Community 0 - "LocatorSpec"
Cohesion: 0.12
Nodes (13): LocatorSpec, clean_name(), test_cards_become_one_component_with_a_shared_root(), test_cards_with_extra_or_missing_elements_stay_one_component(), test_cards_without_test_ids_group_by_similar_structure(), test_component_locators_are_shared_by_every_instance(), test_slots_are_aggregated_across_every_card(), test_clean_name_strips_icon_glyphs() (+5 more)

### Community 1 - "test_states.py"
Cohesion: 0.08
Nodes (32): resolve_value(), State, write_locator_file(), ScanResult, _free(), load_targets(), locate(), run_steps() (+24 more)

### Community 3 - "playwright_sync_api"
Cohesion: 0.15
Nodes (5): BasePage, LoginPage, SecurePage, test_login_page_loads(), test_secure_page_loads()

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (31): attribute, dynamic, strategy, unique, value, name, strategy, value (+23 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (30): strategy, value, dynamic, strategy, unique, value, ignore, locators (+22 more)

### Community 6 - "render.py"
Cohesion: 0.09
Nodes (21): component_class_name(), main(), class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators() (+13 more)

### Community 8 - "heading"
Cohesion: 0.09
Nodes (22): strategy, value, dynamic, strategy, unique, value, name, strategy (+14 more)

### Community 9 - "test_verify.py"
Cohesion: 0.20
Nodes (12): drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments(), test_fix_without_changes_leaves_file_untouched(), test_more_stable_locator_is_reported_as_changed(), test_new_interactive_element_is_reported(), test_page_object_using_unknown_locator_is_drift() (+4 more)

### Community 11 - "site_config"
Cohesion: 0.06
Nodes (24): Commands, Environment, graphify, Hooks, Project overview, logged_in_page(), login_as(), open_as() (+16 more)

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
Nodes (13): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), log_in(), log_in(), config_dir() (+5 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.16
Nodes (5): site_config(), create_storage_state(), login_hook(), main(), state_path()

### Community 30 - "CheckboxesPage"
Cohesion: 0.16
Nodes (6): checkboxes_page(), login_page(), CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+27 more)

### Community 32 - "SiteConfig"
Cohesion: 0.13
Nodes (8): SiteConfig, test_inventory_page_loads(), test_invalid_login_shows_error(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), test_invalid_login_shows_error(), test_logout_returns_to_login(), test_valid_login_reaches_secure_area()

### Community 33 - "sort_select"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.08
Nodes (16): build_slots(), hits(), _component_name(), describe_instances(), find_components(), _find_groups(), _free(), hits_per_instance() (+8 more)

### Community 35 - "verify.py"
Cohesion: 0.11
Nodes (21): ComponentDef, _better_locator(), check_page_object(), _check_slot(), _class_constant(), ComponentClassInfo, _fallback_works(), find_page_object() (+13 more)

### Community 36 - "test_components.py"
Cohesion: 0.05
Nodes (56): load_components(), component_members(), plural(), _belongs(), cluster_siblings(), _features(), similarity(), apply_fixes() (+48 more)

### Community 37 - "scanner/__init__.py"
Cohesion: 0.16
Nodes (4): clear_marks(), collect_elements(), _role_and_name(), LocatorSuggestion

### Community 38 - "Locator"
Cohesion: 0.18
Nodes (3): Conventions, BaseComponent, InventoryItem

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

### Community 44 - "locator_spec.py"
Cohesion: 0.24
Nodes (5): _entry(), load_locators(), LocatorEntry, parse_ignore(), _read()

### Community 45 - "locators"
Cohesion: 0.25
Nodes (7): components, ignore, attribute, strategy, value, page, url

### Community 46 - "ElementInfo"
Cohesion: 0.15
Nodes (12): _slot_name(), ElementInfo, build_candidates(), choose_locator(), element_name(), is_interactive(), _matches_only(), suggest_locators() (+4 more)

### Community 47 - "scanner/cli.py"
Cohesion: 0.07
Nodes (19): main(), PageOpener, run_scan(), run_verify(), verify_targets(), ensure_on_page(), _normalise(), RedirectedError (+11 more)

### Community 48 - "description"
Cohesion: 0.40
Nodes (5): attribute, strategy, unique, value, description

### Community 50 - "test_users.py"
Cohesion: 0.16
Nodes (11): LoginPage, test_login_page_loads(), inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast(), test_sort_by_name_z_to_a() (+3 more)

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

### Community 57 - ".component_roots"
Cohesion: 0.16
Nodes (3): _cached_components(), _cached_locators(), component_def()

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 454 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `test_states.py`, `playwright_sync_api`, `test_components.py`, `site_config`, `saucedemo/conftest.py`, `scanner/cli.py`, `test_users.py`, `config.py`, `framework/auth.py`, `CheckboxesPage`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `LocatorSpec` (e.g. with `build_slots()` and `hits_per_instance()`) actually correct?**
  _`LocatorSpec` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `LocatorSpec` be split into smaller, more focused modules?**
  _Cohesion score 0.11688311688311688 - nodes in this community are weakly interconnected._
- **Why does `LocatorSpec` connect `LocatorSpec` to `test_states.py`, `components.py`, `verify.py`, `test_components.py`, `scanner/__init__.py`, `test_verify.py`, `locator_spec.py`, `ElementInfo`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_states.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07811447811447811 - nodes in this community are weakly interconnected._