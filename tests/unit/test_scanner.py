"""Scanner tests against a static HTML page. They run offline in a real browser via page.set_content."""

from pathlib import Path

import pytest
from playwright.sync_api import Page

from framework.locator_spec import LocatorSpec
from scanner import scan_page
from scanner.extract import SCAN_ATTR
from scanner.models import ElementInfo
from scanner.rank import build_candidates, clean_name, element_name, to_snake

FIXTURE = Path(__file__).parent / "fixtures" / "locator_strategies.html"


@pytest.fixture
def suggestions(page: Page):
    page.set_content(FIXTURE.read_text())
    return {s.name: s for s in scan_page(page).suggestions}


# --- browser-based: full scan of the fixture page -------------------------------------------------


def test_test_id_beats_other_strategies(suggestions):
    save = suggestions["save_btn_button"]
    assert save.spec == LocatorSpec("test_id", "save-btn", attribute="data-testid")
    assert save.unique
    assert save.fallbacks[0] == LocatorSpec("role", "button", name="Save")


def test_role_and_name_used_when_no_test_id(suggestions):
    assert suggestions["cancel_button"].spec == LocatorSpec("role", "button", name="Cancel")


def test_label_is_a_fallback_and_generated_ids_are_skipped(suggestions):
    email = suggestions["email_address_input"]
    assert email.spec == LocatorSpec("role", "textbox", name="Email address")
    assert LocatorSpec("label", "Email address") in email.fallbacks
    assert all("1234567" not in f.value for f in email.fallbacks)


def test_icon_glyph_names_use_loose_matching(suggestions):
    sign_in = next(s for s in suggestions.values() if s.spec.name == "Sign in")
    assert sign_in.spec.exact is False
    assert sign_in.unique


def test_repeated_elements_become_one_flagged_list_entry(suggestions):
    checkboxes = [s for s in suggestions.values() if s.spec == LocatorSpec("role", "checkbox")]
    assert len(checkboxes) == 1
    assert not checkboxes[0].unique
    assert checkboxes[0].matches == 2
    assert checkboxes[0].to_dict()["matches"] == 2


def test_container_does_not_inherit_child_role(suggestions):
    assert "intro_panel" in suggestions  # not "intro_panel_heading"
    assert suggestions["intro_panel"].spec.attribute == "data-test"


def test_hidden_elements_are_ignored(suggestions):
    assert not any("hidden" in name for name in suggestions)


def test_uniqueness_falls_through_to_stable_id(suggestions):
    first, second = suggestions["details_link"], suggestions["details_link_2"]
    assert not first.unique
    assert second.unique and second.spec == LocatorSpec("css", "#details-b")


def test_scan_cleans_up_its_marker_attribute(page: Page):
    page.set_content(FIXTURE.read_text())
    scan_page(page)
    assert page.locator(f"[{SCAN_ATTR}]").count() == 0


def test_every_unique_suggestion_resolves_to_one_element(page: Page):
    page.set_content(FIXTURE.read_text())
    for s in scan_page(page).suggestions:
        if s.unique:
            assert s.spec.resolve(page).count() == 1, s.name


# --- pure functions: no browser needed ------------------------------------------------------------


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("login-button", "login_button"),
        ("User Name", "user_name"),
        ("firstName", "first_name"),
        ("2fa code", "el_2fa_code"),
        ("  ", ""),
    ],
)
def test_to_snake(text, expected):
    assert to_snake(text) == expected


def test_clean_name_strips_icon_glyphs():
    assert clean_name("  Login ") == "Login"


def test_element_name_does_not_repeat_suffix():
    el = ElementInfo(scan_id="0", tag="button", role="button", accessible_name="Login",
                     test_ids={"data-test": "login-button"})
    assert element_name(el) == "login_button"


def test_candidates_are_in_priority_order():
    el = ElementInfo(scan_id="0", tag="input", role="textbox", accessible_name="User",
                     element_id="user", name_attr="user", label="User", placeholder="Your name",
                     test_ids={"data-qa": "user-field"})
    strategies = [c.strategy for c in build_candidates(el)]
    assert strategies == ["test_id", "role", "label", "placeholder", "css", "css"]


def test_elements_removed_after_marking_are_skipped_not_waited_for(page):
    # A framework re-renders a list between marking and reading it: the marked nodes are gone.
    import time
    from scanner.extract import _role_and_name, collect_elements
    page.set_content("<button>Keep</button><ul id='list'><li><a href='/a'>A</a></li></ul>")
    page.evaluate("""() => {
      const original = Element.prototype.setAttribute;
      Element.prototype.setAttribute = function (name, value) {
        original.call(this, name, value);
        if (name === 'data-pom-scan-id' && this.tagName === 'A') queueMicrotask(() => this.remove());
      };
    }""")
    start = time.monotonic()
    elements = collect_elements(page)
    assert [el.tag for el in elements] == ["button"]  # the removed link is dropped
    assert _role_and_name(page, "no-such-id") == (None, None)
    assert time.monotonic() - start < 5  # no 30 s aria_snapshot wait
