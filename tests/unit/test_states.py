"""Page states: config parsing, the step runner, and scanning states for elements that only appear after
actions. Offline: a small fake site is served through Playwright request routing."""

from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pytest
from playwright.sync_api import Browser, Page, Route

from framework.config import State, load_site
from framework.locator_spec import LocatorSpec, load_locators
from generator.render import pick_key_locators
from scanner import scan_page, write_locator_file
from scanner.states import StateError, load_targets, run_steps, scan_states

BASE = "https://states.test"

LOGIN = """<!doctype html><html><body>
  <h1>Sign in</h1>
  <form method="post" action="/login" onsubmit="
      if (this.user.value === 'tomsmith' && this.pass.value === 'secret') {
        event.preventDefault(); location.assign('/secure?flash=1');
      }">
    <input name="user" placeholder="Username">
    <input name="pass" type="password" placeholder="Password">
    <button type="submit">Log in</button>
  </form>
  <button id="check" type="button"
          onclick="document.getElementById('msg').hidden = false; document.getElementById('alert').hidden = false">
    Check form</button>
  <!-- in the DOM from the start, but hidden: they still count as appearing -->
  <p id="msg" data-test="error" hidden>Username is required</p>
  <div id="alert" role="alert" hidden>Please fix the form</div>
  <a href="/secure">Secure area</a>
  {flash}
</body></html>"""

SECURE = """<!doctype html><html><body>
  <h1>Secure area</h1>
  {flash}
  <a href="/logout">Logout</a>
</body></html>"""

CONFIG = """\
base_url: https://states.test
pages:
  login:
    path: /login
    states:
      check:
        - click: check_form_button
      bad_login:
        - fill: {target: username_input, value: nobody}
        - fill: {target: password_input, value: {env: STATES_TEST_PASSWORD, default: wrong}}
        - click: log_in_button
  secure:
    path: /secure
    states:
      after_login:
        from: login
        steps:
          - fill: {target: username_input, user: tom, field: username}
          - fill: {target: password_input, user: tom, field: password}
          - click: log_in_button
users:
  tom: {username: tomsmith, password: secret}
"""


def _serve(route: Route) -> None:
    url = urlsplit(route.request.url)
    if url.path == "/login":
        flash = ""
        if route.request.method == "POST":  # a failed login reloads the page with a message
            flash = '<div id="flash" class="flash error">Your username is invalid!</div>'
        route.fulfill(content_type="text/html", body=LOGIN.replace("{flash}", flash))
    elif url.path == "/secure":
        flash = '<div id="flash" class="flash success">You logged in!</div>' if parse_qs(url.query).get("flash") else ""
        route.fulfill(content_type="text/html", body=SECURE.replace("{flash}", flash))
    else:
        route.fulfill(status=404, body="")


@pytest.fixture
def site(tmp_path: Path):
    (tmp_path / "states.yaml").write_text(CONFIG)
    return load_site("states", tmp_path)


@pytest.fixture
def open_page(browser: Browser, site):
    """Like pom-scan's PageOpener.open: every page in a fresh context."""
    contexts = []

    def open_(name: str) -> Page:
        context = browser.new_context()
        contexts.append(context)
        context.route(f"{BASE}/**", _serve)
        page = context.new_page()
        page.goto(site.url_for(name))
        page.wait_for_load_state("networkidle")
        return page

    yield open_
    for context in contexts:
        try:
            context.close()
        except Exception:
            pass  # already closed by scan_states


def _scan_with_states(open_page, site, page_name: str, locator_dir: Path, only: str | None = None):
    base_page = open_page(page_name)
    base = scan_page(base_page)
    return base, scan_states(open_page, site, page_name, base_page, base, locator_dir, only=only)


# --- config ------------------------------------------------------------------------------------------


def test_states_parse_in_both_forms(site):
    assert site.states["login"]["check"] == State("check", ({"click": "check_form_button"},))
    after_login = site.states["secure"]["after_login"]
    assert after_login.from_page == "login" and len(after_login.steps) == 3


@pytest.mark.parametrize("states, error", [
    ("x: {from: nowhere, steps: [{click: a}]}", "starts from unknown page 'nowhere'"),
    ("x: []", "needs a non-empty list of steps"),
    ("x: {from: login}", "needs a non-empty list of steps"),
])
def test_bad_state_config_is_rejected(tmp_path: Path, states: str, error: str):
    (tmp_path / "bad.yaml").write_text(f"base_url: https://b.test\npages:\n  login:\n    path: /\n    states:\n      {states}\n")
    with pytest.raises(ValueError, match=error):
        load_site("bad", tmp_path)


# --- scanning states ---------------------------------------------------------------------------------


def test_elements_revealed_in_a_state_are_dynamic(open_page, site, tmp_path: Path):
    base, appeared = _scan_with_states(open_page, site, "login", tmp_path, only="check")
    assert {s.name: s.spec for s in appeared} == {
        "error": LocatorSpec("test_id", "error", attribute="data-test"),  # hidden on load, so it still counts
        "alert": LocatorSpec("css", "#alert"),
    }
    assert all(s.dynamic and s.state == "check" for s in appeared)
    assert not [s for s in base.suggestions if s.dynamic]


def test_state_after_a_full_page_reload(open_page, site, tmp_path: Path):
    _, appeared = _scan_with_states(open_page, site, "login", tmp_path, only="bad_login")
    # No test id or role: found as an [id] element. Its text varies by message, so it's not the locator.
    assert [(s.name, s.spec, s.state) for s in appeared] == [("flash", LocatorSpec("css", "#flash"), "bad_login")]


def test_every_state_runs_and_an_element_is_reported_once(open_page, site, tmp_path: Path):
    _, appeared = _scan_with_states(open_page, site, "login", tmp_path)
    assert [(s.name, s.state) for s in appeared] == [("error", "check"), ("alert", "check"), ("flash", "bad_login")]


def test_state_from_another_page(open_page, site, tmp_path: Path):
    # Steps of a `from: login` state use the login page's locator file.
    login = scan_page(open_page("login"))
    write_locator_file(tmp_path / "login.yaml", "login", f"{BASE}/login", login.suggestions)
    _, appeared = _scan_with_states(open_page, site, "secure", tmp_path)
    assert [(s.name, s.spec, s.state) for s in appeared] == [("flash", LocatorSpec("css", "#flash"), "after_login")]


def test_from_state_without_a_locator_file_names_the_missing_locator(open_page, site, tmp_path: Path):
    with pytest.raises(StateError, match=r"state 'after_login', step 1 .*no locator named 'username_input'"):
        _scan_with_states(open_page, site, "secure", tmp_path)


def test_state_must_end_on_the_scanned_page(open_page, site, tmp_path: Path):
    state = State("wander", ({"click": "secure_area_link"},))
    site.states["login"]["wander"] = state
    with pytest.raises(StateError, match=r"state 'wander' must end on page 'login'"):
        _scan_with_states(open_page, site, "login", tmp_path, only="wander")


def test_unknown_state_is_reported(open_page, site, tmp_path: Path):
    with pytest.raises(StateError, match=r"page 'login' has no state 'nope'. Configured: \['bad_login', 'check'\]"):
        _scan_with_states(open_page, site, "login", tmp_path, only="nope")


def test_dynamic_entries_round_trip_and_are_named_apart(open_page, site, tmp_path: Path):
    base, appeared = _scan_with_states(open_page, site, "login", tmp_path)
    path = tmp_path / "out" / "login.yaml"
    write_locator_file(path, "login", f"{BASE}/login", base.suggestions + appeared)
    text = path.read_text()
    assert "# 'dynamic: true' entries only appear after the actions of their 'state'" in text
    entries = load_locators(path)
    assert (entries["flash"].dynamic, entries["flash"].state) == (True, "bad_login")
    assert (entries["log_in_button"].dynamic, entries["log_in_button"].state) == (False, None)
    assert len(entries) == len(base.suggestions) + len(appeared)


# --- the step runner ---------------------------------------------------------------------------------


@pytest.fixture
def login_page(open_page):
    return open_page("login")


@pytest.fixture
def targets(login_page):
    return load_targets(Path("/nonexistent"), "login", scan_page(login_page))


@pytest.mark.parametrize("step, error", [
    ({"hover": "log_in_button"}, "a step is one of click, check"),
    ({"click": "nope"}, "no locator named 'nope'"),
    ({"fill": "username_input"}, "needs a mapping with `target` and `value`"),
    ({"fill": {"target": "username_input", "user": "tom", "field": "email"}}, "`field` must be username or password"),
    ({"fill": {"target": "username_input", "user": "zed", "field": "username"}}, "No user 'zed'"),
    ({"press": {"target": "username_input"}}, "needs a mapping with `target` and `key`"),
    ({"click": {"component": "card", "target": "x"}}, "no component named 'card'"),
])
def test_bad_steps_name_the_state_and_step(login_page, site, targets, step, error):
    with pytest.raises(StateError, match=rf"state 's', step 2 .*{error}"):
        run_steps(login_page, State("s", ({"click": "check_form_button"}, step)), site, targets)


def test_steps_accept_raw_specs_and_fill_values(login_page, site, targets):
    run_steps(login_page, State("s", (
        {"fill": {"target": {"strategy": "placeholder", "value": "Username"}, "value": "abc"}},
        {"press": {"target": "username_input", "key": "End"}},
    )), site, targets)
    assert login_page.get_by_placeholder("Username").input_value() == "abc"


def test_locator_file_names_override_fresh_scan_names(tmp_path: Path):
    (tmp_path / "login.yaml").write_text("locators:\n  user_field: {strategy: placeholder, value: Username}\n")
    targets = load_targets(tmp_path, "login")
    assert targets.names == {"user_field": LocatorSpec("placeholder", "Username")}


# --- generator ---------------------------------------------------------------------------------------


def test_smoke_tests_never_check_dynamic_locators():
    locators = [{"name": "error_message", "unique": True, "dynamic": True},
                {"name": "login_button", "unique": True, "dynamic": False},
                {"name": "flash", "unique": True, "dynamic": True}]
    assert pick_key_locators(locators) == ["login_button"]
