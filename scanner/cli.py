"""pom-scan: open a site's page, discover locators, and write them to sites/<site>/locators/<page>.yaml."""

from __future__ import annotations

import argparse
import sys

from playwright.sync_api import sync_playwright

from framework.config import load_site
from scanner import scan_page, write_locator_file


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pom-scan", description=__doc__)
    parser.add_argument("--site", required=True, help="site name, matching config/sites/<site>.yaml")
    parser.add_argument("--page", required=True, help="page name from the site config's 'pages'")
    parser.add_argument("--headed", action="store_true", help="show the browser while scanning")
    args = parser.parse_args(argv)

    site = load_site(args.site)
    url = site.url_for(args.page)
    out_path = site.site_dir / "locators" / f"{args.page}.yaml"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not args.headed)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("networkidle")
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
