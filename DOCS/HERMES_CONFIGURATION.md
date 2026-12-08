# HERMES_CONFIGURATION.md — Guía de Configuración de Hermes Agent

Este documento explica cómo configurar `$HOME/.hermes/profiles/saia-hermes/config.yaml` y los proveedores LLM (Cloud u Ollama local) para obtener el mejor desempeño pedagógico y técnico con **SAIA-HERMES**.

---

## 1. Configuración Recomendada de `config.yaml`

Edita `$HOME/.hermes/profiles/saia-hermes/config.yaml` (o usa `hermes -p saia-hermes config`) con esta estructura base compatible con `Hermes Agent v0.19.0`:

```yaml
model:
  default: kimi-k2.6
  provider: kimi-coding
  base_url: https://api.moonshot.ai/v1

agent:
  max_turns: 150

terminal:
  backend: local
  cwd: "/ruta/absoluta/a/saia-hermes"

skills:
  external_dirs:
    - "/ruta/absoluta/a/saia-hermes/skills"

memory:
  memory_char_limit: 2200
  user_char_limit: 1375

display:
  tool_progress: all

approvals:
  mode: smart
```

### Puntos clave de esta configuración
- **`terminal.cwd`:** Fija la raíz del repositorio como directorio de trabajo por defecto, garantizando que `AGENTS.md` y las rutas relativas (`CORE/`, `KNOWLEDGE/`, `STUDENT_STATE/`) se encuentren aunque lances Hermes desde otra carpeta.
- **`skills.external_dirs`:** Expone las `41` skills del repositorio directamente sin copiar archivos a `~/.hermes`.
- **`memory_char_limit` / `user_char_limit`:** Conserva los límites compactos (`2200` / `1375`) para que el snapshot congelado en el system prompt no crezca descontroladamente; todo el detalle extenso vive en `STUDENT_STATE/`.
- **Herramientas requeridas (`platform_toolsets.cli`):** Asegúrate de mantener habilitados `file`, `skills`, `memory`, `session_search`, `code_execution` y `terminal`.

---

## 2. Opciones de Proveedor LLM (Modo Dual Recomendado)

### Opción A — Proveedor Cloud (Recomendado para docencia universitaria y pruebas `Fase 9`)
Ofrece mayor adherencia a múltiples herramientas, menor tasa de error en matemáticas/código y ventana amplia de contexto:
- **Con tu credencial actual de Kimi:**
  Copia tu `.env` de credenciales al perfil aislado (sin imprimir su contenido) o configura de nuevo con el asistente:
  ```bash
  cp "$HOME/.hermes/.env" "$HOME/.hermes/profiles/saia-hermes/.env"
  chmod 600 "$HOME/.hermes/profiles/saia-hermes/.env"
  ```
- **Alternativa con Google Gemini API / Anthropic / OpenRouter:**
  Ejecuta el selector interactivo del perfil aislado:
  ```bash
  saia-hermes model
  ```

### Opción B — Modelo Local Offline con Ollama (`http://localhost:11434/v1`)
Útil para demostraciones sin conexión a internet o privacidad local estricta.

> **Requisito crítico verificado en `Hermes Agent v0.19.0` (`agent/agent_init.py`):**
> Hermes exige un mínimo de **`64,000` tokens (`64K`)** de ventana de contexto (`MINIMUM_CONTEXT_LENGTH = 64_000`) y rechaza modelos que reporten menos. Por ello, los modelos `qwen2.5:3b`, `qwen2.5:7b` y `qwen2.5-coder:7b` (`32,768` tokens nativos) **no son compatibles** de forma directa con Hermes v0.19.0. Se requiere un modelo Ollama con **128K nativos + soporte de `tools`**, como `llama3.2:3b` (cabe en 4 GB VRAM) o `llama3.1:8b`.

1. **Descargar un modelo local con 128K nativos y soporte de herramientas:**
   ```bash
   ollama pull llama3.2:3b   # ~2.0 GB (recomendado para 4 GB VRAM)
   # o: ollama pull llama3.1:8b (~4.9 GB, descarga parcial a RAM en 4 GB VRAM)
   ```
2. **Fijar ventana ≥ 64K en Ollama (porque Ollama por defecto asigna 4K si no se indica):**
   ```bash
   printf 'FROM llama3.2:3b\nPARAMETER num_ctx 65536\n' > /tmp/Modelfile.saia
   ollama create saia-local-64k -f /tmp/Modelfile.saia
   ```
3. **Configurar el perfil `saia-local` reduciendo toolsets para menor consumo de contexto (`~28 KB` vs `51 KB`):**
   ```yaml
   model:
     default: saia-local-64k
     provider: custom
     base_url: http://localhost:11434/v1
     context_length: 65536
   platform_toolsets:
     cli: [file, skills, memory, session_search, code_execution, terminal]
   ```
   *(En `.env` del perfil, define `OPENAI_API_KEY=ollama`).*

> **Advertencia de hardware local:** Incluso con 64K configurados, los modelos locales pequeños (`3B–8B`) son más lentos en CPU/4 GB VRAM y tienen menor precisión en seguimiento estricto de múltiples reglas que los modelos frontera Cloud.

---

## 3. Catálogo Multi-Proveedor en Hermes v0.19.0 (Claude, OpenAI, Grok, Qwen, DeepSeek y más)

`Hermes Agent v0.19.0` soporta de forma nativa los siguientes proveedores (`hermes_cli/provider_catalog.py` y `hermes_cli/models.py`):

| Empresa / Familia | Slug `--provider` | Autenticación en `.env` o CLI | Modelos disponibles en catálogo v0.19.0 |
|---|---|---|---|
| **Anthropic (Claude)** | `anthropic` | `ANTHROPIC_API_KEY` (o `CLAUDE_CODE_OAUTH_TOKEN`) | `claude-sonnet-5`, `claude-opus-4-8`, `claude-sonnet-4-6`, `claude-haiku-4-5-20251001` |
| **OpenAI** | `openai-api` / `openai-codex` | `OPENAI_API_KEY` (o OAuth ChatGPT vía `saia-hermes model`) | `gpt-5.4`, `gpt-5.4-mini`, `gpt-5-mini`, `gpt-4.1`, `gpt-4o`, `gpt-4o-mini` |
| **xAI (Grok)** | `xai` / `xai-oauth` | `XAI_API_KEY` (o OAuth SuperGrok vía `saia-hermes auth add xai-oauth`) | `grok-4.3`, `grok-4.5`, `grok-4.6`, `grok-4.7`, `grok-4.20-0309-reasoning` |
| **Qwen (Cloud)** | `alibaba` / `qwen-oauth` | `DASHSCOPE_API_KEY` (o `qwen auth qwen-oauth`) | `qwen3.7-max`, `qwen3.7-plus`, `qwen3.6-plus`, `qwen3.5-plus`, `qwen3-coder-plus` |
| **Local Ollama (`≥ 64K`)** | `custom` | `base_url: http://localhost:11434/v1` (sin clave real) | `llama3.2:3b` / `llama3.1:8b` con `num_ctx 65536` (`qwen2.5:3b/7b` son `32K` < mínimo `64K` de Hermes) |
| **DeepSeek** | `deepseek` | `DEEPSEEK_API_KEY` | `deepseek-chat`, `deepseek-reasoner`, `deepseek-v4-pro`, `deepseek-v4-flash` |
| **Google (Gemini)** | `gemini` / `vertex` | `GEMINI_API_KEY` (o GCP ADC en `vertex`) | `gemini-3.1-pro-preview`, `gemini-3-pro-preview`, `gemini-3.5-flash` |
| **Moonshot (Kimi)** | `kimi-coding` | `KIMI_API_KEY` | `kimi-k3`, `kimi-k2.6`, `kimi-k2.5`, `kimi-k2-thinking` |
| **OpenRouter (Todos)** | `openrouter` | `OPENROUTER_API_KEY` | Enruta a Claude, OpenAI, Grok, Qwen y DeepSeek con una sola clave |

### Cómo añadir claves y cambiar de modelo fácilmente
1. **Plantilla de claves:** Consulta [../scripts/saia-hermes.env.example](../scripts/saia-hermes.env.example) y descomenta las claves de las empresas que tengas disponibles dentro de `~/.hermes/profiles/saia-hermes/.env` (o usa el selector interactivo `saia-hermes setup`).
2. **Cambiar el modelo por defecto de forma interactiva:**
   ```bash
   saia-hermes model
   ```
3. **Lanzar una sesión puntual con otro proveedor sin editar `config.yaml`:**
   ```bash
   saia-hermes --provider anthropic -m claude-sonnet-4-6 chat
   saia-hermes --provider openai-api -m gpt-4o chat
   saia-hermes --provider xai -m grok-4.3 chat
   saia-hermes --provider alibaba -m qwen3.7-plus chat
   saia-hermes --provider deepseek -m deepseek-chat chat
   ```
4. **Cadena automática de respaldo (`fallback_providers`):** Si el modelo principal falla por límite de tasa o sobrecarga, Hermes intenta en orden los respaldos configurados con `saia-hermes fallback add` o en `config.yaml`:
   ```yaml
   fallback_providers:
     - provider: deepseek
       model: deepseek-chat
     - provider: alibaba
       model: qwen3.7-plus
     - provider: openai-api
       model: gpt-4o-mini
   ```

---

## 4. Nota sobre Antigravity y Herramientas Externas

- **Antigravity** actúa como entorno de ingeniería y auditoría para desarrollar y mantener los archivos del repositorio; **no** existe un proveedor API de Antigravity dentro de `Hermes Agent v0.19.0`.
- **Integraciones opcionales fuera del núcleo v1:**
  - *Notificaciones proactivas de repaso espaciado:* requieren activar `cron` + `gateway` (ej. Telegram) en el perfil.
  - *Conexión con Moodle/Canvas institucional:* requeriría un servidor MCP externo dedicado.
