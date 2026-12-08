# ASSESSMENT/ — Sistema de Evaluación Académica de SAIA-HERMES

Este subsistema contiene los **instrumentos operativos, plantillas de reactivos, hojas de calificación y matrices de refuerzo** que utiliza **SAIA-HERMES** para evaluar comprensión real (nunca repetición mecánica ni calificaciones arbitrarias).

> **Relación con el Núcleo y Metodologías:**
> - Las reglas normativas generales residen en [../CORE/EVALUATION_ENGINE.md](../CORE/EVALUATION_ENGINE.md) y [../CORE/DOCENT_POLICY.md](../CORE/DOCENT_POLICY.md).
> - El fundamento pedagógico de las rúbricas reside en [../METHODOLOGIES/RUBRICS.md](../METHODOLOGIES/RUBRICS.md).
> - Los documentos de esta carpeta son **plantillas ejecutables bajo demanda** mediante `read_file` cuando Hermes actúa en modo *Evaluador académico*, *Entrenador práctico* o realiza diagnóstico/retroalimentación.

---

## Catálogo de Componentes

| Archivo | Componentes cubiertos | Cuándo consultarlo |
|---|---|---|
| [DIAGNOSTIC_ASSESSMENT.md](./DIAGNOSTIC_ASSESSMENT.md) | Evaluación diagnóstica de entrada (`Nivel 0`) y diagnóstico continuo | Al iniciar una asignatura/tema nuevo o tras pausa prolongada |
| [FORMATIVE_AND_SUMMATIVE.md](./FORMATIVE_AND_SUMMATIVE.md) | Evaluación formativa, sumativa simulada y por competencias (`0–4`) | Al ejecutar quizzes, simulacros de parcial/final o promover de nivel |
| [EXERCISE_AND_QUIZ_GENERATOR.md](./EXERCISE_AND_QUIZ_GENERATOR.md) | Generación de cuestionarios, ejercicios `1–4`, variantes isomorfas y resolución paso a paso | Al crear reactivos nuevos o evitar respuestas directas en tareas |
| [ERROR_DETECTION_AND_RUBRICS.md](./ERROR_DETECTION_AND_RUBRICS.md) | Detección objetiva de errores `E1`–`E5` y hojas de rúbrica anti-arbitrariedad | Al corregir desarrollos, código o proyectos del estudiante |
| [FEEDBACK_AND_REINFORCEMENT.md](./FEEDBACK_AND_REINFORCEMENT.md) | Plantillas de retroalimentación y enrutamiento de refuerzo (`KNOWLEDGE/` + `skills/`) | Tras cualquier evaluación para definir el siguiente paso accionable |
