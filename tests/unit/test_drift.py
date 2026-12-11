"""Drift monitoring: the Markdown report, the issue state machine, and the `gh` wrapper (against a fake `gh`
executable on PATH). No browser, no network."""

import json
import os
import stat
import sys
from pathlib import Path

import pytest

from framework.locator_spec import LocatorSpec
from scanner import cli
from scanner.drift_issue import (
    LABEL, MARKER, Action, Gh, GhError, Issue, Status, decide, issue_body, load_reports, main, report_in, status_of, sync,
)
from scanner.report import markdown_summary, render_markdown
from scanner.verify import Finding, PageReport

RUN = "https://github.com/o/r/actions/runs/1"


def _report(page="login", findings=(), error=None, applied=(), strict=False) -> dict:
    report = PageReport("shop", page, f"https://shop.test/{page}", Path(f"{page}.yaml"),
                        findings=list(findings), error=error, applied=list(applied))
    return report.to_dict(strict)


BROKEN = Finding("broken", "login_button", "matches no elements; a fallback still finds it",
                 old=LocatorSpec("test_id", "login-btn", attribute="data-test"),
                 new=LocatorSpec("test_id", "login-button", attribute="data-test"))
NEW = Finding("new", "badge", "new in 2 of 4 instances (optional)", new=LocatorSpec("css", "span.badge"),
              component="product", optional=True, present_in=2)
STATE = Finding("state_checked", "empty_submit", "replayed; 1 dynamic entry checked: error_message")
COUNT = Finding("list_count", "items", "list matches 5 (was 6)", old=LocatorSpec("css", ".item"), matches=5)


# --- JSON: drift and fixed per finding --------------------------------------------------------------


def test_json_marks_drift_per_finding_and_honours_strict():
    loose, strict = _report(findings=[BROKEN, COUNT]), _report(findings=[BROKEN, COUNT], strict=True)
    assert [(f["kind"], f["drift"]) for f in loose["findings"]] == [("broken", True), ("list_count", False)]
    assert [f["drift"] for f in strict["findings"]] == [True, True]


def test_json_marks_fixed_findings():
    report = _report(findings=[BROKEN, NEW], applied=[BROKEN])
    assert [(f["name"], f["fixed"]) for f in report["findings"]] == [("login_button", True), ("product.badge", False)]


# --- Markdown ---------------------------------------------------------------------------------------


def test_markdown_for_a_clean_page():
    text = render_markdown([_report()])
    assert text == ("**No locator drift** on 1 of 1 pages\n\n### shop/login — ✅ no drift\n\n"
                    "https://shop.test/login\n")


def test_markdown_table_lists_drift_first_then_info():
    text = render_markdown([_report(findings=[STATE, BROKEN, NEW])])
    assert text.startswith("**Locator drift: 2 issues on 1 of 1 pages**")
    assert "### shop/login — 🔴 2 drift" in text
    rows = [line for line in text.splitlines() if line.startswith("| ") and "---" not in line][1:]
    assert rows == [
        '| 🔴 | broken | `login_button` | `data-test="login-btn"` | matches no elements; a fallback still finds it; '
        'fix: `data-test="login-button"` |',
        '| 🆕 | new | `product.badge` | `css="span.badge"` | new in 2 of 4 instances (optional) |',
        "| ℹ️ | state | `empty_submit` |  | replayed; 1 dynamic entry checked: error_message |",
    ]


def test_markdown_escapes_pipes_and_line_breaks():
    odd = Finding("broken", "a|b", "line one\nline | two", old=LocatorSpec("css", "a[title='x|y']"))
    row = next(line for line in render_markdown([_report(findings=[odd])]).splitlines() if "a\\|b" in line)
    assert row == "| 🔴 | broken | `a\\|b` | `css=\"a[title='x\\|y']\"` | line one line \\| two |"
    assert row.count(" | ") == 4  # still exactly five cells


def test_markdown_for_a_page_that_could_not_be_checked():
    text = render_markdown([_report(error="Expected https://shop.test/a but ended on /login\nhint"),
                            _report("cart")])
    assert "### shop/login — ⚠️ could not be checked\n\nhttps://shop.test/login\n\n> Expected" in text
    assert "/login hint" in text  # one line
    assert markdown_summary([_report(error="x"), _report("cart")]) == (
        "**No locator drift** on 1 of 2 pages · ⚠️ 1 page could not be checked")


def test_markdown_after_fix():
    text = render_markdown([_report(findings=[BROKEN, NEW], applied=[BROKEN])])
    assert text.startswith("**Locator drift: 1 issue on 1 of 1 pages** · 1 fixed by `--fix`")
    assert "| ✅ | broken | `login_button` |" in text and text.rstrip().endswith("**(fixed)** |")


def test_markdown_strict_info_counts_as_drift():
    assert "🔴 1 drift" in render_markdown([_report(findings=[COUNT], strict=True)])
    assert "✅ no drift" in render_markdown([_report(findings=[COUNT])])


# --- the issue state machine ------------------------------------------------------------------------


CLEAN, DRIFT = Status(False, []), Status(True, [])
UNREACHABLE = Status(False, ["shop/login"])


def test_status_of_reports():
    assert status_of([_report()]) == CLEAN
    assert status_of([_report(findings=[BROKEN])]) == DRIFT
    assert status_of([_report(findings=[BROKEN], applied=[BROKEN])]) == CLEAN  # fixed
    assert status_of([_report(error="down"), _report("cart", findings=[STATE])]) == UNREACHABLE


def test_issue_body_keeps_the_report_between_markers():
    body = issue_body("**report**\n", RUN)
    assert body.startswith(MARKER) and RUN in body
    assert report_in(body) == "**report**"
    assert report_in("hand-written body") is None


@pytest.mark.parametrize("existing, status, expected", [
    (None, DRIFT, [("create", None)]),
    (Issue(7, issue_body("old report", RUN)), DRIFT, [("update", 7)]),
    (Issue(7, issue_body("the report", "https://other/run")), DRIFT, []),  # same report: no edit
    (Issue(7, "edited by hand"), DRIFT, [("update", 7)]),
    (None, CLEAN, []),
    (Issue(7, "x"), CLEAN, [("close", 7)]),
    (None, UNREACHABLE, []),  # never opened just because a site is down
    (Issue(7, "x"), UNREACHABLE, [("comment", 7)]),  # and never closed either
    (Issue(7, "x"), Status(True, ["shop/login"]), [("update", 7)]),  # drift elsewhere still counts
])
def test_decide(existing, status, expected):
    actions = decide(existing, status, "the report", RUN)
    assert [(a.kind, a.number) for a in actions] == expected


def test_decide_messages():
    [comment] = decide(Issue(7, "x"), UNREACHABLE, "r", RUN)
    assert "couldn't check shop/login" in comment.body and RUN in comment.body
    [close] = decide(Issue(7, "x"), CLEAN, "r", RUN)
    assert close.body.startswith("✅ Resolved") and RUN in close.body


# --- the gh wrapper, against a fake gh on PATH --------------------------------------------------------


FAKE_GH = """#!{python}
import json, os, sys
log = os.environ["FAKE_GH_LOG"]
with open(log, "a") as f:
    f.write(json.dumps({{"args": sys.argv[1:], "stdin": "" if sys.stdin.isatty() else sys.stdin.read()}}) + "\\n")
if sys.argv[1:3] == ["issue", "list"]:
    print(os.environ.get("FAKE_GH_ISSUES", "[]"))
"""


@pytest.fixture
def fake_gh(tmp_path: Path, monkeypatch):
    """A `gh` executable that logs its calls (args and stdin) and answers `issue list` from an env var."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH.format(python=sys.executable))
    gh.chmod(gh.stat().st_mode | stat.S_IEXEC)
    log = tmp_path / "gh.log"
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_GH_LOG", str(log))

    def calls() -> list[dict]:
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    def set_issues(issues: list[dict]) -> None:
        monkeypatch.setenv("FAKE_GH_ISSUES", json.dumps(issues))

    return calls, set_issues


def test_gh_finds_the_open_issue(fake_gh):
    calls, set_issues = fake_gh
    assert Gh().open_issue() is None
    set_issues([{"number": 7, "body": "b"}])
    assert Gh("o/r").open_issue() == Issue(7, "b")
    assert calls()[-1]["args"] == ["issue", "list", "--label", LABEL, "--state", "open", "--json", "number,body",
                                   "--limit", "1", "--repo", "o/r"]


def test_gh_create_makes_sure_the_label_exists_and_sends_the_body_on_stdin(fake_gh):
    calls, _ = fake_gh
    Gh().apply(Action("create", "body with `code` | pipes"))
    label, create = calls()
    assert label["args"][:4] == ["label", "create", LABEL, "--color"] and "--force" in label["args"]
    assert create["args"] == ["issue", "create", "--title", "Locator drift on the live sites", "--label", LABEL,
                              "--body-file", "-"]
    assert create["stdin"] == "body with `code` | pipes"


@pytest.mark.parametrize("action, args, stdin", [
    (Action("update", "b", 7), ["issue", "edit", "7", "--body-file", "-"], "b"),
    (Action("comment", "c", 7), ["issue", "comment", "7", "--body-file", "-"], "c"),
    (Action("close", "done", 7), ["issue", "close", "7", "--comment", "done"], ""),
])
def test_gh_actions(fake_gh, action, args, stdin):
    calls, _ = fake_gh
    Gh().apply(action)
    assert calls() == [{"args": args, "stdin": stdin}]


def test_sync_runs_the_decided_actions(fake_gh):
    calls, set_issues = fake_gh
    set_issues([{"number": 7, "body": "x"}])
    actions = sync(Gh(), [_report()], RUN)
    assert [a.kind for a in actions] == ["close"]
    assert calls()[-1]["args"][:3] == ["issue", "close", "7"]


def test_sync_dry_run_only_reads(fake_gh, capsys):
    calls, _ = fake_gh
    sync(Gh(), [_report(findings=[BROKEN])], RUN, dry_run=True)
    assert [c["args"][:2] for c in calls()] == [["issue", "list"]]
    assert "[dry run] would create the issue:" in capsys.readouterr().out


@pytest.fixture
def failing_gh(tmp_path: Path, fake_gh, monkeypatch):
    """gh fails the first `fails` calls with an HTTP 504 on stderr, then behaves like the fake gh."""
    def make(fails: int):
        counter = tmp_path / "failures"
        counter.write_text(str(fails))
        real = (tmp_path / "bin" / "gh").read_text()
        (tmp_path / "bin" / "gh").write_text(real.replace(
            "import json, os, sys\n",
            "import json, os, sys\n"
            f"left = int(open({str(counter)!r}).read())\n"
            "if left:\n"
            f"    open({str(counter)!r}, 'w').write(str(left - 1))\n"
            "    sys.stderr.write('HTTP 504: 504 Gateway Timeout\\n'); sys.exit(1)\n"))
        monkeypatch.setattr(Gh, "RETRY_DELAY_S", 0)
    return make


def test_gh_errors_carry_what_gh_printed(failing_gh):
    failing_gh(5)
    with pytest.raises(GhError, match=r"gh issue list failed: HTTP 504: 504 Gateway Timeout"):
        Gh().open_issue()


def test_sync_command_reports_gh_errors_without_a_traceback(failing_gh, report_files, capsys):
    failing_gh(5)
    assert main(["sync", *map(str, report_files), "--run-url", RUN]) == 1
    assert capsys.readouterr().err.endswith("error: gh issue list failed: HTTP 504: 504 Gateway Timeout\n")


def test_reading_the_issue_is_retried(failing_gh, fake_gh, capsys):
    calls, set_issues = fake_gh
    failing_gh(2)  # two failures, then an answer
    set_issues([{"number": 7, "body": "b"}])
    assert Gh().open_issue() == Issue(7, "b")
    assert capsys.readouterr().err.count("retrying") == 2


def test_writes_are_not_retried(failing_gh, fake_gh):
    calls, _ = fake_gh
    failing_gh(1)
    with pytest.raises(GhError, match="gh issue edit failed"):
        Gh().apply(Action("update", "b", 7))
    assert calls() == []  # failed once, never re-sent


# --- command lines ----------------------------------------------------------------------------------


@pytest.fixture
def report_files(tmp_path: Path) -> list[Path]:
    a, b = tmp_path / "shop.json", tmp_path / "blog.json"
    a.write_text(json.dumps([_report(findings=[BROKEN])]))
    b.write_text(json.dumps([_report("home")]))
    return [a, b]


def test_reports_from_several_files_are_combined(report_files):
    assert [r["page"] for r in load_reports(report_files)] == ["login", "home"]


def test_status_command(report_files, capsys):
    main(["status", *map(str, report_files)])
    assert capsys.readouterr().out == "drift=true\nunreachable=\n"


def test_summary_command(report_files, capsys):
    main(["summary", *map(str, report_files)])
    out = capsys.readouterr().out
    assert out.startswith("**Locator drift: 1 issue on 1 of 2 pages**") and "### shop/home — ✅ no drift" in out


@pytest.mark.parametrize("argv, error", [
    (["--site", "saucedemo", "--page", "login", "--markdown"], "need --verify"),
    (["--site", "saucedemo", "--verify", "--json", "--markdown"], "can't be combined"),
])
def test_pom_scan_markdown_flag_validation(argv, error, capsys):
    with pytest.raises(SystemExit):
        cli.main(argv)
    assert error in capsys.readouterr().err
