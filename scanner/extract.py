"""Step 1 of a scan: find the elements worth automating and collect facts about each one."""

from __future__ import annotations

import re

from playwright.sync_api import Page

from scanner.models import ElementInfo

SCAN_ATTR = "data-pom-scan-id"
COMPONENT_ATTR = "data-pom-component"  # "<group>:<instance>" on repeated-structure roots, during a scan
SIBLING_ATTR = "data-pom-sibling"  # "<parent>:<child>" on possible instance roots, while components are grouped
TEST_ID_ATTRIBUTES = ("data-testid", "data-test", "data-qa", "data-cy")

INTERACTIVE_SELECTOR = ", ".join(
    [
        "button",
        "a[href]",
        "input:not([type=hidden])",
        "select",
        "textarea",
        "[role=button]",
        "[role=link]",
        "[role=checkbox]",
        "[role=radio]",
        "[role=tab]",
        "[role=menuitem]",
        "[role=switch]",
        "[contenteditable=true]",
        *(f"[{attr}]" for attr in TEST_ID_ATTRIBUTES),
    ]
)
# Also collected when scanning a page state: messages that appear after an action are often plain
# elements, recognisable only as live regions or by an id (the-internet's `<div id="flash">`).
STATE_EXTRA_SELECTOR = "[role=alert], [role=status], [aria-live], [id]"

# Runs in the browser. Marks every visible candidate element with a temporary scan id and returns
# its raw attributes. Accessible role/name are computed afterwards by Playwright, not guessed here.
_COLLECT_JS = """
([selector, scanAttr, testIdAttrs]) => {
  const visible = (el) => {
    const style = getComputedStyle(el);
    return el.getClientRects().length > 0 && style.visibility !== 'hidden' && style.display !== 'none';
  };
  const clean = (s) => (s || '').replace(/\\s+/g, ' ').trim() || null;
  const out = [];
  let n = 0;
  for (const el of document.querySelectorAll(selector)) {
    if (!visible(el)) continue;
    const id = String(n++);
    el.setAttribute(scanAttr, id);
    const testIds = {};
    for (const a of testIdAttrs) if (el.hasAttribute(a)) testIds[a] = el.getAttribute(a);
    const label = el.labels && el.labels.length ? clean(el.labels[0].innerText) : null;
    out.push({
      scan_id: id,
      tag: el.tagName.toLowerCase(),
      input_type: el.tagName === 'INPUT' ? (el.getAttribute('type') || 'text').toLowerCase() : null,
      element_id: el.id || null,
      name_attr: el.getAttribute('name'),
      label: label,
      placeholder: el.getAttribute('placeholder'),
      text: ['INPUT', 'SELECT', 'TEXTAREA'].includes(el.tagName) ? null : clean(el.innerText),
      test_ids: testIds,
      classes: [...el.classList],
    });
  }
  return out;
}
"""

# First line of an aria snapshot looks like:  - button "Login"   or   - checkbox [checked]
_ARIA_LINE = re.compile(r'^- (?P<role>[a-z]+)(?: "(?P<name>(?:[^"\\]|\\.)*)")?')


def _role_and_name(page: Page, scan_id: str) -> tuple[str | None, str | None]:
    element = page.locator(f'[{SCAN_ATTR}="{scan_id}"]')
    if element.count() == 0:
        return None, None  # re-rendered since it was marked (a list a framework redraws): nothing to read
    snapshot = element.aria_snapshot().strip()
    match = _ARIA_LINE.match(snapshot.splitlines()[0]) if snapshot else None
    if not match:
        return None, None
    role = match.group("role")
    name = match.group("name").replace('\\"', '"') if match.group("name") else None
    # A generic <div>'s snapshot starts with its first *child's* role. Keep the role only if the
    # element itself matches it.
    if element.and_(page.get_by_role(role, name=name, exact=True)).count() != 1:  # type: ignore[arg-type]
        return None, None
    return role, name


def collect_elements(page: Page, extra_selector: str = "") -> list[ElementInfo]:
    """Return info on every visible interactive (or test-id carrying) element on the page, plus any
    matching `extra_selector`.

    Leaves a temporary SCAN_ATTR on each element; call `clear_marks` when done.
    """
    selector = f"{INTERACTIVE_SELECTOR}, {extra_selector}" if extra_selector else INTERACTIVE_SELECTOR
    raw = page.evaluate(_COLLECT_JS, [selector, SCAN_ATTR, list(TEST_ID_ATTRIBUTES)])
    elements = []
    for item in raw:
        if page.locator(f'[{SCAN_ATTR}="{item["scan_id"]}"]').count() == 0:
            continue  # removed or re-rendered since it was marked: its marker (and locator check) is gone
        role, accessible_name = _role_and_name(page, item["scan_id"])
        elements.append(ElementInfo(role=role, accessible_name=accessible_name, **item))
    return elements


def clear_marks(page: Page) -> None:
    page.evaluate(
        "(attrs) => attrs.forEach(a => document.querySelectorAll(`[${a}]`).forEach(el => el.removeAttribute(a)))",
        [SCAN_ATTR, COMPONENT_ATTR, SIBLING_ATTR],
    )
