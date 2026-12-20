# Contributing

How work is done in this project. Setup and commands are in the [README](../README.md).

## Structure

- `framework/` stays site-agnostic. Anything specific to one site belongs in
  `config/sites/<site>.yaml` and `sites/<site>/`.
- Locators live only in `sites/<site>/locators/*.yaml`. Page objects read them through
  `self.loc(name)` and never hold raw selectors.
- Repeated structures (cards, rows) are components: a `components:` section in the YAML and a
  `BaseComponent` subclass in the page module (see `InventoryItem`).
- Page objects contain actions only and return the next page object. `expect` assertions belong
  in tests.
- Page objects for lists that render after navigation wait for their content in
  `wait_until_loaded()`, because list reads like `all_inner_texts()` don't wait on their own.

## Generated files

- `pom-generate` creates page objects and smoke tests. After that they belong to whoever edits
  them: don't regenerate them with `--force`. Hand-written behaviour tests go in
  `tests/test_<page>.py`.
- `pom-scan` without `--out` overwrites a page's locator YAML, including hand edits. To compare a
  new scan with a curated file, scan with `--out` and diff.

## Locator YAML

- Hand-written entries skip the scanner's uniqueness check, so run the tests after adding one.
- Mark entries that appear only after an action `dynamic: true` with `state: <name>`, component
  locators missing from some instances by design `optional: true`, and elements left out on
  purpose under `ignore:`. Then `pom-scan --verify` stays clean (exit 0) on an unchanged site.
- `pom-scan --verify --fix` edits only locator YAML, never page objects.

## Tests

- Users come from `site_config.user(name)`. Credentials are never hard-coded in tests.
- In the SauceDemo multi-user matrix, add an `xfail(strict=True)` only for a failure seen on the
  live site, and give it a reason.
- `pytest -m "not live"` must stay network-free: mark any test that leaves localhost `live`.
- `tests/api/` starts both local apps on free ports itself and never sets `*_BASE_URL`.

## CI

- `ci.yml` checks the local apps with `pom-scan --verify`, then runs `-m "not live"` and uploads
  the HTML report. Live sites run in `tests.yml` and the daily `drift.yml`.
- Workflows keep least-privilege permissions, and shared setup lives in
  `.github/actions/setup-playwright`.

## Commits

- Small commits, one logical change each, with a clear message.
- Run the tests that cover a change before committing it.
