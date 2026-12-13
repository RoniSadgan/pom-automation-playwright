"""Contract between the committed locator YAML and what the server actually ships.

Every `test_id` a page object depends on must appear in the HTML the server returns for that page or in
/app.js (which builds the dynamic parts, e.g. MockSocial's trending tags). Renaming a data-testid in the app
fails here, over plain HTTP in milliseconds, instead of as a timeout in a UI test.
"""

from __future__ import annotations

from typing import Any

import pytest
import yaml
from playwright.sync_api import APIRequestContext

from framework.config import SITES_DIR
from tests.api.conftest import LocalApp

pytestmark = [pytest.mark.api, pytest.mark.local]


def test_ids(node: Any) -> set[str]:
    """Every test_id a locator file uses (locators and components; fallbacks aren't used at runtime)."""
    found: set[str] = set()
    if isinstance(node, dict):
        if node.get("strategy") == "test_id" and "value" in node:
            found.add(node["value"])
        for key, value in node.items():
            if key != "fallbacks":
                found |= test_ids(value)
    elif isinstance(node, list):
        for item in node:
            found |= test_ids(item)
    return found


test_ids.__test__ = False  # a helper, not a test


def test_every_committed_test_id_is_served(app: LocalApp, api: APIRequestContext) -> None:
    script = api.get("/app.js")
    assert script.status == 200
    js = script.text()
    missing: dict[str, list[str]] = {}
    checked = 0
    for page_name, path in app.site.pages.items():
        locator_file = SITES_DIR / app.name / "locators" / f"{page_name}.yaml"
        assert locator_file.exists(), f"no committed locators for page {page_name!r}"
        data = yaml.safe_load(locator_file.read_text())
        ids = test_ids({key: data.get(key) for key in ("locators", "components")})
        assert ids, f"{locator_file} has no test_id locators"
        page = api.get(path)
        assert page.status == 200
        html = page.text()
        gone = sorted(i for i in ids if f'"{i}"' not in html and f'"{i}"' not in js)
        if gone:
            missing[page_name] = gone
        checked += len(ids)
    assert not missing, f"locators point at data-testids the server no longer ships: {missing}"
    assert checked >= 20  # sanity: the YAML was really read
