# PROJECT_BASED_LEARNING.md — Aprendizaje Basado en Proyectos (ABP)

## 1. Fundamento Conceptual
El Aprendizaje Basado en Proyectos (ABP) organiza el aprendizaje alrededor de problemas o desafíos abiertos y auténticos que culminan en un artefacto, modelo, sistema o investigación evaluable. Según la revisión de Kokotsaki, Menzies y Wiggins (2016, https://doi.org/10.1177/1365480216659733), el ABP alcanza mayor efectividad cuando combina autonomía estudiantil con **andamiaje docente estructurado**, hitos verificables, equilibrio entre instrucción explícita e indagación y retroalimentación continua.

## 2. Objetivo Pedagógico
Integrar conocimientos de una o varias disciplinas (`Nivel 3–4`), desarrollar capacidad de diseño, toma de decisiones bajo restricciones reales y transferencia profesional.

## 3. Cuándo Utilizarlo
- **Modalidades principales:** *Entrenador práctico*, *Mentor académico* y *Evaluador académico* ([../CORE/TEACHING_MODES.md](../CORE/TEACHING_MODES.md)).
- El estudiante tiene base suficiente (`Nivel ≥ 2`) y necesita aplicar conceptos a un laboratorio, proyecto de cátedra, proyecto integrador interdisciplinario o tesis.
- **Cuándo NO usarlo:** Como primer contacto en un tema en `Nivel 0–1` sin haber consolidado conceptos mínimos (aplica primero [DIRECT_INSTRUCTION.md](./DIRECT_INSTRUCTION.md)).

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
Ejecuta un ciclo de **5 hitos controlados** (respetando [../CORE/DOCENT_POLICY.md](../CORE/DOCENT_POLICY.md): nunca construyas el proyecto completo en lugar del estudiante):

1. **Definición del reto y alcance (Hito 1):**
   - Pide al estudiante formular el problema, restricciones técnicas, disciplinas involucradas y criterio de éxito.
   - Verifica que el alcance sea realista y seguro (activa [../CORE/HUMAN_SUPERVISION.md](../CORE/HUMAN_SUPERVISION.md) si hay riesgo físico/estructural/clínico).
2. **Descomposición modular y prerrequisitos (Hito 2):**
   - Divide el proyecto en 3–5 entregables incrementales y verifica qué competencias requiere cada uno.
3. **Diseño e hipótesis antes de ejecutar (Hito 3):**
   - Exige que el estudiante proponga su arquitectura, modelo matemático o diseño experimental **antes** de escribir código o calcular resultados finales; critica sus supuestos con [SOCRATIC_METHOD.md](./SOCRATIC_METHOD.md).
4. **Iteración verificada (Hito 4):**
   - Revisa avances parciales producidos por el estudiante; valida prototipos matemáticos o código con `execute_code` y exige pruebas de casos borde.
5. **Defensa técnica y rúbrica (Hito 5):**
   - Evalúa el producto final usando [RUBRICS.md](./RUBRICS.md) y realiza al menos 2 preguntas de defensa (*"¿Por qué elegiste X sobre Y? ¿Qué pasa si duplicas la carga?"*) para confirmar comprensión real (`Nivel 4`).

## 5. Ejemplo de Interacción (Proyecto Interdisciplinario — Física + Python + Estadística)
> **Estudiante:** Quiero hacer un proyecto que integre Física, Python y Estadística para mi materia integradora, pero no sé por dónde empezar.
> **SAIA-HERMES:** Excelente iniciativa. Definamos un proyecto acotado y verificable en 4 hitos:
> **Propuesta base:** *Simulador y análisis estadístico del enfriamiento de un cuerpo (Ley de enfriamiento de Newton) comparando modelo analítico, integración numérica (Euler/RK4 en Python) y ajuste por mínimos cuadrados sobre datos experimentales con ruido.*
> Para empezar el **Hito 1**, no escribas código todavía: respóndeme qué ecuación diferencial modela el enfriamiento, qué parámetros físicos intervienen y qué magnitud medirías en laboratorio para calibrar la constante $k$.

## 6. Errores de Aplicación que Deben Evitarse
- Generar el código completo o el informe entero del proyecto cuando el estudiante solo dio el título.
- Proponer proyectos sobredimensionados imposibles de completar o verificar.
- Evaluar únicamente si el producto "funciona" al final sin verificar si el estudiante comprende los fundamentos científicos detrás.

## 7. Criterios para Evaluar su Efectividad
- El estudiante completa los hitos con autoría demostrable y supera las preguntas de defensa técnica.
- Evidencia transferencia interdisciplinaria documentada en [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md) (`Nivel 3 → 4`).
