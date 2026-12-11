# Graph Report - pom_automation_playwright  (2026-12-11)

## Corpus Check
- 69 files · ~29,601 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 1088 nodes · 2382 edges · 72 communities (47 shown, 25 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `81e495bf`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- LocatorSpec
- test_states.py
- LoginPage
- login_button
- login_button
- render.py
- InventoryPage
- heading
- test_verify.py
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
- states.py
- Locator
- locators
- cart_badge
- cart_link
- image
- saucedemo/conftest.py
- load_components
- locators
- extract.py
- scanner/cli.py
- description
- test_users.py
- menu_button
- remove_button
- add_to_cart_button
- name
- price
- playwright_sync_api
- .component_roots
- apply_fixes
- LocatorSuggestion
- plural
- similarity
- title
- test_scanner.py
- SecurePage
- saucedemo/tests/test_login_smoke.py
- test_inventory_smoke.py

## God Nodes (most connected - your core abstractions)
1. `LocatorSpec` - 70 edges
2. `SiteConfig` - 57 edges
3. `InventoryPage` - 38 edges
4. `Finding` - 30 edges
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
- `Conventions` --references--> `BaseComponent`  [INFERRED]
  CLAUDE.md → framework/base_component.py
- `Conventions` --references--> `InventoryPage`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py
- `Conventions` --references--> `InventoryItem`  [INFERRED]
  CLAUDE.md → sites/saucedemo/pages/inventory_page.py

## Import Cycles
- None detected.

## Communities (72 total, 25 thin omitted)

### Community 0 - "LocatorSpec"
Cohesion: 0.15
Nodes (11): LocatorSpec, content_based(), test_cards_become_one_component_with_a_shared_root(), test_cards_with_extra_or_missing_elements_stay_one_component(), test_cards_without_test_ids_group_by_similar_structure(), test_component_locators_are_shared_by_every_instance(), test_flat_scan_keeps_everything(), test_slots_are_aggregated_across_every_card() (+3 more)

### Community 1 - "test_states.py"
Cohesion: 0.06
Nodes (47): State, write_locator_file(), load_targets(), locate(), run_steps(), scan_states(), StateError, StateFindings (+39 more)

### Community 3 - "LoginPage"
Cohesion: 0.18
Nodes (5): log_in(), checkboxes_page(), login_page(), LoginPage, test_login_page_loads()

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (32): attribute, dynamic, state, strategy, unique, value, name, strategy (+24 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (31): strategy, value, dynamic, state, strategy, unique, value, ignore (+23 more)

### Community 6 - "render.py"
Cohesion: 0.11
Nodes (19): class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators(), _write(), generate() (+11 more)

### Community 7 - "InventoryPage"
Cohesion: 0.15
Nodes (4): InventoryPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge()

### Community 8 - "heading"
Cohesion: 0.08
Nodes (23): strategy, value, dynamic, state, strategy, unique, value, name (+15 more)

### Community 9 - "test_verify.py"
Cohesion: 0.20
Nodes (12): drift(), locator_file(), test_broken_locator_with_working_fallback_is_fixable(), test_fix_updates_yaml_and_keeps_comments(), test_fix_without_changes_leaves_file_untouched(), test_more_stable_locator_is_reported_as_changed(), test_new_interactive_element_is_reported(), test_page_object_using_unknown_locator_is_drift() (+4 more)

### Community 11 - "site_config"
Cohesion: 0.07
Nodes (21): Environment, logged_in_page(), login_as(), open_as(), site_config(), _site_from_path(), storage_state_for(), get() (+13 more)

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
Nodes (13): Credentials, load_site(), _parse_pages(), _parse_state(), _parse_users(), resolve_value(), log_in(), config_dir() (+5 more)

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
Nodes (8): SiteConfig, _value(), test_invalid_login_shows_error(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), test_invalid_login_shows_error(), test_logout_returns_to_login(), test_valid_login_reaches_secure_area()

### Community 33 - "sort_select"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.16
Nodes (9): _belongs(), cluster_siblings(), find_components(), _find_groups(), _free(), _is_group(), _matches_exactly(), _root_candidates() (+1 more)

### Community 35 - "verify.py"
Cohesion: 0.06
Nodes (42): ComponentDef, LocatorEntry, build_slots(), hits(), describe_instances(), hits_per_instance(), instance_hits(), _slot_candidates() (+34 more)

### Community 36 - "test_components.py"
Cohesion: 0.12
Nodes (29): _classes(), generated(), locator_file(), product(), scan(), test_card_elements_leave_the_flat_list_and_small_repeats_stay(), test_component_drift_is_reported_per_instance_and_fixed(), test_component_ignore_stops_suggestions() (+21 more)

### Community 37 - "states.py"
Cohesion: 0.15
Nodes (5): component_class_name(), component_members(), ComponentSuggestion, ScanResult, _free()

### Community 38 - "Locator"
Cohesion: 0.15
Nodes (6): Commands, Conventions, graphify, Hooks, Project overview, InventoryItem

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

### Community 44 - "load_components"
Cohesion: 0.19
Nodes (10): _entry(), load_components(), load_locators(), parse_ignore(), _read(), load_ignore(), test_locator_file_round_trips_components(), test_optional_locators_round_trip() (+2 more)

### Community 45 - "locators"
Cohesion: 0.22
Nodes (8): components, ignore, attribute, strategy, value, locators, page, url

### Community 46 - "extract.py"
Cohesion: 0.33
Nodes (4): clear_marks(), collect_elements(), _role_and_name(), _scan_state_page()

### Community 47 - "scanner/cli.py"
Cohesion: 0.07
Nodes (19): main(), main(), PageOpener, run_scan(), run_verify(), verify_targets(), ensure_on_page(), _normalise() (+11 more)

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

### Community 57 - ".component_roots"
Cohesion: 0.16
Nodes (3): _cached_components(), _cached_locators(), component_def()

### Community 60 - "apply_fixes"
Cohesion: 0.17
Nodes (8): apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_optional(), _set_spec(), _target(), _yaml()

### Community 61 - "LocatorSuggestion"
Cohesion: 0.22
Nodes (4): LocatorSuggestion, suggest_locators(), _component_slots(), visible_count()

### Community 62 - "plural"
Cohesion: 0.24
Nodes (5): plural(), _component_name(), _slot_name(), to_snake(), test_to_snake()

### Community 65 - "similarity"
Cohesion: 0.40
Nodes (5): _features(), similarity(), _sibling(), test_cluster_siblings(), test_similarity_is_jaccard_of_paths_and_root_classes()

### Community 66 - "title"
Cohesion: 0.40
Nodes (5): title, attribute, strategy, unique, value

### Community 67 - "test_scanner.py"
Cohesion: 0.13
Nodes (11): scan_page(), clean_name(), suggestions(), test_clean_name_strips_icon_glyphs(), test_every_unique_suggestion_resolves_to_one_element(), test_label_is_a_fallback_and_generated_ids_are_skipped(), test_repeated_elements_become_one_flagged_list_entry(), test_role_and_name_used_when_no_test_id() (+3 more)

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 472 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `test_states.py`, `verify.py`, `LoginPage`, `states.py`, `saucedemo/tests/test_login_smoke.py`, `test_inventory_smoke.py`, `SecurePage`, `test_components.py`, `site_config`, `saucedemo/conftest.py`, `scanner/cli.py`, `test_users.py`, `playwright_sync_api`, `config.py`, `framework/auth.py`, `CheckboxesPage`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `LocatorSpec` (e.g. with `_flow()` and `_set_spec()`) actually correct?**
  _`LocatorSpec` has 6 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_states.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05844155844155844 - nodes in this community are weakly interconnected._
- **Why does `InventoryPage` connect `InventoryPage` to `.loc`, `Locator`, `.sort_select`, `test_inventory_smoke.py`, `.loc`, `saucedemo/conftest.py`, `site_config`, `test_users.py`, `playwright_sync_api`, `.component_roots`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `.loc` be split into smaller, more focused modules?**
  _Cohesion score 0.1368421052631579 - nodes in this community are weakly interconnected._