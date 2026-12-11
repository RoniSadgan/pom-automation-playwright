"""SiteConfig parsing: pages (plain and protected), users, shared passwords and env overrides."""

from pathlib import Path

import pytest

from framework.config import Credentials, load_site

CONFIG = """\
base_url: https://shop.test/
pages:
  login: /
  account: {path: /account, auth: true}
default_user: alice
password: {env: SHOP_PASSWORD, default: shared-secret}
users:
  alice: {username: alice}
  bob: {username: {env: SHOP_BOB, default: bob}, password: bobs-own}
"""


@pytest.fixture
def config_dir(tmp_path: Path) -> Path:
    (tmp_path / "shop.yaml").write_text(CONFIG)
    return tmp_path


def test_pages_accept_plain_and_protected_form(config_dir):
    site = load_site("shop", config_dir)
    assert site.url_for("login") == "https://shop.test/"
    assert site.url_for("account") == "https://shop.test/account"
    assert site.requires_auth("account")
    assert not site.requires_auth("login")


def test_default_user_and_shared_password(config_dir):
    site = load_site("shop", config_dir)
    assert site.user() == Credentials("alice", "shared-secret")


def test_user_can_override_password(config_dir):
    assert load_site("shop", config_dir).user("bob") == Credentials("bob", "bobs-own")


def test_env_vars_override_defaults(config_dir, monkeypatch):
    monkeypatch.setenv("SHOP_PASSWORD", "from-env")
    monkeypatch.setenv("SHOP_BOB", "robert")
    monkeypatch.setenv("SHOP_BASE_URL", "https://staging.shop.test")
    site = load_site("shop", config_dir)
    assert site.user().password == "from-env"
    assert site.user("bob").username == "robert"
    assert site.url_for("login") == "https://staging.shop.test/"


def test_unknown_user_and_page_list_the_options(config_dir):
    site = load_site("shop", config_dir)
    with pytest.raises(KeyError, match="alice"):
        site.user("carol")
    with pytest.raises(KeyError, match="account"):
        site.url_for("checkout")


def test_credentials_repr_hides_password():
    creds = Credentials("alice", "s3cret-pw")
    assert "s3cret-pw" not in repr(creds)
    assert "alice" in repr(creds)
