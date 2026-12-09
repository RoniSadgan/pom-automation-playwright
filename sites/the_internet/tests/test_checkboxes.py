"""Checkbox behaviour tests (hand-written)."""

import pytest
from playwright.sync_api import expect

from sites.the_internet.pages.checkboxes_page import CheckboxesPage

pytestmark = pytest.mark.live


def test_initial_state(checkboxes_page: CheckboxesPage) -> None:
    expect(checkboxes_page.checkboxes).to_have_count(2)
    expect(checkboxes_page.checkbox(0)).not_to_be_checked()
    expect(checkboxes_page.checkbox(1)).to_be_checked()


def test_checkboxes_can_be_toggled(checkboxes_page: CheckboxesPage) -> None:
    checkboxes_page.set_checked(0, True).set_checked(1, False)
    expect(checkboxes_page.checkbox(0)).to_be_checked()
    expect(checkboxes_page.checkbox(1)).not_to_be_checked()
