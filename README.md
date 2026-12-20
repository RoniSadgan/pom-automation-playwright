# POM Automation with Playwright + pytest

[![CI](https://github.com/RoniSadgan/pom-automation-playwright/actions/workflows/ci.yml/badge.svg)](https://github.com/RoniSadgan/pom-automation-playwright/actions/workflows/ci.yml)
[![Tests](https://github.com/RoniSadgan/pom-automation-playwright/actions/workflows/tests.yml/badge.svg)](https://github.com/RoniSadgan/pom-automation-playwright/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Playwright](https://img.shields.io/badge/playwright-python-2EAD33)
![Test count](https://img.shields.io/badge/tests-433-informational)

A Page Object Model test framework for Python that **discovers locators automatically** and **scaffolds
page objects and tests** for any website, instead of hand-coding everything for one site.

## Quick start

You need **Python 3.11+** and **Git**. Then, from a terminal:

```bash
# 1. Get the code
git clone https://github.com/RoniSadgan/pom-automation-playwright.git
cd pom-automation-playwright

# 2. Create a virtual environment and install the project + Chromium
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e .
playwright install chromium

# 3. Run the 345 offline tests (no internet needed, about 2.5 minutes)
pytest -m "not live"

# 4. Optional: the same run with an HTML report
pytest -m "not live" --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser to see the results. To watch the tests run in a real browser window,
add `--headed --slowmo 300`, for example `pytest sites/fintech --headed --slowmo 300`.
`pytest` with no options runs all 433 tests, including the ones against the live practice sites.
More commands are under [Usage](#usage).

It's demonstrated on two practice sites with different markup styles, plus two local mock apps:

| Site | Markup style | What the scanner picked |
|---|---|---|
| [saucedemo.com](https://www.saucedemo.com) | `data-test` attributes everywhere | test ids |
| [the-internet.herokuapp.com](https://the-internet.herokuapp.com) | no test ids, plain HTML | role + accessible name, labels |
| MockSocial (local, `sites/mocksocial/app/`) | `data-testid` plus semantic roles and labels | test ids, card component |
| PayFlow (local, `sites/fintech/app/`) | `data-testid` plus semantic roles and labels | test ids, activity-item component |

MockSocial is a small social app served from this repo: sign in, post to a feed of several mock users, like/unlike
posts, comment under them and save settings, all kept in the browser's localStorage, so every fresh browser starts from the same seed data.
Demo account: `demo@mocksocial.test` / `Demo123!`. pytest starts the server itself. Start it yourself to open it
in a browser or to run `pom-scan` (`.venv/bin/python -m sites.mocksocial.server`, http://127.0.0.1:8765).
Its tests are marked `local` (not `live`), so `pytest -m "not live"` runs them offline.

PayFlow is a small PayPal-style wallet served from this repo: log in, send money and add funds (with overdraft,
spending-limit and frozen-card checks), search/filter/sort activity, request money and pay or decline requests,
freeze the virtual card and switch the display currency (USD/EUR/ILS). Everything is kept in the browser's
localStorage, so every fresh browser starts from the same seed wallet. Demo account: `demo@payflow.test` / `PayFlow123!`.
pytest starts the server itself on a free port. Start it yourself to open it in a browser or to run `pom-scan`
(`.venv/bin/python -m sites.fintech.server`, http://127.0.0.1:8766). Its tests are marked `local` (not `live`),
so `pytest -m "not live"` runs them offline.

## Highlights

- **Locators are discovered, not hand-written.** `pom-scan` crawls a page (and its post-action *states*), ranks
  candidate locators and keeps only ones that match exactly one element. Page objects read them from YAML.
- **Drift detection.** `pom-scan --verify` re-checks every committed locator against the running site, and
  `--fix` proposes a reviewable YAML diff. A daily workflow keeps one `locator-drift` issue in step.
- **433 tests across four layers:** unit (scanner/generator), UI page-object suites for four sites, an
  HTTP/API layer with API+UI state checks, and a multi-user bug matrix with strict xfails.
- **Deterministic by default.** The two practice apps are served from this repo, so 345 tests run fully offline
  (`pytest -m "not live"`) in about 2.5 minutes, with no network and no shared state between tests.
- **CI on every push and PR**, with a drift gate and a self-contained HTML test report as a build artifact.

## Screenshots

The two practice apps in this repo, captured with Playwright (`docs/screenshots/`).

**PayFlow** (wallet: transfers, requests, card controls, currency switch)

| Dashboard | Activity | Cards & settings | Mobile |
|---|---|---|---|
| ![PayFlow dashboard](docs/screenshots/fintech-dashboard-desktop.png) | ![PayFlow activity](docs/screenshots/fintech-activity-desktop.png) | ![PayFlow wallet](docs/screenshots/fintech-wallet-desktop.png) | ![PayFlow dashboard on mobile](docs/screenshots/fintech-dashboard-mobile.png) |

**MockSocial** (social feed: posts, likes, comments, hashtags, settings)

| Feed | Settings | Login | Mobile |
|---|---|---|---|
| ![MockSocial feed](docs/screenshots/mocksocial-feed-desktop.png) | ![MockSocial settings](docs/screenshots/mocksocial-settings-desktop.png) | ![MockSocial login](docs/screenshots/mocksocial-login-desktop.png) | ![MockSocial feed on mobile](docs/screenshots/mocksocial-feed-mobile.png) |

<details>
<summary>PayFlow login</summary>

![PayFlow login](docs/screenshots/fintech-login-desktop.png)
</details>

## Architecture

```text
                        config/sites/<site>.yaml
                 (base URL, pages, page states, users)
                                  │
         ┌────────────────────────┼────────────────────────┐
         ▼                        ▼                        ▼
  scanner/  pom-scan      generator/  pom-generate   framework/  (site-agnostic)
  find + rank locators    scaffold page objects      BasePage · BaseComponent
  replay page states      and smoke tests (once)     LocatorSpec · SiteConfig
  --verify / --fix drift                             auth
         │                        │                        │
         ▼                        ▼                        │
  sites/<site>/locators/  ──► sites/<site>/pages/  ◄───────┘
  *.yaml                      *_page.py
  (locators as data)          (actions only, no selectors)
                                  │
         ┌────────────────────────┼────────────────────────┐
         ▼                        ▼                        ▼
  sites/<site>/tests/     tests/api/                 tests/unit/
  UI behaviour + smoke    HTTP contract, locator     scanner, generator,
  (pytest-playwright)     contract, API+UI state     config, drift
         │                        │
         ▼                        ▼
  live sites:             local apps served from this repo:
  saucedemo,              MockSocial  (sites/mocksocial/server.py, :8765)
  the-internet            PayFlow     (sites/fintech/server.py,    :8766)
```

CI (`.github/workflows/`):

```text
ci.yml     drift gate on local apps → "not live" tests → HTML report artifact
tests.yml  unit tests on Python 3.11 + latest → live-site tests + drift check
drift.yml  daily drift check of live sites → one locator-drift issue / fix PR
```

| Piece | Where | What it does |
|---|---|---|
| Locator scanner | `scanner/` (`pom-scan`) | Extracts visible interactive elements, ranks test id › role › label › placeholder › text › CSS, keeps unique ones, groups repeated cards into components, replays configured page states for elements that appear after an action. |
| Drift verifier | `scanner/verify.py`, `fix.py`, `report.py` | `--verify` checks every committed locator still resolves to one element (exit 1 on drift); `--fix` rewrites the YAML from vetted fallbacks, keeping comments. |
| POM generator | `generator/` (`pom-generate`) | Jinja2 templates that scaffold page objects and smoke tests from the YAML, once; humans own them afterwards. |
| Page objects | `sites/<site>/pages/` | Typed properties over `self.loc(name)`, actions that return the next page object, `BaseComponent` subclasses for cards and rows. |
| Local apps | `sites/mocksocial/`, `sites/fintech/` | Static HTML/JS apps with seeded data in localStorage, served by a tiny Python server with clean routes and `GET /health`. |
| API tests | `tests/api/` | Playwright `APIRequestContext` tests for routes, headers, payloads and errors, a locator-vs-markup contract, and API+UI state checks. |
| CI | `.github/workflows/`, `.github/actions/setup-playwright` | Shared setup with a cached Chromium; drift gate, tests, HTML report and failure traces as artifacts. |

## Test suite

| Suite | Location | Tests | Runs offline | What it covers |
|---|---|---:|:---:|---|
| SauceDemo | `sites/saucedemo/tests/` | 75 | – (`live`) | Login, inventory sort, cart, checkout, product details, menu; 35-test multi-user bug matrix with strict xfails |
| The Internet | `sites/the_internet/tests/` | 9 | – (`live`) | Form auth and checkboxes on a site with no test ids |
| MockSocial | `sites/mocksocial/tests/` | 78 | ✅ (`local`) | Login/session, posting, likes, comments, hashtags, char counters, settings, persistence, keyboard, responsive layout |
| PayFlow | `sites/fintech/tests/` | 80 | ✅ (`local`) | Transfers, overdraft/limit validation, requests, activity search/filter, card freeze, currencies, cross-page flows |
| API & API+UI | `tests/api/` | 29 | ✅ 25 · 4 `live` | Routes, `/health` payload, content types, caching headers, 404s, path traversal, HEAD/GET parity, 501 on writes, locator contract, client-side auth guard, stateless server vs UI state |
| Unit | `tests/unit/` | 162 | ✅ | Scanner ranking and uniqueness, components, page states, drift verify/fix, generator, config, CLI |
| **Total** | | **433** | **345** | |

```bash
# the 345 offline tests (what ci.yml runs)
pytest -m "not live"

# same, plus the self-contained HTML report
pytest -m "not live" --html=reports/report.html --self-contained-html

# API layer only (~5 s)
pytest tests/api -m "not live"

# API layer incl. the live HTTP checks
pytest -m api
```

## API tests (`tests/api/`)

The API layer talks to the two local apps over HTTP with Playwright's `APIRequestContext` (no extra HTTP
library). `tests/api/conftest.py` serves both apps on free ports and points each site's config at them, so
the same page objects drive the browser side of the API+UI tests.

- **HTTP contract** (`test_http_contract.py`): every page in `config/sites/<site>.yaml` has a route that
  serves its HTML with the right `<title>` and `data-page`; `GET /health` returns JSON listing every route;
  `/`, trailing slashes and query strings resolve; assets have the right `Content-Type`, `Content-Length`
  and `Cache-Control: no-store`; unknown paths are 404; raw `../` and encoded traversal never leak
  `server.py`; `HEAD` matches `GET`; `POST`/`PUT`/`DELETE`/`PATCH` are 501.
- **Locator contract** (`test_locator_contract.py`): every `test_id` in the committed locator YAML is
  shipped by the server, in the page's HTML or in `app.js`. A renamed `data-testid` fails here in
  milliseconds instead of as a UI timeout.
- **API + UI state** (`test_api_ui_state.py`): protected pages are a plain 200 over HTTP while the browser
  redirects to login (the auth guard is client-side); a signed-in page load makes only same-origin,
  successful, `no-store` requests with no console errors; a PayFlow transfer or a MockSocial post changes the
  UI and survives a reload while the server's response stays byte-for-byte identical, and a second browser
  still sees the seed data.
- **Live HTTP checks** (`test_live_endpoints.py`, marked `live`): status-code endpoints on
  the-internet.herokuapp.com and the SauceDemo app shell.

Writing these tests turned up a real server bug: only `GET` went through the route map, so `HEAD /dashboard`
returned 404 and `HEAD /` returned a directory listing of the app folder. `HEAD` now uses the same routing,
and `test_head_matches_get_and_write_methods_are_rejected` guards it.

## Continuous integration

| Workflow | Trigger | Steps |
|---|---|---|
| [`ci.yml`](.github/workflows/ci.yml) | push to `main`, pull requests | Cached Python + Chromium → serve both local apps (waits on `/health`) → `pom-scan --verify` on MockSocial and PayFlow (fails on drift) → `pytest -m "not live" --html=reports/report.html --self-contained-html` → upload `test-report` (14 days) and, on failure, screenshots/traces (7 days) |
| [`tests.yml`](.github/workflows/tests.yml) | push to `main`, pull requests | Unit tests on Python 3.11 and latest → live-site tests → drift check of SauceDemo and The Internet |
| [`drift.yml`](.github/workflows/drift.yml) | daily, manual | Checks live sites for locator drift and keeps one `locator-drift` issue (and optional fix PR) in step |

**Viewing the HTML report:** open a run under *Actions → CI*, download the `test-report` artifact from the
run summary, unzip it and open `report.html` in a browser (it's self-contained: no other files needed). Or
with the GitHub CLI: `gh run download --name test-report` and open `report.html`.

## How it works

```text
live page
   │  1. pom-scan
   ▼
locators/*.yaml          (locators as data)
   │  2. you review and edit the YAML
   │  3. pom-generate
   ▼
pages/ + tests/          (scaffolded once)
   │  4. you add actions
   ▼
page objects + behaviour tests that you own
```

1. **`pom-scan`** opens a page, finds every visible interactive element, builds candidate locators,
   and keeps the best one that matches **exactly that element and nothing else**. The result is a YAML file.
2. **You review the YAML**: delete clutter, rename keys, add elements that only appear later (error
   messages), fix anything flagged `unique: false`.
3. **`pom-generate`** turns each YAML into a page object (one property per locator, one class per
   component) and a smoke test.
4. **You own the generated code**: add actions (`login()`, `add_to_cart()`) and write behaviour tests.
   The generator never overwrites existing files unless you pass `--force`.

### Pages behind a login

Mark the page in the site config: `inventory: {path: /inventory.html, auth: true}`. Then:

- **`pom-scan`** logs in first through the site's `sites/<site>/auth.py` hook, which reuses the
  existing `LoginPage.login()`. It saves the session as a Playwright storage-state file, then scans
  in a context with those cookies. `--user problem` scans as a different user. For sites with
  CAPTCHA or MFA, run `pom-auth --manual` to log in by hand, then use `pom-scan --storage-state <file>`.
- **Tests** log in through the UI only once per user per test run (`storage_state_for`). After that,
  `logged_in_page` / `login_as("problem")` start already logged in. Generated smoke tests for `auth: true`
  pages use `logged_in_page` automatically.
- **Redirect guard:** if the browser doesn't stay on the requested page, `pom-scan` stops with an
  error. Without this check, scanning a protected page would silently scan the login page it was sent to.
- Saved sessions go to `.auth/` (gitignored), because they contain session cookies.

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
Repeated single elements (two identical checkboxes) become **one list entry** with a `matches: 2`
count, not two entries. Repeated *structures*, such as product cards, become components (below).

### Components (repeated cards and rows)

Without grouping, six product cards scan as six copies of every element, each with a per-item locator
(`add-to-cart-sauce-labs-backpack`, `text="$29.99"`): 54 entries for SauceDemo's inventory page. The
scanner now groups them into one component instead (16 page-level entries + 1 component):

```yaml
components:
  inventory_item:
    # matches every card, nothing else
    root: {strategy: test_id, value: inventory-item, attribute: data-test}
    matches: 6
    # resolved inside ONE card, and the same for every card
    locators:
      name: {strategy: test_id, value: inventory-item-name, attribute: data-test, unique: true}
      image: {strategy: role, value: img, unique: true}
      add_to_cart_button: {strategy: role, value: button, name: Add to cart, unique: true}
```

- **Detection:** siblings with the same tag are clustered if they share a root test id value, or if their
  structure is similar: tag paths 3 levels deep plus root classes, ignoring text and attribute values, with a
  Jaccard similarity of at least 0.6. So a card with an extra badge, or a sold-out card without its button,
  stays in the group. A cluster needs at least 2 members, and its median member at least 2 scanned elements.
  The second rule keeps simple repeats (a list of single links) flat. When groups nest, the outermost one wins.
- **Locators inside a component** are collected from the elements of *every* instance, not just the first.
  A locator must find at most one element in each instance and find it in at least 2 instances, so per-item
  values (product names, per-product test ids) are ruled out automatically. Priority: test id, then a **bare
  role** (the card already narrows the search, and names are copy that varies or changes with state),
  then the usual order, then classes (`img.inventory_item_img`, `.inventory_item_label a`). The best-priority
  locator decides which elements a slot is; a weaker one replaces it only if it finds all of those and more
  (`span.price` in every card when one card's price has no test id). Fallbacks find exactly the same elements.
  Names lose the component prefix (`inventory_item_price` -> `price`).
- **Optional locators:** a locator found in only some instances (an add button missing from sold-out cards)
  is written with `optional: true, present_in: <k>`. The generator gives its property an "Optional" docstring.
  An element in a single instance is printed as `skipped`, never dropped silently: with one card to go on it
  can't be told apart from per-item content.
- **Runtime:** `BaseComponent(root)` resolves its `loc(name)` inside the root. `BasePage` adds
  `component_roots(name)`, `components(Cls)` (every instance) and `component(Cls, has_text=..., has=...)`.
  Wrapping the root of *every* card gives list locators: `InventoryItem(page.inventory_items).name`
  matches all six names.
- **Generated code:** the component class goes in the page module, and the page gets `inventory_items`
  (all roots), `inventory_item_list()` and `inventory_item(has_text)`.
- `pom-scan --flat` turns grouping off.

### Page states (elements that appear after an action)

Error messages, cart badges and flash messages aren't on the page when it loads, so a plain scan can't see
them. List the actions that reveal them under the page's `states` in `config/sites/<site>.yaml`:

```yaml
pages:
  login:
    path: /
    states:
      empty_submit:
        - click: login_button          # a locator name from the page's YAML
  inventory:
    path: /inventory.html
    auth: true
    states:
      item_in_cart:
        # inside the first card
        - click: {component: inventory_item, target: add_to_cart_button}
  secure:
    path: /secure
    auth: true
    states:
      after_login:                     # starts on another page, must end on this one
        from: login
        steps:
          # user + field: no credentials written into the config
          - fill: {target: username_input, user: standard, field: username}
          - fill: {target: password_input, user: standard, field: password}
          - click: login_button
```

- **Steps:** `click`, `check`, `wait_for` (a target), `fill` / `select` (`target` + `value`, or `user` +
  `field`), `press` (`target` + `key`). A target is a locator name, `{component, target, nth}` or a raw
  `{strategy: ...}` spec. Names come from the start page's locator file, or the fresh scan of the page.
- **How:** each state runs in a fresh browser context (no cart or session leaks between states). After the
  steps the page must be the scanned page. Anything whose locator finds no *visible* element on the page as
  loaded appeared in that state, and is written with `dynamic: true, state: <name>`. Hidden-in-the-DOM
  messages count as appearing.
- **What's collected:** besides interactive and test-id elements, live regions (`role=alert`,
  `role=status`, `aria-live`) and elements with an `id`, such as the-internet's `<div id="flash">`. Text is
  never used as the locator for those: a message's text is the part that changes.
- **Inside components:** elements that appear inside a card (SauceDemo's "Remove" button, after "Add to
  cart") become dynamic component locators, e.g. `inventory_item.remove_button`. An action usually changes
  one card, so one instance is enough, and per-item values can't be ruled out by comparing cards. Instead:
  only **content-based** locators are used (role + name, text, label, placeholder; never test ids, ids or
  CSS, which are often per item, like `data-test="remove-sauce-labs-backpack"`), and the locator must find
  no visible element in any card on the page as loaded (a product name is there from the start).
- `pom-scan --state <name>` runs one state, `--no-states` none, `--out <file>` writes elsewhere (to compare
  with a curated YAML). Only list actions that are safe to repeat: they run on every scan.

### Drift detection (`pom-scan --verify`)

Sites change after the YAML was reviewed. `pom-scan --verify` re-checks the committed locator files
(and the page objects that use them) against the live page, without rewriting anything:

```console
$ pom-scan --site saucedemo --page login --verify
saucedemo/login  https://www.saucedemo.com/
  ~ changed    username_input  placeholder="Username"  ->  data-test="username"
                               a more stable locator is available (test_id instead of placeholder)
  - broken     login_button    data-test="login-btn"
                               matches no elements; a fallback still finds it
                               fix: data-test="login-button"
  + new        password_input  data-test="password"
  ! page obj   password_input
                               LoginPage uses self.loc("password_input") (line 28) but login.yaml has no such entry
  i state      empty_submit
                               replayed; 1 dynamic entry checked: error_message
  => DRIFT: 4 issues need attention (3 fixable with --fix)
```

| Finding | Meaning | Drift? | `--fix` |
|---|---|---|---|
| `- broken` | matches nothing (a list: matches nothing) | yes | uses the best locator for the element a fallback still finds, or for a rescanned element with the same name (e.g. a renamed test id) |
| `- ambiguous` | a `unique: true` entry matches several elements | yes | same as broken, if a fallback is unique |
| `~ changed` | still works, but a more stable strategy now exists (e.g. a test id was added) | yes | switches to it |
| `+ new` | an interactive element no entry covers | yes | appends it, marked `# added by pom-scan --verify` |
| `! page obj` | a page object calls `self.loc("x")` and the YAML has no `x` | yes | resolved only if a new entry supplies `x` |
| `i list` | a list's `matches:` count changed (that's data, not structure) | with `--strict` | updates `matches:` |
| `i state` (checked) | a page state was replayed and its dynamic entries checked | no | - |
| `- state` (failed) | a state couldn't be replayed: a step failed, or it ended on another page. Its entries weren't checked | yes | - |
| `i state` (missing) | a `dynamic: true` entry names a `state:` the site config doesn't have: only checked as dynamic | with `--strict` | - |
| `i dynamic` | a `dynamic: true` entry without a `state:` isn't on the page right now | no | - |

**Replaying states:** a `dynamic: true` entry with `state: <name>` (written by `pom-scan`, or by hand) is
checked by replaying that page state from the site config, in a fresh browser. A page entry needs a visible
match there, exactly one if `unique`; a component entry needs to be in at least one instance, at most once
per instance. If it doesn't appear: `- broken  error_message  did not appear in state 'empty_submit'`, and
a saved fallback that works in that state is the `--fix`. Each state is replayed once per page, for all
of its entries.

Exit codes: `0` no drift, `1` drift (after `--fix`: drift that still needs a human), `2` a page couldn't be
checked (e.g. redirected to a login page). Without `--page`, every page with a locator file is checked.
`--json` prints a machine-readable report (each finding says whether it's `drift` and whether `--fix` `fixed`
it), and `--markdown` prints Markdown tables for job summaries, issues and pull requests.

Two locator file keys keep the baseline clean:

```yaml
# elements left out on purpose: never reported as new (descendants included)
ignore:
  - '#page-footer'       # a plain string is CSS; a {strategy: ...} mapping works too
locators:
  flash_message:
    strategy: css
    value: '#flash'
    unique: true
    dynamic: true        # only appears after an action, so being absent isn't drift
    state: bad_login     # ...checked by replaying this state (pages.login.states)
```

Elements inside something a list entry or a component root matches belong to it and aren't reported as
new. For components, the root must still match (a changed instance count is `i list`), and each component
locator must find exactly one element in every instance (`- broken  inventory_item.price  missing in 1 of
6 instances`). An `optional: true` locator may be missing from some instances; missing from all of them is
`broken` (unless it's also `dynamic`), and a fallback for it qualifies if it finds at most one element per
instance in at least 2 instances. Elements inside an instance that no component locator finds are offered
as new component locators by the same rules `pom-scan` uses (`+ new  inventory_item.badge`, optional if
not in every instance), and `--fix` adds them to the component. A broken component locator whose element is
suggested under the same name (a renamed test id) is fixed instead of reported as broken + new. List
elements you left out of a component on purpose under that component's own `ignore:` (resolved inside each
instance), e.g. `ignore: [.inventory_item_img a]`, so they aren't suggested again.

`--fix` edits YAML with ruamel.yaml's round-trip mode, so comments, key order and quoting survive and
the diff shows only real changes. It never deletes a broken
entry and never edits page objects: it prints `@property` stubs for new entries instead.

### Drift monitoring (scheduled)

`.github/workflows/drift.yml` runs `pom-scan --verify` (with state replay) for every site in `config/sites/`
(except `local: true` ones) once a day, so drift shows up even in a week nobody pushes:

```text
⏰ daily 06:17 UTC, or "Run workflow" (with an optional "fix" box)
 └─ pom-scan --site <each site> --verify --json
    (a site with drift or errors is retried once after 30 s)
     ├─ Markdown report → the run's job summary, and the JSON reports as an artifact
     ├─ drift     → open, or update, one issue labelled "locator-drift"
     ├─ no drift  → close that issue as resolved
     ├─ a page couldn't be checked (site down, redirected)
     │            → comment on the issue if one is open;
     │              never opens or closes it on that alone
     └─ fix: true and drift
                  → pom-scan --verify --fix
                  → pull request from drift/fix-<date>
```

- **One issue, kept in step:** its body holds the latest report and is only edited when the report changes.
- **Fix pull requests are opt-in** (the `fix` input on a manual run). They contain locator YAML only, and
  list what was fixed and what still needs a human. Pull requests opened with the workflow's token don't
  start CI: close and reopen one (or push to it) to run the tests.
- **Least privilege:** the check job can write issues; only the fix job can push and open pull requests.
- On a pull request that changes the monitoring itself, the workflow does a dry run: the report and the
  issue actions it *would* take, nothing written.
- Locally: `pom-scan --site saucedemo --verify --json > saucedemo.json`, then
  `python -m scanner.drift_issue summary saucedemo.json` (or `status`, or `sync --run-url <url> --dry-run`).

Both workflows install Chromium through `.github/actions/setup-playwright`, which caches the browser
download, keyed on the Playwright version. The system libraries still come from apt on every run.

## Multi-user bug detection (SauceDemo)

SauceDemo has test users with deliberate bugs. `sites/saucedemo/tests/test_users.py` runs **the same
checks for every user**. Each known bug is marked `xfail(strict=True)` with a reason:

| Check | standard | problem | performance_glitch | error | visual |
|---|---|---|---|---|---|
| can log in | ✅ | ✅ | ✅ | ✅ | ✅ |
| login < 3 s | ✅ | ✅ | ❌ ~5.8 s | ✅ | ✅ |
| catalogue matches standard user | ✅ | ✅ | ✅ | ✅ | ❌ random prices |
| each product has its own image | ✅ | ❌ all 404 | ✅ | ✅ | ❌ Backpack 404 |
| add + remove every product | ✅ | ❌ | ✅ | ❌ JS error | ✅ |
| sort by price | ✅ | ❌ | ✅ | ❌ alert | ❌ |
| sort by name Z→A | ✅ | ❌ | ✅ | ❌ alert | ✅ |

Why `xfail(strict=True)` and not separate "assert the bug exists" tests:
- One test describes correct behaviour. Bugs are *exceptions* recorded next to it, with a reason.
- The suite stays green while the known bugs are there. If a bug stops happening, the test XPASSes
  and strict mode turns that into a failure, so stale expectations don't go unnoticed.
- Every ❌ above was **observed on the live site before it was marked**. The matrix also found the
  visual user's broken Backpack image, which manual exploration had missed.

`locked_out_user` is covered in `test_login.py`: its login is rejected with an error message.

## Project layout

```text
config/sites/<site>.yaml      base URL, page paths, credential env vars;
                              everything site-specific starts here
framework/                    site-agnostic core
  base_page.py                BasePage: open(), wait_until_loaded(), loc(name), components
  base_component.py           BaseComponent: one repeated structure (card, row);
                              loc(name) resolves inside its root
  naming.py                   what a component's members are called in generated page objects
  locator_spec.py             LocatorSpec: strategy + value -> Playwright Locator; YAML loading
  config.py                   SiteConfig + load_site(): pages, protected pages, named users
  auth.py                     log in + save storage state; pom-auth command
scanner/                      locator discovery (extract.py -> rank.py -> YAML)
                              + redirect guard
  components.py               groups repeated structures into components
  verify.py                   drift detection (--verify)
  fix.py                      comment-preserving YAML fixes (--fix)
  report.py                   drift report output
generator/                    Jinja2 templates + render.py
sites/<site>/
  locators/<page>.yaml        locator data (scanned, then reviewed)
  pages/<page>_page.py        page objects: locators + actions, no assertions
  tests/test_<page>_smoke.py  generated smoke tests
  tests/test_<page>.py        hand-written behaviour tests
  auth.py                     log_in(page, site, user): how to log in to this site
  conftest.py                 site fixtures (e.g. logged-in inventory_page)
tests/unit/                   offline tests for config, scanner, redirect guard and generator
tests/api/                    HTTP + API/UI tests against the local apps
                              (Playwright APIRequestContext)
docs/screenshots/             README screenshots of MockSocial and PayFlow
.github/workflows/            ci.yml (drift gate + offline tests + HTML report),
                              tests.yml, drift.yml
conftest.py                   site_config (from the test's folder), login_as, logged_in_page
```

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
playwright install chromium
```

## Usage

```bash
# Run everything (unit + live site tests)
pytest
pytest tests/unit                # offline only
pytest -m "not live"             # skip tests that hit real websites
pytest tests/api                 # API and API+UI tests
pytest -m "not users"            # skip the multi-user matrix (the slowest part, ~90 s)
pytest -m users -rxX             # only the matrix, listing each expected failure's reason

# Offline tests plus the HTML report
pytest -m "not live" --html=reports/report.html --self-contained-html

# Watch it run
pytest sites/saucedemo --headed --slowmo 300

# Add a new page or site
pom-scan --site the_internet --page login    # writes sites/the_internet/locators/login.yaml
pom-scan --site saucedemo --page inventory   # `auth: true` page: logs in first
pom-scan --site saucedemo --page inventory --user visual   # scan as another user
pom-scan --site saucedemo --page inventory --flat          # no component grouping

# Only one configured state (--no-states: none)
pom-scan --site saucedemo --page login --state empty_submit

# Write elsewhere, to compare with the committed file
pom-scan --site saucedemo --page login --out /tmp/login.yaml

# Scaffold missing page objects + smoke tests
pom-generate --site the_internet

# Check committed locators against the live site (exit 1 on drift)
pom-scan --site saucedemo --verify                       # every page with a locator file
pom-scan --site saucedemo --page login --verify --fix    # update the YAML, keep comments
pom-scan --site saucedemo --verify --strict --json       # list size changes count too; JSON
pom-scan --site saucedemo --verify --markdown            # Markdown tables (as in the issue)
python -m scanner.drift_issue summary saucedemo.json     # Markdown from saved --json output

# Just save a login session
pom-auth --site saucedemo [--user problem] [--manual]
```

To add a **new site**: create `config/sites/<name>.yaml` with `base_url`, `pages` and `users`. For pages
behind a login, also add `sites/<name>/auth.py`. Then scan and generate.
Failed tests save a screenshot and a trace in `test-results/` (`playwright show-trace <trace.zip>`).

Users are named in the site config (`site_config.user("locked_out")`). Any value can come from an env var
(for example `SAUCEDEMO_PASSWORD`). The defaults are the public demo values.

## Design decisions

The working rules for changing the project are in [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

- **Locators are data, not code.** A UI change means rescanning and reviewing a small YAML diff,
  not editing Python. Page objects never contain raw selectors.
- **Generate once, then own it.** Always regenerating would wipe out hand-written actions. The
  trade-off is that template improvements don't reach existing files. `smoke_test: false` in a YAML
  opts a page out of smoke tests, for example a confirmation page you can only reach by finishing a flow.
- **Fallbacks are informational, not "self-healing".** The scanner records alternative unique
  locators, but they're never tried automatically at runtime. A silently-switched locator hides real UI
  changes and can make tests pass for the wrong reason. When the main locator breaks, the test fails,
  and the YAML already lists vetted replacements. `pom-scan --verify --fix` uses them to locate the
  element and propose a fix, which shows up as a reviewable YAML diff, never as a runtime switch.
- **Generated tests only check the basics.** A tool can see *what is on* a page, not *what should
  happen*. Behaviour assertions (locked-out user sees an error) are written by hand.
- **Actions in pages, assertions in tests.** Page methods return the next page object
  (`login()` -> `InventoryPage`), so tests read like user journeys.
- **Uniqueness is checked against the scanned element itself.** Each element is marked temporarily
  during the scan, so a locator counts only if it matches *that* element, not just any single element.

## Limitations / next steps

- Replaying a state runs its actions again on the live site on every `--verify`, like `pom-scan` does.
  Keep states to actions that are safe to repeat.
- A per-item element that only appears after an action (a "View Backpack in cart" link revealed in one card)
  passes both component-state rules and is suggested. Review dynamic component locators before committing.
- An element in exactly one instance (the only "Sale" badge on the page) is `skipped` by the scanner and
  never suggested by `--verify`. Add it by hand with `optional: true`, or scan a page state where it
  appears in more instances.
- Optional locators made from text or an accessible name could pick up a value two items share by chance
  (two products priced `$9.99`). Review `optional: true` entries before committing.
- Shadow DOM and iframes aren't scanned.
