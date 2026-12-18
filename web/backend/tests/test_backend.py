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
        state = parse_student_state(REPO_ROOT / "STUDENT_STATE")
        self.assertTrue(state["profile"]["is_template"])
        self.assertFalse(state["has_real_competencies"])
        self.assertEqual(state["recurrent_errors"], [])
        # Ensure fenced ```markdown example in LEARNING_HISTORY.md is ignored
        self.assertEqual(state["recent_sessions"], [])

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


if __name__ == "__main__":
    unittest.main()
