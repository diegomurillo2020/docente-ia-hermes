"""FastAPI BFF backend for the SAIA-HERMES student web interface."""

from __future__ import annotations

import os
import re
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator, Dict, Optional

import httpx
from fastapi import FastAPI, HTTPException, Query, Request, Response
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from web.backend.config import WebSettings, load_settings
from web.backend.engine_manager import get_engine_state, switch_engine
from web.backend.memory_vault import (
    add_memory_entry,
    build_obsidian_graph,
    delete_memory_entry,
    get_hermes_memories,
    get_vault_documents,
    save_vault_document,
)
from web.backend.oauth_manager import (
    disconnect_oauth_provider,
    get_oauth_providers_status,
    poll_oauth_session,
    start_oauth_flow,
    submit_anthropic_pkce,
)
from web.backend.saia_parser import parse_skills, parse_student_state, parse_teaching_modes

_SAFE_ID_RE = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")

_PLACEHOLDER_HTML = """<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>SAIA-HERMES Web</title>
    <style>
      body { font-family: system-ui, sans-serif; background: #0f172a; color: #e2e8f0; display: grid; place-items: center; min-height: 100vh; margin: 0; }
      .card { max-width: 520px; padding: 2rem; border-radius: 16px; background: #1e293b; border: 1px solid #334155; }
      code { background: #0f172a; padding: 0.15rem 0.4rem; border-radius: 6px; }
    </style>
  </head>
  <body>
    <div class="card">
      <h1>SAIA-HERMES Web Backend activo</h1>
      <p>El servidor puente está listo, pero aún falta compilar el frontend en <code>web/frontend/dist</code>.</p>
      <p>Estado API: <a href="/api/saia/status" style="color:#38bdf8">/api/saia/status</a></p>
    </div>
  </body>
</html>
"""


class CreateSessionPayload(BaseModel):
    title: Optional[str] = None
    id: Optional[str] = None


class UpdateSessionPayload(BaseModel):
    title: Optional[str] = None
    end_reason: Optional[str] = None


class ChatMessagePayload(BaseModel):
    message: str = Field(min_length=1)
    mode: Optional[str] = None
    skill: Optional[str] = None
    instructions: Optional[str] = None


class ApprovalPayload(BaseModel):
    choice: str
    all: bool = False


class EngineSwitchPayload(BaseModel):
    provider: str = Field(min_length=1)
    model: str = Field(min_length=1)
    base_url: Optional[str] = None
    context_length: Optional[int] = None
    api_key: Optional[str] = None
    restart_gateway: bool = True


class VaultSavePayload(BaseModel):
    content: str


class MemoryEntryPayload(BaseModel):
    source: str
    text: str = Field(min_length=1)


class OAuthSubmitPayload(BaseModel):
    session_id: str = Field(min_length=1)
    code: str = Field(min_length=1)


def _validate_identifier(value: str, label: str = "id") -> str:
    if ".." in value or not _SAFE_ID_RE.fullmatch(value):
        raise HTTPException(status_code=400, detail=f"Invalid {label}")
    return value


def build_ephemeral_context(
    mode: Optional[str],
    skill: Optional[str],
    extra_instructions: Optional[str],
    modes_catalog: list[dict[str, str]],
) -> Optional[str]:
    """Build lightweight pedagogical context hint from UI selectors."""
    parts: list[str] = []
    if mode and mode.strip().upper() != "AUTO":
        mode_code = mode.strip().upper()
        matched = next((m for m in modes_catalog if m["code"].upper() == mode_code), None)
        if matched:
            parts.append(
                f"Modalidad seleccionada explícitamente en la interfaz: {matched['code']} — {matched['name']} ({matched['purpose']})."
            )
    if skill and skill.strip():
        clean_skill = re.sub(r"[^a-zA-Z0-9_-]", "", skill.strip())
        if clean_skill:
            parts.append(
                f"Disciplina prioritaria elegida por el estudiante: `{clean_skill}`. Carga `skill_view(\"{clean_skill}\")` si aún no está cargada en la sesión."
            )
    if extra_instructions and extra_instructions.strip():
        parts.append(extra_instructions.strip())

    if not parts:
        return None
    return "[Contexto UI SAIA-HERMES] " + " ".join(parts)


def create_app(
    settings: Optional[WebSettings] = None,
    transport: Optional[httpx.AsyncBaseTransport] = None,
) -> FastAPI:
    """Construct the FastAPI BFF application."""
    resolved = settings or load_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        client_kwargs: Dict[str, Any] = {
            "base_url": resolved.api_base_url,
            "timeout": httpx.Timeout(connect=5.0, read=None, write=30.0, pool=10.0),
        }
        if transport is not None:
            client_kwargs["transport"] = transport
        async with httpx.AsyncClient(**client_kwargs) as client:
            app.state.http = client
            yield

    app = FastAPI(
        title="SAIA-HERMES Web BFF",
        version="1.0.0",
        lifespan=lifespan,
    )
    app.state.settings = resolved

    def _upstream_headers(include_json: bool = True) -> Dict[str, str]:
        headers: Dict[str, str] = {}
        if resolved.api_key:
            headers["Authorization"] = f"Bearer {resolved.api_key}"
        if resolved.session_key:
            headers["X-Hermes-Session-Key"] = resolved.session_key
        if include_json:
            headers["Content-Type"] = "application/json"
        return headers

    async def _proxy_json(
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Dict[str, Any]] = None,
    ) -> JSONResponse:
        client: httpx.AsyncClient = app.state.http
        try:
            resp = await client.request(
                method,
                path,
                params=params,
                json=json_body,
                headers=_upstream_headers(include_json=json_body is not None),
                timeout=30.0,
            )
        except httpx.RequestError:
            return JSONResponse(
                {
                    "error": {
                        "message": "El servidor de Hermes (gateway) no está en ejecución.",
                        "code": "gateway_unavailable",
                    }
                },
                status_code=503,
            )
        try:
            payload = resp.json()
        except Exception:
            payload = {"error": {"message": resp.text or "Upstream error", "code": "upstream_error"}}
        return JSONResponse(payload, status_code=resp.status_code)

    # ------------------------------------------------------------------
    # SAIA-HERMES academic metadata & local status endpoints
    # ------------------------------------------------------------------

    @app.get("/api/saia/status")
    async def get_saia_status() -> Dict[str, Any]:
        client: httpx.AsyncClient = app.state.http
        gateway_reachable = False
        gateway_health: Optional[Dict[str, Any]] = None
        available_models: list[str] = []

        try:
            health_resp = await client.get("/health", timeout=2.5)
            if health_resp.status_code == 200:
                gateway_reachable = True
                gateway_health = health_resp.json()
                models_resp = await client.get(
                    "/v1/models",
                    headers=_upstream_headers(include_json=False),
                    timeout=2.5,
                )
                if models_resp.status_code == 200:
                    data = models_resp.json().get("data", [])
                    available_models = [str(m.get("id")) for m in data if m.get("id")]
        except httpx.RequestError:
            gateway_reachable = False

        engine_info = get_engine_state(resolved, probe_local=False)["active"]

        return {
            "status": "ok",
            "profile": resolved.profile_name,
            "model": engine_info["model"] or resolved.model_name,
            "provider": engine_info["display_provider"] or resolved.provider_name,
            "raw_provider": engine_info["provider"],
            "api_configured": bool(resolved.api_key),
            "gateway_reachable": gateway_reachable,
            "gateway_health": gateway_health,
            "available_models": available_models,
            "frontend_built": (resolved.frontend_dist_dir / "index.html").exists(),
        }

    @app.get("/api/saia/skills")
    async def get_saia_skills() -> Dict[str, Any]:
        return parse_skills(resolved.skills_dir)

    @app.get("/api/saia/modes")
    async def get_saia_modes() -> Dict[str, Any]:
        return {"modes": parse_teaching_modes(resolved.core_dir)}

    @app.get("/api/saia/student-state")
    async def get_saia_student_state() -> Dict[str, Any]:
        data = parse_student_state(resolved.student_state_dir)
        data["memories"] = get_hermes_memories(resolved)
        return data

    @app.get("/api/saia/engine")
    async def get_saia_engine(probe: bool = Query(default=True)) -> Dict[str, Any]:
        return get_engine_state(resolved, probe_local=probe)

    @app.post("/api/saia/engine")
    async def post_saia_engine(payload: EngineSwitchPayload) -> JSONResponse:
        try:
            result = switch_engine(
                resolved,
                provider=payload.provider,
                model=payload.model,
                base_url=payload.base_url,
                context_length=payload.context_length,
                api_key=payload.api_key,
                restart_gateway=payload.restart_gateway,
            )
            return JSONResponse(result, status_code=200)
        except ValueError as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "invalid_engine"}}, status_code=400)

    @app.get("/api/saia/oauth")
    async def get_saia_oauth() -> Dict[str, Any]:
        return {"providers": get_oauth_providers_status(resolved)}

    @app.post("/api/saia/oauth/{provider_id}/start")
    async def post_saia_oauth_start(provider_id: str) -> JSONResponse:
        clean_pid = _validate_identifier(provider_id, "provider_id")
        try:
            res = await start_oauth_flow(resolved, clean_pid)
            return JSONResponse(res, status_code=200)
        except ValueError as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "oauth_invalid"}}, status_code=400)
        except Exception as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "oauth_start_failed"}}, status_code=500)

    @app.post("/api/saia/oauth/{provider_id}/submit")
    async def post_saia_oauth_submit(provider_id: str, payload: OAuthSubmitPayload) -> JSONResponse:
        clean_pid = _validate_identifier(provider_id, "provider_id")
        if clean_pid != "anthropic":
            return JSONResponse(
                {"error": {"message": "Este proveedor no usa envío manual de código PKCE.", "code": "oauth_invalid"}},
                status_code=400,
            )
        try:
            res = submit_anthropic_pkce(resolved, payload.session_id, payload.code)
            return JSONResponse(res, status_code=200)
        except ValueError as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "oauth_invalid"}}, status_code=400)

    @app.get("/api/saia/oauth/{provider_id}/poll/{session_id}")
    async def get_saia_oauth_poll(provider_id: str, session_id: str) -> JSONResponse:
        clean_pid = _validate_identifier(provider_id, "provider_id")
        clean_sid = _validate_identifier(session_id, "session_id")
        try:
            res = poll_oauth_session(clean_pid, clean_sid)
            return JSONResponse(res, status_code=200)
        except ValueError as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "oauth_not_found"}}, status_code=404)

    @app.delete("/api/saia/oauth/{provider_id}")
    async def delete_saia_oauth(provider_id: str) -> JSONResponse:
        clean_pid = _validate_identifier(provider_id, "provider_id")
        try:
            res = disconnect_oauth_provider(resolved, clean_pid)
            return JSONResponse(res, status_code=200)
        except ValueError as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "oauth_invalid"}}, status_code=400)

    @app.get("/api/saia/vault")
    async def get_saia_vault() -> Dict[str, Any]:
        return get_vault_documents(resolved)

    @app.put("/api/saia/vault/{doc_id}")
    async def put_saia_vault_doc(doc_id: str, payload: VaultSavePayload) -> JSONResponse:
        clean_id = _validate_identifier(doc_id, "doc_id")
        try:
            res = save_vault_document(resolved, clean_id, payload.content)
            return JSONResponse(res, status_code=200)
        except ValueError as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "vault_error"}}, status_code=400)

    @app.post("/api/saia/memory-entry")
    async def post_saia_memory_entry(payload: MemoryEntryPayload) -> JSONResponse:
        try:
            res = add_memory_entry(resolved, payload.source, payload.text)
            return JSONResponse(res, status_code=200)
        except ValueError as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "memory_error"}}, status_code=400)

    @app.delete("/api/saia/memory-entry/{source}/{index}")
    async def delete_saia_memory_entry(source: str, index: int) -> JSONResponse:
        clean_source = _validate_identifier(source, "source")
        try:
            res = delete_memory_entry(resolved, clean_source, index)
            return JSONResponse(res, status_code=200)
        except (ValueError, IndexError) as exc:
            return JSONResponse({"error": {"message": str(exc), "code": "memory_error"}}, status_code=400)

    @app.get("/api/saia/graph")
    async def get_saia_graph() -> Dict[str, Any]:
        return build_obsidian_graph(resolved)

    # ------------------------------------------------------------------
    # Authenticated proxy to Hermes api_server (/api/sessions, /v1/runs)
    # ------------------------------------------------------------------

    @app.get("/api/sessions")
    async def list_sessions(
        limit: int = Query(default=50, ge=1, le=200),
        offset: int = Query(default=0, ge=0),
        source: Optional[str] = Query(default=None),
    ) -> JSONResponse:
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        if source:
            params["source"] = source
        return await _proxy_json("GET", "/api/sessions", params=params)

    @app.post("/api/sessions")
    async def create_session(payload: CreateSessionPayload) -> JSONResponse:
        body: Dict[str, Any] = {}
        if payload.title is not None:
            body["title"] = payload.title
        if payload.id is not None:
            body["id"] = _validate_identifier(payload.id, "session_id")
        return await _proxy_json("POST", "/api/sessions", json_body=body)

    @app.get("/api/sessions/{session_id}")
    async def get_session(session_id: str) -> JSONResponse:
        sid = _validate_identifier(session_id, "session_id")
        return await _proxy_json("GET", f"/api/sessions/{sid}")

    @app.patch("/api/sessions/{session_id}")
    async def patch_session(session_id: str, payload: UpdateSessionPayload) -> JSONResponse:
        sid = _validate_identifier(session_id, "session_id")
        body = payload.model_dump(exclude_none=True)
        return await _proxy_json("PATCH", f"/api/sessions/{sid}", json_body=body)

    @app.delete("/api/sessions/{session_id}")
    async def delete_session(session_id: str) -> JSONResponse:
        sid = _validate_identifier(session_id, "session_id")
        return await _proxy_json("DELETE", f"/api/sessions/{sid}")

    @app.get("/api/sessions/{session_id}/messages")
    async def get_session_messages(session_id: str) -> JSONResponse:
        sid = _validate_identifier(session_id, "session_id")
        return await _proxy_json("GET", f"/api/sessions/{sid}/messages")

    @app.post("/api/sessions/{session_id}/chat/stream")
    async def stream_session_chat(
        session_id: str,
        payload: ChatMessagePayload,
        request: Request,
    ) -> Response:
        sid = _validate_identifier(session_id, "session_id")
        modes_catalog = parse_teaching_modes(resolved.core_dir)
        ephemeral = build_ephemeral_context(
            mode=payload.mode,
            skill=payload.skill,
            extra_instructions=payload.instructions,
            modes_catalog=modes_catalog,
        )
        upstream_body: Dict[str, Any] = {"message": payload.message}
        if ephemeral:
            upstream_body["system_message"] = ephemeral

        client: httpx.AsyncClient = app.state.http
        req = client.build_request(
            "POST",
            f"/api/sessions/{sid}/chat/stream",
            json=upstream_body,
            headers=_upstream_headers(include_json=True),
        )
        try:
            upstream = await client.send(req, stream=True)
        except httpx.RequestError:
            return JSONResponse(
                {
                    "error": {
                        "message": "El servidor de Hermes (gateway) no está disponible.",
                        "code": "gateway_unavailable",
                    }
                },
                status_code=503,
            )

        if upstream.status_code != 200:
            raw_err = await upstream.aread()
            await upstream.aclose()
            return Response(
                content=raw_err,
                status_code=upstream.status_code,
                media_type=upstream.headers.get("content-type", "application/json"),
            )

        async def _sse_generator() -> AsyncIterator[bytes]:
            try:
                if upstream.is_stream_consumed:
                    if upstream.content:
                        yield upstream.content
                    return
                async for chunk in upstream.aiter_raw():
                    if await request.is_disconnected():
                        break
                    if chunk:
                        yield chunk
            finally:
                await upstream.aclose()

        return StreamingResponse(
            _sse_generator(),
            status_code=200,
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "X-Accel-Buffering": "no",
                "X-Hermes-Session-Id": sid,
            },
        )

    @app.post("/api/runs/{run_id}/stop")
    async def stop_run(run_id: str) -> JSONResponse:
        rid = _validate_identifier(run_id, "run_id")
        return await _proxy_json("POST", f"/v1/runs/{rid}/stop")

    @app.post("/api/runs/{run_id}/approval")
    async def approve_run(run_id: str, payload: ApprovalPayload) -> JSONResponse:
        rid = _validate_identifier(run_id, "run_id")
        return await _proxy_json(
            "POST",
            f"/v1/runs/{rid}/approval",
            json_body={"choice": payload.choice, "all": payload.all},
        )

    # ------------------------------------------------------------------
    # Frontend static assets & SPA fallback
    # ------------------------------------------------------------------

    dist_dir = resolved.frontend_dist_dir
    assets_dir = dist_dir / "assets"
    if assets_dir.is_dir():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")

    @app.get("/", include_in_schema=False)
    async def serve_index() -> Response:
        index_path = dist_dir / "index.html"
        if index_path.is_file():
            return FileResponse(index_path)
        return HTMLResponse(_PLACEHOLDER_HTML)

    @app.get("/{full_path:path}", include_in_schema=False)
    async def serve_spa(full_path: str) -> Response:
        if full_path.startswith("api/") or full_path == "api":
            raise HTTPException(status_code=404, detail="API endpoint not found")
        candidate = (dist_dir / full_path).resolve()
        if (
            dist_dir.is_dir()
            and candidate.is_relative_to(dist_dir.resolve())
            and candidate.is_file()
        ):
            return FileResponse(candidate)
        index_path = dist_dir / "index.html"
        if index_path.is_file():
            return FileResponse(index_path)
        return HTMLResponse(_PLACEHOLDER_HTML)

    return app


app = create_app()


def main() -> None:
    import uvicorn

    settings = load_settings()
    uvicorn.run(
        app,
        host=settings.web_host,
        port=settings.web_port,
        log_level=os.environ.get("SAIA_WEB_LOG_LEVEL", "info"),
    )


if __name__ == "__main__":
    main()
