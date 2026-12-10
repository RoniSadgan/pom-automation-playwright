# Graph Report - pom_automation_playwright  (2026-12-10)

## Corpus Check
- 67 files · ~21,309 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 928 nodes · 1842 edges · 59 communities (35 shown, 24 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 131 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `97716123`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_scanner.py
- the_internet/conftest.py
- LoginPage
- playwright_sync_api
- login_button
- login_button
- render.py
- InventoryPage
- heading
- SecurePage
- .loc
- site_config
- users
- pages
- checkboxes.yaml
- pom-automation-playwright
- SiteConfig
- locators
- naming.py
- CheckboxesPage
- with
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
- pytest
- scanner/__init__.py
- remove_button
- add_to_cart_button
- name
- price
- root

## God Nodes (most connected - your core abstractions)
1. `SiteConfig` - 52 edges
2. `LocatorSpec` - 51 edges
3. `InventoryPage` - 38 edges
4. `BasePage` - 25 edges
5. `Finding` - 23 edges
6. `ElementInfo` - 21 edges
7. `load_site()` - 20 edges
8. `LoginPage` - 19 edges
9. `scan_page()` - 19 edges
10. `load_locators()` - 19 edges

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

## Communities (59 total, 24 thin omitted)

### Community 0 - "test_scanner.py"
Cohesion: 0.15
Nodes (9): build_candidates(), clean_name(), test_candidates_are_in_priority_order(), test_clean_name_strips_icon_glyphs(), test_label_is_a_fallback_and_generated_ids_are_skipped(), test_repeated_elements_become_one_flagged_list_entry(), test_role_and_name_used_when_no_test_id(), test_test_id_beats_other_strategies() (+1 more)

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
Cohesion: 0.05
Nodes (11): Commands, Conventions, graphify, Hooks, Project overview, InventoryItem, InventoryPage, test_inventory_page_loads() (+3 more)

### Community 8 - "heading"
Cohesion: 0.09
Nodes (22): strategy, value, dynamic, strategy, unique, value, name, strategy (+14 more)

### Community 11 - "site_config"
Cohesion: 0.07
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

### Community 27 - "SiteConfig"
Cohesion: 0.05
Nodes (32): create_storage_state(), login_hook(), main(), state_path(), Credentials, load_site(), _parse_pages(), _parse_users() (+24 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "naming.py"
Cohesion: 0.25
Nodes (4): _component_name(), _slot_name(), to_snake(), test_to_snake()

### Community 30 - "CheckboxesPage"
Cohesion: 0.25
Nodes (4): CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

### Community 31 - "with"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, jobs, live, unit, name, needs (+27 more)

### Community 33 - "sort_select"
Cohesion: 0.40
Nodes (5): sort_select, attribute, strategy, unique, value

### Community 34 - "components.py"
Cohesion: 0.18
Nodes (8): find_components(), _find_groups(), _free(), _is_group(), _matches_exactly(), _root_candidates(), _slot_candidates(), _valid_slot()

### Community 35 - "verify.py"
Cohesion: 0.06
Nodes (42): _cached_components(), _cached_locators(), component_def(), ComponentDef, _entry(), load_components(), load_locators(), LocatorEntry (+34 more)

### Community 36 - "test_components.py"
Cohesion: 0.06
Nodes (39): LocatorSpec, component_members(), plural(), _belongs(), cluster_siblings(), _features(), similarity(), apply_fixes() (+31 more)

### Community 37 - "scanner/__init__.py"
Cohesion: 0.20
Nodes (3): component_class_name(), ComponentSuggestion, LocatorSuggestion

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
Cohesion: 0.24
Nodes (6): ElementInfo, choose_locator(), element_name(), _matches_only(), suggest_locators(), test_element_name_does_not_repeat_suffix()

### Community 47 - "scanner/cli.py"
Cohesion: 0.07
Nodes (19): main(), PageOpener, run_scan(), run_verify(), verify_targets(), ensure_on_page(), _normalise(), RedirectedError (+11 more)

### Community 48 - ".resolve"
Cohesion: 0.22
Nodes (3): hits(), hits_per_instance(), instance_hits()

### Community 51 - "scanner/__init__.py"
Cohesion: 0.16
Nodes (8): clear_marks(), collect_elements(), _role_and_name(), scan_page(), ScanResult, suggestions(), test_every_unique_suggestion_resolves_to_one_element(), test_scan_cleans_up_its_marker_attribute()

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 421 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `.__init__`, `the_internet/conftest.py`, `LoginPage`, `playwright_sync_api`, `test_components.py`, `InventoryPage`, `SecurePage`, `saucedemo/conftest.py`, `site_config`, `scanner/cli.py`, `pytest`, `CheckboxesPage`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 24 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `login_button` be split into smaller, more focused modules?**
  _Cohesion score 0.07459677419354839 - nodes in this community are weakly interconnected._
- **Why does `BasePage` connect `playwright_sync_api` to `.__init__`, `LoginPage`, `test_components.py`, `InventoryPage`, `SecurePage`, `.loc`, `site_config`, `CheckboxesPage`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `LocatorSpec` (e.g. with `_flow()` and `_set_spec()`) actually correct?**
  _`LocatorSpec` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `login_button` be split into smaller, more focused modules?**
  _Cohesion score 0.06881720430107527 - nodes in this community are weakly interconnected._