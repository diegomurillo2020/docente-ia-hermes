"""Runtime configuration loader for the SAIA-HERMES web backend.

Reads non-secret profile defaults from ``config.yaml`` and keeps
``API_SERVER_KEY`` strictly server-side from ``.env`` / process environment.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional

import yaml


DEFAULT_REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PROFILE_NAME = "saia-hermes"
DEFAULT_API_HOST = "127.0.0.1"
DEFAULT_API_PORT = 8642
DEFAULT_WEB_HOST = "127.0.0.1"
DEFAULT_WEB_PORT = 8780
DEFAULT_SESSION_KEY = "saia-hermes-web-student"


def parse_dotenv_file(env_path: Path) -> Dict[str, str]:
    """Parse active KEY=VALUE pairs from a .env file without mutating os.environ."""
    values: Dict[str, str] = {}
    if not env_path.exists():
        return values
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip()
        if len(val) >= 2 and ((val[0] == val[-1] == '"') or (val[0] == val[-1] == "'")):
            val = val[1:-1]
        if key:
            values[key] = val
    return values


def _read_yaml_dict(path: Path) -> Dict:
    if not path.exists():
        return {}
    loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
    return loaded if isinstance(loaded, dict) else {}


def _safe_int(raw: Optional[str], default: int) -> int:
    try:
        return int(raw) if raw is not None and str(raw).strip() else default
    except ValueError:
        return default


@dataclass(frozen=True)
class WebSettings:
    """Resolved server-side settings for the SAIA-HERMES web BFF."""

    repo_root: Path
    profile_name: str
    profile_dir: Path
    api_base_url: str
    api_key: str
    web_host: str
    web_port: int
    session_key: str
    model_name: str
    provider_name: str
    frontend_dist_dir: Path

    @property
    def student_state_dir(self) -> Path:
        return self.repo_root / "STUDENT_STATE"

    @property
    def skills_dir(self) -> Path:
        return self.repo_root / "skills"

    @property
    def core_dir(self) -> Path:
        return self.repo_root / "CORE"


def load_settings(
    repo_root: Optional[Path] = None,
    profile_dir: Optional[Path] = None,
) -> WebSettings:
    """Resolve runtime settings from environment, profile .env, and config.yaml."""
    resolved_repo = Path(
        os.environ.get("SAIA_REPO_ROOT") or (repo_root or DEFAULT_REPO_ROOT)
    ).resolve()
    profile_name = os.environ.get("SAIA_HERMES_PROFILE", DEFAULT_PROFILE_NAME).strip() or DEFAULT_PROFILE_NAME
    resolved_profile_dir = Path(
        os.environ.get("SAIA_PROFILE_DIR")
        or profile_dir
        or (Path.home() / ".hermes" / "profiles" / profile_name)
    ).expanduser()

    dotenv = parse_dotenv_file(resolved_profile_dir / ".env")
    cfg = _read_yaml_dict(resolved_profile_dir / "config.yaml")

    def get_setting(name: str, default: str = "") -> str:
        env_val = os.environ.get(name)
        if env_val is not None and env_val.strip() != "":
            return env_val.strip()
        return dotenv.get(name, default).strip()

    api_host = get_setting("API_SERVER_HOST", DEFAULT_API_HOST)
    api_port = _safe_int(get_setting("API_SERVER_PORT", str(DEFAULT_API_PORT)), DEFAULT_API_PORT)
    api_key = get_setting("API_SERVER_KEY", "")
    web_host = get_setting("SAIA_WEB_HOST", DEFAULT_WEB_HOST)
    web_port = _safe_int(get_setting("SAIA_WEB_PORT", str(DEFAULT_WEB_PORT)), DEFAULT_WEB_PORT)
    session_key = get_setting("SAIA_HERMES_SESSION_KEY", DEFAULT_SESSION_KEY)

    model_cfg = cfg.get("model") if isinstance(cfg.get("model"), dict) else {}
    model_name = str(model_cfg.get("default") or "saia-hermes")
    provider_name = str(model_cfg.get("provider") or "configured")

    frontend_dist_dir = Path(
        os.environ.get("SAIA_FRONTEND_DIST")
        or (resolved_repo / "web" / "frontend" / "dist")
    ).resolve()

    return WebSettings(
        repo_root=resolved_repo,
        profile_name=profile_name,
        profile_dir=resolved_profile_dir,
        api_base_url=f"http://{api_host}:{api_port}",
        api_key=api_key,
        web_host=web_host,
        web_port=web_port,
        session_key=session_key,
        model_name=model_name,
        provider_name=provider_name,
        frontend_dist_dir=frontend_dist_dir,
    )
