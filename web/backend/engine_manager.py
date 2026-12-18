"""Engine / LLM provider management for the SAIA-HERMES web backend.

Reads and updates the isolated Hermes profile's ``config.yaml`` and ``.env``
without ever returning raw API keys to the frontend. Supports switching cloud
providers as well as local Ollama (>= 64K context) and restarting the running
gateway cleanly so new credentials take effect immediately.
"""

from __future__ import annotations

import os
import re
import signal
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import httpx
import yaml

from web.backend.config import WebSettings, parse_dotenv_file
from web.backend.oauth_manager import get_oauth_providers_status


MIN_HERMES_CONTEXT = 64_000

CURATED_PROVIDERS: List[Dict[str, Any]] = [
    {
        "slug": "openai-codex",
        "label": "ChatGPT / OpenAI (Suscripción OAuth)",
        "category": "subscription",
        "env_var": "",
        "alt_env_vars": [],
        "default_base_url": "",
        "requires_api_key": False,
        "oauth_id": "openai-codex",
        "models": ["gpt-5.4", "gpt-5.4-mini", "gpt-5-mini", "gpt-5.3-codex", "gpt-5.6-sol"],
    },
    {
        "slug": "xai-oauth",
        "label": "xAI Grok (Suscripción SuperGrok)",
        "category": "subscription",
        "env_var": "",
        "alt_env_vars": [],
        "default_base_url": "",
        "requires_api_key": False,
        "oauth_id": "xai-oauth",
        "models": ["grok-4.3", "grok-4.20-0309-reasoning", "grok-4.20-0309-non-reasoning"],
    },
    {
        "slug": "nous",
        "label": "Nous Portal (OAuth)",
        "category": "subscription",
        "env_var": "NOUS_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "",
        "requires_api_key": False,
        "oauth_id": "nous",
        "models": ["anthropic/claude-sonnet-5.5", "anthropic/claude-haiku-5.5", "openai/gpt-6.3-astra"],
    },
    {
        "slug": "minimax-oauth",
        "label": "MiniMax (OAuth)",
        "category": "subscription",
        "env_var": "",
        "alt_env_vars": [],
        "default_base_url": "",
        "requires_api_key": False,
        "oauth_id": "minimax-oauth",
        "models": ["MiniMax-M3", "MiniMax-M2.7", "MiniMax-M2.7-highspeed"],
    },
    {
        "slug": "qwen-oauth",
        "label": "Qwen Portal (Qwen CLI)",
        "category": "subscription",
        "env_var": "QWEN_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "",
        "requires_api_key": False,
        "oauth_id": "qwen-oauth",
        "models": ["qwen3.7-plus", "qwen3.6-plus", "qwen3-coder-plus"],
    },
    {
        "slug": "kimi-coding",
        "label": "Kimi / Moonshot",
        "category": "cloud",
        "env_var": "KIMI_API_KEY",
        "alt_env_vars": ["KIMI_CODING_API_KEY"],
        "default_base_url": "https://api.moonshot.ai/v1",
        "requires_api_key": True,
        "models": ["kimi-k2.6", "kimi-k3", "kimi-k2.5", "kimi-k2-thinking"],
    },
    {
        "slug": "gemini",
        "label": "Google Gemini",
        "category": "cloud",
        "env_var": "GEMINI_API_KEY",
        "alt_env_vars": ["GOOGLE_API_KEY"],
        "default_base_url": "https://generativelanguage.googleapis.com/v1beta",
        "requires_api_key": True,
        "models": ["gemini-3.1-pro-preview", "gemini-3-pro-preview", "gemini-3.5-flash", "gemini-3.7-flash"],
    },
    {
        "slug": "deepseek",
        "label": "DeepSeek (Solo API Key)",
        "category": "cloud",
        "env_var": "DEEPSEEK_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "https://api.deepseek.com/v1",
        "requires_api_key": True,
        "models": ["deepseek-chat", "deepseek-reasoner"],
    },
    {
        "slug": "anthropic",
        "label": "Anthropic Claude (API Key u OAuth)",
        "category": "cloud",
        "env_var": "ANTHROPIC_API_KEY",
        "alt_env_vars": ["ANTHROPIC_TOKEN", "CLAUDE_CODE_OAUTH_TOKEN"],
        "default_base_url": "https://api.anthropic.com",
        "requires_api_key": True,
        "oauth_id": "anthropic",
        "models": ["claude-sonnet-4-6", "claude-opus-4-8", "claude-haiku-4-5-20251001", "claude-sonnet-5"],
    },
    {
        "slug": "openai-api",
        "label": "OpenAI",
        "category": "cloud",
        "env_var": "OPENAI_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "https://api.openai.com/v1",
        "requires_api_key": True,
        "models": ["gpt-4o", "gpt-4.1", "gpt-5-mini", "gpt-5.4"],
    },
    {
        "slug": "alibaba",
        "label": "Qwen Cloud (Alibaba)",
        "category": "cloud",
        "env_var": "DASHSCOPE_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
        "requires_api_key": True,
        "models": ["qwen3.7-plus", "qwen3.7-max", "qwen3.6-plus", "qwen3-coder-plus"],
    },
    {
        "slug": "xai",
        "label": "xAI Grok",
        "category": "cloud",
        "env_var": "XAI_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "https://api.x.ai/v1",
        "requires_api_key": True,
        "models": ["grok-4.3", "grok-4.5", "grok-4.20-0309-reasoning"],
    },
    {
        "slug": "openrouter",
        "label": "OpenRouter (Multi-modelo)",
        "category": "cloud",
        "env_var": "OPENROUTER_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "https://openrouter.ai/api/v1",
        "requires_api_key": True,
        "models": [
            "anthropic/claude-sonnet-4.6",
            "openai/gpt-4o",
            "deepseek/deepseek-chat",
            "google/gemini-3.1-pro-preview",
        ],
    },
    {
        "slug": "ollama",
        "label": "Ollama Local (Offline ≥ 64K)",
        "category": "local",
        "env_var": "",
        "alt_env_vars": [],
        "default_base_url": "http://localhost:11434/v1",
        "requires_api_key": False,
        "models": ["saia-llama8b", "llama3.1:8b", "llama3.2:3b"],
    },
    {
        "slug": "custom",
        "label": "Endpoint OpenAI-compatible",
        "category": "local",
        "env_var": "OPENAI_API_KEY",
        "alt_env_vars": [],
        "default_base_url": "http://localhost:11434/v1",
        "requires_api_key": False,
        "models": [],
    },
]

_PROVIDER_BY_SLUG = {p["slug"]: p for p in CURATED_PROVIDERS}


def _mask_secret(value: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        return ""
    if len(cleaned) <= 6:
        return "•" * len(cleaned)
    return f"••••{cleaned[-4:]}"


def _read_config_yaml(profile_dir: Path) -> Dict[str, Any]:
    cfg_path = profile_dir / "config.yaml"
    if not cfg_path.exists():
        return {}
    loaded = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    return loaded if isinstance(loaded, dict) else {}


def probe_ollama_models(ollama_base_url: str = "http://127.0.0.1:11434") -> Dict[str, Any]:
    """Probe local Ollama daemon for installed models and their native context lengths."""
    base = ollama_base_url.rstrip("/")
    if base.endswith("/v1"):
        base = base[:-3]
    try:
        resp = httpx.get(f"{base}/api/tags", timeout=0.8)
        if resp.status_code != 200:
            return {"reachable": False, "models": []}
        payload = resp.json()
        models: List[Dict[str, Any]] = []
        for entry in payload.get("models") or []:
            name = str(entry.get("name") or entry.get("model") or "").strip()
            if not name:
                continue
            details = entry.get("details") if isinstance(entry.get("details"), dict) else {}
            ctx = details.get("context_length")
            try:
                ctx_int = int(ctx) if ctx is not None else None
            except (TypeError, ValueError):
                ctx_int = None
            caps = list(entry.get("capabilities") or [])
            models.append(
                {
                    "name": name,
                    "parameter_size": str(details.get("parameter_size") or ""),
                    "context_length": ctx_int,
                    "compatible": (ctx_int is None) or (ctx_int >= MIN_HERMES_CONTEXT),
                    "supports_tools": (not caps) or ("tools" in caps),
                }
            )
        return {"reachable": True, "models": models}
    except Exception:
        return {"reachable": False, "models": []}


def get_engine_state(settings: WebSettings, probe_local: bool = True) -> Dict[str, Any]:
    """Return active model/provider configuration and credential readiness (never raw keys)."""
    cfg = _read_config_yaml(settings.profile_dir)
    dotenv = parse_dotenv_file(settings.profile_dir / ".env")
    model_cfg = cfg.get("model") if isinstance(cfg.get("model"), dict) else {}

    active_provider = str(model_cfg.get("provider") or settings.provider_name or "kimi-coding")
    active_model = str(model_cfg.get("default") or settings.model_name or "")
    active_base_url = str(model_cfg.get("base_url") or "")
    active_ctx = model_cfg.get("context_length")

    display_provider = active_provider
    if active_provider == "custom" and "11434" in active_base_url:
        display_provider = "ollama"

    ollama_info = probe_ollama_models() if probe_local else {"reachable": False, "models": []}
    oauth_list = get_oauth_providers_status(settings)
    oauth_by_id = {o["id"]: o for o in oauth_list}

    providers_out: List[Dict[str, Any]] = []
    for p in CURATED_PROVIDERS:
        env_candidates = [p["env_var"], *p["alt_env_vars"]]
        matched_val = ""
        matched_var = p["env_var"]
        for var in env_candidates:
            if var and dotenv.get(var, "").strip():
                matched_val = dotenv[var].strip()
                matched_var = var
                break

        oauth_id = p.get("oauth_id")
        oauth_entry = oauth_by_id.get(oauth_id) if oauth_id else None
        oauth_logged_in = bool(oauth_entry and oauth_entry["status"].get("logged_in"))

        if p["category"] == "subscription":
            has_credentials = oauth_logged_in or bool(matched_val)
            key_hint = (
                (oauth_entry["status"].get("token_preview") or "OAuth")
                if oauth_logged_in
                else (_mask_secret(matched_val) if matched_val else "")
            )
        else:
            has_credentials = (not p["requires_api_key"]) or bool(matched_val) or oauth_logged_in
            key_hint = (
                _mask_secret(matched_val)
                if matched_val
                else ((oauth_entry["status"].get("token_preview") or "OAuth") if oauth_logged_in else "")
            )

        model_list = list(p["models"])
        if p["slug"] == "ollama" and ollama_info["models"]:
            installed_names = [m["name"] for m in ollama_info["models"] if m["compatible"]]
            for extra in model_list:
                if extra not in installed_names:
                    installed_names.append(extra)
            model_list = installed_names

        providers_out.append(
            {
                "slug": p["slug"],
                "label": p["label"],
                "category": p["category"],
                "env_var": matched_var,
                "requires_api_key": p["requires_api_key"],
                "oauth_id": oauth_id or "",
                "oauth_logged_in": oauth_logged_in,
                "has_credentials": has_credentials,
                "key_hint": key_hint,
                "default_base_url": p["default_base_url"],
                "models": model_list,
            }
        )

    return {
        "active": {
            "provider": active_provider,
            "display_provider": display_provider,
            "model": active_model,
            "base_url": active_base_url,
            "context_length": active_ctx,
        },
        "providers": providers_out,
        "oauth_providers": oauth_list,
        "ollama": ollama_info,
        "min_context_length": MIN_HERMES_CONTEXT,
    }


def _upsert_dotenv_var(env_path: Path, key: str, value: str) -> None:
    """Safely insert or update a single KEY=VALUE line in .env with 0600 permissions."""
    if not key or re.search(r"[\r\n\x00=]", key) or re.search(r"[\r\n\x00]", value):
        raise ValueError("Invalid .env key or value")

    env_path.parent.mkdir(parents=True, exist_ok=True)
    lines = env_path.read_text(encoding="utf-8").splitlines() if env_path.exists() else []
    pattern = re.compile(rf"^\s*#?\s*{re.escape(key)}\s*=")
    replaced = False
    new_lines: List[str] = []

    for line in lines:
        if not replaced and pattern.match(line) and not line.lstrip().startswith("# ---"):
            new_lines.append(f"{key}={value}")
            replaced = True
        else:
            new_lines.append(line)

    if not replaced:
        new_lines.append(f"{key}={value}")

    env_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    env_path.chmod(0o600)


def _find_hermes_binary() -> Optional[str]:
    candidates = [
        os.environ.get("HERMES_BIN", ""),
        shutil.which("hermes") or "",
        str(Path.home() / "hermes-agent" / "venv" / "bin" / "hermes"),
        str(Path.home() / ".local" / "bin" / "hermes"),
    ]
    for cand in candidates:
        if cand and os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


def restart_gateway_if_running(settings: WebSettings) -> Dict[str, Any]:
    """Restart the SAIA-HERMES gateway process so updated .env/config.yaml take effect."""
    run_dir = settings.profile_dir / "run"
    log_dir = settings.profile_dir / "logs"
    pid_file = run_dir / "gateway.pid"

    # Check if gateway is listening or tracked by PID
    gateway_was_active = False
    try:
        r = httpx.get(f"{settings.api_base_url}/health", timeout=1.0)
        gateway_was_active = r.status_code == 200
    except Exception:
        gateway_was_active = False

    old_pid: Optional[int] = None
    if pid_file.exists():
        try:
            old_pid = int(pid_file.read_text(encoding="utf-8").strip())
            os.kill(old_pid, 0)
            gateway_was_active = True
        except Exception:
            old_pid = None

    if not gateway_was_active:
        return {"restarted": False, "gateway_running": False}

    if old_pid is None:
        return {
            "restarted": False,
            "gateway_running": True,
            "warning": "Configuración guardada. Como el gateway se inició manualmente fuera del lanzador, reinícialo si añadiste una API key nueva.",
        }

    if old_pid is not None:
        try:
            os.kill(old_pid, signal.SIGTERM)
            for _ in range(24):
                time.sleep(0.25)
                try:
                    os.kill(old_pid, 0)
                except OSError:
                    break
            else:
                os.kill(old_pid, signal.SIGKILL)
        except OSError:
            pass
        pid_file.unlink(missing_ok=True)

    hermes_bin = _find_hermes_binary()
    if not hermes_bin:
        return {"restarted": False, "gateway_running": False, "warning": "No se encontró el binario 'hermes' para reiniciar."}

    run_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = (log_dir / "web_gateway.log").open("a", encoding="utf-8")
    proc = subprocess.Popen(
        [hermes_bin, "-p", settings.profile_name, "gateway", "run"],
        cwd=str(settings.repo_root),
        stdout=log_file,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        start_new_session=True,
    )
    log_file.close()
    pid_file.write_text(f"{proc.pid}\n", encoding="utf-8")

    for _ in range(50):
        try:
            r = httpx.get(f"{settings.api_base_url}/health", timeout=1.0)
            if r.status_code == 200:
                return {"restarted": True, "gateway_running": True, "pid": proc.pid}
        except Exception:
            pass
        time.sleep(0.35)

    return {
        "restarted": True,
        "gateway_running": False,
        "warning": "El gateway se reinició pero tardó en responder /health.",
    }


def switch_engine(
    settings: WebSettings,
    *,
    provider: str,
    model: str,
    base_url: Optional[str] = None,
    context_length: Optional[int] = None,
    api_key: Optional[str] = None,
    restart_gateway: bool = True,
) -> Dict[str, Any]:
    """Persist new provider/model (and optional API key) to profile config & restart gateway."""
    raw_provider = provider.strip()
    clean_model = model.strip()
    if not raw_provider or not clean_model:
        raise ValueError("Proveedor y modelo son obligatorios.")
    if re.search(r"[\r\n\x00]", raw_provider) or re.search(r"[\r\n\x00]", clean_model):
        raise ValueError("Proveedor o modelo contiene caracteres inválidos.")

    descriptor = _PROVIDER_BY_SLUG.get(raw_provider)
    effective_provider = "custom" if raw_provider == "ollama" else raw_provider

    resolved_base_url = (base_url or "").strip()
    if not resolved_base_url and descriptor:
        resolved_base_url = descriptor["default_base_url"]

    env_path = settings.profile_dir / ".env"
    if api_key is not None and api_key.strip():
        target_env_var = (descriptor["env_var"] if descriptor and descriptor["env_var"] else "OPENAI_API_KEY")
        _upsert_dotenv_var(env_path, target_env_var, api_key.strip())

    # Validate credentials exist when provider requires API key or OAuth login
    oauth_by_id = {o["id"]: o for o in get_oauth_providers_status(settings)}
    oauth_id = descriptor.get("oauth_id") if descriptor else None
    oauth_logged_in = bool(oauth_id and oauth_by_id.get(oauth_id, {}).get("status", {}).get("logged_in"))

    if descriptor and descriptor["category"] == "subscription" and not oauth_logged_in:
        dotenv = parse_dotenv_file(env_path)
        env_candidates = [descriptor["env_var"], *descriptor["alt_env_vars"]]
        if not any(dotenv.get(v, "").strip() for v in env_candidates if v):
            raise ValueError(
                f"Primero conecta tu cuenta de {descriptor['label']} desde la sección de Cuentas / Suscripciones."
            )
    elif descriptor and descriptor["requires_api_key"] and not oauth_logged_in:
        dotenv = parse_dotenv_file(env_path)
        env_candidates = [descriptor["env_var"], *descriptor["alt_env_vars"]]
        if not any(dotenv.get(v, "").strip() for v in env_candidates if v):
            raise ValueError(
                f"Falta configurar {descriptor['env_var']} (o iniciar sesión OAuth) para {descriptor['label']}."
            )

    cfg_path = settings.profile_dir / "config.yaml"
    cfg = _read_config_yaml(settings.profile_dir)
    model_cfg = cfg.get("model") if isinstance(cfg.get("model"), dict) else {}

    model_cfg["default"] = clean_model
    model_cfg["provider"] = effective_provider
    if resolved_base_url:
        model_cfg["base_url"] = resolved_base_url
    else:
        model_cfg.pop("base_url", None)

    if effective_provider == "custom":
        ctx = context_length if context_length and context_length >= MIN_HERMES_CONTEXT else 65536
        model_cfg["context_length"] = int(ctx)
    else:
        model_cfg.pop("context_length", None)

    cfg["model"] = model_cfg
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    cfg_path.write_text(
        yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )

    restart_info = (
        restart_gateway_if_running(settings)
        if restart_gateway
        else {"restarted": False, "gateway_running": False}
    )

    return {
        "updated": True,
        "engine": get_engine_state(settings, probe_local=(raw_provider in {"ollama", "custom"})),
        "restart": restart_info,
    }
