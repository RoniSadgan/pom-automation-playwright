"""Site configuration: everything that differs between target websites lives in YAML, not code."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = PROJECT_ROOT / "config" / "sites"
SITES_DIR = PROJECT_ROOT / "sites"


@dataclass(frozen=True)
class SiteConfig:
    name: str
    base_url: str
    pages: dict[str, str]
    credentials: dict[str, str] = field(default_factory=dict)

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

    @property
    def site_dir(self) -> Path:
        return SITES_DIR / self.name


def _resolve_credentials(raw: dict) -> dict[str, str]:
    """Each credential is {env: VAR_NAME, default: value}; the env var wins when set."""
    resolved = {}
    for key, spec in (raw or {}).items():
        if isinstance(spec, dict):
            resolved[key] = os.environ.get(spec.get("env", ""), spec.get("default", ""))
        else:
            resolved[key] = str(spec)
    return resolved


def load_site(name: str, config_dir: Path = CONFIG_DIR) -> SiteConfig:
    path = config_dir / f"{name}.yaml"
    if not path.exists():
        available = sorted(p.stem for p in config_dir.glob("*.yaml"))
        raise FileNotFoundError(f"No config for site '{name}' at {path}. Available: {available}")
    data = yaml.safe_load(path.read_text()) or {}
    env_prefix = name.upper()
    return SiteConfig(
        name=name,
        base_url=os.environ.get(f"{env_prefix}_BASE_URL", data["base_url"]),
        pages=data.get("pages", {}),
        credentials=_resolve_credentials(data.get("credentials", {})),
    )
