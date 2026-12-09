"""Generator tests: render into a temporary sites/ folder, never touching the real one."""

from pathlib import Path

import pytest

from generator.render import class_name, generate_site, pick_key_locators

LOCATOR_YAML = """\
page: login
url: https://example.test/login
locators:
  username_input: {strategy: test_id, value: username, attribute: data-test, unique: true}
  login_button: {strategy: role, value: button, name: Log in, unique: true}
  row_checkbox: {strategy: role, value: checkbox, unique: false}
  footer_link: {strategy: text, value: About us, unique: true}
"""


@pytest.fixture
def sites_dir(tmp_path: Path) -> Path:
    locators = tmp_path / "demo" / "locators"
    locators.mkdir(parents=True)
    (locators / "login.yaml").write_text(LOCATOR_YAML)
    return tmp_path


def test_generates_valid_python(sites_dir):
    results = generate_site("demo", sites_dir=sites_dir)
    assert [r.action for r in results] == ["created", "created"]
    for result in results:
        compile(result.path.read_text(), str(result.path), "exec")  # raises SyntaxError if broken


def test_page_object_has_a_property_per_locator_and_flags_non_unique(sites_dir):
    generate_site("demo", sites_dir=sites_dir)
    source = (sites_dir / "demo" / "pages" / "login_page.py").read_text()
    assert "class LoginPage(BasePage):" in source
    for name in ("username_input", "login_button", "row_checkbox", "footer_link"):
        assert f"def {name}(self) -> Locator:" in source
    assert source.count("TODO: not unique") == 1


def test_smoke_test_checks_only_unique_key_elements(sites_dir):
    generate_site("demo", sites_dir=sites_dir)
    source = (sites_dir / "demo" / "tests" / "test_login_smoke.py").read_text()
    assert "expect(login_page.username_input).to_be_visible()" in source
    assert "expect(login_page.login_button).to_be_visible()" in source
    assert "row_checkbox" not in source  # not unique: would fail strict mode
    assert "footer_link" not in source  # not a key element


def test_existing_files_are_not_overwritten_without_force(sites_dir):
    generate_site("demo", sites_dir=sites_dir)
    page_file = sites_dir / "demo" / "pages" / "login_page.py"
    page_file.write_text("# my hand edits\n")

    assert {r.action for r in generate_site("demo", sites_dir=sites_dir)} == {"skipped"}
    assert page_file.read_text() == "# my hand edits\n"

    assert {r.action for r in generate_site("demo", sites_dir=sites_dir, force=True)} == {"overwritten"}
    assert "class LoginPage" in page_file.read_text()


def test_smoke_test_opt_out(sites_dir):
    locator_file = sites_dir / "demo" / "locators" / "login.yaml"
    locator_file.write_text("smoke_test: false\n" + LOCATOR_YAML)
    results = generate_site("demo", sites_dir=sites_dir)
    assert [r.path.name for r in results] == ["login_page.py"]
    assert not (sites_dir / "demo" / "tests" / "test_login_smoke.py").exists()


def test_unknown_page_is_an_error(sites_dir):
    with pytest.raises(FileNotFoundError, match="checkout"):
        generate_site("demo", pages=["checkout"], sites_dir=sites_dir)


def test_class_name():
    assert class_name("login") == "LoginPage"
    assert class_name("product_details") == "ProductDetailsPage"


def test_key_locators_fall_back_to_first_unique():
    locators = [{"name": "intro", "unique": True}, {"name": "dup", "unique": False}]
    assert pick_key_locators(locators) == ["intro"]
