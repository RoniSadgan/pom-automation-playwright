# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

Page Object Model framework for Playwright (Python sync API) + pytest. It has a locator scanner (`scanner/`)
and a scaffolding generator (`generator/`), demonstrated on saucedemo.com, the-internet.herokuapp.com and two local apps that pytest starts itself:
MockSocial in `sites/mocksocial/app/` (`.venv/bin/python -m sites.mocksocial.server`, port 8765) and
PayFlow, a wallet app in `sites/fintech/app/` (`.venv/bin/python -m sites.fintech.server`, port 8766).
See README.md for the workflow and design decisions.

## Environment

- Python 3.15 virtualenv at `.venv/`. The project is installed editable (`.venv/bin/pip install -e .`), and dependencies are listed in `pyproject.toml`.
- `pytest-playwright` provides the `page`/`browser`/`new_context` fixtures. The root `conftest.py` adds `site_config`
  (worked out from the test's path, `sites/<site>/...`), `login_as(user)` and `logged_in_page`. These log in once per
  user per session via `sites/<site>/auth.py` and reuse the storage state. Site-specific fixtures live in `sites/<site>/conftest.py`.
- Browser binaries: `.venv/bin/playwright install chromium`

## Commands

```bash
.venv/bin/pytest                                  # all tests (unit + live sites)
.venv/bin/pytest tests/unit                       # offline scanner/generator tests
.venv/bin/pytest -m "not live"                    # skip tests that hit real websites (MockSocial and PayFlow `local` tests still run)
.venv/bin/pytest -m "not users"                   # skip the slow SauceDemo multi-user matrix
.venv/bin/pytest tests/api -m "not live"          # API + API/UI tests against both local apps (~5 s)
.venv/bin/pytest -m "not live" --html=reports/report.html --self-contained-html   # what ci.yml runs (reports/ is gitignored)
.venv/bin/pytest -m users -rxX                    # only the matrix, with xfail reasons
.venv/bin/pytest path/to/test_file.py::test_name  # single test
.venv/bin/pom-scan --site <site> --page <page>    # writes sites/<site>/locators/<page>.yaml (--flat: no components)
.venv/bin/pom-scan --site <site> --page <p> --user <u>   # scan as a user (auto for `auth: true` pages)
.venv/bin/pom-scan --site <site> --page <p> [--state s | --no-states] [--out f]   # page states (pages.<p>.states)
.venv/bin/pom-scan --site <site> [--page p] --verify [--fix] [--strict] [--json | --markdown]   # drift check: exit 1 on drift
.venv/bin/python -m scanner.drift_issue {status|summary|sync --run-url u [--dry-run]} reports/*.json   # drift.yml helpers
.venv/bin/pom-generate --site <site> [--page p]   # scaffolds missing page objects + smoke tests
.venv/bin/pom-auth --site <site> [--user u] [--manual]   # save a login session to .auth/ (gitignored)
```

## Conventions

- `framework/` must stay site-agnostic. Site specifics belong in `config/sites/*.yaml` and `sites/<site>/`.
- Locators live only in `sites/<site>/locators/*.yaml`. Page objects access them via `self.loc(name)` properties and never hold raw selectors.
- Repeated structures (cards, rows) are components: a `components:` section in the YAML, and a `BaseComponent`
  subclass in the page module whose `loc(name)` resolves inside one instance (see `InventoryItem`). Keep the page's
  public API stable when moving lists to components; wrap all roots in the component for list reads.
- Page objects have actions only and return the next page object. `expect` assertions belong in tests.
- Generated files (`pages/*_page.py`, `tests/test_*_smoke.py`) are owned by humans after creation. Never run
  `pom-generate --force` on them without asking. Hand-written behaviour tests go in `tests/test_<page>.py`.
- Hand-written YAML entries skip the scanner's uniqueness check, so verify new ones by running the tests.
  Mark entries that only appear after an action `dynamic: true` plus `state: <name>` (a page state in the site
  config; `--verify` replays it to check the entry), component locators missing from some instances
  by design `optional: true` (not `dynamic`), and list elements left out on purpose under the file's
  top-level `ignore:` (or, inside a card, under that component's `ignore:`), so `pom-scan --verify` stays
  clean (exit 0) on an unchanged site.
- `pom-scan --verify --fix` only edits locator YAML (comments are kept). It never edits page objects.
- `.github/workflows/drift.yml` checks the live sites daily and keeps one `locator-drift` issue in step. Keep
  its jobs least-privilege, and keep CI setup in `.github/actions/setup-playwright` (shared, cached Chromium).
- `pom-scan` without `--out` overwrites the page's locator YAML, including hand edits. To check what a scan
  (or a new page state) produces against a curated file, scan with `--out` and compare.
- Users come from `site_config.user(name)`. Never hard-code credentials in tests.
- In `sites/saucedemo/tests/test_users.py`, add an `xfail(strict=True)` only for a failure you have seen on the live site,
  and give it a reason.
- `tests/api/` serves both local apps itself on free ports (`tests/api/conftest.py`, `LocalApp.site` is the site config
  pointed there) and never sets `*_BASE_URL`, so it can't clash with the site conftests. Its sessions come from
  `signed_in_state`, not `storage_state_for` (that cache is keyed by site name, not origin). A new local site needs
  an `APP_SPECS` entry there. Keep `pytest -m "not live"` network-free: mark anything that leaves localhost `live`.
- `.github/workflows/ci.yml` gates on `pom-scan --verify` for the local apps, then runs `-m "not live"` and uploads
  `reports/report.html` (pytest-html). Live sites stay in `tests.yml` and `drift.yml`.
- Page objects for lists that render after navigation should wait for content in `wait_until_loaded()`
  (see `InventoryPage`), because list reads like `all_inner_texts()` don't auto-wait.

## Hooks

`.claude/settings.json` runs `graphify hook-guard` before Bash/Grep/Read/Glob calls and after compaction. If one of those calls is blocked, follow the graphify rules below and don't try to bypass the hook.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
