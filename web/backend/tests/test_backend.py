"""Unit and integration tests for the SAIA-HERMES web BFF backend."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

import httpx
from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from web.backend.app import build_ephemeral_context, create_app
from web.backend.config import WebSettings
from web.backend.engine_manager import get_engine_state, switch_engine
from web.backend.memory_vault import (
    add_memory_entry,
    build_obsidian_graph,
    delete_memory_entry,
    save_vault_document,
)
from web.backend.saia_parser import (
    parse_skills,
    parse_student_state,
    parse_teaching_modes,
)


class SaiaParserTests(unittest.TestCase):
    def test_parses_real_skills_and_modes(self) -> None:
        skills_data = parse_skills(REPO_ROOT / "skills")
        self.assertEqual(skills_data["total"], 41)
        self.assertEqual(len(skills_data["areas"]), 6)
        area_slugs = [a["slug"] for a in skills_data["areas"]]
        self.assertEqual(
            area_slugs,
            ["mathematics", "physics", "chemistry", "programming", "engineering", "research"],
        )

        modes = parse_teaching_modes(REPO_ROOT / "CORE")
        self.assertEqual([m["code"] for m in modes], ["A", "B", "C", "D", "E"])

    def test_parses_template_student_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            (tmp_dir / "STUDENT_PROFILE.md").write_text(
                """# STUDENT_PROFILE.md
## 1. Ficha del Estudiante (Estado Actual)
- **Identificador / Alias académico:** *(Sin registrar)*
- **Institución y Carrera:** *(Sin registrar)*
- **Ciclo / Semestre actual:** *(Sin registrar)*
- **Asignaturas activas del periodo:**
  - *(Ninguna registrada aún)*
""",
                encoding="utf-8",
            )
            (tmp_dir / "COMPETENCY_TRACKING.md").write_text(
                """# COMPETENCY_TRACKING.md
## 2. Matriz de Competencias por Asignatura
| Asignatura / Área | Competencia específica | Nivel (0–4) | Estado | Evidencias registradas | Última revisión | Próximo repaso |
|---|---|---|---|---|---|---|
| *(Ejemplo — Plantilla)* Cálculo I | Derivación | `0` | Pendiente | — | — | — |
""",
                encoding="utf-8",
            )
            (tmp_dir / "LEARNING_HISTORY.md").write_text(
                (REPO_ROOT / "STUDENT_STATE" / "LEARNING_HISTORY.md").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            state = parse_student_state(tmp_dir)
            self.assertTrue(state["profile"]["is_template"])
            self.assertFalse(state["has_real_competencies"])
            self.assertEqual(state["recurrent_errors"], [])
            # Ensure fenced ```markdown example in LEARNING_HISTORY.md is ignored
            self.assertEqual(state["recent_sessions"], [])

    def test_parses_concise_agent_authored_student_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            (tmp_dir / "STUDENT_PROFILE.md").write_text(
                """# Perfil del Estudiante
- Carrera: Ingenieria de Sistemas
- Asignatura activa: Fisica I (preparacion primer parcial)
- Semestre/ano: no especificado
- Modalidad preferida: paso a paso, espanol tecnico

## Observaciones pedagogicas
- Requiere nivelacion en trigonometria.
""",
                encoding="utf-8",
            )
            (tmp_dir / "COMPETENCY_TRACKING.md").write_text(
                """# COMPETENCY_TRACKING.md
## Fisica I — Mecanica
| Competencia | Nivel | Evidencia | Fecha |
|---|---|---|---|
| C1 Modelado dinamico | 1 — Conocimiento inicial | Diagnostico Nivel 0 | 2026-12-17 |

## Errores recurrentes detectados
- E1 (vacios de prerrequisito): trigonometria basica.

## Proxima meta inmediata
- Puente de nivelacion 3-4-5.
""",
                encoding="utf-8",
            )
            state = parse_student_state(tmp_dir)
            self.assertFalse(state["profile"]["is_template"])
            self.assertEqual(state["profile"]["institution_career"], "Ingenieria de Sistemas")
            self.assertEqual(state["profile"]["active_subjects"], ["Fisica I (preparacion primer parcial)"])
            self.assertEqual(state["profile"]["observations"], ["Requiere nivelacion en trigonometria."])
            self.assertTrue(state["has_real_competencies"])
            self.assertEqual(state["competencies"][0]["level"], 1)
            self.assertEqual(state["recurrent_errors"][0]["code"], "E1")
            self.assertEqual(state["immediate_goals"], ["Puente de nivelacion 3-4-5."])

    def test_parses_populated_student_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            (tmp_dir / "STUDENT_PROFILE.md").write_text(
                """# STUDENT_PROFILE.md
## 1. Ficha del Estudiante (Estado Actual)
- **Identificador / Alias académico:** Ana Torres
- **Institución y Carrera:** Ingeniería de Sistemas
- **Ciclo / Semestre actual:** 3.er semestre
- **Asignaturas activas del periodo:**
  - Cálculo II
  - Estructuras de Datos
- **Metas académicas vigentes:** Aprobar primer parcial con ≥ 80%
- **Preferencias de interacción observables:**
  - Idioma técnico: Español
  - Ritmo y densidad preferida: Paso a paso con micro-preguntas
""",
                encoding="utf-8",
            )
            (tmp_dir / "COMPETENCY_TRACKING.md").write_text(
                """# COMPETENCY_TRACKING.md
## 2. Matriz de Competencias por Asignatura
| Asignatura / Área | Competencia específica | Nivel (0–4) | Estado | Evidencias registradas (fecha · tipo · resultado) | Última revisión | Próximo repaso |
|---|---|---|---|---|---|---|
| Cálculo II | Integración por partes | `3` | Consolidado | 2026-12-10 · Práctica · 2/2 sin pistas | 2026-12-10 | 2026-12-17 |

## 3. Registro de Errores Recurrentes (`E1`–`E5`)
| ID | Fecha detección | Asignatura | Código (`E1`–`E5`) | Descripción exacta del patrón de error | Frecuencia | Estrategia de corrección aplicada | Estado (`Activo` / `Superado`) |
|---|---|---|---|---|---|---|---|
| ERR-01 | 2026-12-09 | Cálculo II | `E2` | Omite constante de integración +C | 2 | Verificación por derivación inversa | Activo |
""",
                encoding="utf-8",
            )
            (tmp_dir / "LEARNING_HISTORY.md").write_text(
                """# LEARNING_HISTORY.md
## 3. Agenda de Repetición Espaciada (Cola Activa)
| Competencia / Tema | Última práctica exitosa | Intervalo sugerido | Próxima fecha objetivo | Estado |
|---|---|---|---|---|
| Integración por partes | 2026-12-10 | 7 días | 2026-12-17 | Pendiente |

## 4. Bitácora de Sesiones
```markdown
### [AAAA-MM-DD] — Asignatura / Tema
- **Modalidad(es):** Plantilla
```

### [2026-12-10] — Cálculo II / Integración por partes
- **Modalidad(es):** C — Entrenador práctico
- **Objetivo de la sesión:** Resolver 2 ejercicios autónomos
""",
                encoding="utf-8",
            )

            state = parse_student_state(tmp_dir)
            self.assertFalse(state["profile"]["is_template"])
            self.assertEqual(state["profile"]["alias"], "Ana Torres")
            self.assertEqual(state["profile"]["active_subjects"], ["Cálculo II", "Estructuras de Datos"])
            self.assertTrue(state["has_real_competencies"])
            self.assertEqual(state["competencies"][0]["level"], 3)
            self.assertEqual(state["recurrent_errors"][0]["code"], "E2")
            self.assertEqual(state["spaced_repetition"][0]["topic"], "Integración por partes")
            self.assertEqual(len(state["recent_sessions"]), 1)
            self.assertEqual(state["recent_sessions"][0]["date"], "2026-12-10")


class _MockAsyncStream(httpx.AsyncByteStream):
    def __init__(self, chunks: list[bytes]) -> None:
        self._chunks = chunks

    async def __aiter__(self):
        for chunk in self._chunks:
            yield chunk


class WebBffTests(unittest.TestCase):
    def _make_settings(self, tmp_dir: Path) -> WebSettings:
        return WebSettings(
            repo_root=REPO_ROOT,
            profile_name="saia-hermes",
            profile_dir=tmp_dir,
            api_base_url="http://127.0.0.1:8642",
            api_key="super-secret-test-key",
            web_host="127.0.0.1",
            web_port=8780,
            session_key="saia-web-test-key",
            model_name="kimi-k2.6",
            provider_name="kimi-coding",
            frontend_dist_dir=tmp_dir / "missing_dist",
        )

    def test_status_sessions_and_sse_streaming_injects_auth_server_side(self) -> None:
        captured_requests: list[httpx.Request] = []

        async def handler(request: httpx.Request) -> httpx.Response:
            captured_requests.append(request)
            if request.url.path == "/health":
                return httpx.Response(200, json={"status": "ok", "platform": "hermes-agent", "version": "0.19.0"})
            if request.url.path == "/v1/models":
                self.assertEqual(request.headers.get("authorization"), "Bearer super-secret-test-key")
                return httpx.Response(200, json={"data": [{"id": "saia-hermes"}]})
            if request.url.path == "/api/sessions" and request.method == "POST":
                self.assertEqual(request.headers.get("authorization"), "Bearer super-secret-test-key")
                self.assertEqual(request.headers.get("x-hermes-session-key"), "saia-web-test-key")
                return httpx.Response(201, json={"object": "hermes.session", "session": {"id": "sess_1", "title": "Cálculo"}})
            if request.url.path == "/api/sessions/sess_1/chat/stream":
                body = json.loads(request.content.decode("utf-8"))
                self.assertIn("Modalidad seleccionada explícitamente", body.get("system_message", ""))
                self.assertIn("calculus", body.get("system_message", ""))
                chunks = [
                    b'event: run.started\ndata: {"seq":1}\n\n',
                    b'event: assistant.delta\ndata: {"delta":"Hola "}\n\n',
                    b'event: assistant.completed\ndata: {"content":"Hola estudiante"}\n\n',
                    b'event: done\ndata: {}\n\n',
                ]
                return httpx.Response(
                    200,
                    stream=_MockAsyncStream(chunks),
                    headers={"content-type": "text/event-stream"},
                )
            return httpx.Response(404, json={"error": {"message": "not found"}})

        with tempfile.TemporaryDirectory() as tmp:
            app = create_app(
                settings=self._make_settings(Path(tmp)),
                transport=httpx.MockTransport(handler),
            )
            with TestClient(app) as client:
                status_resp = client.get("/api/saia/status")
                self.assertEqual(status_resp.status_code, 200)
                status_json = status_resp.json()
                self.assertTrue(status_json["gateway_reachable"])
                self.assertTrue(status_json["api_configured"])
                self.assertNotIn("super-secret-test-key", status_resp.text)

                sess_resp = client.post("/api/sessions", json={"title": "Cálculo"})
                self.assertEqual(sess_resp.status_code, 201)
                self.assertEqual(sess_resp.json()["session"]["id"], "sess_1")

                stream_resp = client.post(
                    "/api/sessions/sess_1/chat/stream",
                    json={"message": "Explícame límites", "mode": "B", "skill": "calculus"},
                )
                self.assertEqual(stream_resp.status_code, 200)
                self.assertIn("event: assistant.delta", stream_resp.text)
                self.assertIn("Hola estudiante", stream_resp.text)

                # Invalid session id rejected
                bad_resp = client.get("/api/sessions/bad..id/messages")
                self.assertEqual(bad_resp.status_code, 400)

    def test_gateway_unavailable_returns_503(self) -> None:
        def failing_handler(request: httpx.Request) -> httpx.Response:
            raise httpx.ConnectError("Connection refused", request=request)

        with tempfile.TemporaryDirectory() as tmp:
            app = create_app(
                settings=self._make_settings(Path(tmp)),
                transport=httpx.MockTransport(failing_handler),
            )
            with TestClient(app) as client:
                status_resp = client.get("/api/saia/status")
                self.assertEqual(status_resp.status_code, 200)
                self.assertFalse(status_resp.json()["gateway_reachable"])

                sessions_resp = client.get("/api/sessions")
                self.assertEqual(sessions_resp.status_code, 503)
                self.assertEqual(sessions_resp.json()["error"]["code"], "gateway_unavailable")

    def test_build_ephemeral_context(self) -> None:
        modes = parse_teaching_modes(REPO_ROOT / "CORE")
        self.assertIsNone(build_ephemeral_context("auto", "", None, modes))
        ctx = build_ephemeral_context("B", "calculus", None, modes)
        self.assertIn("Tutor socrático", ctx)
        self.assertIn("calculus", ctx)

    def test_spa_blocks_path_traversal_and_unknown_api_routes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            dist = tmp_path / "dist"
            dist.mkdir()
            (dist / "index.html").write_text("<html>SAIA-WEB</html>", encoding="utf-8")
            # Secret file outside dist/
            (tmp_path / "secret.txt").write_text("DO_NOT_LEAK", encoding="utf-8")

            settings = WebSettings(
                repo_root=REPO_ROOT,
                profile_name="saia-hermes",
                profile_dir=tmp_path,
                api_base_url="http://127.0.0.1:8642",
                api_key="secret-key-never-leak",
                web_host="127.0.0.1",
                web_port=8780,
                session_key="saia-web-test-key",
                model_name="kimi-k2.6",
                provider_name="kimi-coding",
                frontend_dist_dir=dist,
            )
            app = create_app(settings=settings)
            with TestClient(app) as client:
                r = client.get("/../secret.txt")
                self.assertNotIn("DO_NOT_LEAK", r.text)

                api_404 = client.get("/api/nonexistent")
                self.assertEqual(api_404.status_code, 404)

                skills_resp = client.get("/api/saia/skills")
                self.assertEqual(skills_resp.status_code, 200)
                self.assertNotIn("secret-key-never-leak", skills_resp.text)


class EngineAndVaultTests(unittest.TestCase):
    def _settings_in(self, base: Path) -> WebSettings:
        profile_dir = base / "profile"
        (profile_dir / "memories").mkdir(parents=True)
        (profile_dir / ".env").write_text("KIMI_API_KEY=sk-kimi-secret-1234\n", encoding="utf-8")
        (profile_dir / "config.yaml").write_text(
            "model:\n  default: kimi-k2.6\n  provider: kimi-coding\n",
            encoding="utf-8",
        )
        (profile_dir / "memories" / "USER.md").write_text("Carrera: Sistemas", encoding="utf-8")
        (profile_dir / "memories" / "MEMORY.md").write_text("Calculo: Nivel 2", encoding="utf-8")

        repo_copy = base / "repo"
        (repo_copy / "STUDENT_STATE").mkdir(parents=True)
        (repo_copy / "STUDENT_STATE" / "STUDENT_PROFILE.md").write_text(
            "# Perfil\n- Carrera: Sistemas\n- Asignatura activa: Calculo I\n",
            encoding="utf-8",
        )
        (repo_copy / "STUDENT_STATE" / "COMPETENCY_TRACKING.md").write_text(
            "# Comp\n## Calculo I\n| Competencia | Nivel | Evidencia | Fecha |\n|---|---|---|---|\n| Limites | 2 | Guia | 2026-12-17 |\n",
            encoding="utf-8",
        )
        (repo_copy / "STUDENT_STATE" / "LEARNING_HISTORY.md").write_text("# Hist\n", encoding="utf-8")
        return WebSettings(
            repo_root=repo_copy,
            profile_name="saia-hermes",
            profile_dir=profile_dir,
            api_base_url="http://127.0.0.1:8642",
            api_key="test-api-key",
            web_host="127.0.0.1",
            web_port=8780,
            session_key="test-session",
            model_name="kimi-k2.6",
            provider_name="kimi-coding",
            frontend_dist_dir=base / "missing_dist",
        )

    def test_engine_switch_masks_secrets_and_supports_ollama(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings_in(Path(tmp))
            state = get_engine_state(settings, probe_local=False)
            self.assertEqual(state["active"]["model"], "kimi-k2.6")
            self.assertNotIn("sk-kimi-secret-1234", json.dumps(state))

            # Switch to local Ollama without API key
            res = switch_engine(
                settings,
                provider="ollama",
                model="saia-llama8b",
                restart_gateway=False,
            )
            self.assertTrue(res["updated"])
            self.assertEqual(res["engine"]["active"]["provider"], "custom")
            self.assertEqual(res["engine"]["active"]["display_provider"], "ollama")
            self.assertEqual(res["engine"]["active"]["context_length"], 65536)

            # Switching to deepseek without key fails cleanly
            with self.assertRaises(ValueError):
                switch_engine(settings, provider="deepseek", model="deepseek-chat", restart_gateway=False)

            # Providing key saves it in .env and never leaks raw key
            res2 = switch_engine(
                settings,
                provider="deepseek",
                model="deepseek-chat",
                api_key="sk-ds-9876",
                restart_gateway=False,
            )
            self.assertEqual(res2["engine"]["active"]["provider"], "deepseek")
            self.assertIsNone(res2["engine"]["active"]["context_length"])
            self.assertNotIn("sk-ds-9876", json.dumps(res2))

    def test_obsidian_vault_memory_crud_and_graph(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings_in(Path(tmp))
            added = add_memory_entry(settings, "user_memory", "Prefiere pistas antes de formulas")
            self.assertTrue(added["added"])
            self.assertEqual(len(added["memories"]["user_memory"]["entries"]), 2)

            deleted = delete_memory_entry(settings, "user_memory", 0)
            self.assertTrue(deleted["deleted"])
            self.assertEqual(len(deleted["memories"]["user_memory"]["entries"]), 1)

            with self.assertRaises(ValueError):
                save_vault_document(settings, "user_memory", "x" * 1500)
            with self.assertRaises(ValueError):
                save_vault_document(settings, "knowledge:anything.md", "nope")

            graph = build_obsidian_graph(settings)
            self.assertGreaterEqual(graph["stats"]["total_nodes"], 4)
            self.assertGreaterEqual(graph["stats"]["total_edges"], 3)

            app = create_app(settings=settings)
            with TestClient(app) as client:
                self.assertEqual(client.get("/api/saia/graph").status_code, 200)
                self.assertEqual(client.get("/api/saia/vault").status_code, 200)
                self.assertEqual(client.get("/api/saia/engine?probe=false").status_code, 200)
                oauth_resp = client.get("/api/saia/oauth")
                self.assertEqual(oauth_resp.status_code, 200)
                oauth_ids = [p["id"] for p in oauth_resp.json()["providers"]]
                self.assertIn("openai-codex", oauth_ids)
                self.assertIn("anthropic", oauth_ids)
                self.assertIn("xai-oauth", oauth_ids)

                pkce_start = client.post("/api/saia/oauth/anthropic/start")
                self.assertEqual(pkce_start.status_code, 200)
                self.assertEqual(pkce_start.json()["flow"], "pkce")
                self.assertIn("claude.ai/oauth/authorize", pkce_start.json()["auth_url"])

    def test_subscription_provider_requires_oauth_unless_logged_in(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings_in(Path(tmp))
            with self.assertRaises(ValueError):
                switch_engine(
                    settings,
                    provider="openai-codex",
                    model="gpt-5.4",
                    restart_gateway=False,
                )

            # Simulate CLAUDE_CODE_OAUTH_TOKEN configured in .env for anthropic
            switch_engine(
                settings,
                provider="anthropic",
                model="claude-sonnet-4-6",
                api_key="sk-ant-oat01-simulated-token",
                restart_gateway=False,
            )
            state = get_engine_state(settings, probe_local=False)
            self.assertEqual(state["active"]["provider"], "anthropic")
            self.assertEqual(state["active"]["model"], "claude-sonnet-4-6")
            self.assertNotIn("sk-ant-oat01-simulated-token", json.dumps(state))


if __name__ == "__main__":
    unittest.main()
