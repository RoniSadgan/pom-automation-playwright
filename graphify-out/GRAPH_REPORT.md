# Graph Report - pom_automation_playwright  (2026-12-10)

## Corpus Check
- 67 files · ~22,344 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 941 nodes · 1886 edges · 65 communities (39 shown, 26 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 140 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c4e1d479`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- LocatorSpec
- test_verify.py
- playwright_sync_api
- login_button
- login_button
- render.py
- InventoryPage
- heading
- BasePage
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
- title
- locators
- ElementInfo
- scanner/cli.py
- .resolve
- test_users.py
- scanner/__init__.py
- remove_button
- add_to_cart_button
- name
- price
- root
- CLAUDE.md
- test_inventory_smoke.py

## God Nodes (most connected - your core abstractions)
1. `LocatorSpec` - 55 edges
2. `SiteConfig` - 52 edges
3. `InventoryPage` - 38 edges
4. `BasePage` - 25 edges
5. `Finding` - 23 edges
6. `ElementInfo` - 21 edges
7. `find_components()` - 20 edges
8. `scan_page()` - 20 edges
9. `load_site()` - 20 edges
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

## Communities (65 total, 26 thin omitted)

### Community 0 - "LocatorSpec"
Cohesion: 0.08
Nodes (18): LocatorSpec, clean_name(), test_cards_become_one_component_with_a_shared_root(), test_cards_with_extra_or_missing_elements_stay_one_component(), test_cards_without_test_ids_group_by_similar_structure(), test_component_locators_are_shared_by_every_instance(), test_slots_are_aggregated_across_every_card(), test_clean_name_strips_icon_glyphs() (+10 more)

### Community 1 - "test_verify.py"
Cohesion: 0.12
Nodes (15): apply_fixes(), _flow(), _new_entry(), _set_matches(), _set_spec(), _target(), _yaml(), drift() (+7 more)

### Community 4 - "login_button"
Cohesion: 0.07
Nodes (31): attribute, dynamic, strategy, unique, value, name, strategy, value (+23 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (30): strategy, value, dynamic, strategy, unique, value, ignore, locators (+22 more)

### Community 6 - "render.py"
Cohesion: 0.09
Nodes (24): _entry(), load_components(), load_locators(), _read(), class_name(), _ensure_package(), generate_page(), generate_site() (+16 more)

### Community 7 - "InventoryPage"
Cohesion: 0.17
Nodes (4): InventoryPage, test_adding_a_product_updates_cart_badge(), test_inventory_lists_products(), test_removing_a_product_updates_cart_badge()

### Community 8 - "heading"
Cohesion: 0.09
Nodes (22): strategy, value, dynamic, strategy, unique, value, name, strategy (+14 more)

### Community 9 - "BasePage"
Cohesion: 0.15
Nodes (6): BasePage, log_in(), LoginPage, SecurePage, test_login_page_loads(), test_secure_page_loads()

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
Cohesion: 0.12
Nodes (12): Credentials, load_site(), _parse_pages(), _parse_users(), _resolve(), log_in(), config_dir(), test_default_user_and_shared_password() (+4 more)

### Community 28 - "locators"
Cohesion: 0.05
Nodes (43): name, strategy, unique, value, name, strategy, value, name (+35 more)

### Community 29 - "framework/auth.py"
Cohesion: 0.20
Nodes (4): create_storage_state(), login_hook(), main(), state_path()

### Community 30 - "CheckboxesPage"
Cohesion: 0.16
Nodes (6): checkboxes_page(), login_page(), CheckboxesPage, test_checkboxes_page_loads(), test_checkboxes_can_be_toggled(), test_initial_state()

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
Cohesion: 0.15
Nodes (12): _component_name(), find_components(), hits(), _find_groups(), _free(), _is_group(), _matches_exactly(), _root_candidates() (+4 more)

### Community 35 - "verify.py"
Cohesion: 0.09
Nodes (26): _cached_components(), _cached_locators(), component_def(), ComponentDef, LocatorEntry, _line(), _better_locator(), check_page_object() (+18 more)

### Community 36 - "test_components.py"
Cohesion: 0.10
Nodes (29): _belongs(), cluster_siblings(), _features(), similarity(), _classes(), generated(), locator_file(), product() (+21 more)

### Community 37 - "scanner/__init__.py"
Cohesion: 0.12
Nodes (7): component_class_name(), component_members(), plural(), ComponentSuggestion, LocatorSuggestion, test_card_elements_leave_the_flat_list_and_small_repeats_stay(), test_plural()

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
Cohesion: 0.16
Nodes (10): _slot_candidates(), ElementInfo, build_candidates(), choose_locator(), element_name(), is_interactive(), _matches_only(), suggest_locators() (+2 more)

### Community 47 - "scanner/cli.py"
Cohesion: 0.06
Nodes (19): main(), main(), PageOpener, run_scan(), run_verify(), verify_targets(), ensure_on_page(), _normalise() (+11 more)

### Community 50 - "test_users.py"
Cohesion: 0.21
Nodes (9): inventory_as(), test_add_and_remove_every_product(), test_catalogue_matches_standard_user(), test_each_product_has_its_own_image(), test_login_is_fast(), test_sort_by_name_z_to_a(), test_sort_by_price_low_to_high(), test_user_can_log_in() (+1 more)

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

### Community 59 - "CLAUDE.md"
Cohesion: 0.29
Nodes (5): Commands, Conventions, graphify, Hooks, Project overview

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 424 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `playwright_sync_api`, `test_components.py`, `BasePage`, `site_config`, `saucedemo/conftest.py`, `scanner/cli.py`, `test_users.py`, `test_inventory_smoke.py`, `config.py`, `framework/auth.py`, `CheckboxesPage`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `LocatorSpec` (e.g. with `find_components()` and `hits_per_instance()`) actually correct?**
  _`LocatorSpec` has 18 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `LocatorSpec` be split into smaller, more focused modules?**
  _Cohesion score 0.08374384236453201 - nodes in this community are weakly interconnected._
- **Why does `BasePage` connect `BasePage` to `SiteConfig`, `.loc`, `playwright_sync_api`, `test_components.py`, `InventoryPage`, `.loc`, `site_config`, `.component_roots`, `.wait_until_loaded`, `CheckboxesPage`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `SiteConfig` (e.g. with `login_as()` and `site_config()`) actually correct?**
  _`SiteConfig` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_verify.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._