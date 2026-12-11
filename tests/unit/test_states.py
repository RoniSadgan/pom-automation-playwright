"""Page states: config parsing, the step runner, and scanning states for elements that only appear after
actions. Offline: a small fake site is served through Playwright request routing."""

import shutil
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pytest
from playwright.sync_api import Browser, Page, Route

import tests.unit.test_states as fake_site  # _serve reads the page HTML from these globals: tests patch them

from framework.config import State, load_site
from framework.locator_spec import LocatorSpec, load_components, load_locators
from generator.render import pick_key_locators
from scanner import scan_page, write_locator_file
from scanner.fix import apply_fixes
from scanner.report import render_text
from scanner.states import StateError, content_based, load_targets, run_steps, scan_states
from scanner.verify import PageReport, StateReplay, load_ignore, verify_page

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

LOGIN_FLASH = '<div id="flash" class="flash error">Your username is invalid!</div>'  # after a failed login

SECURE = """<!doctype html><html><body>
  <h1>Secure area</h1>
  {flash}
  <a href="/logout">Logout</a>
</body></html>"""

CARD = """
    <li class="card" data-test="product">
      <img src="{item}.png" alt="{title}" data-test="img-{item}">
      <a href="/p/{item}">{title}</a>
      <span class="price" data-test="price">{price}</span>
      <button data-test="add-{item}" onclick="toggle(this, '{item}')">Add to cart</button>
      <button data-test="details-{item}">Details</button>
    </li>"""

SHOP = """<!doctype html><html><body>
  <header><a href="/cart">Cart</a> <span id="badge-slot"></span></header>
  <ul class="products">{cards}</ul>
  <script>
    let inCart = 0;
    function toggle(button, item) {
      // Like SauceDemo: the same button turns into "Remove", with a per-item test id.
      const adding = button.textContent === 'Add to cart';
      button.textContent = adding ? 'Remove' : 'Add to cart';
      button.dataset.test = (adding ? 'remove-' : 'add-') + item;
      inCart += adding ? 1 : -1;
      document.getElementById('badge-slot').innerHTML = inCart ? `<span data-test="cart-badge">${inCart}</span>` : '';
    }
  </script>
</body></html>""".replace("{cards}", "".join(
    CARD.replace("{item}", item).replace("{title}", title).replace("{price}", price)
    for item, title, price in [("backpack", "Backpack", "$29.99"), ("bike", "Bike Light", "$9.99"),
                               ("onesie", "Onesie", "$7.99")]))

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
  shop:
    path: /shop
    states:
      one_in_cart:
        - click: {component: product, target: add_to_cart_button}
      two_in_cart:
        - click: {component: product, target: add_to_cart_button}
        - click: {component: product, target: add_to_cart_button, nth: 1}
users:
  tom: {username: tomsmith, password: secret}
"""


def _serve(route: Route) -> None:
    url = urlsplit(route.request.url)
    if url.path == "/login":
        flash = ""
        if route.request.method == "POST":  # a failed login reloads the page with a message
            flash = LOGIN_FLASH
        route.fulfill(content_type="text/html", body=LOGIN.replace("{flash}", flash))
    elif url.path == "/secure":
        flash = '<div id="flash" class="flash success">You logged in!</div>' if parse_qs(url.query).get("flash") else ""
        route.fulfill(content_type="text/html", body=SECURE.replace("{flash}", flash))
    elif url.path == "/shop":
        route.fulfill(content_type="text/html", body=SHOP)
    else:
        route.fulfill(status=404, body="")


def _load_site(config_dir: Path):
    (config_dir / "states.yaml").write_text(CONFIG)
    return load_site("states", config_dir)


@pytest.fixture
def site(tmp_path: Path):
    return _load_site(tmp_path)


@contextmanager
def _opener(browser: Browser, site):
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

    try:
        yield open_
    finally:
        for context in contexts:
            try:
                context.close()
            except Exception:
                pass  # already closed by scan_states


@pytest.fixture
def open_page(browser: Browser, site):
    with _opener(browser, site) as open_:
        yield open_


def _scan_with_states(open_page, site, page_name: str, locator_dir: Path, only: str | None = None):
    base_page = open_page(page_name)
    base = scan_page(base_page)
    return base, scan_states(open_page, site, page_name, base_page, base, locator_dir, only=only).locators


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


# --- states inside components ------------------------------------------------------------------------


@pytest.fixture
def shop(open_page, site, tmp_path: Path):
    base_page = open_page("shop")
    base = scan_page(base_page)
    assert [c.name for c in base.components] == ["product"]
    return base, scan_states(open_page, site, "shop", base_page, base, tmp_path)


def test_element_revealed_in_one_card_becomes_a_dynamic_component_locator(shop):
    _, findings = shop
    [remove] = findings.component_locators["product"]
    assert (remove.name, remove.spec) == ("remove_button", LocatorSpec("role", "button", name="Remove"))
    assert (remove.dynamic, remove.state, remove.optional, remove.present_in) == (True, "one_in_cart", False, None)
    # The page-level badge appears too, outside the cards.
    assert [(s.name, s.state) for s in findings.locators] == [("cart_badge", "one_in_cart")]


def test_component_state_locators_are_content_based_only(shop):
    _, findings = shop
    [remove] = findings.component_locators["product"]
    # data-test="remove-backpack" is per item: no test id, id or CSS, not even as a fallback.
    assert all(content_based(spec) for spec in [remove.spec, *remove.fallbacks])
    assert LocatorSpec("text", "Remove") in remove.fallbacks


def test_a_later_state_does_not_repeat_a_component_locator(shop):
    _, findings = shop
    # two_in_cart shows "Remove" in two cards: same locator, already found by one_in_cart.
    assert [s.state for s in findings.component_locators["product"]] == ["one_in_cart"]


def test_findings_are_added_to_the_scan_and_written(shop, tmp_path: Path):
    base, findings = shop
    result = findings.apply(base)
    path = tmp_path / "out" / "shop.yaml"
    write_locator_file(path, "shop", f"{BASE}/shop", result.suggestions, result.components)
    slots = load_components(path)["product"].locators
    assert (slots["remove_button"].dynamic, slots["remove_button"].state) == (True, "one_in_cart")
    assert not slots["add_to_cart_button"].dynamic
    assert (load_locators(path)["cart_badge"].dynamic, load_locators(path)["cart_badge"].state) == (True, "one_in_cart")


def test_content_based():
    assert content_based(LocatorSpec("role", "button", name="Remove"))
    assert content_based(LocatorSpec("text", "Remove"))
    assert not content_based(LocatorSpec("role", "button"))
    assert not content_based(LocatorSpec("test_id", "remove", attribute="data-test"))
    assert not content_based(LocatorSpec("css", "button.remove"))


# --- verify: replaying states ------------------------------------------------------------------------


def _scan_to_file(open_page, site, page_name: str, locator_dir: Path) -> Path:
    """What `pom-scan --page <page_name>` writes, with its states."""
    base_page = open_page(page_name)
    base = scan_page(base_page)
    result = scan_states(open_page, site, page_name, base_page, base, locator_dir).apply(base)
    path = locator_dir / f"{page_name}.yaml"
    write_locator_file(path, page_name, site.url_for(page_name), result.suggestions, result.components)
    base_page.context.close()
    return path


def _verify(open_page, site, page_name: str, locator_dir: Path) -> dict[str, list]:
    """`pom-scan --verify` for one page, with state replay. Findings by label (a state's findings by name)."""
    path = locator_dir / f"{page_name}.yaml"
    findings = verify_page(open_page(page_name), load_locators(path), load_ignore(path), load_components(path),
                           StateReplay(open_page, site, page_name, locator_dir))
    by_label: dict[str, list] = {}
    for f in findings:
        by_label.setdefault(f.label, []).append(f)
    return by_label


@pytest.fixture(scope="module")
def scanned_once(browser: Browser, tmp_path_factory) -> Path:
    """Locator files for every fake-site page, as pom-scan writes them (login first: secure's state uses it).
    Scanned once per module: scanning with states is the slow part."""
    directory = tmp_path_factory.mktemp("scanned")
    site = _load_site(tmp_path_factory.mktemp("config"))
    with _opener(browser, site) as open_:
        for page_name in ("login", "secure", "shop"):
            _scan_to_file(open_, site, page_name, directory)
    return directory


@pytest.fixture
def scanned(scanned_once: Path, tmp_path: Path) -> Path:
    """A copy per test, since tests apply fixes to the files."""
    directory = tmp_path / "locators"
    shutil.copytree(scanned_once, directory)
    return directory


def _kinds(by_label: dict[str, list]) -> dict[str, list[str]]:
    return {label: [f.kind for f in fs] for label, fs in by_label.items()}


@pytest.mark.parametrize("page_name, states", [
    ("login", {"check": "error, alert", "bad_login": "flash"}),
    ("secure", {"after_login": "flash"}),  # a `from: login` state
    ("shop", {"one_in_cart": "cart_badge, product.remove_button"}),  # page and component locators
])
def test_unchanged_site_replays_every_state_clean(open_page, site, scanned, page_name, states):
    found = _verify(open_page, site, page_name, scanned)
    assert _kinds(found) == {name: ["state_checked"] for name in states}  # no drift, no "not on the page"
    for name, labels in states.items():
        assert found[name][0].detail.endswith(f"checked: {labels}")


def test_without_replay_dynamic_entries_are_only_excused(open_page, scanned):
    path = scanned / "login.yaml"
    findings = verify_page(open_page("login"), load_locators(path), load_ignore(path), load_components(path))
    # error and alert are in the DOM from the start (hidden), so the base check finds them; flash isn't.
    assert [(f.name, f.kind) for f in findings] == [("flash", "dynamic_absent")]


def test_dynamic_entry_that_does_not_appear_is_broken_and_a_fallback_fixes_it(open_page, site, scanned, monkeypatch):
    assert load_locators(scanned / "login.yaml")["error"].fallbacks == [LocatorSpec("css", "#msg")]
    monkeypatch.setattr(fake_site, "LOGIN", fake_site.LOGIN.replace('data-test="error"', 'data-test="problem"'))
    found = _verify(open_page, site, "login", scanned)
    [error] = found["error"]
    assert (error.kind, error.detail) == ("broken", "did not appear in state 'check'; a fallback works in that state")
    assert error.new == LocatorSpec("css", "#msg")
    assert [f.kind for f in found["check"]] == ["state_checked"]  # the state itself ran fine

    apply_fixes(scanned / "login.yaml", [error])
    entry = load_locators(scanned / "login.yaml")["error"]
    assert (entry.spec, entry.dynamic, entry.state) == (LocatorSpec("css", "#msg"), True, "check")
    assert _kinds(_verify(open_page, site, "login", scanned)) == {"check": ["state_checked"],
                                                                  "bad_login": ["state_checked"]}


def test_dynamic_entry_with_no_working_fallback_stays_broken(open_page, site, scanned, monkeypatch):
    monkeypatch.setattr(fake_site, "LOGIN_FLASH", fake_site.LOGIN_FLASH.replace('id="flash"', 'id="notice"'))
    [flash] = _verify(open_page, site, "login", scanned)["flash"]
    assert (flash.kind, flash.detail, flash.fixable) == ("broken", "did not appear in state 'bad_login'", False)


def test_dynamic_component_locator_must_appear_in_an_instance(open_page, site, scanned, monkeypatch):
    shop = fake_site.SHOP.replace("adding ? 'Remove'", "adding ? 'Delete'")
    monkeypatch.setattr(fake_site, "SHOP", shop)
    found = _verify(open_page, site, "shop", scanned)
    [remove] = found["product.remove_button"]
    assert (remove.kind, remove.component) == ("broken", "product")
    assert remove.detail == "did not appear in any instance in state 'one_in_cart'"
    assert not remove.fixable  # its fallback is text "Remove": gone too
    assert [f.kind for f in found["one_in_cart"]] == ["state_checked"]


def test_a_failing_state_is_drift_and_names_what_was_not_checked(open_page, site, scanned):
    site.states["login"]["check"] = State("check", ({"click": "nope"},))
    found = _verify(open_page, site, "login", scanned)
    [failed] = found["check"]
    assert failed.kind == "state_failed" and not failed.fixable
    assert failed.detail.startswith("state 'check', step 1 {'click': 'nope'}: no locator named 'nope'")
    assert failed.detail.endswith("(not checked: error, alert)")
    assert "error" not in found and "alert" not in found  # neither excused nor reported broken
    assert [f.kind for f in found["bad_login"]] == ["state_checked"]


def test_a_state_ending_on_another_page_fails(open_page, site, scanned):
    site.states["login"]["bad_login"] = State("bad_login", ({"click": "secure_area_link"},))
    [failed] = _verify(open_page, site, "login", scanned)["bad_login"]
    assert failed.kind == "state_failed" and "must end on page 'login'" in failed.detail


def test_a_state_missing_from_the_config_warns_and_falls_back(open_page, site, scanned, tmp_path: Path):
    del site.states["login"]["bad_login"]
    found = _verify(open_page, site, "login", scanned)
    [flash] = found["flash"]
    assert flash.kind == "state_missing"
    assert flash.detail == ("state 'bad_login' isn't configured for page 'login' (known: ['check']); "
                            "only checked as dynamic")
    report = PageReport("states", "login", f"{BASE}/login", scanned / "login.yaml",
                        findings=[f for fs in found.values() for f in fs])
    assert not report.drift() and [f.name for f in report.drift(strict=True)] == ["flash"]


def test_report_shows_state_lines(open_page, site, scanned):
    site.states["login"]["check"] = State("check", ({"click": "nope"},))
    report = PageReport("states", "login", f"{BASE}/login", scanned / "login.yaml",
                        findings=[f for fs in _verify(open_page, site, "login", scanned).values() for f in fs])
    text = render_text(report)
    assert "  - state      check" in text
    assert "  i state      bad_login" in text
    assert "=> DRIFT: 1 issue needs attention" in text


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
