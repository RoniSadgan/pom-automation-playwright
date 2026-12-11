"""pom-scan: open a site's page, discover locators, and write them to sites/<site>/locators/<page>.yaml.

With --verify, compare existing locator files (and page objects) against the live page instead:
exit 0 = no drift, 1 = drift, 2 = a page couldn't be checked. --fix updates the locator files.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from playwright.sync_api import Browser, Page, sync_playwright

from framework.auth import create_storage_state
from framework.config import SiteConfig, load_site
from scanner import RedirectedError, ensure_on_page, scan_page, write_locator_file
from scanner.components import MIN_SLOT_INSTANCES
from scanner.states import StateError, scan_states

EXIT_OK, EXIT_DRIFT, EXIT_ERROR = 0, 1, 2


class LoginError(Exception):
    """Logging in (for an `auth: true` page or --user) failed, so the page can't be opened."""


class PageOpener:
    """Opens a site's pages in fresh contexts, logging in where needed (once per user per run)."""

    def __init__(self, browser: Browser, site: SiteConfig, user: str | None, storage_state: Path | None):
        self.browser, self.site, self.user, self.storage_state = browser, site, user, storage_state
        self._states: dict[str | None, Path] = {}
        self._login_errors: dict[str | None, LoginError] = {}  # failed logins aren't retried for every page

    def _state_for(self, page_name: str) -> Path | None:
        if self.storage_state is not None:
            return self.storage_state
        if not (self.user or self.site.requires_auth(page_name)):
            return None
        if self.user in self._login_errors:
            raise self._login_errors[self.user]
        if self.user not in self._states:
            # Log in fresh on every run: cheap, and saved sessions expire (saucedemo's after 10 minutes).
            try:
                self._states[self.user] = create_storage_state(self.browser, self.site, self.user)
            except Exception as exc:  # the site's login hook can fail any way (rejected, timeout, no user)
                who = self.user or self.site.default_user
                error = LoginError(f"Could not log in as '{who}': {exc}")
                self._login_errors[self.user] = error
                raise error from None
            print(f"Logged in as '{self.user or self.site.default_user}' (session saved to {self._states[self.user]})",
                  file=sys.stderr)
        return self._states[self.user]

    def open(self, page_name: str) -> Page:
        """Go to the page and wait for it to settle. Raises RedirectedError (with a hint) if bounced."""
        url = self.site.url_for(page_name)
        state = self._state_for(page_name)
        page = self.browser.new_context(storage_state=state).new_page()
        page.goto(url)
        page.wait_for_load_state("networkidle")
        try:
            ensure_on_page(page, url)
        except RedirectedError as exc:
            page.context.close()
            hint = (
                "The saved login may have expired: run `pom-auth` again."
                if state
                else f"Does it need a login? Mark it `auth: true` in config/sites/{self.site.name}.yaml."
            )
            raise RedirectedError(f"{exc}\n{hint}") from None
        return page


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pom-scan", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--site", required=True, help="site name, matching config/sites/<site>.yaml")
    parser.add_argument("--page", help="page name from the site config's 'pages' (optional with --verify: all pages)")
    parser.add_argument("--user", help="log in as this user first (default for `auth: true` pages: the site's default_user)")
    parser.add_argument("--storage-state", type=Path,
                        help="use a saved login (e.g. from `pom-auth --manual`) instead of logging in")
    parser.add_argument("--headed", action="store_true", help="show the browser while scanning")
    parser.add_argument("--flat", action="store_true",
                        help="don't group repeated structures (cards, rows) into components")
    states = parser.add_argument_group("page states (configured under pages.<page>.states)")
    states.add_argument("--state", help="run only this state (default: every state configured for the page)")
    states.add_argument("--no-states", action="store_true", help="scan the page as loaded only")
    parser.add_argument("--out", type=Path,
                        help="write the locator file here instead of sites/<site>/locators/<page>.yaml")
    verify = parser.add_argument_group("drift detection")
    verify.add_argument("--verify", action="store_true",
                        help="compare existing locator files and page objects with the live page; exit 1 on drift")
    verify.add_argument("--fix", action="store_true",
                        help="with --verify: update locator files (comments and hand edits are kept)")
    verify.add_argument("--strict", action="store_true",
                        help="with --verify: list size changes count as drift too")
    verify.add_argument("--json", action="store_true", help="with --verify: print the report as JSON")
    verify.add_argument("--markdown", action="store_true",
                        help="with --verify: print the report as Markdown tables (job summaries, issues, PRs)")
    args = parser.parse_args(argv)

    if (args.fix or args.strict or args.json or args.markdown) and not args.verify:
        parser.error("--fix, --strict, --json and --markdown need --verify")
    if args.json and args.markdown:
        parser.error("--json and --markdown can't be combined")
    if args.verify and (args.state or args.no_states or args.out):
        parser.error("--state, --no-states and --out are for scanning, not --verify")
    if args.state and args.no_states:
        parser.error("--state and --no-states can't be combined")
    if not args.verify and not args.page:
        parser.error("--page is required (unless you use --verify)")

    site = load_site(args.site)
    if args.verify:
        return run_verify(site, args)
    return run_scan(site, args)


def run_scan(site: SiteConfig, args: argparse.Namespace) -> int:
    url = site.url_for(args.page)
    locator_dir = site.site_dir / "locators"
    out_path = args.out or locator_dir / f"{args.page}.yaml"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not args.headed)
        opener = PageOpener(browser, site, args.user, args.storage_state)
        try:
            page = opener.open(args.page)
            result = scan_page(page, components=not args.flat)
            if not args.no_states:
                result = scan_states(opener.open, site, args.page, page, result, locator_dir,
                                     only=args.state).apply(result)
        except (RedirectedError, LoginError, StateError) as exc:
            print(f"error: {exc}\nNothing was written.", file=sys.stderr)
            return EXIT_ERROR
        finally:
            browser.close()

    suggestions, components = result.suggestions, result.components
    write_locator_file(out_path, args.page, url, suggestions, components)

    names = [s.name for s in suggestions] + [f"  {s.name}" for c in components for s in c.locators]
    width = max(map(len, names), default=10)
    print(f"Scanned {url}: {len(suggestions)} elements, {len(components)} components\n")
    for s in suggestions:
        flag = "" if s.unique else "   <-- NOT UNIQUE, needs review"
        if s.dynamic:
            flag += f"   (dynamic: appears in state '{s.state}')"
        print(f"  {s.name:<{width}}  {s.spec.describe()}{flag}")
    for c in components:
        print(f"\n  component {c.name} ({c.class_name}): {c.root.describe()}, {c.matches} instances")
        for s in c.locators:
            flag = f"   (optional: in {s.present_in} of {c.matches})" if s.optional else ""
            if s.dynamic:
                flag += f"   (dynamic: appears in state '{s.state}')"
            print(f"    {s.name:<{width}}{s.spec.describe()}{flag}")
        for skipped in c.skipped:
            print(f"    skipped: {skipped}  <-- no locator shared by at least {MIN_SLOT_INSTANCES} instances")
    print(f"\nWrote {out_path}")
    return EXIT_OK


def verify_targets(site: SiteConfig, page: str | None) -> list[str]:
    """Pages to verify: the one asked for, or every configured page that has a locator file."""
    locator_dir = site.site_dir / "locators"
    if page:
        site.url_for(page)  # raises a clear KeyError for unknown pages
        if not (locator_dir / f"{page}.yaml").exists():
            raise FileNotFoundError(f"No locator file {locator_dir / page}.yaml: run `pom-scan` first.")
        return [page]
    return [p for p in site.pages if (locator_dir / f"{p}.yaml").exists()]


def run_verify(site: SiteConfig, args: argparse.Namespace) -> int:
    # Imported here so a plain scan doesn't need ruamel.yaml loaded.
    from scanner.fix import apply_fixes
    from scanner.report import render_json, render_markdown, render_text
    from scanner.verify import PageReport, StateReplay, verify_locator_file

    try:
        pages = verify_targets(site, args.page)
    except (KeyError, FileNotFoundError) as exc:
        print(f"error: {exc.args[0]}", file=sys.stderr)
        return EXIT_ERROR
    if not pages:
        print(f"error: no locator files in {site.site_dir / 'locators'}", file=sys.stderr)
        return EXIT_ERROR

    reports, exit_code, blocks = [], EXIT_OK, []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not args.headed)
        opener = PageOpener(browser, site, args.user, args.storage_state)
        for name in pages:
            locator_file = site.site_dir / "locators" / f"{name}.yaml"
            report = PageReport(site.name, name, site.url_for(name), locator_file)
            try:
                page = opener.open(name)
            except (RedirectedError, LoginError) as exc:
                report.error = str(exc)
            else:
                replay = StateReplay(opener.open, site, name, site.site_dir / "locators")
                report.findings, info = verify_locator_file(page, locator_file, site.site_dir / "pages", replay)
                if info:
                    report.page_object, report.page_object_class = info.path, info.class_name
                    report.page_object_locs = frozenset(info.loc_names)
                    report.component_classes = {c.component: (c.class_name, frozenset(c.loc_names))
                                                for c in info.component_classes}
                page.context.close()
            applied = []
            if args.fix and not report.error:
                applied = apply_fixes(locator_file, report.findings)
                # A new entry can also supply a name the page object was missing.
                added = {(f.component, f.name) for f in applied if f.kind == "new"}
                applied += [f for f in report.findings
                            if f.kind == "missing_key" and f.name and (f.component, f.name) in added]
            report.applied = applied
            reports.append(report)
            blocks.append(render_text(report, args.strict, applied))
            remaining = [f for f in report.drift(args.strict) if f not in applied]
            if report.error:
                exit_code = EXIT_ERROR
            elif remaining and exit_code == EXIT_OK:
                exit_code = EXIT_DRIFT
        browser.close()

    if args.json:
        print(render_json(reports, args.strict))
    elif args.markdown:
        print(render_markdown([r.to_dict(args.strict) for r in reports]))
    else:
        print("\n\n".join(blocks))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
