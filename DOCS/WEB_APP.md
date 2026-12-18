# WEB_APP.md — Aplicación Web Estudiantil y Lanzador de 1 Clic

**SAIA-HERMES Web** ofrece una interfaz de chat moderna enfocada al estudiante (Markdown, fórmulas matemáticas en LaTeX con KaTeX, bloques de código con resaltado, historial de sesiones, selector de modalidad docente `A–E` y panel visual de competencias `0–4`), conectada directamente al perfil `saia-hermes` de **Hermes Agent**.

---

## 1. Arquitectura Local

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

## 2. Requisitos y Configuración Inicial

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

## 3. Lanzador Automático de 1 Clic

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

## 4. Variables Opcionales de Red y Perfil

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

## 5. Pruebas del Módulo Web

```bash
~/hermes-agent/venv/bin/python -m unittest discover -s web/backend/tests -v
```
