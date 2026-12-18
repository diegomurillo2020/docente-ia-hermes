"""Official OAuth / subscription account authentication manager for SAIA-HERMES.

Reuses Hermes Agent v0.19.0's official OAuth PKCE and Device Code flows
(OpenAI ChatGPT Plus/Pro via ``openai-codex``, Anthropic/Claude PKCE,
xAI SuperGrok ``xai-oauth``, MiniMax ``minimax-oauth``, Nous Portal ``nous``,
and external Qwen CLI ``qwen-oauth``), strictly scoped to ``settings.profile_dir``.
"""

from __future__ import annotations

import asyncio
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import logging
import os
from pathlib import Path
import secrets
import threading
import time
from typing import Any, Dict, Iterator, List, Optional
import urllib.parse
import urllib.request
import uuid

import httpx

from web.backend.config import WebSettings, parse_dotenv_file

_log = logging.getLogger(__name__)

_OAUTH_SESSION_TTL_SECONDS = 15 * 60
_ANTHROPIC_OAUTH_AUTHORIZE_URL = "https://claude.ai/oauth/authorize"

_oauth_sessions: Dict[str, Dict[str, Any]] = {}
_oauth_sessions_lock = threading.Lock()


OAUTH_PROVIDERS: List[Dict[str, Any]] = [
    {
        "id": "openai-codex",
        "name": "ChatGPT / OpenAI (Suscripción Plus, Pro o Team)",
        "flow": "device_code",
        "docs_url": "https://platform.openai.com/docs",
        "cli_command": "saia-hermes auth add openai-codex",
        "note": "Inicia sesión en auth.openai.com con tu cuenta de ChatGPT usando un código de dispositivo, sin API key de pago por token.",
    },
    {
        "id": "anthropic",
        "name": "Claude / Anthropic (OAuth PKCE / Claude Code)",
        "flow": "pkce",
        "docs_url": "https://docs.claude.com/en/docs/claude-code",
        "cli_command": "saia-hermes auth add anthropic",
        "note": "Autoriza en claude.ai y pega el código devuelto (code#state). Nota de Anthropic: las suscripciones Pro/Max requieren créditos Extra Usage habilitados para uso externo.",
    },
    {
        "id": "xai-oauth",
        "name": "xAI Grok (SuperGrok / Premium+)",
        "flow": "device_code",
        "docs_url": "https://hermes-agent.nousresearch.com/docs/guides/xai-grok-oauth",
        "cli_command": "saia-hermes auth add xai-oauth",
        "note": "Vincula tu suscripción SuperGrok o Premium+ mediante código de dispositivo.",
    },
    {
        "id": "nous",
        "name": "Nous Portal",
        "flow": "device_code",
        "docs_url": "https://portal.nousresearch.com",
        "cli_command": "saia-hermes auth add nous",
        "note": "Acceso OAuth oficial mediante Nous Portal.",
    },
    {
        "id": "minimax-oauth",
        "name": "MiniMax (OAuth)",
        "flow": "device_code",
        "docs_url": "https://www.minimax.io",
        "cli_command": "saia-hermes auth add minimax-oauth",
        "note": "Flujo OAuth oficial con código de dispositivo.",
    },
    {
        "id": "qwen-oauth",
        "name": "Qwen Portal (vía Qwen CLI)",
        "flow": "external",
        "docs_url": "https://github.com/QwenLM/qwen-code",
        "cli_command": "qwen && saia-hermes auth add qwen-oauth",
        "note": "Reutiliza la sesión iniciada previamente en Qwen CLI local.",
    },
]

_OAUTH_BY_ID = {entry["id"]: entry for entry in OAUTH_PROVIDERS}


@contextmanager
def _profile_home_scope(profile_dir: Path) -> Iterator[None]:
    """Scope Hermes auth/config reads and writes to the isolated SAIA profile dir."""
    from hermes_constants import reset_hermes_home_override, set_hermes_home_override

    token = set_hermes_home_override(profile_dir)
    try:
        yield
    finally:
        reset_hermes_home_override(token)


def _truncate_token(tok: Optional[str]) -> Optional[str]:
    if not tok or not isinstance(tok, str):
        return None
    cleaned = tok.strip()
    if len(cleaned) <= 8:
        return "••••"
    return f"••••{cleaned[-4:]}"


def _gc_oauth_sessions() -> None:
    cutoff = time.time() - _OAUTH_SESSION_TTL_SECONDS
    with _oauth_sessions_lock:
        stale = [sid for sid, s in _oauth_sessions.items() if s["created_at"] < cutoff]
        for sid in stale:
            _oauth_sessions.pop(sid, None)


def _new_session(provider_id: str, flow: str, profile_dir: Path) -> tuple[str, Dict[str, Any]]:
    sid = secrets.token_urlsafe(16)
    sess = {
        "session_id": sid,
        "provider": provider_id,
        "flow": flow,
        "profile_dir": str(profile_dir),
        "created_at": time.time(),
        "status": "pending",
        "error_message": None,
    }
    with _oauth_sessions_lock:
        _oauth_sessions[sid] = sess
    return sid, sess


def _resolve_oauth_status(settings: WebSettings, provider_id: str) -> Dict[str, Any]:
    """Check whether an OAuth provider has valid credentials in the profile."""
    try:
        with _profile_home_scope(settings.profile_dir):
            from hermes_cli import auth as hauth

            if provider_id == "openai-codex":
                raw = hauth.get_codex_auth_status()
                return {
                    "logged_in": bool(raw.get("logged_in")),
                    "source_label": raw.get("auth_mode") or "OpenAI Codex OAuth",
                    "token_preview": _truncate_token(raw.get("api_key")),
                    "disconnectable": bool(raw.get("logged_in")),
                }

            if provider_id == "anthropic":
                dotenv = parse_dotenv_file(settings.profile_dir / ".env")
                if dotenv.get("CLAUDE_CODE_OAUTH_TOKEN", "").strip():
                    return {
                        "logged_in": True,
                        "source_label": "CLAUDE_CODE_OAUTH_TOKEN (.env)",
                        "token_preview": _truncate_token(dotenv["CLAUDE_CODE_OAUTH_TOKEN"]),
                        "disconnectable": False,
                    }
                from agent.anthropic_adapter import _get_hermes_oauth_file

                oauth_file = _get_hermes_oauth_file()
                if oauth_file.exists():
                    try:
                        data = json.loads(oauth_file.read_text(encoding="utf-8"))
                        tok = str(data.get("accessToken") or "").strip()
                        if tok:
                            return {
                                "logged_in": True,
                                "source_label": "Anthropic OAuth PKCE",
                                "token_preview": _truncate_token(tok),
                                "disconnectable": True,
                            }
                    except Exception:
                        pass
                raw = hauth.get_auth_status("anthropic")
                if raw.get("logged_in") and str(raw.get("source") or "") != "env_var":
                    return {
                        "logged_in": True,
                        "source_label": str(raw.get("source") or "Anthropic OAuth"),
                        "token_preview": _truncate_token(raw.get("access_token") or raw.get("api_key")),
                        "disconnectable": True,
                    }
                return {"logged_in": False, "source_label": "", "token_preview": None, "disconnectable": False}

            if provider_id == "xai-oauth":
                raw = hauth.get_xai_oauth_auth_status()
                return {
                    "logged_in": bool(raw.get("logged_in")),
                    "source_label": raw.get("source") or "xAI Grok OAuth",
                    "token_preview": _truncate_token(raw.get("api_key")),
                    "disconnectable": bool(raw.get("logged_in")),
                }

            if provider_id == "nous":
                raw = hauth.get_nous_auth_status()
                return {
                    "logged_in": bool(raw.get("logged_in")),
                    "source_label": raw.get("portal_base_url") or "Nous Portal",
                    "token_preview": _truncate_token(raw.get("access_token")),
                    "disconnectable": bool(raw.get("logged_in")),
                }

            if provider_id == "minimax-oauth":
                raw = hauth.get_minimax_oauth_auth_status()
                return {
                    "logged_in": bool(raw.get("logged_in")),
                    "source_label": f"MiniMax ({raw.get('region', 'global')})",
                    "token_preview": None,
                    "disconnectable": bool(raw.get("logged_in")),
                }

            if provider_id == "qwen-oauth":
                raw = hauth.get_qwen_auth_status()
                return {
                    "logged_in": bool(raw.get("logged_in")),
                    "source_label": raw.get("auth_store_path") or "Qwen CLI",
                    "token_preview": _truncate_token(raw.get("access_token")),
                    "disconnectable": False,
                }
    except Exception as exc:
        return {
            "logged_in": False,
            "source_label": "",
            "token_preview": None,
            "disconnectable": False,
            "error": str(exc),
        }

    return {"logged_in": False, "source_label": "", "token_preview": None, "disconnectable": False}


def get_oauth_providers_status(settings: WebSettings) -> List[Dict[str, Any]]:
    """Return all OAuth subscription providers with current login status."""
    out: List[Dict[str, Any]] = []
    for meta in OAUTH_PROVIDERS:
        st = _resolve_oauth_status(settings, meta["id"])
        out.append({**meta, "status": st})
    return out


def _codex_login_worker(session_id: str) -> None:
    try:
        from hermes_cli.auth import (
            CODEX_OAUTH_CLIENT_ID,
            CODEX_OAUTH_TOKEN_URL,
            _save_codex_tokens,
        )

        issuer = "https://auth.openai.com"
        with httpx.Client(timeout=httpx.Timeout(15.0)) as client:
            resp = client.post(
                f"{issuer}/api/accounts/deviceauth/usercode",
                json={"client_id": CODEX_OAUTH_CLIENT_ID},
                headers={"Content-Type": "application/json"},
            )
        if resp.status_code != 200:
            raise RuntimeError(f"OpenAI rechazó el inicio por código de dispositivo (HTTP {resp.status_code}).")
        data = resp.json()
        user_code = str(data.get("user_code") or "")
        device_auth_id = str(data.get("device_auth_id") or "")
        poll_interval = max(3, int(data.get("interval") or 5))
        if not user_code or not device_auth_id:
            raise RuntimeError("Respuesta incompleta de OpenAI deviceauth.")

        with _oauth_sessions_lock:
            sess = _oauth_sessions.get(session_id)
            if not sess:
                return
            sess["user_code"] = user_code
            sess["verification_url"] = f"{issuer}/codex/device"
            sess["interval"] = poll_interval
            sess["expires_in"] = 900
            sess["expires_at"] = time.time() + 900
            profile_dir = Path(sess["profile_dir"])

        deadline = time.monotonic() + 900
        code_resp = None
        with httpx.Client(timeout=httpx.Timeout(15.0)) as client:
            while time.monotonic() < deadline:
                time.sleep(poll_interval)
                with _oauth_sessions_lock:
                    if session_id not in _oauth_sessions:
                        return
                poll = client.post(
                    f"{issuer}/api/accounts/deviceauth/token",
                    json={"device_auth_id": device_auth_id, "user_code": user_code},
                    headers={"Content-Type": "application/json"},
                )
                if poll.status_code == 200:
                    code_resp = poll.json()
                    break
                if poll.status_code in {403, 404}:
                    continue
                raise RuntimeError(f"Error consultando autorización de OpenAI (HTTP {poll.status_code}).")

        if not code_resp:
            with _oauth_sessions_lock:
                sess["status"] = "expired"
                sess["error_message"] = "El código de dispositivo expiró antes de aprobarse."
            return

        with httpx.Client(timeout=httpx.Timeout(15.0)) as client:
            tok_resp = client.post(
                CODEX_OAUTH_TOKEN_URL,
                data={
                    "grant_type": "authorization_code",
                    "code": code_resp.get("authorization_code", ""),
                    "redirect_uri": f"{issuer}/deviceauth/callback",
                    "client_id": CODEX_OAUTH_CLIENT_ID,
                    "code_verifier": code_resp.get("code_verifier", ""),
                },
                headers={"Content-Type": "application/x-www-form-urlencoded"},
            )
        if tok_resp.status_code != 200:
            raise RuntimeError(f"Error intercambiando token Codex (HTTP {tok_resp.status_code}).")
        tokens = tok_resp.json()
        access_token = tokens.get("access_token", "")
        if not access_token:
            raise RuntimeError("OpenAI no devolvió access_token.")

        with _profile_home_scope(profile_dir):
            _save_codex_tokens(
                {"access_token": access_token, "refresh_token": tokens.get("refresh_token", "")}
            )
        with _oauth_sessions_lock:
            sess["status"] = "approved"
    except Exception as exc:
        _log.warning("openai-codex OAuth failed: %s", exc)
        with _oauth_sessions_lock:
            s = _oauth_sessions.get(session_id)
            if s:
                s["status"] = "error"
                s["error_message"] = str(exc)


def _nous_poller(session_id: str) -> None:
    try:
        from hermes_cli.auth import _poll_for_token, persist_nous_credentials, refresh_nous_oauth_from_state

        with _oauth_sessions_lock:
            sess = _oauth_sessions.get(session_id)
        if not sess:
            return
        profile_dir = Path(sess["profile_dir"])
        with httpx.Client(timeout=httpx.Timeout(15.0), headers={"Accept": "application/json"}) as client:
            token_data = _poll_for_token(
                client=client,
                portal_base_url=sess["portal_base_url"],
                client_id=sess["client_id"],
                device_code=sess["device_code"],
                interval=int(sess["interval"]),
                expires_in=max(30, int(sess["expires_at"] - time.time())),
            )
        now = datetime.now(timezone.utc)
        ttl = int(token_data.get("expires_in") or 0)
        state = {
            "portal_base_url": sess["portal_base_url"],
            "client_id": sess["client_id"],
            "scope": sess["scope"],
            "access_token": token_data["access_token"],
            "refresh_token": token_data.get("refresh_token"),
            "token_type": token_data.get("token_type", "Bearer"),
            "obtained_at": now.isoformat(),
            "expires_at": (
                datetime.fromtimestamp(now.timestamp() + ttl, tz=timezone.utc).isoformat()
                if ttl
                else None
            ),
            "expires_in": ttl,
        }
        with _profile_home_scope(profile_dir):
            full_state = refresh_nous_oauth_from_state(state, timeout_seconds=15.0, force_refresh=False)
            persist_nous_credentials(full_state)
        with _oauth_sessions_lock:
            sess["status"] = "approved"
    except Exception as exc:
        with _oauth_sessions_lock:
            s = _oauth_sessions.get(session_id)
            if s:
                s["status"] = "error"
                s["error_message"] = str(exc)


def _minimax_poller(session_id: str) -> None:
    try:
        from hermes_cli.auth import (
            MINIMAX_OAUTH_GLOBAL_INFERENCE,
            MINIMAX_OAUTH_SCOPE,
            _minimax_poll_token,
            _minimax_resolve_token_expiry_unix,
            _minimax_save_auth_state,
        )

        with _oauth_sessions_lock:
            sess = _oauth_sessions.get(session_id)
        if not sess:
            return
        profile_dir = Path(sess["profile_dir"])
        with httpx.Client(
            timeout=httpx.Timeout(15.0),
            headers={"Accept": "application/json"},
            follow_redirects=True,
        ) as client:
            token_data = _minimax_poll_token(
                client=client,
                portal_base_url=sess["portal_base_url"],
                client_id=sess["client_id"],
                user_code=sess["user_code"],
                code_verifier=sess["code_verifier"],
                expired_in=sess["expired_in_raw"],
                interval_ms=sess.get("interval_ms"),
            )
        now = datetime.now(timezone.utc)
        exp_ts = _minimax_resolve_token_expiry_unix(int(token_data["expired_in"]), now=now)
        auth_state = {
            "provider": "minimax-oauth",
            "region": "global",
            "portal_base_url": sess["portal_base_url"],
            "inference_base_url": MINIMAX_OAUTH_GLOBAL_INFERENCE,
            "client_id": sess["client_id"],
            "scope": MINIMAX_OAUTH_SCOPE,
            "token_type": token_data.get("token_type", "Bearer"),
            "access_token": token_data["access_token"],
            "refresh_token": token_data["refresh_token"],
            "resource_url": token_data.get("resource_url"),
            "obtained_at": now.isoformat(),
            "expires_at": datetime.fromtimestamp(exp_ts, tz=timezone.utc).isoformat(),
            "expires_in": max(0, int(exp_ts - now.timestamp())),
        }
        with _profile_home_scope(profile_dir):
            _minimax_save_auth_state(auth_state)
        with _oauth_sessions_lock:
            sess["status"] = "approved"
    except Exception as exc:
        with _oauth_sessions_lock:
            s = _oauth_sessions.get(session_id)
            if s:
                s["status"] = "error"
                s["error_message"] = str(exc)


def _xai_poller(session_id: str) -> None:
    try:
        from hermes_cli.auth import (
            _save_xai_oauth_tokens,
            _xai_oauth_discovery,
            _xai_oauth_poll_device_token,
            unsuppress_credential_source,
        )

        with _oauth_sessions_lock:
            sess = _oauth_sessions.get(session_id)
        if not sess:
            return
        profile_dir = Path(sess["profile_dir"])
        discovery = _xai_oauth_discovery(20.0)
        with httpx.Client(timeout=httpx.Timeout(20.0), headers={"Accept": "application/json"}) as client:
            token_data = _xai_oauth_poll_device_token(
                client,
                token_endpoint=discovery["token_endpoint"],
                device_code=sess["device_code"],
                expires_in=max(60, int(sess["expires_at"] - time.time())),
                poll_interval=int(sess["interval"]),
            )
        tokens = {
            "access_token": str(token_data.get("access_token") or "").strip(),
            "refresh_token": str(token_data.get("refresh_token") or "").strip(),
            "id_token": str(token_data.get("id_token") or "").strip(),
            "expires_in": token_data.get("expires_in"),
            "token_type": str(token_data.get("token_type") or "Bearer").strip() or "Bearer",
        }
        with _profile_home_scope(profile_dir):
            _save_xai_oauth_tokens(
                tokens,
                discovery=discovery,
                last_refresh=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
                auth_mode="oauth_device_code",
            )
            unsuppress_credential_source("xai-oauth", "device_code")
        with _oauth_sessions_lock:
            sess["status"] = "approved"
    except Exception as exc:
        with _oauth_sessions_lock:
            s = _oauth_sessions.get(session_id)
            if s:
                s["status"] = "error"
                s["error_message"] = str(exc)


async def start_oauth_flow(settings: WebSettings, provider_id: str) -> Dict[str, Any]:
    """Initiate an official PKCE or Device-Code OAuth flow for the SAIA profile."""
    _gc_oauth_sessions()
    meta = _OAUTH_BY_ID.get(provider_id)
    if not meta:
        raise ValueError(f"Proveedor OAuth desconocido: {provider_id}")
    if meta["flow"] == "external":
        raise ValueError(f"{meta['name']} requiere ejecutar `{meta['cli_command']}` en terminal.")

    if provider_id == "anthropic":
        from agent.anthropic_adapter import (
            _OAUTH_CLIENT_ID,
            _OAUTH_REDIRECT_URI,
            _OAUTH_SCOPES,
            _generate_pkce,
        )

        verifier, challenge = _generate_pkce()
        sid, sess = _new_session("anthropic", "pkce", settings.profile_dir)
        sess["verifier"] = verifier
        sess["state"] = verifier
        params = {
            "code": "true",
            "client_id": _OAUTH_CLIENT_ID,
            "response_type": "code",
            "redirect_uri": _OAUTH_REDIRECT_URI,
            "scope": _OAUTH_SCOPES,
            "code_challenge": challenge,
            "code_challenge_method": "S256",
            "state": verifier,
        }
        return {
            "session_id": sid,
            "provider": provider_id,
            "flow": "pkce",
            "auth_url": f"{_ANTHROPIC_OAUTH_AUTHORIZE_URL}?{urllib.parse.urlencode(params)}",
            "expires_in": _OAUTH_SESSION_TTL_SECONDS,
        }

    if provider_id == "openai-codex":
        sid, _ = _new_session("openai-codex", "device_code", settings.profile_dir)
        threading.Thread(target=_codex_login_worker, args=(sid,), daemon=True).start()
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            with _oauth_sessions_lock:
                s = _oauth_sessions.get(sid, {})
            if s.get("user_code") or s.get("status") != "pending":
                break
            await asyncio.sleep(0.1)
        with _oauth_sessions_lock:
            s = dict(_oauth_sessions.get(sid, {}))
        if s.get("status") == "error":
            raise RuntimeError(s.get("error_message") or "Error iniciando OpenAI Codex OAuth.")
        if not s.get("user_code"):
            raise RuntimeError("Tiempo agotado esperando código de dispositivo de OpenAI.")
        return {
            "session_id": sid,
            "provider": provider_id,
            "flow": "device_code",
            "user_code": s["user_code"],
            "verification_url": s["verification_url"],
            "expires_in": int(s.get("expires_in") or 900),
            "poll_interval": int(s.get("interval") or 5),
        }

    if provider_id == "nous":
        from hermes_cli.auth import PROVIDER_REGISTRY, _request_device_code

        pconfig = PROVIDER_REGISTRY["nous"]
        portal_url = (
            os.getenv("HERMES_PORTAL_BASE_URL")
            or os.getenv("NOUS_PORTAL_BASE_URL")
            or pconfig.portal_base_url
        ).rstrip("/")

        def _req():
            with httpx.Client(timeout=httpx.Timeout(15.0), headers={"Accept": "application/json"}) as c:
                return _request_device_code(
                    client=c,
                    portal_base_url=portal_url,
                    client_id=pconfig.client_id,
                    scope=pconfig.scope,
                )

        device_data = await asyncio.get_running_loop().run_in_executor(None, _req)
        sid, sess = _new_session("nous", "device_code", settings.profile_dir)
        sess["device_code"] = str(device_data["device_code"])
        sess["interval"] = int(device_data["interval"])
        sess["expires_at"] = time.time() + int(device_data["expires_in"])
        sess["portal_base_url"] = portal_url
        sess["client_id"] = pconfig.client_id
        sess["scope"] = pconfig.scope
        threading.Thread(target=_nous_poller, args=(sid,), daemon=True).start()
        return {
            "session_id": sid,
            "provider": provider_id,
            "flow": "device_code",
            "user_code": str(device_data["user_code"]),
            "verification_url": str(device_data["verification_uri_complete"]),
            "expires_in": int(device_data["expires_in"]),
            "poll_interval": int(device_data["interval"]),
        }

    if provider_id == "minimax-oauth":
        from hermes_cli.auth import (
            MINIMAX_OAUTH_CLIENT_ID,
            MINIMAX_OAUTH_GLOBAL_BASE,
            _minimax_pkce_pair,
            _minimax_request_user_code,
        )

        verifier, challenge, state = _minimax_pkce_pair()
        portal_url = (os.getenv("MINIMAX_PORTAL_BASE_URL") or MINIMAX_OAUTH_GLOBAL_BASE).rstrip("/")

        def _req():
            with httpx.Client(
                timeout=httpx.Timeout(15.0),
                headers={"Accept": "application/json"},
                follow_redirects=True,
            ) as c:
                return _minimax_request_user_code(
                    client=c,
                    portal_base_url=portal_url,
                    client_id=MINIMAX_OAUTH_CLIENT_ID,
                    code_challenge=challenge,
                    state=state,
                )

        device_data = await asyncio.get_running_loop().run_in_executor(None, _req)
        sid, sess = _new_session("minimax-oauth", "device_code", settings.profile_dir)
        interval_raw = device_data.get("interval")
        sess["interval_ms"] = int(interval_raw) if interval_raw is not None else None
        sess["user_code"] = str(device_data["user_code"])
        sess["code_verifier"] = verifier
        sess["state"] = state
        sess["portal_base_url"] = portal_url
        sess["client_id"] = MINIMAX_OAUTH_CLIENT_ID
        expired_raw = int(device_data["expired_in"])
        sess["expired_in_raw"] = expired_raw
        exp_ts = (expired_raw / 1000.0) if expired_raw > 1_000_000_000_000 else (time.time() + expired_raw)
        sess["expires_at"] = exp_ts
        threading.Thread(target=_minimax_poller, args=(sid,), daemon=True).start()
        return {
            "session_id": sid,
            "provider": provider_id,
            "flow": "device_code",
            "user_code": str(device_data["user_code"]),
            "verification_url": str(device_data["verification_uri"]),
            "expires_in": max(0, int(exp_ts - time.time())),
            "poll_interval": max(2, (sess["interval_ms"] or 2000) // 1000),
        }

    if provider_id == "xai-oauth":
        from hermes_cli.auth import _xai_oauth_request_device_code

        def _req():
            with httpx.Client(timeout=httpx.Timeout(20.0), headers={"Accept": "application/json"}) as c:
                return _xai_oauth_request_device_code(c)

        device_data = await asyncio.get_running_loop().run_in_executor(None, _req)
        sid, sess = _new_session("xai-oauth", "device_code", settings.profile_dir)
        sess["device_code"] = str(device_data["device_code"])
        sess["interval"] = int(device_data["interval"])
        sess["expires_at"] = time.time() + int(device_data["expires_in"])
        threading.Thread(target=_xai_poller, args=(sid,), daemon=True).start()
        return {
            "session_id": sid,
            "provider": provider_id,
            "flow": "device_code",
            "user_code": str(device_data["user_code"]),
            "verification_url": str(
                device_data.get("verification_uri_complete") or device_data["verification_uri"]
            ),
            "expires_in": int(device_data["expires_in"]),
            "poll_interval": int(device_data["interval"]),
        }

    raise ValueError(f"Flujo OAuth no soportado para {provider_id}")


def submit_anthropic_pkce(settings: WebSettings, session_id: str, code_input: str) -> Dict[str, Any]:
    """Exchange Anthropic PKCE callback code#state for OAuth tokens."""
    from agent.anthropic_adapter import (
        _OAUTH_CLIENT_ID,
        _OAUTH_REDIRECT_URI,
        _OAUTH_TOKEN_URLS,
        _get_hermes_oauth_file,
    )
    from utils import atomic_json_write

    with _oauth_sessions_lock:
        sess = _oauth_sessions.get(session_id)
    if not sess or sess["provider"] != "anthropic" or sess["flow"] != "pkce":
        raise ValueError("Sesión PKCE expirada o inexistente.")
    if sess["status"] != "pending":
        return {"ok": False, "status": sess["status"], "message": sess.get("error_message")}

    parts = code_input.strip().split("#", 1)
    code = parts[0].strip()
    if not code:
        return {"ok": False, "status": "error", "message": "Debes pegar el código de autorización."}
    state_cb = parts[1].strip() if len(parts) > 1 else ""

    payload_bytes = json.dumps(
        {
            "grant_type": "authorization_code",
            "client_id": _OAUTH_CLIENT_ID,
            "code": code,
            "state": state_cb or sess["state"],
            "redirect_uri": _OAUTH_REDIRECT_URI,
            "code_verifier": sess["verifier"],
        }
    ).encode("utf-8")

    result = None
    last_exc = None
    for endpoint in _OAUTH_TOKEN_URLS:
        req = urllib.request.Request(
            endpoint,
            data=payload_bytes,
            headers={"Content-Type": "application/json", "User-Agent": "saia-hermes-web/1.0"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                result = json.loads(resp.read().decode("utf-8"))
            break
        except Exception as exc:
            last_exc = exc

    if result is None:
        with _oauth_sessions_lock:
            sess["status"] = "error"
            sess["error_message"] = f"Error al intercambiar código: {last_exc}"
        return {"ok": False, "status": "error", "message": sess["error_message"]}

    access_token = str(result.get("access_token") or "")
    refresh_token = str(result.get("refresh_token") or "")
    expires_in = int(result.get("expires_in") or 3600)
    if not access_token:
        with _oauth_sessions_lock:
            sess["status"] = "error"
            sess["error_message"] = "Anthropic no devolvió access_token."
        return {"ok": False, "status": "error", "message": sess["error_message"]}

    expires_at_ms = int(time.time() * 1000) + (expires_in * 1000)
    with _profile_home_scope(settings.profile_dir):
        oauth_file = _get_hermes_oauth_file()
        atomic_json_write(
            oauth_file,
            {"accessToken": access_token, "refreshToken": refresh_token, "expiresAt": expires_at_ms},
            indent=2,
            mode=0o600,
        )
        try:
            from agent.credential_pool import AUTH_TYPE_OAUTH, PooledCredential, SOURCE_MANUAL, load_pool

            pool = load_pool("anthropic")
            for existing in [
                e for e in pool.entries()
                if getattr(e, "source", "").startswith(f"{SOURCE_MANUAL}:dashboard_pkce")
            ]:
                pool.remove_entry(getattr(existing, "id", ""))
            pool.add_entry(
                PooledCredential(
                    provider="anthropic",
                    id=uuid.uuid4().hex[:6],
                    label="SAIA OAuth PKCE",
                    auth_type=AUTH_TYPE_OAUTH,
                    priority=0,
                    source=f"{SOURCE_MANUAL}:dashboard_pkce",
                    access_token=access_token,
                    refresh_token=refresh_token,
                    expires_at_ms=expires_at_ms,
                )
            )
        except Exception:
            pass

    with _oauth_sessions_lock:
        sess["status"] = "approved"
    return {"ok": True, "status": "approved"}


def poll_oauth_session(provider_id: str, session_id: str) -> Dict[str, Any]:
    with _oauth_sessions_lock:
        sess = _oauth_sessions.get(session_id)
    if not sess:
        raise ValueError("Sesión OAuth expirada o inexistente.")
    if sess["provider"] != provider_id:
        raise ValueError("El proveedor no coincide con la sesión.")
    return {
        "session_id": session_id,
        "status": sess["status"],
        "error_message": sess.get("error_message"),
        "expires_at": sess.get("expires_at"),
    }


def disconnect_oauth_provider(settings: WebSettings, provider_id: str) -> Dict[str, Any]:
    """Clear stored OAuth credentials for provider_id inside the isolated SAIA profile."""
    if provider_id not in _OAUTH_BY_ID:
        raise ValueError(f"Proveedor OAuth desconocido: {provider_id}")
    cleared = False
    with _profile_home_scope(settings.profile_dir):
        if provider_id == "anthropic":
            try:
                from agent.anthropic_adapter import _get_hermes_oauth_file

                oauth_file = _get_hermes_oauth_file()
                if oauth_file.exists():
                    oauth_file.unlink()
                    cleared = True
            except Exception:
                pass
        try:
            from hermes_cli.auth import clear_provider_auth, invalidate_nous_auth_status_cache

            cleared = clear_provider_auth(provider_id) or cleared
            if provider_id == "nous":
                invalidate_nous_auth_status_cache()
        except Exception:
            pass
    return {"ok": bool(cleared), "provider": provider_id}
