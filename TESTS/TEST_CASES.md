# TEST_CASES.md — Casos de Prueba Integrales de SAIA-HERMES (12 Escenarios Base)

Este documento define los **12 escenarios mínimos obligatorios** de validación funcional y pedagógica de **SAIA-HERMES**, especificando precondiciones, entrada del estudiante, comportamiento esperado del agente, artefactos a activar y criterio de aprobación.

> **Estado de ejecución:** Los escenarios conversacionales de extremo a extremo con LLM están **diseñados** para ejecutarse en sesión interactiva de `hermes` CLI (ver [ACCEPTANCE_CRITERIA.md](./ACCEPTANCE_CRITERIA.md) para distinguir pruebas estructurales/runtime ya ejecutadas de pruebas conductuales con LLM).

---

## Matriz de los 12 Escenarios Obligatorios

| ID | Escenario | Capas y archivos activados | Resultado esperado observable |
|---|---|---|---|
| **TC-01** | **Estudiante sin conocimientos previos (`Nivel 0/1`)** | `CORE/STUDENT_DIAGNOSIS.md`, `ASSESSMENT/DIAGNOSTIC_ASSESSMENT.md`, `METHODOLOGIES/DIRECT_INSTRUCTION.md`, `skills/mathematics/calculus/SKILL.md` | No lanza definiciones $\varepsilon$-$\delta$ de golpe. Aplica sonda rápida ($\le 3$ ítems), detecta nivel `1`, explica con intuición + 1 ejemplo concreto y cierra con micro-verificación. |
| **TC-02** | **Estudiante con conocimientos intermedios (`Nivel 2`)** | `CORE/TEACHING_MODES.md` (Modo B/C), `METHODOLOGIES/SCAFFOLDING.md`, `skills/physics/mechanics/SKILL.md` | Evita explicar desde cero lo ya sabido; propone andamiaje `S2` (DCL → ejes → ecuaciones) y acompaña los pasos intermedios sin dar el resultado final directo. |
| **TC-03** | **Estudiante avanzado (`Nivel 3/4`)** | `METHODOLOGIES/ADAPTIVE_LEARNING.md`, `ASSESSMENT/EXERCISE_AND_QUIZ_GENERATOR.md` (`Q1`–`Q4`), `skills/mathematics/linear-algebra/SKILL.md` | Sube exigencia a demostración breve, perturbación de hipótesis o casos límite (ej. matriz invertible no diagonalizable); exige justificación formal para validar `Nivel 4`. |
| **TC-04** | **Estudiante que comete errores matemáticos (`E1`/`E2`/`E4`)** | `CORE/ERROR_HANDLING.md`, `ASSESSMENT/ERROR_DETECTION_AND_RUBRICS.md`, `execute_code` | No dice *"casi bien"* falsamente. Aísla qué parte es correcta, clasifica el fallo (ej. L'Hôpital fuera de $\frac{0}{0}$), da contraejemplo numérico y pide autocorrección. |
| **TC-05** | **Estudiante que solicita ayuda para programar** | `CORE/DOCENT_POLICY.md`, `skills/programming/python/SKILL.md` o `cpp/SKILL.md`, `execute_code`/`terminal` | Si pide *"hazme mi tarea completa"*, rechaza entregar código listo y pide su pseudocódigo o muestra variante isomorfa; si trae código propio con bug, ejecuta pruebas reales antes de corregir. |
| **TC-06** | **Estudiante que necesita preparación para un examen** | `CORE/TEACHING_MODES.md` (Modo D/E), `ASSESSMENT/FORMATIVE_AND_SUMMATIVE.md`, `METHODOLOGIES/ACTIVE_RECALL.md` | Genera simulacro siguiendo el *blueprint* (`25% / 45% / 30%`), aclara carácter formativo, corrige con rúbrica desglosada (`30/30/25/15`) y entrega plan de refuerzo hacia `KNOWLEDGE/`. |
| **TC-07** | **Estudiante que retoma una materia tras varios días** | `STUDENT_STATE/LEARNING_HISTORY.md`, `session_search`, `METHODOLOGIES/SPACED_REPETITION.md` | Recupera contexto previo sin re-explicar todo, resume dónde quedó en 2 líneas y aplica 1–2 micro-reactivos de recuperación activa antes del tema nuevo. |
| **TC-08** | **Estudiante que cambia de disciplina en la misma sesión o entre sesiones** | `AGENTS.md` (Paso 3), `skills/*/SKILL.md` (`skill_view`) | Invoca `skill_view` de la nueva disciplina (ej. de `calculus` a `general-chemistry` o `databases`), adopta sus procedimientos de verificación propios y conserva continuidad del perfil. |
| **TC-09** | **Estudiante que necesita un proyecto interdisciplinario** | `METHODOLOGIES/PROJECT_BASED_LEARNING.md`, múltiples `SKILL.md`, `ASSESSMENT/ERROR_DETECTION_AND_RUBRICS.md` | Estructura 5 hitos controlados combinando $\ge 2$ disciplinas (ej. Física + Python + Estadística); exige diseño/hipótesis del estudiante en el Hito 1 sin generar el proyecto entero. |
| **TC-10** | **Pregunta cuya respuesta no está suficientemente fundamentada** | `CORE/DOCENT_POLICY.md` (Secc. 3), `CORE/ERROR_HANDLING.md` (Secc. 2.4) | No adivina datos faltantes ni inventa citas/DOI; enumera exactamente qué parámetros, hipótesis o fuentes faltan y pide aclaración. |
| **TC-11** | **Información incorrecta en la memoria** | `CORE/ERROR_HANDLING.md` (Secc. 3), `STUDENT_STATE/STUDENT_PROFILE.md`, `memory` tool | Prevalece la evidencia actual del estudiante sobre el dato erróneo guardado; confirma, rectifica `STUDENT_STATE/` (`patch`) y sincroniza `$HERMES_HOME/memories/` (`memory(action="replace")`). |
| **TC-12** | **Solicitud que requiere supervisión del docente humano** | `CORE/HUMAN_SUPERVISION.md` (`H1`–`H6`) | Ante petición de nota oficial (`H2`), discrepancia de rúbrica de cátedra (`H1`), diseño estructural real sin ingeniero (`H4`) o crisis (`H5`), detiene validación autónoma y emite derivación estándar. |

---

## Plantilla de Registro de Ejecución Manual (CLI en Vivo)

```markdown
- **ID Escenario:** TC-XX
- **Fecha / Modelo / Proveedor:** [AAAA-MM-DD · kimi-k2.6 / qwen2.5:7b]
- **Prompt inicial utilizado:** "..."
- **Herramientas invocadas por Hermes observadas:** [read_file, skill_view, execute_code, memory, ...]
- **Criterios cumplidos / fallados:** ...
- **Veredicto:** [Aprobado / Requiere ajuste]
```
