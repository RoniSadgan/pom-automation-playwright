"""pom-scan's PageOpener: a failed login becomes a LoginError (no password shown), raised once per user."""

from pathlib import Path

import pytest

from framework.config import load_site
from scanner import cli

CONFIG = """\
base_url: https://shop.test/
pages:
  home: /
  account: {path: /account, auth: true}
  orders: {path: /orders, auth: true}
default_user: alice
users:
  alice: {username: alice, password: s3cret-pw}
"""


def test_failed_login_is_a_login_error_and_not_retried(tmp_path: Path, monkeypatch):
    (tmp_path / "shop.yaml").write_text(CONFIG)
    site = load_site("shop", tmp_path)
    calls = []

    def reject(browser, site, user):
        calls.append(user)
        raise RuntimeError(f"rejected: {site.user(user)!r}")

    monkeypatch.setattr(cli, "create_storage_state", reject)
    opener = cli.PageOpener(browser=None, site=site, user=None, storage_state=None)

    assert opener._state_for("home") is None  # public pages don't log in
    for page in ("account", "orders"):
        with pytest.raises(cli.LoginError, match="Could not log in as 'alice': rejected") as exc:
            opener._state_for(page)
        assert "s3cret-pw" not in str(exc.value)
    assert calls == [None]
