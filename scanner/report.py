"""Render verify results as a readable diff-style report, JSON for CI tooling, or Markdown tables for job
summaries, issues and pull requests."""

from __future__ import annotations

import json

from scanner.verify import Finding, PageReport

SYMBOL = {
    "broken": "-",
    "ambiguous": "-",
    "changed": "~",
    "new": "+",
    "missing_key": "!",
    "list_count": "i",
    "dynamic_absent": "i",
    "state_failed": "-",
    "state_missing": "i",
    "state_checked": "i",
}
LABEL = {
    "broken": "broken",
    "ambiguous": "ambiguous",
    "changed": "changed",
    "new": "new",
    "missing_key": "page obj",
    "list_count": "list",
    "dynamic_absent": "dynamic",
    "state_failed": "state",
    "state_missing": "state",
    "state_checked": "state",
}


def _line(f: Finding, width: int, drift: bool) -> list[str]:
    symbol = SYMBOL[f.kind] if drift else "i"
    head = f"  {symbol} {LABEL[f.kind]:<9}  {f.label:<{width}}"
    if f.kind == "new" and f.new:
        lines = [f"{head}  {f.new.describe()}"]
    elif f.kind == "changed":
        lines = [f"{head}  {f.old.describe()}  ->  {f.new.describe()}"]
    elif f.old:
        lines = [f"{head}  {f.old.describe()}"]
    else:
        lines = [head.rstrip()]
    pad = " " * (len(head) + 2)
    if f.kind != "new" or not f.new:
        lines.append(f"{pad}{f.detail}")
    if f.new and f.kind in ("broken", "ambiguous"):
        lines.append(f"{pad}fix: {f.new.describe()}")
    return lines


def render_text(report: PageReport, strict: bool = False, applied: list[Finding] | None = None) -> str:
    out = [f"{report.site}/{report.page}  {report.url}"]
    if report.error:
        out.append(f"  error: {report.error}")
        return "\n".join(out)
    drift, info = report.drift(strict), report.info(strict)
    width = max((len(f.label) for f in report.findings), default=0)
    for f in drift:
        out += _line(f, width, drift=True)
    for f in info:
        out += _line(f, width, drift=False)
    applied = applied or []
    remaining = [f for f in drift if f not in applied]
    edits = [f for f in applied if f.kind != "missing_key"]  # missing_key is resolved by a "new" edit
    if edits:
        out.append(f"  => fixed {len(edits)} in {report.locator_file}")
    if not drift:
        out.append("  => OK, no drift")
    elif remaining:
        fixable = sum(f.fixable for f in remaining)
        hint = f" ({fixable} fixable with --fix)" if fixable and not applied else ""
        out.append(f"  => DRIFT: {len(remaining)} {'issue needs' if len(remaining) == 1 else 'issues need'} attention{hint}")
    else:
        out.append("  => all drift fixed")
    stubs = property_stubs(report, applied)
    if stubs:
        out.append(f"\n  New entries have no property in {report.page_object.name} yet. Paste if you need them:\n")
        out.append(stubs)
    return "\n".join(out)


def _stub(name: str, optional: bool | None = None) -> str:
    doc = '        """Optional: not in every instance."""\n' if optional else ""
    return f"    @property\n    def {name}(self) -> Locator:\n{doc}        return self.loc(\"{name}\")\n"


def property_stubs(report: PageReport, applied: list[Finding]) -> str:
    """Property code for new entries that were written to the YAML (page objects are hand-owned).
    New component locators are grouped under their component class, if the module defines one."""
    if not report.page_object:
        return ""
    new = [f for f in applied if f.kind == "new"]
    blocks = [_stub(f.name) for f in new if f.component is None and f.name not in report.page_object_locs]
    for component in dict.fromkeys(f.component for f in new if f.component):
        if component not in report.component_classes:
            continue
        class_name, locs = report.component_classes[component]
        stubs = [_stub(f.name, f.optional) for f in new if f.component == component and f.name not in locs]
        if stubs:
            blocks.append(f"    # in class {class_name}:\n" + "\n".join(stubs))
    return "\n".join(blocks)


def render_json(reports: list[PageReport], strict: bool = False) -> str:
    return json.dumps([r.to_dict(strict) for r in reports], indent=2)


# --- Markdown (from the JSON report dicts, so CI can render once-verified results without a browser) ---

MARKDOWN_ICON = {
    "broken": "🔴",
    "ambiguous": "🔴",
    "state_failed": "🔴",
    "changed": "🟡",
    "new": "🆕",
    "missing_key": "❗",
}


def _cell(text) -> str:
    """Table-safe text: no line breaks, and `|` escaped (GitHub honours `\\|` inside code spans too)."""
    return " ".join(str(text or "").split()).replace("|", "\\|")


def _code(text) -> str:
    return f"`{_cell(text)}`" if text else ""


def markdown_summary(reports: list[dict]) -> str:
    """One line: how much drift on how many pages, and how many couldn't be checked."""
    drifting = [r for r in reports if not r.get("error") and any(f["drift"] and not f["fixed"] for f in r["findings"])]
    issues = sum(1 for r in drifting for f in r["findings"] if f["drift"] and not f["fixed"])
    errors = [r for r in reports if r.get("error")]
    fixed = sum(1 for r in reports for f in r["findings"] if f["fixed"])
    parts = [f"**Locator drift: {issues} {'issue' if issues == 1 else 'issues'} on {len(drifting)} of "
             f"{len(reports)} pages**" if drifting else f"**No locator drift** on {len(reports) - len(errors)} "
             f"of {len(reports)} pages"]
    if fixed:
        parts.append(f"{fixed} fixed by `--fix`")
    if errors:
        parts.append(f"⚠️ {len(errors)} {'page' if len(errors) == 1 else 'pages'} could not be checked")
    return " · ".join(parts)


def render_markdown(reports: list[dict]) -> str:
    """A summary line, then a section per page with a table of findings (the dicts of PageReport.to_dict)."""
    out = [markdown_summary(reports)]
    for r in reports:
        title = f"{r['site']}/{r['page']}"
        drift = [f for f in r["findings"] if f["drift"] and not f["fixed"]]
        if r.get("error"):
            status = "⚠️ could not be checked"
        elif drift:
            status = f"🔴 {len(drift)} drift"
        else:
            status = "✅ no drift"
        out.append(f"\n### {title} — {status}\n\n{r['url']}")
        if r.get("error"):
            out.append(f"\n> {_cell(r['error'])}")
            continue
        if not r["findings"]:
            continue
        out.append("\n| | Kind | Entry | Locator | Detail |\n|---|---|---|---|---|")
        # Drift first (the report's own order within each group), then fixed, then info.
        ordered = drift + [f for f in r["findings"] if f["fixed"]] + [f for f in r["findings"] if not f["drift"] and not f["fixed"]]
        for f in ordered:
            icon = "✅" if f["fixed"] else MARKDOWN_ICON.get(f["kind"], "🔴") if f["drift"] else "ℹ️"
            label = LABEL.get(f["kind"], f["kind"])
            locator = _code(f.get("old") or f.get("new"))
            detail = _cell(f["detail"])
            if f.get("new") and f.get("old"):
                detail += f"; fix: {_code(f['new'])}"
            if f["fixed"]:
                detail += " **(fixed)**"
            out.append(f"| {icon} | {label} | {_code(f['name'])} | {locator} | {detail} |")
    return "\n".join(out) + "\n"
