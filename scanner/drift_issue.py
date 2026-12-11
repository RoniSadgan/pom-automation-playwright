"""Keep one GitHub issue in step with the scheduled locator drift check (.github/workflows/drift.yml).

    python -m scanner.drift_issue status reports/*.json             # drift=true|false (for $GITHUB_OUTPUT)
    python -m scanner.drift_issue summary reports/*.json            # Markdown report (job summary)
    python -m scanner.drift_issue sync reports/*.json --run-url URL  # create / update / close the issue
    python -m scanner.drift_issue sync ... --dry-run                 # print the actions instead

The input is `pom-scan --verify --json` output, one file per site. `decide` is a pure function from the
check's result and the open issue (if any) to a list of actions; `Gh` runs them with the `gh` CLI.

  drift                          no issue  -> create it      issue -> update it (only if the report changed)
  no drift, every page checked   no issue  -> nothing        issue -> close it as resolved
  no drift, a page unreachable   no issue  -> nothing        issue -> comment; neither opened nor closed,
                                                             since the unreachable page wasn't re-checked
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from scanner.report import render_markdown

LABEL = "locator-drift"
TITLE = "Locator drift on the live sites"
MARKER = "<!-- pom-scan:locator-drift -->"
REPORT_START, REPORT_END = "<!-- report:start -->", "<!-- report:end -->"


@dataclass(frozen=True)
class Status:
    drift: bool  # some checked page has drift
    unreachable: list[str]  # pages that couldn't be checked (site down, redirected): "site/page"


@dataclass(frozen=True)
class Issue:
    number: int
    body: str


@dataclass(frozen=True)
class Action:
    kind: str  # create, update, comment, close
    body: str
    number: int | None = None  # the issue, except for create


def status_of(reports: list[dict]) -> Status:
    """From PageReport.to_dict() dicts. A fixed finding is no longer drift."""
    drift = any(f["drift"] and not f["fixed"] for r in reports if not r.get("error") for f in r["findings"])
    return Status(drift, [f"{r['site']}/{r['page']}" for r in reports if r.get("error")])


def issue_body(report: str, run_url: str) -> str:
    return (f"{MARKER}\nThe scheduled locator check found drift ([workflow run]({run_url})). This issue is updated "
            f"by every run while drift remains, and closed when a run finds none.\n\n"
            f"{REPORT_START}\n{report.strip()}\n{REPORT_END}\n")


def report_in(body: str) -> str | None:
    """The report part of an issue body, without the run link (which changes every run)."""
    match = re.search(re.escape(REPORT_START) + r"\n(.*?)\n" + re.escape(REPORT_END), body, re.S)
    return match.group(1).strip() if match else None


def decide(existing: Issue | None, status: Status, report: str, run_url: str) -> list[Action]:
    """What to do with the locator-drift issue after a check. Pure: no I/O."""
    if status.drift:
        body = issue_body(report, run_url)
        if existing is None:
            return [Action("create", body)]
        if report_in(existing.body) != report.strip():
            return [Action("update", body, existing.number)]
        return []
    if existing is None:
        return []
    if status.unreachable:
        pages = ", ".join(status.unreachable)
        return [Action("comment", f"⚠️ [This run]({run_url}) couldn't check {pages} (site unreachable or "
                                  f"redirected). Leaving this issue open until every page is checked again.",
                       existing.number)]
    return [Action("close", f"✅ Resolved: [this run]({run_url}) found no locator drift on any page.",
                   existing.number)]


class GhError(RuntimeError):
    """A `gh` call failed; the message includes what gh printed (e.g. "HTTP 504: Gateway Timeout")."""


class Gh:
    """The few `gh` calls the sync needs. Bodies go through stdin, so Markdown is never shell-quoted.
    Only the read (finding the open issue) is retried: retrying a create that timed out but went through
    would open a second issue."""

    READ_ATTEMPTS = 3
    RETRY_DELAY_S = 5.0

    def __init__(self, repo: str | None = None):
        self.repo = repo

    def _run(self, *args: str, stdin: str | None = None, attempts: int = 1) -> str:
        command = ["gh", *args] + (["--repo", self.repo] if self.repo else [])
        for attempt in range(1, attempts + 1):
            result = subprocess.run(command, input=stdin, capture_output=True, text=True)
            if result.returncode == 0:
                return result.stdout
            message = (result.stderr or result.stdout).strip() or f"exit status {result.returncode}"
            if attempt < attempts:
                print(f"gh {' '.join(args[:2])} failed ({message}); retrying", file=sys.stderr)
                time.sleep(self.RETRY_DELAY_S)
        raise GhError(f"gh {' '.join(args[:2])} failed: {message}")

    def open_issue(self) -> Issue | None:
        found = json.loads(self._run("issue", "list", "--label", LABEL, "--state", "open",
                                     "--json", "number,body", "--limit", "1", attempts=self.READ_ATTEMPTS))
        return Issue(found[0]["number"], found[0]["body"]) if found else None

    def apply(self, action: Action) -> None:
        if action.kind == "create":
            self._run("label", "create", LABEL, "--color", "D93F0B", "--force",
                      "--description", "Locators no longer match the live site")
            self._run("issue", "create", "--title", TITLE, "--label", LABEL, "--body-file", "-", stdin=action.body)
        elif action.kind == "update":
            self._run("issue", "edit", str(action.number), "--body-file", "-", stdin=action.body)
        elif action.kind == "comment":
            self._run("issue", "comment", str(action.number), "--body-file", "-", stdin=action.body)
        elif action.kind == "close":
            self._run("issue", "close", str(action.number), "--comment", action.body)
        else:
            raise ValueError(f"unknown action {action.kind!r}")


def load_reports(paths: list[Path]) -> list[dict]:
    reports: list[dict] = []
    for path in paths:
        reports += json.loads(path.read_text())
    return reports


def sync(gh: Gh, reports: list[dict], run_url: str, dry_run: bool = False) -> list[Action]:
    actions = decide(gh.open_issue(), status_of(reports), render_markdown(reports), run_url)
    for action in actions:
        if dry_run:
            print(f"[dry run] would {action.kind} the issue"
                  + (f" #{action.number}" if action.number else "") + f":\n{action.body}\n")
        else:
            gh.apply(action)
    if not actions:
        print("Nothing to do: the issue already matches this run.")
    return actions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m scanner.drift_issue", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    status = sub.add_parser("status", help="print drift=true|false and unreachable=<pages> lines")
    status.add_argument("reports", nargs="+", type=Path, help="pom-scan --verify --json output files")
    summary = sub.add_parser("summary", help="print the Markdown report")
    summary.add_argument("reports", nargs="+", type=Path, help="pom-scan --verify --json output files")
    sync_ = sub.add_parser("sync", help="create, update, comment on or close the locator-drift issue")
    sync_.add_argument("reports", nargs="+", type=Path)
    sync_.add_argument("--run-url", required=True, help="link to the workflow run, for the issue")
    sync_.add_argument("--repo", help="owner/name (default: the current repository)")
    sync_.add_argument("--dry-run", action="store_true", help="print the actions instead of running them")
    args = parser.parse_args(argv)

    reports = load_reports(args.reports)
    if args.command == "status":
        result = status_of(reports)
        print(f"drift={'true' if result.drift else 'false'}\nunreachable={','.join(result.unreachable)}")
    elif args.command == "summary":
        print(render_markdown(reports), end="")
    else:
        try:
            sync(Gh(args.repo), reports, args.run_url, args.dry_run)
        except GhError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
