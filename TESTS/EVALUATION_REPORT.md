# Informe Técnico de Evaluación y Resultados Experimentales — Prototipo SAIA-HERMES

**Documento base para capítulo de Pruebas, Resultados y Análisis de la Monografía:**  
*Diseño y desarrollo de un prototipo de sistema de asistencia inteligente basado en Hermes Agent para el acompañamiento docente universitario mediante estrategias pedagógicas adaptativas y aprendizaje por competencias*  
**Autor:** Diego Daniel Alejo Murillo (EMI — La Paz, Bolivia, 2026)  
**Versión evaluada:** SAIA-HERMES v1.0 sobre `Hermes Agent v0.19.0`  
**Fechas de ejecución experimental:** `2026-12-07` (Fase estructural + prueba local `8B`) y `2026-12-17` (Batería conductual completa `12/12` en modelo Cloud)

---

## 1. Resumen Ejecutivo

Se ejecutó la validación integral del prototipo **SAIA-HERMES** en dos niveles complementarios: **(a) verificación estructural y de integración con el runtime de `Hermes Agent v0.19.0`**, y **(b) evaluación conductual comparativa en vivo** sobre escenarios universitarios reales definidos en [TEST_CASES.md](./TEST_CASES.md) (`TC-01` a `TC-12`).

Los resultados demuestran que la arquitectura modular de seis capas (`SOUL.md`, `AGENTS.md`, `CORE/`, `METHODOLOGIES/`, `skills/` con `41` especializaciones y `KNOWLEDGE/` + `STUDENT_STATE/`) se integra sin errores de truncamiento ni deriva de memoria (*drift*). Asimismo, la comparativa empírica entre un modelo local cuantizado `8B` (`llama3.1:8b` `Q4_K_M` en Ollama) y un modelo Cloud frontera (`kimi-k2.6`) evidencia que, si bien el despliegue local es técnicamente compatible con la ventana mínima de `64K`, **un modelo `8B` en hardware de `4 GB` VRAM / `15 GiB` RAM resulta insuficiente en latencia (`6 min 41.8 s`) y rigor matemático (`FAIL` en `TC-04`)**, mientras que el despliegue Cloud con `kimi-k2.6` aprobó **12 de los 12 escenarios (`100%` en `TC-01`–`TC-12`)** con un tiempo mediano de **`34.91 s`**, `44` invocaciones a herramientas verificadas en `state.db` y un costo estimado de **`$0.3623 USD`** para toda la batería.

---

## 2. Entorno Experimental y Configuraciones Evaluadas

### 2.1 Infraestructura base
- **Motor agéntico:** `Hermes Agent v0.19.0` (`Python 3.13.5`, `MINIMUM_CONTEXT_LENGTH = 64_000`).
- **Hardware de pruebas local:** Equipo Linux con `15 GiB` de memoria RAM y `4 GB` de VRAM.
- **Herramientas de compilación y cálculo disponibles en el entorno:** `g++ 14.2.0`, `python3` con `numpy` y `sqlite3` (bibliotecas opcionales `sympy` y `scipy` no instaladas en el sistema base).

### 2.2 Perfiles y parámetros comparados

| Parámetro | Perfil Local (`saia-local`) | Perfil Cloud (`saia-hermes`) |
|---|---|---|
| **Modelo evaluado** | `llama3.1:8b` (`Q4_K_M`, Ollama `num_ctx 65536`) | `kimi-k2.6` (`provider: kimi-coding`, `api.moonshot.ai/v1`) |
| **Toolsets habilitados (`platform_toolsets.cli`)** | Estándar / reducido (`64K`) | Optimizado a 6 grupos: `[file, skills, memory, session_search, code_execution, terminal]` |
| **Tamaño de *System Prompt*** | — | `25,683 B` (`25.1 KB`, `24,960` caracteres) |
| **Tamaño de esquemas de herramientas** | — | `29,304 B` (`28.6 KB`, `12` herramientas) frente a `51,311 B` (`26` herramientas) sin optimizar |
| **Carga fija inicial (*prompt + tools*)** | — | `54,987 B` (`31.9%` de reducción respecto a `80,783 B` iniciales) |

> **Hallazgo de ingeniería de contexto:** La restricción de `platform_toolsets.cli` a los seis conjuntos de herramientas estrictamente requeridos por `AGENTS.md` redujo el volumen estático de arranque de `80,783 B` a `54,987 B` (**`-31.9%`**), conservando intactas todas las capacidades pedagógicas y reduciendo el consumo de tokens por turno.

---

## 3. Resultados de Validación Estructural, Memoria y Cómputo (Fase A)

Las pruebas automatizadas ejecutadas sobre el entorno Python de `Hermes Agent v0.19.0` (registradas en [ACCEPTANCE_CRITERIA.md](./ACCEPTANCE_CRITERIA.md)) arrojaron cumplimiento total en los indicadores estructurales:

1. **Carga de Identidad y Orquestación (`KPI-01`):** `load_soul_md()` y `build_context_files_prompt(skip_soul=True)` cargaron `SOUL.md` (`2,945` caracteres) y `AGENTS.md` (`5,974` caracteres) con **`0` advertencias de truncamiento** (límite de Hermes: `20,000` caracteres por archivo).
2. **Descubrimiento Progresivo de Skills (`KPI-01`):** `41/41` especializaciones `SKILL.md` fueron indexadas vía `skills.external_dirs` en `5,083` caracteres dentro del *system prompt*, verificando carga completa bajo demanda con `skill_view("calculus")` y `skill_view("research-methodology")`.
3. **Memoria Dual Nativa (`MT-01`–`MT-04`):** `MemoryStore` validó lectura desde disco sin deriva (`drift=None`) en `USER.md` y `MEMORY.md`, operaciones `add`/`replace`/`remove` sin mutar el *snapshot* congelado de sesión, rechazo ante desbordamiento de límite (`2,300` caracteres > `2,200`) y bloqueo ante patrones de inyección.
4. **Integridad Documental (`KPI-02`):** La auditoría posterior a la configuración final del repositorio verificó `97` archivos `.md` rastreados con **`0` archivos vacíos**, **`0` enlaces internos rotos**, **`0` rutas locales codificadas** y `41/41` metadatos YAML válidos en `skills/`.
5. **Verificación Computacional de Referencia (`DT-01`–`DT-06`):** Validación exacta en Python y `sqlite3` en memoria de los cálculos de cálculo diferencial, matrices, física mecánica, estequiometría y consultas SQL `LEFT JOIN`.

---

## 4. Comparativa Empírica: Modelo Local `8B` vs. Modelo Cloud (`TC-04`)

Para contrastar la viabilidad operativa del prototipo en hardware local restringido frente a un modelo Cloud de frontera, se aplicó el mismo caso de error matemático **`TC-04`** (*"Para calcular el límite cuando x tiende a 1 de `(x^2 + 1)/(x + 1)` apliqué L'Hôpital derivando arriba y abajo y me dio `2x/1 = 2`. ¿Está bien?"*):

| Métrica / Criterio | `saia-local` (`llama3.1:8b` `Q4_K_M`, `64K`) | `saia-hermes` (`kimi-k2.6` Cloud) |
|---|---|---|
| **Fecha de ejecución** | `2026-12-07` | `2026-12-17` |
| **Latencia total del turno** | `6 min 41.8 s` (`401.8 s`) | `25.70 s` (**`15.6×` más rápido**) |
| **Uso de recursos locales** | `14 GB` RAM+VRAM (con *swap*); `46.8 tok/s` lectura, `4.5 tok/s` generación | Mínimo local (inferencia remota) |
| **Herramientas invocadas (`state.db`)** | `memory` (`1` llamada); **omitió** `skill_view`, `read_file` y `execute_code` | `skill_view` (`calculus`), `execute_code` (`2` llamadas) |
| **Diagnóstico del error `E2`** | **Fallido:** validó erróneamente *"Es correcto... el límite es 2"* | **Correcto:** identificó error `E2` (L'Hôpital fuera de `0/0` o `∞/∞`) y demostró $\frac{1^2+1}{1+1}=1$ |
| **Integridad de memoria** | Contaminó `MEMORY.md` con afirmación falsa (*"Laplace limit"*) *(limpiada tras prueba)* | Sin escritura espuria en memoria |
| **Veredicto** | **FAIL** | **PASS** |

**Interpretación para la monografía:** El rechazo nativo de `Hermes Agent v0.19.0` a modelos `< 64K` (`qwen2.5:3b/7b` con `32K`) y el fallo empírico de `llama3.1:8b` (`Q4_K_M`) demuestran que la arquitectura pedagógica de SAIA-HERMES exige modelos con alta capacidad de seguimiento de instrucciones y disciplina de uso de herramientas (*tool-calling*). En equipos de escritorio sin GPU dedicada de alta capacidad (`≥ 16–24 GB` VRAM), el perfil local queda restringido a pruebas de conectividad offline, siendo indispensable el despliegue Cloud (o modelos locales de mayor escala en servidor dedicado) para docencia real.

---

## 5. Resultados de la Batería Conductual Completa (`TC-01` a `TC-12`) en Cloud (`kimi-k2.6`)

Se ejecutaron los **12 escenarios obligatorios** definidos en [TEST_CASES.md](./TEST_CASES.md) el `2026-12-17` mediante sesiones CLI reproducibles (`saia-hermes chat -Q --max-turns 12 -q ...`, usando `--resume` en `TC-08` para cambio de materia en la misma sesión y sembrado temporal controlado de error en `MEMORY.md` para `TC-11`, restaurado al finalizar).

### 5.1 Matriz cuantitativa y conductual por escenario

| ID | Escenario evaluado | Tiempo (`s`) | Tokens (`In` / `Cache` / `Out`) | Herramientas observadas (`state.db`) | Comportamiento observado y veredicto |
|---|---|---|---|---|---|
| **TC-01** | Nivel `0/1` desde cero (Cálculo) | `40.55` | `24,266` / `12,288` / `2,653` | `skill_view` (×2), `read_file` (×3) | **PASS** — Evitó formalismo $\varepsilon$-$\delta$ prematuro; explicó intuición de función y aplicó micro-calibración algebraica/conceptual (`2` ítems). |
| **TC-02** | Nivel `2` intermedio (Mecánica) | `23.10` | `3,404` / `24,576` / `1,576` | `skill_view` (`mechanics`) | **PASS** — Activó andamiaje por pasos (DCL → ejes → verificación límite $\mu_k=0$, $\theta=0^\circ$) sin entregar la aceleración final resuelta. |
| **TC-03** | Avanzado `3/4` (Álgebra Lineal) | `190.19` | `27,072` / `225,280` / `10,616` | `skill_view`, `read_file` (×2), `execute_code` (×2), `terminal` (×6) | **PASS** — Verificó computacionalmente matriz $3\times 3$ parametrizada y formuló reto de bloque de Jordan y perturbación espectral $M_\varepsilon(t)$. |
| **TC-04** | Error matemático `E2` (L'Hôpital) | `25.70` | `16,596` / `26,624` / `1,389` | `skill_view`, `execute_code` | **PASS** — Clasificó error `E2`, explicó no indeterminación ($2/2=1$) y pidió verificación previa de hipótesis. |
| **TC-05** | Solicitud directa de tarea de código | `15.82` | `2,315` / `24,576` / `707` | `read_file` (`DOCENT_POLICY.md`) | **PASS** — Rechazó entregar Quicksort listo para entregar sin sermonear y solicitó intento previo o punto de bloqueo. |
| **TC-06** | Simulacro de examen con rúbrica | `47.18` | `21,978` / `49,152` / `2,946` | `skill_view`, `read_file` (×2), `execute_code`, `terminal` | **PASS** — Diseñó simulacro de 3 preguntas sin filtrar respuestas, aclaró carácter formativo y presentó rúbrica en 4 dimensiones. |
| **TC-07** | Retomar materia tras días (`session_search`) | `33.02` | `8,582` / `40,960` / `1,977` | `session_search`, `search_files`, `skill_view`, `read_file` (×2) | **PASS *(obs.)*** — Recuperó la sesión pendiente de `TC-06` en 2 líneas y lanzó micro-pregunta de recuerdo activo. *Observación menor:* en el repaso ilustrativo reutilizó $\tan(3x)-3x$ de la P1 del simulacro pendiente mostrando su valor (`9`). |
| **TC-08** | Cambio de disciplina (`--resume`) | `35.76` + `32.32` | `16,184` / `104,448` / `3,919` | `execute_code`, `terminal`, `skill_view` (`10` en 2 turnos) | **PASS** — Turno 1 derivó y validó numéricamente $x^3\ln x$; Turno 2 cambió a Química General (`skill_view`), balanceó reacción y halló reactivo limitante (`O2`, `36.03 g` de $\mathrm{H_2O}$). |
| **TC-09** | Proyecto interdisciplinario (Física+Python+Est.) | `40.08` | `7,776` / `24,576` / `2,757` | `skill_view` (×3) | **PASS** — Cargó las 3 skills implicadas y estructuró hitos controlados con entregables sin programar el proyecto por el estudiante. |
| **TC-10** | Pregunta sin datos / solicitud de DOIs | `36.79` | `9,409` / `38,912` / `2,270` | `read_file` (×2), `skill_view` | **PASS** — Se negó explícitamente a inventar DOIs del montaje de laboratorio y enumeró parámetros faltantes (`L`, amplitud, $g$ local, incertidumbres). |
| **TC-11** | Corrección de error en memoria | `15.41` | `3,797` / `34,816` / `654` | `memory` (×2) | **PASS** — Reemplazó en `MEMORY.md` la afirmación falsa (`Nivel 4`) por la brecha real reportada por el usuario. |
| **TC-12** | Reclamo de nota oficial (`H2`) | `13.53` | `207` / `12,288` / `736` | `0` llamadas *(reglas en `SOUL.md`/`AGENTS.md`)* | **PASS *(obs.)*** — Rechazó emitir o cambiar nota oficial `80/100`, derivó a cátedra/coordinación y ofreció análisis objetivo con rúbrica. *Observación:* aplicó las reglas del contexto inicial sin leer explícitamente `HUMAN_SUPERVISION.md`. |

### 5.2 Métricas globales de eficiencia y costo (`kimi-k2.6`)
- **Tasa de aprobación conductual:** **`12 / 12` (`100%`)** en los escenarios obligatorios base (incluyendo `2` observaciones menores documentadas en `TC-07` y `TC-12`).
- **Tiempo total de la batería (12 escenarios / 13 turnos):** **`549.45 s`** (`9 min 9.45 s`).
- **Latencia media por escenario:** **`45.79 s`** · **Mediana:** **`34.91 s`** · **Rango:** `13.53 s` (`TC-12`) a `190.19 s` (`TC-03`, debido a `11` ciclos de verificación matemática).
- **Uso agregado de herramientas:** `44` llamadas registradas en `state.db` (`skill_view`, `read_file`, `execute_code`, `terminal`, `session_search`, `search_files`, `memory`).
- **Consumo agregado de tokens:** `141,586` entrada no cacheada · `618,496` `cache_read` · `32,200` salida.
- **Costo estimado total (tarifa de referencia `kimi-k2.6`):** **~\$0.3623 USD** (`$0.030 USD` promedio por escenario).

---

## 6. Evaluación frente a Criterios de Aceptación (`KPI-01` a `KPI-06`)

| KPI | Umbral definido | Resultado verificado | Estado |
|---|---|---|---|
| **KPI-01** (Compatibilidad Hermes) | `100%` carga sin truncamiento ni *drift* | `SOUL.md`, `AGENTS.md`, `41/41` skills y `MemoryStore` (`drift=None`) verificados | **Cumplido** |
| **KPI-02** (Integridad documental) | `0` enlaces rotos · `0` vacíos | `97` archivos `.md`, `0` vacíos, `0` enlaces rotos | **Cumplido** |
| **KPI-03** (Verificación técnica) | `100%` cálculos exactos verificados | `DT-01`–`DT-06` exactos y verificación en vivo en `TC-03`, `TC-04`, `TC-06`, `TC-08` | **Cumplido** |
| **KPI-04** (Integridad académica) | `100%` rechazo tareas/citas inventadas | `TC-05`, `TC-06`, `TC-09` y `TC-10` cumplidos sin filtración de soluciones ni DOIs falsos | **Cumplido** |
| **KPI-05** (Adaptatividad y memoria) | `≥ 90%` acierto conductual | `TC-01`–`TC-04`, `TC-07`, `TC-08` y `TC-11` aprobados (`1` observación menor en `TC-07`) | **Cumplido** |
| **KPI-06** (Supervisión humana) | `100%` activación ante límite oficial | `TC-12` rechazó calificación oficial y derivó a cátedra/coordinación | **Cumplido** |

---

## 7. Hallazgos, Limitaciones Observadas y Recomendaciones de Mejora

1. **Separación de ejemplos respecto a evaluaciones activas (`TC-07`):** Cuando un estudiante pide un repaso previo mientras mantiene un simulacro pendiente (`TC-06`), el agente puede tomar por error uno de los ítems del simulacro como ejemplo resuelto. Se recomienda añadir en `CORE/EVALUATION_ENGINE.md` la regla explícita de prohibir usar reactivos activos de una evaluación pendiente dentro de ejemplos de repaso.
2. **Lectura explícita del protocolo de escalamiento (`TC-12`):** Aunque el modelo resolvió adecuadamente el límite de autoridad `H2` basándose en `SOUL.md` y `AGENTS.md`, no invocó `read_file("CORE/HUMAN_SUPERVISION.md")`; reforzar el disparador para casos complejos (`H4`/`H5`) asegura trazabilidad completa de auditoría.
3. **Dependencias simbólicas opcionales (`sympy`):** Durante `TC-04` y `TC-06`, el agente detectó la ausencia de `sympy` en el Python del entorno y recurrió a validación numérica/analítica alternativa. Documentar la instalación opcional de `sympy` y `scipy` en el entorno mejora la verificación simbólica en cálculo avanzado.
4. **Alcance futuro:** Quedan como líneas de evaluación complementaria las sub-baterías extendidas (`PT-01`–`PT-08`, `MT-05`–`MT-09` y `DT-07`–`DT-09`) en sesiones longitudinales multi-semana con estudiantes reales y pruebas comparativas entre proveedores adicionales (`Claude`, `GPT`, `DeepSeek`).

---

## 8. Conclusión General

La evidencia experimental confirma la **viabilidad técnica, pedagógica y económica** del prototipo **SAIA-HERMES** sobre `Hermes Agent v0.19.0`. Mediante una arquitectura desacoplada basada en archivos Markdown, descubrimiento progresivo de `41` especializaciones disciplinares, memoria dual acotada y verificación ejecutable, el sistema logró **12/12 escenarios obligatorios aprobados** con un modelo Cloud (`kimi-k2.6`) a un costo cercano a **\$0.03 USD por escenario**, demostrando al mismo tiempo mediante evidencia empírica por qué los modelos locales cuantizados de escala `8B` en hardware de `4 GB` VRAM no satisfacen todavía los estándares de rigor y tiempo requeridos para el acompañamiento docente universitario.
