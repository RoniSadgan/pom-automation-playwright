# Graph Report - pom_automation_playwright  (2026-12-09)

## Corpus Check
- 49 files · ~7,287 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 411 nodes · 720 edges · 27 communities (15 shown, 12 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 56 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- test_scanner.py
- SiteConfig
- .loc
- BasePage
- login_button
- login_button
- render.py
- cart_badge
- heading
- scanner/cli.py
- LoginPage
- site_config
- credentials
- pages
- checkboxes.yaml
- pom-automation-playwright

## God Nodes (most connected - your core abstractions)
1. `SiteConfig` - 27 edges
2. `LoginPage` - 19 edges
3. `BasePage` - 18 edges
4. `LocatorSpec` - 18 edges
5. `InventoryPage` - 18 edges
6. `LoginPage` - 18 edges
7. `generate_site()` - 14 edges
8. `scan_page()` - 13 edges
9. `ElementInfo` - 12 edges
10. `CheckboxesPage` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Design decisions` --references--> `InventoryPage`  [INFERRED]
  README.md → sites/saucedemo/pages/inventory_page.py
- `Environment` --references--> `site_config()`  [INFERRED]
  CLAUDE.md → conftest.py
- `site_config()` --uses--> `SiteConfig`  [INFERRED]
  conftest.py → framework/config.py
- `inventory_page()` --uses--> `SiteConfig`  [INFERRED]
  sites/saucedemo/conftest.py → framework/config.py
- `login_page()` --uses--> `SiteConfig`  [INFERRED]
  sites/saucedemo/conftest.py → framework/config.py

## Import Cycles
- None detected.

## Communities (27 total, 12 thin omitted)

### Community 0 - "test_scanner.py"
Cohesion: 0.06
Nodes (26): LocatorSpec, clear_marks(), collect_elements(), _role_and_name(), scan_page(), ElementInfo, LocatorSuggestion, build_candidates() (+18 more)

### Community 1 - "SiteConfig"
Cohesion: 0.09
Nodes (11): SiteConfig, test_login_page_loads(), test_locked_out_user_sees_error(), test_standard_user_can_log_in(), checkboxes_page(), login_page(), CheckboxesPage, test_checkboxes_page_loads() (+3 more)

### Community 2 - ".loc"
Cohesion: 0.08
Nodes (16): Design decisions, How it works, Limitations / next steps, Locator priority, POM Automation with Playwright + pytest, Project layout, Setup, Usage (+8 more)

### Community 3 - "BasePage"
Cohesion: 0.09
Nodes (5): BasePage, _cached_locators(), load_locators(), LocatorEntry, SecurePage

### Community 4 - "login_button"
Cohesion: 0.08
Nodes (30): attribute, strategy, unique, value, name, strategy, value, locators (+22 more)

### Community 5 - "login_button"
Cohesion: 0.07
Nodes (28): strategy, value, strategy, unique, value, locators, flash_message, login_button (+20 more)

### Community 6 - "render.py"
Cohesion: 0.14
Nodes (16): class_name(), _ensure_package(), generate_page(), generate_site(), GeneratedFile, pick_key_locators(), _write(), sites_dir() (+8 more)

### Community 7 - "cart_badge"
Cohesion: 0.11
Nodes (18): attribute, strategy, unique, value, attribute, strategy, unique, value (+10 more)

### Community 8 - "heading"
Cohesion: 0.11
Nodes (17): strategy, unique, value, name, strategy, unique, value, locators (+9 more)

### Community 9 - "scanner/cli.py"
Cohesion: 0.17
Nodes (5): load_site(), _resolve_credentials(), main(), main(), write_locator_file()

### Community 10 - "LoginPage"
Cohesion: 0.21
Nodes (4): LoginPage, test_invalid_login_shows_error(), test_logout_returns_to_login(), test_valid_login_reaches_secure_area()

### Community 11 - "site_config"
Cohesion: 0.13
Nodes (8): Commands, Conventions, Environment, graphify, Hooks, Project overview, site_config(), _site_from_path()

### Community 12 - "credentials"
Cohesion: 0.13
Nodes (14): base_url, credentials, locked_out_username, password, username, default, env, pages (+6 more)

### Community 13 - "pages"
Cohesion: 0.15
Nodes (12): base_url, credentials, password, username, pages, checkboxes, login, secure (+4 more)

### Community 14 - "checkboxes.yaml"
Cohesion: 0.22
Nodes (8): strategy, unique, value, locators, checkboxes, page, scanned_at, url

## Knowledge Gaps
- **1 isolated node(s):** `pom-automation-playwright`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 198 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SiteConfig` connect `SiteConfig` to `.loc`, `BasePage`, `scanner/cli.py`, `LoginPage`, `site_config`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `SiteConfig` (e.g. with `site_config()` and `BasePage`) actually correct?**
  _`SiteConfig` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pom-automation-playwright` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_scanner.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05970149253731343 - nodes in this community are weakly interconnected._
- **Why does `InventoryPage` connect `.loc` to `SiteConfig`, `BasePage`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `LoginPage` (e.g. with `login_page()` and `SecurePage`) actually correct?**
  _`LoginPage` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `SiteConfig` be split into smaller, more focused modules?**
  _Cohesion score 0.09302325581395349 - nodes in this community are weakly interconnected._