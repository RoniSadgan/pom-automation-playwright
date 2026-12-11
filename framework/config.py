"""Site configuration: everything that differs between target websites lives in YAML, not code."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = PROJECT_ROOT / "config" / "sites"
SITES_DIR = PROJECT_ROOT / "sites"
AUTH_DIR = PROJECT_ROOT / ".auth"  # saved login state (session cookies): gitignored


@dataclass(frozen=True)
class Credentials:
    username: str
    password: str = field(repr=False)  # kept out of reprs, so tracebacks and logs never show it


@dataclass(frozen=True)
class State:
    """A page state reached by actions, scanned for elements that only appear then (pom-scan).

    Starts on its own page, or on `from_page` for states reached from another page (e.g. the flash
    message on /secure right after logging in on /login). The steps must end on the state's own page.
    """

    name: str
    steps: tuple[dict, ...]  # each {action: argument}; run by scanner.states
    from_page: str | None = None


@dataclass(frozen=True)
class SiteConfig:
    name: str
    base_url: str
    pages: dict[str, str]  # page name -> path
    protected_pages: frozenset[str] = frozenset()  # pages that need a logged-in session
    users: dict[str, Credentials] = field(default_factory=dict)
    default_user: str | None = None
    states: dict[str, dict[str, State]] = field(default_factory=dict)  # page name -> state name -> State

    def url_for(self, page_name: str) -> str:
        """Absolute URL of a named page, e.g. url_for("login")."""
        try:
            path = self.pages[page_name]
        except KeyError:
            raise KeyError(
                f"Page '{page_name}' is not defined for site '{self.name}'. "
                f"Known pages: {sorted(self.pages)}"
            ) from None
        return self.base_url.rstrip("/") + "/" + path.lstrip("/")

    def requires_auth(self, page_name: str) -> bool:
        return page_name in self.protected_pages

    def user(self, name: str | None = None) -> Credentials:
        """Credentials for a named user. With no name, the site's default user."""
        key = name or self.default_user
        if key is None or key not in self.users:
            raise KeyError(f"No user '{key}' for site '{self.name}'. Known users: {sorted(self.users)}")
        return self.users[key]

    @property
    def site_dir(self) -> Path:
        return SITES_DIR / self.name


def resolve_value(value) -> str:
    """A config value is either a literal or {env: VAR_NAME, default: value}; the env var wins when set."""
    if isinstance(value, dict):
        return os.environ.get(value.get("env", ""), str(value.get("default", "")))
    return "" if value is None else str(value)


def _parse_pages(raw: dict) -> tuple[dict[str, str], frozenset[str], dict[str, dict[str, State]]]:
    """Pages are `name: /path` or `name: {path: /path, auth: true, states: {...}}`."""
    paths, protected, states = {}, set(), {}
    for name, spec in (raw or {}).items():
        if isinstance(spec, dict):
            paths[name] = spec["path"]
            if spec.get("auth"):
                protected.add(name)
            if spec.get("states"):
                states[name] = {state: _parse_state(name, state, raw_state)
                                for state, raw_state in spec["states"].items()}
        else:
            paths[name] = spec
    for page, page_states in states.items():
        for state in page_states.values():
            if state.from_page is not None and state.from_page not in paths:
                raise ValueError(f"State '{state.name}' of page '{page}' starts from unknown page "
                                 f"'{state.from_page}'. Known pages: {sorted(paths)}")
    return paths, frozenset(protected), states


def _parse_state(page: str, name: str, raw) -> State:
    """A state is a list of steps, or {from: <page>, steps: [...]} to start on another page."""
    from_page = None
    if isinstance(raw, dict):
        from_page, raw = raw.get("from"), raw.get("steps")
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"State '{name}' of page '{page}' needs a non-empty list of steps")
    return State(name, tuple(raw), from_page)


def _parse_users(data: dict) -> dict[str, Credentials]:
    """Users share the site-level `password` unless they set their own."""
    shared_password = data.get("password")
    users = {}
    for name, spec in (data.get("users") or {}).items():
        users[name] = Credentials(
            username=resolve_value(spec.get("username")),
            password=resolve_value(spec.get("password", shared_password)),
        )
    return users


def load_site(name: str, config_dir: Path = CONFIG_DIR) -> SiteConfig:
    path = config_dir / f"{name}.yaml"
    if not path.exists():
        available = sorted(p.stem for p in config_dir.glob("*.yaml"))
        raise FileNotFoundError(f"No config for site '{name}' at {path}. Available: {available}")
    data = yaml.safe_load(path.read_text()) or {}
    pages, protected, states = _parse_pages(data.get("pages", {}))
    users = _parse_users(data)
    return SiteConfig(
        name=name,
        base_url=os.environ.get(f"{name.upper()}_BASE_URL", data["base_url"]),
        pages=pages,
        protected_pages=protected,
        users=users,
        default_user=data.get("default_user") or next(iter(users), None),
        states=states,
    )
