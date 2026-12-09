# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

Page Object Model framework for Playwright (Python sync API) + pytest. It has a locator scanner (`scanner/`)
and a scaffolding generator (`generator/`), demonstrated on saucedemo.com and the-internet.herokuapp.com.
See README.md for the workflow and design decisions.

## Environment

- Python 3.15 virtualenv at `.venv/`. The project is installed editable (`.venv/bin/pip install -e .`), and dependencies are listed in `pyproject.toml`.
- `pytest-playwright` provides the `page`/`browser` fixtures. The root `conftest.py` adds `site_config`, which is worked out
  from the test's path (`sites/<site>/...`). Site-specific fixtures live in `sites/<site>/conftest.py`.
- Browser binaries: `.venv/bin/playwright install chromium`

## Commands

```bash
.venv/bin/pytest                                  # all tests (unit + live sites)
.venv/bin/pytest tests/unit                       # offline scanner/generator tests
.venv/bin/pytest -m "not live"                    # skip tests that hit real websites
.venv/bin/pytest path/to/test_file.py::test_name  # single test
.venv/bin/pom-scan --site <site> --page <page>    # writes sites/<site>/locators/<page>.yaml
.venv/bin/pom-generate --site <site> [--page p]   # scaffolds missing page objects + smoke tests
```

## Conventions

- `framework/` must stay site-agnostic. Site specifics belong in `config/sites/*.yaml` and `sites/<site>/`.
- Locators live only in `sites/<site>/locators/*.yaml`. Page objects access them via `self.loc(name)` properties and never hold raw selectors.
- Page objects have actions only and return the next page object. `expect` assertions belong in tests.
- Generated files (`pages/*_page.py`, `tests/test_*_smoke.py`) are owned by humans after creation. Never run
  `pom-generate --force` on them without asking. Hand-written behaviour tests go in `tests/test_<page>.py`.
- Hand-written YAML entries skip the scanner's uniqueness check, so verify new ones by running the tests.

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
