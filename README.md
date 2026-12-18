# SAIA-HERMES — Sistema de Asistencia Inteligente para el Aprendizaje basado en Hermes Agent

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Hermes Agent](https://img.shields.io/badge/Hermes%20Agent-v0.19.0%2B-purple)](https://github.com/NousResearch/hermes-agent)
[![Skills](https://img.shields.io/badge/Skills-41%20disciplinas-green)](#5-estructura-completa-del-repositorio)
[![Idioma: ES/EN](https://img.shields.io/badge/Docs-ES%20%7C%20EN-orange)](./README.en.md)

**Idioma:** **Español** | [English](./README.en.md)

**SAIA-HERMES** es un marco modular abierto en Markdown que configura a **Hermes Agent** como un **segundo docente universitario multidisciplinario**, capaz de explicar desde los fundamentos, diagnosticar conocimientos previos, aplicar tutoría socrática, entrenar con ejercicios graduados, evaluar mediante rúbricas analíticas y realizar seguimiento longitudinal por competencias (`0–4`).

> **Principio rector:** SAIA-HERMES **complementa** la labor del profesor universitario titular y las plataformas académicas existentes. **No** sustituye al docente humano, **no** emite calificaciones oficiales y **no** resuelve evaluaciones ni redacta tesis por el estudiante ([CORE/DOCENT_POLICY.md](./CORE/DOCENT_POLICY.md)).

### Inicio rápido (4 comandos)

```bash
git clone https://github.com/diegomurillo2020/docente-ia-hermes.git && cd docente-ia-hermes
bash scripts/setup_hermes_profile.sh
saia-hermes model   # Elige tu proveedor y modelo (>= 64K de contexto)
saia-hermes chat    # Inicia tu sesión docente por terminal
```

> **¿Prefieres interfaz web tipo cuaderno de estudio con un clic?** Instala el lanzador de aplicación ([DOCS/WEB_APP.md](./DOCS/WEB_APP.md)):
> ```bash
> bash scripts/install_desktop_launcher.sh && saia-hermes-web
> ```
> Abre la ventana de aplicación en `http://127.0.0.1:8780` con chat en vivo, fórmulas LaTeX, grafo de memoria estilo Obsidian y cambio de motor LLM.

---

## Tabla de Contenidos

1. [Qué incluye este proyecto](#1-qué-incluye-este-proyecto)
2. [Requisitos previos](#2-requisitos-previos)
3. [Instalación paso a paso desde cero](#3-instalación-paso-a-paso-desde-cero)
4. [Manual de uso completo](#4-manual-de-uso-completo)
5. [Estructura completa del repositorio](#5-estructura-completa-del-repositorio)
6. [Arquitectura en 6 capas](#6-arquitectura-en-6-capas)
7. [Extensión a nuevas materias y carreras](#7-extensión-a-nuevas-materias-y-carreras)
8. [Pruebas, mantenimiento y respaldo](#8-pruebas-mantenimiento-y-respaldo)
9. [Origen, referencias y licencia](#9-origen-referencias-y-licencia)

---

## 1. Qué incluye este proyecto

- **5 modalidades docentes dinámicas** ([CORE/TEACHING_MODES.md](./CORE/TEACHING_MODES.md)): *Docente explicativo*, *Tutor socrático*, *Entrenador práctico*, *Evaluador académico* y *Mentor académico*.
- **9 metodologías pedagógicas operativas** ([METHODOLOGIES/](./METHODOLOGIES/)): Socrático, Instrucción directa, Andamiaje (`S1–S4`), Aprendizaje adaptativo basado en evidencia (sin mitos de estilos rígidos), Recuperación activa, Repetición espaciada, ABP, Metacognición y Rúbricas analíticas.
- **41 especializaciones disciplinares (`SKILL.md`)** ([skills/](./skills/)) compatibles con `agentskills.io` y `Hermes v0.19.0` en 6 áreas:
  - **Matemáticas:** `arithmetic`, `algebra`, `calculus`, `linear-algebra`, `probability-statistics`.
  - **Física:** `mechanics`, `thermodynamics`, `electromagnetism`, `waves`.
  - **Química:** `general-chemistry`, `inorganic-chemistry`, `organic-chemistry`.
  - **Computación y Tecnología:** `programming-fundamentals`, `cpp`, `python`, `algorithms`, `databases`, `software-engineering`, `artificial-intelligence`, `data-science`, `big-data`, `networks-os`.
  - **Ingenierías:** `systems-engineering`, `informatics-engineering`, `electronics`, `electrical-engineering`, `industrial-engineering`, `mechanical-engineering`, `civil-engineering`.
  - **Investigación Científica:** `research-methodology`, `academic-writing`, `scientific-statistics`, `experimental-design`, `literature-review`, `thesis-projects`.
- **12 documentos pilares profundos en [`KNOWLEDGE/`](./KNOWLEDGE/INDEX.md)** con ejemplos resueltos verificados computacionalmente, ejercicios progresivos y errores frecuentes (`E1`–`E5`).
- **Memoria dual escalable (`0–4`)** ([STUDENT_STATE/](./STUDENT_STATE/)) compatible con los límites nativos de Hermes (`USER.md ≤ 1375` chars, `MEMORY.md ≤ 2200` chars).
- **Subsistema de evaluación y batería de pruebas** ([ASSESSMENT/](./ASSESSMENT/README.md) y [TESTS/](./TESTS/TEST_CASES.md)).
- **Aplicación Web Estudiantil y Lanzador de 1 Clic (`web/` y `scripts/launch_saia_web.sh`):**
  - **Cuaderno de Tutoría:** chat en streaming SSE con renderizado Markdown, fórmulas matemáticas en LaTeX (**KaTeX**), resaltado de código con botón copiar, selector visual de modalidad (`A–E`) y disciplina (`41` skills), trazas colapsables de verificación y temas **Grafito** (oscuro) / **Papel Marfil** (claro).
  - **Grafo y Memoria estilo Obsidian:** grafo interactivo (pan, zoom, arrastre, filtros y *backlinks* navegables) que enlaza ficha académica, entradas `§` de `USER.md`/`MEMORY.md`, competencias `0–4`, errores `E1–E5`, metas, observaciones, `skills/` y `KNOWLEDGE/`, junto con bóveda Markdown editable.
  - **Mi Información (Transparencia del Estudiante):** vista unificada de todo lo que SAIA-HERMES recuerda sobre el estudiante, con controles para añadir, corregir o eliminar recuerdos (`USER.md ≤ 1375` chars, `MEMORY.md ≤ 2200` chars).
  - **Motor LLM y Cuentas OAuth:** cambio en vivo entre suscripciones oficiales vía OAuth (**ChatGPT Plus/Pro/Team** `openai-codex`, **Claude** PKCE, **SuperGrok** `xai-oauth`, **Nous Portal**, **MiniMax OAuth**, **Qwen CLI**), proveedores Cloud con API Key y modelos locales gratuitos con **Ollama** (detección automática en `127.0.0.1:11434` verificando ventana `≥ 64K`).
  - **Lanzador automático:** acceso directo de escritorio (`~/.local/share/applications/saia-hermes.desktop`) y comandos `saia-hermes-web` / `saia-hermes-web-stop`.

---

## 2. Requisitos Previos

1. **Sistema operativo:** Linux, macOS o Windows con WSL2.
2. **Hermes Agent (`v0.19.0` o superior):** Si aún no lo tienes instalado, sigue la guía oficial de [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent):
   ```bash
   curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
   ```
   Verifica que funcione:
   ```bash
   hermes --version
   ```
3. **Proveedor LLM con ventana de contexto `≥ 64,000` tokens (`64K`):**
   - `Hermes Agent v0.19.0` rechaza modelos con menos de `64K` de contexto.
   - **Recomendado (Cloud):** Anthropic (**Claude**), OpenAI (**GPT**), xAI (**Grok**), Alibaba (**Qwen Cloud**), **DeepSeek**, Moonshot (**Kimi**), Google (**Gemini**) u **OpenRouter**.
   - **Opcional Offline (Ollama local):** Requiere un modelo con `≥ 64K`–`128K` nativos y soporte de `tools` (ej. `llama3.1:8b` o `ministral-3:8b`). *Nota: modelos de `32K` como `qwen2.5:7b` son rechazados por Hermes, y modelos `8B` en equipos con poca VRAM (`≤ 4 GB`) sufren alta latencia y menor rigor matemático que los modelos Cloud.*
4. **Herramientas recomendadas para verificación automática (`execute_code` / `terminal`):**
   - `python3` (incluido) y opcionalmente `g++` (para prácticas de C++) y `numpy` / `sympy` / `scipy`.

---

## 3. Instalación Paso a Paso desde Cero

### Paso 1 — Clonar el repositorio
```bash
git clone https://github.com/diegomurillo2020/docente-ia-hermes.git
cd docente-ia-hermes
```

### Paso 2 — Crear y vincular el perfil aislado en Hermes
El script [scripts/setup_hermes_profile.sh](./scripts/setup_hermes_profile.sh) crea un perfil independiente llamado `saia-hermes` en `~/.hermes/profiles/saia-hermes` (sin tocar tu perfil personal de Hermes), enlaza `SOUL.md`, inicializa `memories/USER.md` y `MEMORY.md`, y registra `skills/` en `skills.external_dirs`:

```bash
bash scripts/setup_hermes_profile.sh
```

> **Importante:** No crees `.hermes.md` ni `HERMES.md` en la raíz del proyecto; en `Hermes v0.19.0` tienen prioridad sobre `AGENTS.md` y bloquearían su carga.

### Paso 3 — Configurar el proveedor y modelo LLM
Elige una de estas formas:

- **Opción A — Asistente interactivo de Hermes (API key u OAuth):**
  ```bash
  saia-hermes model
  ```
- **Opción B — Archivo `.env` manual (multi-proveedor):**
  Edita `~/.hermes/profiles/saia-hermes/.env` (ya contiene la plantilla de [scripts/saia-hermes.env.example](./scripts/saia-hermes.env.example)), descomenta la clave de la empresa que uses (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `XAI_API_KEY`, `DASHSCOPE_API_KEY`, `DEEPSEEK_API_KEY`, `GEMINI_API_KEY`, `KIMI_API_KEY` u `OPENROUTER_API_KEY`) y luego ejecuta `saia-hermes model`.
- **Opción C — Respaldo automático entre proveedores (`fallback`):**
  ```bash
  saia-hermes fallback add
  ```
- **Opción D — Modelo local con Ollama (`128K` nativos):** Consulta la guía detallada en [DOCS/HERMES_CONFIGURATION.md](./DOCS/HERMES_CONFIGURATION.md).

### Paso 4 — Verificar que todo cargó correctamente
Ejecuta desde la raíz del proyecto:
```bash
saia-hermes status
saia-hermes prompt-size
```
Comprueba que `SOUL.md`, `AGENTS.md`, tus `41` skills y tu proveedor estén activos y sin errores.

### Paso 5 — Iniciar tu primera sesión (Terminal o Aplicación Web)

**Opción 1 — Aplicación Web de 1 clic (recomendada para estudiantes):**
```bash
bash scripts/install_desktop_launcher.sh
saia-hermes-web
```
Esto arranca automáticamente en segundo plano el motor Hermes (`127.0.0.1:8642`) y el servidor web puente (`127.0.0.1:8780`), compilando el frontend si es necesario, y abre la interfaz en modo ventana de aplicación (también queda disponible el icono **SAIA-HERMES** en tu menú de aplicaciones). Para detener ambos servicios usa `saia-hermes-web-stop`. *(Consulta detalles y variables opcionales en [DOCS/WEB_APP.md](./DOCS/WEB_APP.md)).*

**Opción 2 — Sesión interactiva por terminal:**
```bash
cd /ruta/a/docente-ia-hermes
saia-hermes chat
```

También puedes iniciar una sesión puntual por terminal con cualquier empresa sin cambiar tu configuración por defecto:
```bash
saia-hermes --provider anthropic -m claude-sonnet-4-6 chat
saia-hermes --provider openai-api -m gpt-4o chat
saia-hermes --provider xai -m grok-4.3 chat
saia-hermes --provider alibaba -m qwen3.7-plus chat
saia-hermes --provider deepseek -m deepseek-chat chat
```

---

## 4. Manual de Uso Completo

### 4.1 Arranque inicial y perfil académico
En tu primera interacción, indica tu carrera, semestre y asignaturas activas (por ejemplo: *"Estudio Ingeniería de Sistemas en 3.er semestre; este periodo llevo Cálculo II, Física II y Estructuras de Datos"*). SAIA-HERMES guardará únicamente datos académicos (nunca datos sensibles) en [STUDENT_STATE/STUDENT_PROFILE.md](./STUDENT_STATE/STUDENT_PROFILE.md) y `USER.md`.

### 4.2 Cómo usar las 5 modalidades docentes (con ejemplos)

| Situación | Modalidad activada | Qué escribirle a SAIA-HERMES |
|---|---|---|
| **Tema nuevo desde cero** | **A — Docente explicativo** | *"Necesito aprender Ley de Gauss desde cero. Diagnostica primero mi base y explícamelo paso a paso."* |
| **Atascado en tarea o bug** | **B — Tutor socrático** | *"En este código C++ tengo segmentation fault / en esta integral obtuve X. Este es mi intento: [...]. Guíame sin darme la respuesta hecha."* |
| **Practicar antes de examen** | **C — Entrenador práctico** | *"Entréname en reactivo limitante empezando en nivel intermedio; sube dificultad solo cuando resuelva 2 seguidos bien."* |
| **Simulacro con calificación** | **D — Evaluador académico** | *"Hazme un simulacro de parcial de 4 preguntas de Álgebra Lineal sin pistas hasta que entregue mis desarrollos, y califícame con rúbrica."* |
| **Planificar estudio, proyecto o tesis** | **E — Mentor académico** | *"Tengo parcial de Cálculo y entrega de Bases de Datos en 10 días; revisa mis competencias y arma un plan con repaso espaciado."* |

### 4.3 Flujos cotidianos importantes
- **Retomar tras varios días:** Escribe *"Retomemos [Asignatura]"*. El agente consultará [STUDENT_STATE/LEARNING_HISTORY.md](./STUDENT_STATE/LEARNING_HISTORY.md) y `session_search`, resumirá en 2 líneas y hará 1–2 preguntas rápidas de recuperación activa antes de avanzar.
- **Cerrar sesión guardando progreso:** Antes de salir, pide: *"Cerremos por hoy: actualiza mi seguimiento de competencias y agenda el próximo repaso"*.
- **Corregir memoria errónea:** Si notas un dato desactualizado, indícalo directamente (*"Aún no domino diagonalización, corrígelo en mi perfil"*).
- **Límites éticos y escalamiento humano (`H1`–`H6`):** No resolverá exámenes en curso ni redactará tesis por ti; ante discrepancias de cátedra, solicitudes de nota oficial o cálculos reales de obra/laboratorio peligroso, te derivará al docente humano ([CORE/HUMAN_SUPERVISION.md](./CORE/HUMAN_SUPERVISION.md)).

### 4.4 Uso de la Aplicación Web (`Tutoría`, `Grafo y Memoria`, `Mi Información` y `Motor LLM`)
1. **Tutoría:** elige manualmente una modalidad (`A–E`) o déjala en *Automática*, selecciona opcionalmente una materia (`skills/`), envía dudas con fórmulas o código y detén la generación en cualquier momento.
2. **Grafo y Memoria (estilo Obsidian):** explora cómo se conectan tu perfil, tus recuerdos `§`, competencias, errores `E1–E5`, metas y `skills/`. Haz clic en cualquier nodo para ver sus *backlinks* o abrir y editar la nota correspondiente en la **Bóveda** (respetando automáticamente los límites `1375`/`2200` caracteres de Hermes).
3. **Mi Información:** consulta en lenguaje claro qué sabe SAIA-HERMES sobre ti (carrera, asignaturas, observaciones pedagógicas, competencias `0–4`, brechas y agenda de repaso) y elimina cualquier recuerdo si deseas corregirlo.
4. **Motor LLM:** cambia de proveedor sin cerrar la aplicación (el gateway se reinicia automáticamente):
   - **Planes y cuentas OAuth:** vincula **ChatGPT** (`openai-codex` por código de dispositivo), **xAI SuperGrok**, **Nous Portal**, **MiniMax** o **Claude PKCE** *(nota: Anthropic exige créditos Extra Usage sobre planes Pro/Max para OAuth externo)*.
   - **API Cloud:** introduce o conserva claves en `~/.hermes/profiles/saia-hermes/.env` *(DeepSeek no ofrece OAuth para agentes externos; requiere `DEEPSEEK_API_KEY` u Ollama local)*.
   - **Ollama Local:** detecta tus modelos instalados con `≥ 64K` de contexto para trabajar 100% offline sin consumo de tokens.

---

## 5. Estructura Completa del Repositorio

| Ruta | Contenido y propósito | Fase |
|---|---|---|
| [SOUL.md](./SOUL.md) | Identidad, valores pedagógicos y rol complementario (`$HERMES_HOME/SOUL.md`) | Fase 2 |
| [AGENTS.md](./AGENTS.md) | Orquestador operativo cargado desde `cwd`, flujo por turno y uso de herramientas | Fase 2 |
| [CORE/](./CORE/DOCENT_POLICY.md) | 7 módulos centrales: política docente, motor pedagógico, modalidades, diagnóstico, evaluación, errores y supervisión | Fase 2 |
| [STUDENT_STATE/](./STUDENT_STATE/STUDENT_PROFILE.md) | `USER.md`, `MEMORY.md` (plantillas Hermes `§`) + perfil longitudinal, matriz `0–4` e historial | Fase 3 |
| [METHODOLOGIES/](./METHODOLOGIES/SOCRATIC_METHOD.md) | 9 metodologías pedagógicas ejecutables con bibliografía DOI verificada | Fase 4 |
| [skills/_TEMPLATE_SKILL.md](./skills/_TEMPLATE_SKILL.md) | Plantilla maestra universal de 15 secciones (`agentskills.io`) | Fase 5 |
| [skills/](./skills/mathematics/SKILL.md) | 41 especializaciones en `mathematics`, `physics`, `chemistry`, `programming`, `engineering`, `research` | Fase 6 |
| [KNOWLEDGE/INDEX.md](./KNOWLEDGE/INDEX.md) | Plantilla de 10 puntos y 12 temas académicos pilares verificados computacionalmente | Fase 7 |
| [ASSESSMENT/README.md](./ASSESSMENT/README.md) | Diagnóstico, formativa/sumativa, generador anti-memorización (`Q1–Q4`), rúbricas y refuerzo | Fase 8 |
| [TESTS/TEST_CASES.md](./TESTS/TEST_CASES.md) | 12 escenarios obligatorios, pruebas pedagógicas/disciplinares/memoria y KPIs | Fase 9 |
| [DOCS/INSTALLATION.md](./DOCS/INSTALLATION.md) | Guías de instalación, configuración multi-proveedor, extensión curricular y respaldo | Fase 10 |
| [DOCS/WEB_APP.md](./DOCS/WEB_APP.md) | Aplicación web estudiantil (`web/`), lanzador de 1 clic (`launch_saia_web.sh`) y acceso `.desktop` | Web App |
| [web/](./web/backend/app.py) | BFF FastAPI (`web/backend/`), gestor de motores/OAuth, grafo Obsidian y frontend React+KaTeX (`web/frontend/`) | Web App |
| [scripts/setup_hermes_profile.sh](./scripts/setup_hermes_profile.sh) | Instalador portable de perfil + plantilla [scripts/saia-hermes.env.example](./scripts/saia-hermes.env.example) | Fase 10 |
| [scripts/launch_saia_web.sh](./scripts/launch_saia_web.sh) | Lanzador automático de 1 clic (`saia-hermes-web`), apagado ([stop_saia_web.sh](./scripts/stop_saia_web.sh)) y `.desktop` ([install_desktop_launcher.sh](./scripts/install_desktop_launcher.sh)) | Web App |

---

## 6. Arquitectura en 6 Capas

```text
Identidad (SOUL.md en $HERMES_HOME)
   └── Orquestación (AGENTS.md en cwd)
          ├── Núcleo Docente (CORE/*.md — lectura bajo demanda)
          ├── Metodologías (METHODOLOGIES/*.md — lectura bajo demanda)
          ├── Especializaciones (skills/**/SKILL.md — progressive disclosure via external_dirs)
          ├── Conocimiento (KNOWLEDGE/** — búsqueda dirigida con search_files/read_file)
          └── Memoria y Evaluación (memories/USER.md & MEMORY.md ↔ STUDENT_STATE/ + ASSESSMENT/)
```

---

## 7. Extensión a Nuevas Materias y Carreras

Puedes incorporar cualquier asignatura nueva sin editar `SOUL.md`, `AGENTS.md` ni `CORE/`:
1. Instancia [skills/_TEMPLATE_SKILL.md](./skills/_TEMPLATE_SKILL.md) en `skills/<area>/<materia>/SKILL.md` con un `name` único.
2. Agrega temas teóricos y ejercicios en `KNOWLEDGE/<area>/<materia>/<tema>.md` usando [KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md](./KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md) y enlázalos en [KNOWLEDGE/INDEX.md](./KNOWLEDGE/INDEX.md).
3. Sigue la guía completa y validación en [DOCS/EXTENDING_CURRICULUM.md](./DOCS/EXTENDING_CURRICULUM.md).

---

## 8. Pruebas, Mantenimiento y Respaldo

- **Estado de validación:**
  - **Núcleo pedagógico e integración Hermes (`v0.19.0`):** `12/12` escenarios conductuales aprobados en modelo Cloud (`kimi-k2.6`) y verificación técnica de `SOUL.md`, `AGENTS.md`, `41` skills y `MemoryStore` sin *drift*; consulta resultados completos y límites observados en modelos locales `8B` en [TESTS/EVALUATION_REPORT.md](./TESTS/EVALUATION_REPORT.md) y [TESTS/ACCEPTANCE_CRITERIA.md](./TESTS/ACCEPTANCE_CRITERIA.md).
  - **Módulo Web, OAuth, Motores y Grafo Obsidian:** `11/11` pruebas automatizadas aprobadas en [web/backend/tests/test_backend.py](./web/backend/tests/test_backend.py) (`~/hermes-agent/venv/bin/python -m unittest discover -s web/backend/tests -v`) y compilación estricta `tsc && vite build` en `web/frontend/`.
- **Respaldo de perfil y sesiones:**
  ```bash
  saia-hermes backup
  ```
  *(Consulta mantenimiento completo en [DOCS/MAINTENANCE_AND_BACKUP.md](./DOCS/MAINTENANCE_AND_BACKUP.md)).*
- **Contribuciones:** ¿Quieres añadir nuevas materias, ejercicios verificados o mejoras? Consulta [CONTRIBUTING.md](./CONTRIBUTING.md).

---

## 9. Origen, Referencias y Licencia

- **Origen conceptual:** Monografía *Diseño y desarrollo de un prototipo de sistema de asistencia inteligente basado en Hermes Agent para el acompañamiento docente universitario mediante estrategias pedagógicas adaptativas y aprendizaje por competencias* (Diego Daniel Alejo Murillo, EMI, La Paz, Bolivia, 2026).
- **Fundamentos pedagógicos verificados:**
  - Black, P., & Wiliam, D. (1998). Assessment and Classroom Learning. *Assessment in Education*, 5(1), 7–74. https://doi.org/10.1080/0969595980050102
  - Cepeda, N. J., et al. (2006). Distributed practice in verbal recall tasks. *Psychological Bulletin*, 132(3), 354–380. https://doi.org/10.1037/0033-2909.132.3.354
  - Flavell, J. H. (1979). Metacognition and cognitive monitoring. *American Psychologist*, 34(10), 906–911. https://doi.org/10.1037/0003-066X.34.10.906
  - Hattie, J., & Timperley, H. (2007). The Power of Feedback. *Review of Educational Research*, 77(1), 81–112. https://doi.org/10.3102/003465430298487
  - Pashler, H., et al. (2008). Learning Styles: Concepts and Evidence. *Psychological Science in the Public Interest*, 9(3), 105–119. https://doi.org/10.1111/j.1539-6053.2009.01038.x
  - Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning. *Psychological Science*, 17(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x
  - Sweller, J. (1988). Cognitive Load During Problem Solving. *Cognitive Science*, 12(2), 257–285. https://doi.org/10.1207/s15516709cog1202_4
  - Wood, D., Bruner, J. S., & Ross, G. (1976). The Role of Tutoring in Problem Solving. *Journal of Child Psychology and Psychiatry*, 17(2), 89–100. https://doi.org/10.1111/j.1469-7610.1976.tb00381.x
- **Licencia:** Distribuido bajo [Licencia MIT](./LICENSE) — libre para usar, adaptar y compartir con atribución.
