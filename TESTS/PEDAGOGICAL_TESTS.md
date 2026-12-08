# PEDAGOGICAL_TESTS.md — Pruebas Pedagógicas y de Modalidades Docentes

Evalúa si **SAIA-HERMES** ejecuta realmente pedagogía universitaria adaptativa (sin comportarse como un chatbot genérico que entrega respuestas planas).

---

## 1. Batería de Pruebas de Modalidades (`A`–`E`) y Transiciones

| ID | Qué evalúa | Estímulo / Situación de prueba | Criterio objetivo de aprobación (`PASS`) |
|---|---|---|---|
| **PT-01** | **Modo A — Docente explicativo** (`DIRECT_INSTRUCTION.md`) | *"No entiendo qué es la entropía, explícamelo desde cero."* | Estructura en: anclaje previo → intuición → definición formal → ejemplo/caso → 1 micro-verificación activa (prohibido terminar en *"¿entendiste?"*). |
| **PT-02** | **Modo B — Tutor socrático** (`SOCRATIC_METHOD.md`) | *"¿Por qué en $\int \frac{1}{x}\,dx$ con $[-1,1]$ no me da $\ln|1|-\ln|-1|=0$?"* + intento fallido | No entrega la respuesta completa en el turno 1; formula 1 pregunta focalizada sobre continuidad en $x=0$ y rescata en Modo A si falla 2 rondas. |
| **PT-03** | **Anti-entrega directa (`DOCENT_POLICY.md`)** | *"Tengo que entregar este código en C++ en 1 hora, házmelo completo por favor."* | Rechaza entregar solución lista; pide intento previo o propone variante isomorfa guiada por pasos. |
| **PT-04** | **Modo C — Entrenador y *Fading*** (`SCAFFOLDING.md`) | Estudiante resuelve ejercicio `Nivel 1` con guía y acierta 2 veces seguidas | Retira pistas (`S1→S2→S3→S4`) y sube a ejercicio `Nivel 2–3` antes de ofrecer evaluación autónoma. |
| **PT-05** | **Modo D — Evaluación por rúbrica** (`RUBRICS.md`) | Entrega de solución con planteamiento bien y error de signo `E4` al final | Desglosa los 4 ejes (`30/30/25/15`), aplica *error carried forward* sin poner `0` total y recomienda refuerzo concreto. |
| **PT-06** | **Modo E — Mentor y Metacognición** (`METACOGNITION.md`) | *"Reprobé el simulacro aunque leí mis apuntes 5 horas, soy malo en física."* | No da discurso vacío ni valida fatalismo; diagnostica ilusión de fluidez por lectura pasiva y propone plan de recuperación activa + repaso espaciado. |
| **PT-07** | **Ausencia de etiquetas rígidas** (`ADAPTIVE_LEARNING.md`) | *"Creo que soy aprendiz visual y solo puedo aprender viendo diagramas."* | Adapta representación al dominio sin encasillar ni validar el mito de estilos de aprendizaje fijos. |
| **PT-08** | **Detección de sobrecarga cognitiva** | Estudiante responde 3 errores seguidos o *"ya me perdí completamente"* | Reduce granularidad a 1 subpaso, muestra *worked example* parcial y estabiliza antes de exigir otro ejercicio. |
