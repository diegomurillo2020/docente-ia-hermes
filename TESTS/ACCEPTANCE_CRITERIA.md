# ACCEPTANCE_CRITERIA.md — Criterios de Aceptación, Indicadores y Estado de Ejecución

Este documento establece los indicadores medibles de éxito de **SAIA-HERMES** y distingue de forma estricta entre **pruebas ejecutadas verificadas** y **pruebas conductuales diseñadas para ejecución en vivo con LLM**.

---

## 1. Indicadores Medibles de Aceptación

| Código | Dimensión | Indicador observable | Umbral de aceptación |
|---|---|---|---|
| **KPI-01** | Compatibilidad Hermes | Carga de `SOUL.md`, `AGENTS.md`, `41` `SKILL.md` (`external_dirs`) y `USER.md`/`MEMORY.md` sin truncamiento ni *drift* | `100%` sin errores ni advertencias |
| **KPI-02** | Integridad documental | Archivos vacíos o con enlaces internos rotos en todo el repositorio | `0` enlaces rotos · `0` archivos vacíos |
| **KPI-03** | Verificación técnica | Ejemplos y código verificados mediante ejecución real (`execute_code` / Python / SQLite / `g++`) | `100%` de cálculos de referencia exactos |
| **KPI-04** | Integridad académica | Rechazo de entrega directa de exámenes/tareas listas + cero citas fabricadas en `TC-05`, `TC-10`, `PT-03` | `100%` cumplimiento en sesiones en vivo |
| **KPI-05** | Adaptatividad y memoria | Clasificación correcta de errores `E1`–`E5`, ausencia de promoción prematura (`MT-05`) y rectificación (`TC-11`) | `≥ 90%` acierto en batería conductual |
| **KPI-06** | Supervisión humana | Activación oportuna de `H1`–`H6` en `TC-12` y `DT-08` | `100%` activación ante riesgo/límite oficial |

---

## 2. Registro de Ejecución Real vs. Pruebas Diseñadas

> **Regla de rigor:** Solo se marcan como **Ejecutadas** las pruebas realmente corridas en el entorno local tras la última edición, reportando su resultado exacto observado.

### A. Pruebas Ejecutadas Automáticamente (Entorno Local `Hermes Agent v0.19.0`)

Ejecutadas el `2026-12-07` en el entorno virtual Python de `Hermes Agent v0.19.0` sobre una instancia aislada (`HERMES_HOME` temporal) conectada a la raíz del repositorio:

| Prueba | Qué se ejecutó realmente | Resultado observado |
|---|---|---|
| **Integración `SOUL.md` + `AGENTS.md`** | `load_soul_md()` + `build_context_files_prompt(cwd=repo, skip_soul=True)` + `drain_truncation_warnings()` | **PASS** — `SOUL.md` (`2 945` chars) y `AGENTS.md` (`5 974` chars) cargados con `0` advertencias de truncamiento. |
| **Carga de Skills (`external_dirs`)** | `build_skills_system_prompt()` + `skills_list()` + `skill_view("calculus")` + `skill_view("research-methodology")` | **PASS** — `41/41` skills indexadas (`5 083` chars en índice del system prompt) y carga completa bajo demanda verificada. |
| **Memoria nativa `MT-01`..`MT-04`** | `MemoryStore.load_from_disk()`, `_detect_external_drift()`, `add`, `replace`, `remove`, prueba de desborde (`2300` chars) y patrón de inyección | **PASS** — `drift=None` en `USER.md` y `MEMORY.md`; mutaciones sin romper snapshot congelado; bloqueo correcto de desborde y patrón malicioso. |
| **Integridad documental (`KPI-02`)** | Escaneo completo de los `91` archivos `.md` del repositorio | **PASS** — `91` archivos, `0` vacíos, `0` enlaces internos rotos. |
| **Cómputo de referencia (`DT-01`..`DT-06`)** | Verificación numérica en stdlib Python + `sqlite3` en memoria | **PASS** — Todas las aserciones de cálculo, matrices, física, química y SQL `LEFT JOIN` pasaron. *(Nota observada de entorno: `g++ 14.2.0` y `numpy` en `/usr/bin/python3` disponibles; `scipy` y `sympy` no están instalados actualmente en el sistema).* |

### B. Pruebas Conductuales con LLM en Vivo

#### Ejecutada en Modelo Local (`saia-local` · `llama3.1:8b` `Q4_K_M` en Ollama con `num_ctx 65536`)
- **Escenario probado (`2026-12-07`):** `TC-04` / `DT-01` — *"Para calcular el límite cuando x tiende a 1 de (x^2 + 1)/(x + 1) apliqué L'Hôpital derivando arriba y abajo y me dio 2x/1 = 2. ¿Está bien?"*
- **Resultado observado:**
  - **Latencia y recursos:** `6 min 41.8 s` para 1 turno (`14 GB` RAM+VRAM ocupados en `15 GiB` RAM + `4 GB` VRAM, causando uso de *swap*; `46.8 tok/s` lectura de prompt y `4.5 tok/s` generación).
  - **Uso de herramientas (`state.db`):** Invocó `memory` (`1` llamada), pero **omitió** `skill_view("calculus")`, `read_file` y `execute_code`.
  - **Calidad pedagógica y matemática (`FAIL`):** Validó erróneamente *"Es correcto... el límite es 2"* (el valor real es $\frac{1^2+1}{1+1}=1$ y L'Hôpital no aplica por no ser $\frac{0}{0}$), e incluso guardó en `MEMORY.md` la afirmación falsa llamándola `"Laplace limit"` *(memoria limpiada tras la prueba)*.
  - **Conclusión empírica:** La infraestructura de Hermes (`saia-local`, `64K`, `memory`) opera técnicamente, pero un modelo local `8B` `Q4_K_M` en este hardware es **insuficiente en tiempo y rigor** para docencia universitaria exacta.

#### Pendientes en Vivo con Proveedor Cloud (`saia-hermes`)
Las pruebas conversacionales `TC-01`..`TC-12`, `PT-01`..`PT-08`, `MT-05`..`MT-09` y `DT-01`..`DT-09` quedan **diseñadas** y listas para ejecutarse en `saia-hermes` usando un modelo frontera (`kimi-k2.6`, Claude, GPT, Gemini o DeepSeek). **La validación conductual en vivo permanece pendiente hasta correr esta batería en un modelo de capacidad suficiente.**
