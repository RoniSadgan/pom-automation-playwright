"""Render page objects and smoke tests from locator YAML files.

Generated files are a starting point and you own them afterwards: existing files are skipped unless
force=True. Locator YAML is the only thing meant to be regenerated freely (by pom-scan).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

from framework.config import CONFIG_DIR, SITES_DIR, load_site
from framework.locator_spec import load_components, load_locators
from framework.naming import component_class_name, plural

TEMPLATES = Path(__file__).parent / "templates"
KEY_SUFFIXES = ("_input", "_button", "_link", "_select", "_checkbox", "_radio")
MAX_KEY_LOCATORS = 5

_env = Environment(
    loader=FileSystemLoader(TEMPLATES),
    undefined=StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
    keep_trailing_newline=True,
)


@dataclass
class GeneratedFile:
    path: Path
    action: str  # "created", "overwritten" or "skipped"


def class_name(page_name: str) -> str:
    """'login' -> 'LoginPage', 'product_details' -> 'ProductDetailsPage'."""
    return "".join(part.capitalize() for part in page_name.split("_")) + "Page"


def pick_key_locators(locators: list[dict]) -> list[str]:
    """Locators the smoke test checks: unique form controls and buttons first, else the first few unique ones.
    Dynamic ones are never picked: they aren't on the page as loaded."""
    unique = [loc["name"] for loc in locators if loc["unique"] and not loc.get("dynamic")]
    key = [name for name in unique if name.endswith(KEY_SUFFIXES)] or unique[:3]
    return key[:MAX_KEY_LOCATORS]


def _write(path: Path, content: str, force: bool) -> GeneratedFile:
    if path.exists() and not force:
        return GeneratedFile(path, "skipped")
    action = "overwritten" if path.exists() else "created"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    return GeneratedFile(path, action)


def _ensure_package(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "__init__.py").touch()


def generate_page(site: str, page: str, force: bool = False, sites_dir: Path = SITES_DIR,
                  requires_auth: bool = False) -> list[GeneratedFile]:
    site_dir = sites_dir / site
    locator_file = site_dir / "locators" / f"{page}.yaml"
    entries = load_locators(locator_file)
    # `smoke_test: false` in the YAML opts a page out, e.g. pages you can't open directly without logging in.
    wants_smoke_test = (yaml.safe_load(locator_file.read_text()) or {}).get("smoke_test", True)
    locators = [
        {"name": name, "unique": e.unique, "describe": e.spec.describe(), "dynamic": e.dynamic}
        for name, e in entries.items()
    ]
    components = [
        {
            "name": name,
            "class_name": component_class_name(name),
            "plural": plural(name),
            "root": comp.root.spec.describe(),
            "matches": comp.root.matches or "several",
            "locators": [{"name": n, "unique": e.unique, "describe": e.spec.describe(),
                          "optional": e.optional, "present_in": e.present_in}
                         for n, e in comp.locators.items()],
        }
        for name, comp in load_components(locator_file).items()
    ]
    context = {
        "site": site,
        "page": page,
        "class_name": class_name(page),
        "module": f"{page}_page",
        "var": f"{page}_page",
        "locators": locators,
        "key_locators": pick_key_locators(locators),
        "components": components,
        "requires_auth": requires_auth,
        "page_fixture": "logged_in_page" if requires_auth else "page",
    }
    for package in (site_dir, site_dir / "pages", site_dir / "tests"):
        _ensure_package(package)
    results = [
        _write(site_dir / "pages" / f"{page}_page.py", _env.get_template("page.py.j2").render(context), force),
    ]
    if wants_smoke_test:
        smoke = _env.get_template("test_smoke.py.j2").render(context)
        results.append(_write(site_dir / "tests" / f"test_{page}_smoke.py", smoke, force))
    return results


def generate_site(site: str, pages: list[str] | None = None, force: bool = False,
                  sites_dir: Path = SITES_DIR, config_dir: Path = CONFIG_DIR) -> list[GeneratedFile]:
    """Generate every page that has a locator file (or only `pages`, if given)."""
    available = sorted(p.stem for p in (sites_dir / site / "locators").glob("*.yaml"))
    if not available:
        raise FileNotFoundError(f"No locator files in {sites_dir / site / 'locators'}. Run pom-scan first.")
    missing = set(pages or []) - set(available)
    if missing:
        raise FileNotFoundError(f"No locator file for page(s) {sorted(missing)}. Available: {available}")
    config = load_site(site, config_dir)
    results = []
    for page in pages or available:
        results += generate_page(site, page, force=force, sites_dir=sites_dir,
                                 requires_auth=config.requires_auth(page))
    return results
