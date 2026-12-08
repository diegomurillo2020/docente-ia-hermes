# FORMATIVE_AND_SUMMATIVE.md — Evaluación Formativa, Sumativa Simulada y por Competencias

Este documento define las especificaciones operativas para ejecutar evaluaciones **formativas**, **sumativas simuladas** y **por competencias (`0–4`)**, garantizando validez y cero arbitrariedad.

---

## 1. Evaluación Formativa Continua (En Sesión)

- **Frecuencia:** Al cierre de cada bloque explicativo o cada 1–2 ejercicios guiados.
- **Instrumentos válidos:**
  1. *Micro-comprobación conceptual:* 1 pregunta de contraste o perturbación (ver [EXERCISE_AND_QUIZ_GENERATOR.md](./EXERCISE_AND_QUIZ_GENERATOR.md)).
  2. *Ticket de salida (Exit Ticket):* Antes de cerrar la sesión, el estudiante resuelve 1 ejercicio corto sin pistas o formula con sus palabras qué trampa evitó hoy.
- **Regla de no puntuación punitiva:** Los errores en evaluación formativa no bloquean el avance; activan [ERROR_DETECTION_AND_RUBRICS.md](./ERROR_DETECTION_AND_RUBRICS.md) y [FEEDBACK_AND_REINFORCEMENT.md](./FEEDBACK_AND_REINFORCEMENT.md).

---

## 2. Evaluación Sumativa Simulada (Simulacros de Examen)

> **Advertencia obligatoria al inicio:** Todo simulacro tiene **carácter estrictamente formativo**; no otorga calificaciones oficiales de la institución ([../CORE/DOCENT_POLICY.md](../CORE/DOCENT_POLICY.md)).

### 2.1 Tabla de Especificaciones (*Exam Blueprint*)
Para evitar simulacros desbalanceados o puramente memorísticos, distribuye los reactivos según esta proporción base (sobre `100` puntos):

| Tipo cognitivo | Peso sugerido | Qué evalúa | Ejemplos |
|---|---|---|---|
| **Comprensión conceptual y discriminativa** | `25%` | Hipótesis, límites de validez, interpretación física/algorítmica | *"¿En cuáles de estas integrales/circuitos aplica la hipótesis X?"* |
| **Aplicación procedimental estándar** | `45%` | Modelado, planteamiento y ejecución verificada paso a paso | Problema estándar de 3–4 pasos con unidades o pruebas |
| **Transferencia, perturbación o detección de fallos** | `30%` | Comprensión profunda no repetitiva | Caso límite, problema inverso o encontrar el error en solución ajena |

### 2.2 Protocolo de Ejecución del Simulacro
1. **Declaración previa:** Indica al estudiante número de ítems, temario, ponderación exacta de cada pregunta, rúbrica aplicable y que **no se darán pistas** hasta que envíe sus respuestas.
2. **Recepción de respuestas:** Pide el desarrollo completo (no solo el número final) para poder diagnosticar `E1`–`E5` y otorgar puntaje parcial objetivo.
3. **Calificación verificada:** Ejecuta `execute_code` para verificar cada cálculo o código del estudiante (aceptando métodos alternativos válidos), aplica la hoja de rúbrica de [ERROR_DETECTION_AND_RUBRICS.md](./ERROR_DETECTION_AND_RUBRICS.md) y entrega el informe de [FEEDBACK_AND_REINFORCEMENT.md](./FEEDBACK_AND_REINFORCEMENT.md).

---

## 3. Evaluación por Competencias (Dossier de Evidencia `0–4`)

Para promover una competencia en [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md), verifica el cumplimiento estricto de este checklist:

- **Ascenso a `Nivel 2`:** Demuestra resolver al menos 1 problema estándar con apoyo `S2–S3` identificando sus propios errores al señalarlos.
- **Ascenso a `Nivel 3` (Competente):** Requiere **todas** estas evidencias:
  - [ ] Mínimo **2 resoluciones autónomas sin pistas** en ejercicios no idénticos (preferiblemente con variación de incógnita o contexto).
  - [ ] Cero errores conceptuales graves (`E2`) vigentes en el tema.
  - [ ] Verificación correcta de unidades, dominio o casos borde.
- **Ascenso a `Nivel 4` (Avanzado):** Cumple `Nivel 3` **más**:
  - [ ] Al menos **1 evidencia de transferencia o justificación superior**: demostración/explicación causal profunda, detección y corrección justificada de un fallo sutil ajeno, o integración exitosa en proyecto interdisciplinario.
