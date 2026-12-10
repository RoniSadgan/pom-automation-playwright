"""Scan page states reached by actions, to find elements that only appear then (error messages, badges).

States are configured per page in config/sites/<site>.yaml:

    pages:
      login:
        path: /
        states:
          empty_submit:                       # a list of steps, starting on this page
            - click: login_button
      secure:
        path: /secure
        auth: true
        states:
          after_login:                        # or start on another page and end on this one
            from: login
            steps:
              - fill: {target: username_input, user: standard, field: username}
              - fill: {target: password_input, user: standard, field: password}
              - click: login_button

Steps are {action: argument}. Actions: click, check, wait_for (argument: a target), fill and select
(a mapping with `target` and `value`, or `user` + `field` (username/password) to use a configured user),
press (`target` and `key`). A target is a locator name from the start page's locator file (or, on the
page being scanned, from the fresh scan), {component: <name>, target: <locator>, nth: 0} for a locator
inside one instance, or a raw {strategy: ...} spec.

Each state runs in a fresh browser context, so states don't affect each other (a cart, a session). After
the steps the page must be the scanned page. Its elements are compared with the page as loaded: anything
whose locator finds no *visible* element on the loaded page appeared in that state, and is written with
`dynamic: true, state: <name>`. Elements inside components are left to the component scan.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Locator, Page

from framework.config import SiteConfig, State, resolve_value
from framework.locator_spec import LocatorSpec, load_components, load_locators
from framework.naming import component_members
from scanner import RedirectedError, ensure_on_page, scan_page
from scanner.extract import STATE_EXTRA_SELECTOR
from scanner.models import LocatorSuggestion, ScanResult

ACTIONS = ("click", "check", "wait_for", "fill", "select", "press")
STEP_TIMEOUT_MS = 10_000  # a step that can't find its target fails fast, with the step named
# Visible matches only: an error message is often in the DOM from the start, just hidden.
_VISIBLE_COUNT_JS = """
(els) => els.filter((el) => {
  const style = getComputedStyle(el);
  return el.getClientRects().length > 0 && style.visibility !== 'hidden' && style.display !== 'none';
}).length
"""


class StateError(Exception):
    """A state couldn't be run: bad config, a step that failed, or it ended on another page."""


@dataclass
class Targets:
    """Locator names a state's steps can use, on the page the state starts on."""

    names: dict[str, LocatorSpec] = field(default_factory=dict)
    components: dict[str, tuple[LocatorSpec, dict[str, LocatorSpec]]] = field(default_factory=dict)  # root, slots


def load_targets(locator_dir: Path, page_name: str, fresh: ScanResult | None = None) -> Targets:
    """Names from a fresh scan of the page (if any), overridden by its locator file (if it exists), so
    names a human renamed in the YAML work too."""
    targets = Targets()
    if fresh is not None:
        targets.names = {s.name: s.spec for s in fresh.suggestions}
        targets.components = {c.name: (c.root, {s.name: s.spec for s in c.locators}) for c in fresh.components}
    path = locator_dir / f"{page_name}.yaml"
    if path.exists():
        targets.names.update({name: entry.spec for name, entry in load_locators(path).items()})
        targets.components.update({name: (c.root.spec, {n: e.spec for n, e in c.locators.items()})
                                   for name, c in load_components(path).items()})
    return targets


def locate(page: Page, ref, targets: Targets) -> Locator:
    """A step's target: a locator name, {component, target, nth}, {strategy: ...}, or {target: <any of those>}."""
    if isinstance(ref, str):
        if ref not in targets.names:
            raise StateError(f"no locator named '{ref}'. Known: {sorted(targets.names)}")
        return targets.names[ref].resolve(page)
    if isinstance(ref, dict) and "component" in ref:
        name, slot = ref["component"], ref.get("target")
        if name not in targets.components:
            raise StateError(f"no component named '{name}'. Known: {sorted(targets.components)}")
        root, slots = targets.components[name]
        if slot not in slots:
            raise StateError(f"no locator named '{slot}' in component '{name}'. Known: {sorted(slots)}")
        return slots[slot].resolve(root.resolve(page).nth(ref.get("nth", 0)))
    if isinstance(ref, dict) and "strategy" in ref:
        return LocatorSpec.from_dict(ref).resolve(page)
    if isinstance(ref, dict) and "target" in ref:
        return locate(page, ref["target"], targets)
    raise StateError(f"can't tell what to act on: {ref!r}")


def _value(arg, site: SiteConfig) -> str:
    if not isinstance(arg, dict):
        raise StateError("needs a mapping with `target` and `value` (or `user` and `field`)")
    if "value" in arg:
        return resolve_value(arg["value"])
    if "user" in arg:
        if arg.get("field") not in ("username", "password"):
            raise StateError("`field` must be username or password")
        try:
            return getattr(site.user(arg["user"]), arg["field"])
        except KeyError as exc:
            raise StateError(exc.args[0]) from None
    raise StateError("needs `value`, or `user` and `field`")


def run_steps(page: Page, state: State, site: SiteConfig, targets: Targets) -> None:
    """Run a state's steps, then wait for the page to settle. Raises StateError naming the failing step."""
    for number, step in enumerate(state.steps, 1):
        try:
            if not isinstance(step, dict) or len(step) != 1 or next(iter(step)) not in ACTIONS:
                raise StateError(f"a step is one of {', '.join(ACTIONS)}, as {{action: argument}}")
            action, arg = next(iter(step.items()))
            target = locate(page, arg, targets)
            if action == "click":
                target.click(timeout=STEP_TIMEOUT_MS)
            elif action == "check":
                target.check(timeout=STEP_TIMEOUT_MS)
            elif action == "wait_for":
                target.wait_for(timeout=STEP_TIMEOUT_MS)
            elif action == "fill":
                target.fill(_value(arg, site), timeout=STEP_TIMEOUT_MS)
            elif action == "select":
                target.select_option(_value(arg, site), timeout=STEP_TIMEOUT_MS)
            elif action == "press":
                if not isinstance(arg, dict) or "key" not in arg:
                    raise StateError("needs a mapping with `target` and `key`")
                target.press(arg["key"], timeout=STEP_TIMEOUT_MS)
        except (StateError, PlaywrightError) as exc:
            message = str(exc).splitlines()[0]
            raise StateError(f"state '{state.name}', step {number} {step!r}: {message}") from None
    page.wait_for_load_state("networkidle")


def scan_states(open_page: Callable[[str], Page], site: SiteConfig, page_name: str, base_page: Page,
                base: ScanResult, locator_dir: Path, only: str | None = None) -> list[LocatorSuggestion]:
    """Run the page's configured states and return the elements that appeared in them, as dynamic
    suggestions named apart from the base scan's. `open_page(name)` opens a page in a fresh context
    (logging in if needed); `base_page` is the scanned page as loaded, still open."""
    states = site.states.get(page_name, {})
    if only is not None:
        if only not in states:
            raise StateError(f"page '{page_name}' has no state '{only}'. Configured: {sorted(states)}")
        states = {only: states[only]}
    taken = {s.name for s in base.suggestions}.union(*(component_members(c.name) for c in base.components))
    seen = {repr(s.spec) for s in base.suggestions}
    appeared: list[LocatorSuggestion] = []
    for state in states.values():
        start = state.from_page or page_name
        targets = load_targets(locator_dir, start, base if start == page_name else None)
        page = open_page(start)
        try:
            run_steps(page, state, site, targets)
            try:
                ensure_on_page(page, site.url_for(page_name))
            except RedirectedError as exc:
                raise StateError(f"state '{state.name}' must end on page '{page_name}': {exc}") from None
            result = scan_page(page, extra_selector=STATE_EXTRA_SELECTOR, static_text=False)
        finally:
            page.context.close()
        for suggestion in result.suggestions:
            key = repr(suggestion.spec)
            if key in seen or suggestion.spec.resolve(base_page).evaluate_all(_VISIBLE_COUNT_JS):
                continue  # visible on the page as loaded too (or found by an earlier state)
            seen.add(key)
            suggestion.name = _free(suggestion.name, taken)
            suggestion.dynamic, suggestion.state = True, state.name
            appeared.append(suggestion)
    return appeared


def _free(base: str, taken: set[str]) -> str:
    name, counter = base, 2
    while name in taken:
        name, counter = f"{base}_{counter}", counter + 1
    taken.add(name)
    return name
