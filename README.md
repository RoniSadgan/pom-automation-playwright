# POM Automation with Playwright + pytest

A Page Object Model test framework for Python that **discovers locators automatically** and **scaffolds
page objects and tests** for any website, instead of hand-coding everything for one site.

It's demonstrated on two practice sites with different markup styles:

| Site | Markup style | What the scanner picked |
|---|---|---|
| [saucedemo.com](https://www.saucedemo.com) | `data-test` attributes everywhere | test ids |
| [the-internet.herokuapp.com](https://the-internet.herokuapp.com) | no test ids, plain HTML | role + accessible name, labels |

## How it works

```
 pom-scan                    review              pom-generate                 you
 ────────►  locators/*.yaml  ───────►  (edit YAML)  ──────────►  pages/ + tests/  ───►  add actions
 (live page)   (data)                                (scaffolded once)          + behaviour tests
```

1. **`pom-scan`** opens a page, finds every visible interactive element, builds candidate locators,
   and keeps the best one that matches **exactly that element and nothing else**. The result is a YAML file.
2. **You review the YAML**: delete clutter, rename keys, add elements that only appear later (error
   messages), fix anything flagged `unique: false`.
3. **`pom-generate`** turns each YAML into a page object (one property per locator) and a smoke test.
4. **You own the generated code**: add actions (`login()`, `add_to_cart()`) and write behaviour tests.
   The generator never overwrites existing files unless you pass `--force`.

### Locator priority

| # | Strategy | Example | Why this rank |
|---|---|---|---|
| 1 | test id | `data-test="login-button"` | Added for testing on purpose; survives text and layout changes |
| 2 | role + accessible name | `role=button[name="Login"]` | What users and screen readers see; survives markup refactors |
| 3 | label | `label="Email address"` | Stable for form fields with a real `<label>` |
| 4 | placeholder | `placeholder="Search"` | Placeholders are copy and change often |
| 5 | text | `text="Details"` | Breaks when the copy changes or the page is translated |
| 6 | css id | `#username` | OK if hand-written. Generated-looking ids (`ember123`, hashes) are skipped |
| 7 | css name | `input[name="user"]` | Last resort for form fields |

XPath and `nth()` are never generated, because they encode page structure, and structure changes most often.
If nothing is unique, the element is still written, flagged `unique: false`, so a human decides.

## Project layout

```
config/sites/<site>.yaml     base URL, page paths, credential env vars. Everything site-specific starts here
framework/                   site-agnostic core
  base_page.py               BasePage: open(), wait_until_loaded(), loc(name)
  locator_spec.py            LocatorSpec: strategy + value -> Playwright Locator; YAML loading
  config.py                  SiteConfig + load_site()
scanner/                     locator discovery (extract.py -> rank.py -> YAML)
generator/                   Jinja2 templates + render.py
sites/<site>/
  locators/<page>.yaml       locator data (scanned, then reviewed)
  pages/<page>_page.py       page objects: locators + actions, no assertions
  tests/test_<page>_smoke.py generated smoke tests
  tests/test_<page>.py       hand-written behaviour tests
  conftest.py                site fixtures (e.g. logged-in `inventory_page`)
tests/unit/                  offline tests for the scanner and generator
conftest.py                  `site_config` fixture (worked out from the test's folder)
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
playwright install chromium
```

## Usage

```bash
# Run everything (unit + live site tests)
pytest
pytest tests/unit            # offline only
pytest -m "not live"         # skip tests that hit real websites
pytest sites/saucedemo --headed --slowmo 300   # watch it run

# Add a new page or site
pom-scan --site the_internet --page login      # writes sites/the_internet/locators/login.yaml
pom-generate --site the_internet               # scaffolds missing page objects + smoke tests
```

To add a **new site**: create `config/sites/<name>.yaml` with `base_url` and `pages`, then scan and generate.
Failed tests save a screenshot and a trace in `test-results/` (`playwright show-trace <trace.zip>`).

Credentials come from env vars named in the site config (for example `SAUCEDEMO_PASSWORD`). The defaults are the
public demo values.

## Design decisions

- **Locators are data, not code.** A UI change means rescanning and reviewing a small YAML diff,
  not editing Python. Page objects never contain raw selectors.
- **Generate once, then own it.** Always regenerating would wipe out hand-written actions. The
  trade-off is that template improvements don't reach existing files. `smoke_test: false` in a YAML
  opts a page out of smoke tests, for example pages that require a login.
- **Fallbacks are informational, not "self-healing".** The scanner records alternative unique
  locators, but they're never tried automatically at runtime. A silently-switched locator hides real UI
  changes and can make tests pass for the wrong reason. When the main locator breaks, the test fails,
  and the YAML already lists vetted replacements.
- **Generated tests only check the basics.** A tool can see *what is on* a page, not *what should
  happen*. Behaviour assertions (locked-out user sees an error) are written by hand.
- **Actions in pages, assertions in tests.** Page methods return the next page object
  (`login()` -> `InventoryPage`), so tests read like user journeys.
- **Uniqueness is checked against the scanned element itself.** Each element is marked temporarily
  during the scan, so a locator counts only if it matches *that* element, not just any single element.

## Limitations / next steps

- The scanner sees one page in one state. Pages behind a login (`inventory`, `secure`) have hand-written YAML.
  Next: scanning with saved auth (`storage_state`).
- `pom-scan --verify`: re-check committed YAML against the live site and report broken locators.
- Shadow DOM and iframes aren't scanned.
- GitHub Actions CI.
