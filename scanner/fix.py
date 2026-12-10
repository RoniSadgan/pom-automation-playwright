"""`pom-scan --verify --fix`: apply fixable findings to a locator file without losing hand edits.

ruamel.yaml's round-trip mode keeps comments, key order and quoting, so the diff a fix produces is
only the lines that changed. Broken entries with no replacement are never deleted: a human decides.
Page objects are never touched (they're hand-owned); the CLI prints property stubs instead.
"""

from __future__ import annotations

import io
from pathlib import Path

from ruamel.yaml import YAML
from ruamel.yaml.comments import CommentedMap, CommentedSeq

from framework.locator_spec import LocatorSpec
from scanner.verify import Finding

SPEC_KEYS = ("strategy", "value", "name", "attribute", "exact")
ADDED_COMMENT = "added by pom-scan --verify"


def _yaml() -> YAML:
    y = YAML()
    y.preserve_quotes = True
    y.indent(mapping=2, sequence=2, offset=0)  # the layout pom-scan writes
    y.width = 4096
    return y


def _flow(spec: LocatorSpec) -> CommentedMap:
    data = CommentedMap(spec.to_dict())
    data.fa.set_flow_style()  # fallbacks are written one per line: - {strategy: role, ...}
    return data


def _set_spec(entry: CommentedMap, spec: LocatorSpec, fallbacks: list[LocatorSpec]) -> None:
    """Replace an entry's locator fields in place, keeping its other keys (and their comments)."""
    new = spec.to_dict()
    for key in SPEC_KEYS:
        if key in entry and key not in new:
            del entry[key]
    position = 0
    for key in SPEC_KEYS:
        if key in new:
            if key in entry:
                entry[key] = new[key]
                position = list(entry).index(key) + 1
            else:
                entry.insert(position, key, new[key])
                position += 1
    if fallbacks:
        entry["fallbacks"] = CommentedSeq(_flow(f) for f in fallbacks)
    elif "fallbacks" in entry:
        del entry["fallbacks"]


def _set_matches(entry: CommentedMap, count: int) -> None:
    if "matches" in entry:
        entry["matches"] = count
        return
    keys = list(entry)
    after = next((k for k in ("unique", "root_fallbacks", "root") if k in entry), None)
    entry.insert(keys.index(after) + 1 if after else len(keys), "matches", count)


def _target(data: CommentedMap, f: Finding) -> CommentedMap:
    """The YAML mapping a finding is about: a page locator, a component, or a locator inside one."""
    if f.component is None:
        return data["locators"][f.name]
    component = data["components"][f.component]
    return component["locators"][f.name] if f.name else component


def _set_optional(entry: CommentedMap, finding: Finding) -> None:
    """Write a component locator's optional/present_in as the finding says (None: leave them alone)."""
    if finding.optional is None:
        return
    if finding.optional:
        entry["optional"], entry["present_in"] = True, finding.present_in
    else:
        for key in ("optional", "present_in"):
            if key in entry:
                del entry[key]


def _new_entry(finding: Finding) -> CommentedMap:
    entry = CommentedMap(finding.new.to_dict())
    entry["unique"] = True
    _set_optional(entry, finding)
    if finding.fallbacks:
        entry["fallbacks"] = CommentedSeq(_flow(f) for f in finding.fallbacks)
    return entry


def apply_fixes(locator_file: Path, findings: list[Finding]) -> list[Finding]:
    """Write every fixable finding into locator_file. Returns the findings that were applied."""
    y = _yaml()
    data = y.load(locator_file.read_text())
    if data.get("locators") is None:
        data["locators"] = CommentedMap()
    locators: CommentedMap = data["locators"]
    applied = []
    for f in findings:
        if not f.fixable:
            continue
        if f.kind == "new":
            if f.component is None:
                target, indent = locators, 2
            else:
                component = data["components"][f.component]
                if component.get("locators") is None:
                    component["locators"] = CommentedMap()
                target, indent = component["locators"], 6  # components: / <name>: / locators: / <slot>:
            target[f.name] = _new_entry(f)
            # column: two spaces after "<indent><name>:", matching hand-written comments
            target.yaml_add_eol_comment(ADDED_COMMENT, f.name, column=indent + len(f.name) + 3)
        elif f.kind == "list_count":
            _set_matches(_target(data, f), f.matches)
        else:  # broken / ambiguous / changed with a replacement
            entry = _target(data, f)
            _set_spec(entry, f.new, f.fallbacks)
            entry["unique"] = True
            _set_optional(entry, f)
        applied.append(f)
    if applied:
        buf = io.StringIO()
        y.dump(data, buf)
        locator_file.write_text(buf.getvalue())
    return applied
