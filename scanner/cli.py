"""pom-scan: open a site's page, discover locators, and write them to sites/<site>/locators/<page>.yaml."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from framework.auth import create_storage_state
from framework.config import load_site
from scanner import RedirectedError, ensure_on_page, scan_page, write_locator_file


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pom-scan", description=__doc__)
    parser.add_argument("--site", required=True, help="site name, matching config/sites/<site>.yaml")
    parser.add_argument("--page", required=True, help="page name from the site config's 'pages'")
    parser.add_argument("--user", help="log in as this user first (default for `auth: true` pages: the site's default_user)")
    parser.add_argument("--storage-state", type=Path,
                        help="use a saved login (e.g. from `pom-auth --manual`) instead of logging in")
    parser.add_argument("--headed", action="store_true", help="show the browser while scanning")
    args = parser.parse_args(argv)

    site = load_site(args.site)
    url = site.url_for(args.page)
    out_path = site.site_dir / "locators" / f"{args.page}.yaml"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not args.headed)
        state = args.storage_state
        if state is None and (args.user or site.requires_auth(args.page)):
            # Log in fresh on every scan: cheap, and saved sessions expire (saucedemo's after 10 minutes).
            state = create_storage_state(browser, site, args.user)
            print(f"Logged in as '{args.user or site.default_user}' (session saved to {state})")
        context = browser.new_context(storage_state=state)
        page = context.new_page()
        page.goto(url)
        page.wait_for_load_state("networkidle")
        try:
            ensure_on_page(page, url)
        except RedirectedError as exc:
            hint = (
                "The saved login may have expired: run `pom-auth` again."
                if state
                else f"Does it need a login? Mark it `auth: true` in config/sites/{site.name}.yaml."
            )
            print(f"error: {exc}\n{hint}\nNothing was written.", file=sys.stderr)
            return 2
        suggestions = scan_page(page)
        browser.close()

    write_locator_file(out_path, args.page, url, suggestions)

    width = max((len(s.name) for s in suggestions), default=10)
    print(f"Scanned {url}: {len(suggestions)} elements\n")
    for s in suggestions:
        flag = "" if s.unique else "   <-- NOT UNIQUE, needs review"
        print(f"  {s.name:<{width}}  {s.spec.describe()}{flag}")
    print(f"\nWrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
