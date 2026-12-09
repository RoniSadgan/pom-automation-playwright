"""Drift detection tests: verify a locator file against two versions of a static page, offline.

drift_v1.html is the page the locator file was written for; drift_v2.html is the same page after a
"release" that renames test ids, duplicates a button, adds elements and shrinks a list.
"""

import shutil
from pathlib import Path

import pytest
from playwright.sync_api import Page

from framework.locator_spec import LocatorSpec, load_locators
from scanner.extract import SCAN_ATTR
from scanner.fix import ADDED_COMMENT, apply_fixes
from scanner.report import render_text
from scanner.verify import PageReport, find_page_object, load_ignore, verify_locator_file, verify_page

FIXTURES = Path(__file__).parent / "fixtures"

PAGE_OBJECT = '''\
from framework.base_page import BasePage


class OrdersPage(BasePage):
    PAGE_NAME = "orders"

    @property
    def save_button(self):
        return self.loc("save_button")

    def archive(self):
        self.loc("archive_button").click()  # entry was never added to the YAML
'''


@pytest.fixture
def locator_file(tmp_path: Path) -> Path:
    path = tmp_path / "locators" / "orders.yaml"
    path.parent.mkdir()
    shutil.copy(FIXTURES / "drift_locators.yaml", path)
    return path


def _verify(page: Page, version: str, locator_file: Path) -> dict:
    page.set_content((FIXTURES / f"drift_{version}.html").read_text())
    findings = verify_page(page, load_locators(locator_file), load_ignore(locator_file))
    return {f.name: f for f in findings}


@pytest.fixture
def drift(page: Page, locator_file: Path) -> dict:
    return _verify(page, "v2", locator_file)


def test_unchanged_page_has_no_drift(page: Page, locator_file: Path):
    findings = _verify(page, "v1", locator_file)
    assert [(f.name, f.kind) for f in findings.values()] == [("toast", "dynamic_absent")]


def test_broken_locator_with_working_fallback_is_fixable(drift):
    f = drift["save_button"]
    assert f.kind == "broken"
    assert f.new == LocatorSpec("test_id", "save-button", attribute="data-testid")  # best locator, found via fallback


def test_renamed_test_id_is_paired_with_the_rescanned_element(drift):
    f = drift["remove_order_button"]
    assert f.kind == "broken"
    assert f.new == LocatorSpec("test_id", "remove-order", attribute="data-testid")
    assert not [x for x in drift.values() if x.kind == "new" and x.new == f.new]  # not also reported as new


def test_locator_matching_several_elements_is_ambiguous(drift):
    f = drift["cancel_button"]
    assert f.kind == "ambiguous"
    assert not f.fixable


def test_more_stable_locator_is_reported_as_changed(drift):
    f = drift["help_link"]
    assert f.kind == "changed"
    assert f.old == LocatorSpec("role", "link", name="Help")
    assert f.new == LocatorSpec("test_id", "help-link", attribute="data-testid")


def test_new_interactive_element_is_reported(drift):
    assert drift["export_button"].kind == "new"
    assert drift["export_button"].new == LocatorSpec("role", "button", name="Export")


def test_ignored_and_list_owned_elements_are_not_new(drift):
    new = [f.name for f in drift.values() if f.kind == "new"]
    assert new == ["export_button"]  # not the footer links, not the "Open" buttons inside orders


def test_list_size_change_and_absent_dynamic_entry_are_info_only(drift):
    assert drift["orders"].kind == "list_count"
    assert drift["orders"].matches == 2
    assert drift["toast"].kind == "dynamic_absent"
    report = PageReport("demo", "orders", "", Path("orders.yaml"), findings=list(drift.values()))
    assert drift["orders"] not in report.drift()
    assert drift["orders"] in report.drift(strict=True)
    assert drift["toast"] not in report.drift(strict=True)


def test_verify_cleans_up_scan_marks(page: Page, drift):
    assert page.locator(f"[{SCAN_ATTR}]").count() == 0


def test_page_object_using_unknown_locator_is_drift(page: Page, locator_file: Path, tmp_path: Path):
    pages = tmp_path / "pages"
    pages.mkdir()
    (pages / "orders_page.py").write_text(PAGE_OBJECT)
    assert find_page_object(pages, "orders").class_name == "OrdersPage"
    page.set_content((FIXTURES / "drift_v1.html").read_text())
    findings, info = verify_locator_file(page, locator_file, pages)
    missing = [f for f in findings if f.kind == "missing_key"]
    assert [f.name for f in missing] == ["archive_button"]
    assert "line 12" in missing[0].detail


def test_fix_updates_yaml_and_keeps_comments(page: Page, locator_file: Path, drift):
    before = locator_file.read_text()
    applied = apply_fixes(locator_file, list(drift.values()))
    after = locator_file.read_text()

    assert {f.name for f in applied} == {"save_button", "remove_order_button", "help_link", "export_button", "orders"}
    for comment in ("This comment must survive --fix", "# links we don't automate", "# primary action",
                    "# one per order", "# appears after saving"):
        assert comment in after
    assert f"export_button:  # {ADDED_COMMENT}" in after
    assert "value: delete-btn" not in after and "value: delete-btn" in before

    entries = load_locators(locator_file)
    assert entries["save_button"].spec == LocatorSpec("test_id", "save-button", attribute="data-testid")
    assert LocatorSpec("role", "button", name="Save") in entries["save_button"].fallbacks
    assert entries["help_link"].spec.strategy == "test_id"
    assert entries["orders"].matches == 2
    assert entries["cancel_button"].spec == LocatorSpec("role", "button", name="Cancel")  # left for a human

    # Re-verifying the fixed file leaves only what needs a human.
    remaining = _verify(page, "v2", locator_file)
    assert {(f.name, f.kind) for f in remaining.values()} == {("cancel_button", "ambiguous"), ("toast", "dynamic_absent")}


def test_fix_without_changes_leaves_file_untouched(page: Page, locator_file: Path):
    before = locator_file.read_text()
    assert apply_fixes(locator_file, list(_verify(page, "v1", locator_file).values())) == []
    assert locator_file.read_text() == before


def test_report_text(drift, locator_file: Path):
    report = PageReport("demo", "orders", "https://example.test/orders", locator_file, findings=list(drift.values()))
    text = render_text(report)
    assert "- broken     save_button" in text
    assert 'fix: data-testid="save-button"' in text
    assert "~ changed    help_link" in text and "->" in text
    assert "+ new        export_button" in text
    assert "i list       orders" in text
    assert "DRIFT: 5 issues need attention (4 fixable with --fix)" in text
