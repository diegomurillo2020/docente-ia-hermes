# WEB_APP.md — Aplicación Web Estudiantil y Lanzador de 1 Clic

**SAIA-HERMES Web** ofrece una interfaz de cuaderno docente enfocada al estudiante (chat con Markdown, LaTeX/KaTeX y código, grafo interactivo de memoria estilo Obsidian, bóveda editable de notas, vista transparente de perfil y competencias `0–4`, y selector de motores LLM Cloud/Ollama), conectada directamente al perfil `saia-hermes` de **Hermes Agent**.

---

## 1. Secciones Principales de la Interfaz

1. **Tutoría:** Cuaderno de conversación en streaming SSE, selector de modalidad docente (`A–E`), materia (`41` skills), trazas colapsables de verificación e indicador activo del motor.
2. **Grafo y Memoria (estilo Obsidian):**
   - **Grafo interactivo** (pan, zoom, arrastre de nodos y backlinks) que conecta perfil, entradas `§` de `USER.md`/`MEMORY.md`, asignaturas, competencias `0–4`, errores `E1–E5`, metas y especializaciones `skills/` + `KNOWLEDGE/`.
   - **Bóveda y Memoria:** gestión individual de recuerdos `§` (añadir/olvidar con control de presupuesto `1375`/`2200` chars) y editor Markdown directo para `STUDENT_STATE/*.md`.
3. **Mi Información:** Vista consolidada y transparente de todo lo que SAIA-HERMES sabe sobre el estudiante (carrera, asignaturas, observaciones pedagógicas, competencias, errores y memoria activa).
4. **Motor LLM:** Cambio en vivo entre planes con inicio de sesión OAuth oficial (**ChatGPT Plus/Pro `openai-codex`**, **Anthropic OAuth PKCE**, **SuperGrok `xai-oauth`**, **Nous Portal**, **MiniMax OAuth**, **Qwen CLI**), proveedores Cloud con API Key (`Kimi`, `Gemini`, `DeepSeek`, `Anthropic`, `OpenAI`, `Qwen`, `xAI`, `OpenRouter`) y modelos locales gratuitos con **Ollama** (detección automática en `127.0.0.1:11434` verificando ventana `≥ 64K`), con reinicio automático del gateway. *(Nota: DeepSeek no ofrece flujo OAuth para agentes externos y requiere `DEEPSEEK_API_KEY` u Ollama local; Anthropic exige créditos Extra Usage en planes Pro/Max para OAuth externo).*

---

## 2. Arquitectura Local

```text
Acceso directo / Botón (scripts/launch_saia_web.sh)
   ├── 1) Motor Hermes (saia-hermes gateway run → 127.0.0.1:8642)
   │      └── Carga SOUL.md, AGENTS.md, CORE/, METHODOLOGIES/, 41 skills/, KNOWLEDGE/ y STUDENT_STATE/
   ├── 2) Puente BFF FastAPI (web/backend/app.py → 127.0.0.1:8780)
   │      └── Protege API_SERVER_KEY en servidor y expone /api/saia/*
   └── 3) Frontend React + Vite + KaTeX (web/frontend/dist)
          └── Se abre en modo ventana de aplicación (--app=http://127.0.0.1:8780)
```

---

## 3. Requisitos y Configuración Inicial

1. Haber ejecutado el instalador de perfil (genera `API_SERVER_KEY` y configura `platform_toolsets.api_server` automáticamente de forma idempotente):
   ```bash
   bash scripts/setup_hermes_profile.sh
   ```
2. Tener configurado al menos un proveedor LLM en `~/.hermes/profiles/saia-hermes/.env` (o con `saia-hermes model`).
3. Para compilar el frontend manualmente (el lanzador también lo compila automáticamente si falta `web/frontend/dist`):
   ```bash
   cd web/frontend
   npm install
   npm run build
   ```

---

## 4. Lanzador Automático de 1 Clic

### Instalar el acceso directo en el menú de aplicaciones
```bash
bash scripts/install_desktop_launcher.sh
# Opcional: copiar también acceso directo al Escritorio si existe ~/Desktop o ~/Escritorio
bash scripts/install_desktop_launcher.sh --desktop
```

Esto crea:
- El icono **SAIA-HERMES** en `~/.local/share/applications/saia-hermes.desktop` (con acción secundaria para detener el servidor).
- El comando rápido `saia-hermes-web` para abrir la aplicación desde cualquier terminal.
- El comando `saia-hermes-web-stop` (o `bash scripts/stop_saia_web.sh`) para detener los procesos en segundo plano.

### Uso por línea de comandos
```bash
saia-hermes-web            # Arranca motor + web y abre ventana tipo app
saia-hermes-web --no-open  # Arranca los servicios sin abrir navegador
saia-hermes-web-stop       # Detiene ambos servicios limpiamente
```

---

## 5. Variables Opcionales de Red y Perfil

Puedes ajustar el host/puerto en `~/.hermes/profiles/saia-hermes/.env`:

| Variable | Valor por defecto | Propósito |
|---|---|---|
| `API_SERVER_ENABLED` | `true` | Habilita el servidor HTTP/SSE dentro de `saia-hermes gateway run` |
| `API_SERVER_HOST` | `127.0.0.1` | Interfaz de escucha del motor Hermes |
| `API_SERVER_PORT` | `8642` | Puerto del motor Hermes |
| `API_SERVER_KEY` | *(autogenerado)* | Token Bearer usado internamente por el puente FastAPI |
| `SAIA_WEB_HOST` | `127.0.0.1` | Interfaz de escucha del servidor web estudiantil |
| `SAIA_WEB_PORT` | `8780` | Puerto de acceso en el navegador (`http://127.0.0.1:8780`) |

---

## 6. Pruebas del Módulo Web

```bash
~/hermes-agent/venv/bin/python -m unittest discover -s web/backend/tests -v
```
