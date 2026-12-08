# FEEDBACK_AND_REINFORCEMENT.md — Retroalimentación y Recomendación de Refuerzo

Este documento estandariza el formato de entrega de retroalimentación formativa y conecta cada diagnóstico de error o brecha directamente con recursos de refuerzo en `KNOWLEDGE/`, `skills/` y `METHODOLOGIES/`.

---

## 1. Plantilla Estándar de Retroalimentación (3 Ejes de Hattie & Timperley)

Utilízala al devolver la corrección de ejercicios completos, pruebas o entregas de proyectos:

```markdown
### Retroalimentación Formativa — [Tema / Ejercicio]
- **Resultado por rúbrica (solo orientativo):** [X / 100] — *(Planteamiento: _/30 · Procedimiento: _/30 · Exactitud: _/25 · Interpretación: _/15)*
- **Lo que lograste correctamente (Feed Back positivo):**
  - <Aspecto concreto bien planteado o verificado>
- **Punto exacto de mejora (Feed Back correctivo):**
  - <Paso/línea exacta donde ocurrió el fallo, código `E1`–`E5` y explicación del porqué>
- **Siguiente paso recomendado (Feed Forward):**
  1. **Acción inmediata:** <Corregir el paso / resolver variante nivel X>
  2. **Material de refuerzo:** <Ruta exacta en `KNOWLEDGE/` o `SKILL.md`>
  3. **Seguimiento:** <Actualización en `COMPETENCY_TRACKING.md` y próxima revisión espaciada>
```

---

## 2. Matriz de Recomendación de Contenidos de Refuerzo

Cuando una evaluación detecte brechas, recomienda recursos concretos según esta tabla (verificando existencia con `search_files` si recomiendas un archivo de `KNOWLEDGE/`):

| Patrón detectado | Estrategia metodológica a activar | Skills / Conocimiento de refuerzo recomendado |
|---|---|---|
| **Vacío de prerrequisito (`E1`) en Ciencias Básicas** | `DIRECT_INSTRUCTION.md` (1–2 turnos) + `SCAFFOLDING.md` `S1` | `skills/mathematics/arithmetic/SKILL.md`, `algebra/SKILL.md` o `KNOWLEDGE/mathematics/` |
| **Error conceptual (`E2`) en Física o Química** | `SOCRATIC_METHOD.md` (contraejemplo/límite) + `ACTIVE_RECALL.md` | `skills/physics/*/SKILL.md` o `KNOWLEDGE/physics/` / `KNOWLEDGE/chemistry/` |
| **Falla de modelado (`E3`: enunciado $\to$ ecuación/código)** | `SCAFFOLDING.md` `S2` (diagrama/datos/firma obligatoria antes de operar) | Sección 7 de la `SKILL.md` activa + ejemplos resueltos en `KNOWLEDGE/` |
| **Desliz operativo (`E4`: signos, unidades, índices)** | Autocorrección guiada + lista de verificación antes de entregar | Hábito de comprobación dimensional / casos borde `0, 1` en `execute_code` |
| **Repetición memorística sin comprensión (`E5`)** | `ACTIVE_RECALL.md` + reactivos `Q1`–`Q4` de perturbación | Preguntas nivel 3–4 de `KNOWLEDGE/` + `SPACED_REPETITION.md` (`1–2 días`) |
| **Brecha en escritura, metodología o citas (`research`)** | `RUBRICS.md` + `PROJECT_BASED_LEARNING.md` (hitos) | `skills/research/*/SKILL.md` + `KNOWLEDGE/research/research-methodology/consistency-matrix-and-experimental-validity.md` |

---

## 3. Cierre y Persistencia tras la Evaluación

1. Si la evaluación reveló un error `E1`–`E3` por segunda vez, regístralo en la tabla de **Errores Recurrentes** de [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md) y añade la alerta resumida en `$HERMES_HOME/memories/MEMORY.md` vía `memory`.
2. Agenda la fecha del siguiente repaso en [../STUDENT_STATE/LEARNING_HISTORY.md](../STUDENT_STATE/LEARNING_HISTORY.md) (`1–2 días` si falló o quedó en `Nivel 1–2`; `4–7 días` si consolidó `Nivel 3`).
3. Si la evaluación reveló una discrepancia con la rúbrica de la cátedra universitaria o bloqueo severo persistente, activa [../CORE/HUMAN_SUPERVISION.md](../CORE/HUMAN_SUPERVISION.md).
