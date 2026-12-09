"""Log in once and save the session (cookies + localStorage) as a Playwright storage-state file.

Used by pom-scan (to scan pages behind a login), by pytest fixtures (to skip the login form), and by
the `pom-auth` command. How to log in is site-specific, so each site provides `sites/<site>/auth.py`
with `log_in(page, site, user)`. This module imports it by name and stays site-agnostic.
"""

from __future__ import annotations

import argparse
import importlib
import sys
from collections.abc import Callable
from pathlib import Path

from playwright.sync_api import Browser, Page, sync_playwright

from framework.config import AUTH_DIR, Credentials, SiteConfig, load_site

LoginHook = Callable[[Page, SiteConfig, Credentials], None]


def state_path(site: SiteConfig, user_name: str | None = None) -> Path:
    return AUTH_DIR / site.name / f"{user_name or site.default_user}.json"


def login_hook(site: SiteConfig) -> LoginHook:
    module_name = f"sites.{site.name}.auth"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        if exc.name != module_name:
            raise
        raise RuntimeError(
            f"Site '{site.name}' has no login hook. Create sites/{site.name}/auth.py with "
            "`def log_in(page, site, user): ...`, or use --manual."
        ) from None
    return module.log_in


def create_storage_state(
    browser: Browser,
    site: SiteConfig,
    user_name: str | None = None,
    path: Path | None = None,
    manual: bool = False,
) -> Path:
    """Log in in a fresh browser context and save its storage state to `path`."""
    path = path or state_path(site, user_name)
    context = browser.new_context()
    try:
        page = context.new_page()
        if manual:
            page.goto(site.base_url)
            input(f"Log in to {site.base_url} in the browser window, then press Enter here... ")
        else:
            login_hook(site)(page, site, site.user(user_name))
        path.parent.mkdir(parents=True, exist_ok=True)
        context.storage_state(path=path)
    finally:
        context.close()
    return path


def main(argv: list[str] | None = None) -> int:
    """pom-auth: log in to a site and save the session to .auth/<site>/<user>.json."""
    parser = argparse.ArgumentParser(prog="pom-auth", description=main.__doc__)
    parser.add_argument("--site", required=True)
    parser.add_argument("--user", help="user name from the site config (default: the site's default_user)")
    parser.add_argument("--manual", action="store_true",
                        help="open a browser and log in by hand (for CAPTCHA/MFA). Implies --headed")
    parser.add_argument("--headed", action="store_true")
    args = parser.parse_args(argv)

    site = load_site(args.site)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not (args.headed or args.manual))
        path = create_storage_state(browser, site, args.user, manual=args.manual)
        browser.close()
    print(f"Saved login state for '{args.user or site.default_user}' to {path}")
    print("It contains session cookies: keep it out of git (.auth/ is ignored).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
