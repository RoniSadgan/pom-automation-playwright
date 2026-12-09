"""pom-generate: scaffold page objects and smoke tests from sites/<site>/locators/*.yaml."""

from __future__ import annotations

import argparse
import sys

from framework.config import PROJECT_ROOT
from generator.render import generate_site


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pom-generate", description=__doc__)
    parser.add_argument("--site", required=True, help="site name, matching sites/<site>/")
    parser.add_argument("--page", action="append", dest="pages",
                        help="page to generate (repeatable). Default: every page with a locator file")
    parser.add_argument("--force", action="store_true",
                        help="overwrite existing files. This discards your edits to them!")
    args = parser.parse_args(argv)

    try:
        results = generate_site(args.site, args.pages, force=args.force)
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    for result in results:
        print(f"  {result.action:<11} {result.path.relative_to(PROJECT_ROOT)}")
    if any(r.action == "skipped" for r in results):
        print("\nSkipped files already exist and may contain your edits. Use --force to overwrite them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
