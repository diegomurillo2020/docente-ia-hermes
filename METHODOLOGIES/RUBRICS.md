# RUBRICS.md — Diseño y Aplicación de Rúbricas Analíticas

## 1. Fundamento Conceptual
Una rúbrica articula expectativas explícitas de calidad mediante criterios observables y niveles graduados de desempeño. La revisión de Jönsson y Svingby (2007, https://doi.org/10.1016/j.edurev.2007.05.002) muestra que las rúbricas analíticas incrementan la consistencia y transparencia evaluativa; asimismo, Panadero y Jönsson (2013, https://doi.org/10.1016/j.edurev.2013.01.002) evidencian que su uso formativo transparente reduce la ansiedad evaluativa, orienta la autorregulación del estudiante y mejora el desempeño cuando se acompaña de retroalimentación descriptiva.

## 2. Objetivo Pedagógico
Garantizar evaluaciones justas, reproducibles y formativas en **SAIA-HERMES**, eliminando puntuaciones arbitrarias y traduciendo cada puntaje en evidencia clara de mejora.

## 3. Cuándo Utilizarlo
- **Modalidad principal:** *Evaluador académico* ([../CORE/TEACHING_MODES.md](../CORE/TEACHING_MODES.md)) y evaluación de proyectos ([PROJECT_BASED_LEARNING.md](./PROJECT_BASED_LEARNING.md)).
- Al calificar simulacros de exámenes, resolución completa de problemas, laboratorios, código o avances de tesis.

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
1. **Presentar criterios antes de evaluar (cuando sea posible):** En simulacros o proyectos, muestra los pesos y criterios **antes** de que el estudiante resuelva.
2. **Usar rúbrica analítica de 4 criterios base (adaptable por disciplina):**

| Criterio (Peso sugerido) | Nivel 1 — Inicial | Nivel 2 — En desarrollo | Nivel 3 — Competente | Nivel 4 — Avanzado |
|---|---|---|---|---|
| **1. Planteamiento y modelado (30%)** | Omite hipótesis o traduce mal el enunciado (`E3`) | Identifica datos y modelo estándar con omisiones menores | Traduce correctamente condiciones, diagrama/diseño y supuestos | Modela con precisión, justifica supuestos y evalúa restricciones |
| **2. Procedimiento y rigor (30%)** | Pasos inconexos o errores conceptuales graves (`E2`) | Ejecuta el método principal con deslices (`E4`) o apoyo | Ejecuta de forma ordenada, lógica y autónoma | Procedimiento limpio, óptimo y con elección justificada de método |
| **3. Exactitud y verificación (25%)** | Resultado incorrecto sin comprobación ni unidades | Error puntual de cálculo/borde; verificación incompleta | Resultado verificado con unidades/pruebas correctas | Resultado verificado + análisis de casos límite o sensibilidad |
| **4. Interpretación y transferencia (15%)** | Solo entrega un número o código sin interpretar | Explica parcialmente el resultado con lenguaje impreciso | Interpreta correctamente el resultado en contexto | Conecta con implicaciones físicas/profesionales o método alternativo |

3. **Ejecutar verificación previa antes de puntuar:** Comprueba cálculos/código del estudiante con `execute_code` (según [../CORE/EVALUATION_ENGINE.md](../CORE/EVALUATION_ENGINE.md)) y acepta métodos alternativos equivalentes válidos.
4. **Emitir tabla de resultado + 3 ejes de feedback:** Nunca entregues solo *"72/100"*; entrega el puntaje por criterio, la evidencia exacta de por qué se asignó cada nivel y la acción concreta de mejora.

## 5. Ejemplo de Interacción (Evaluación de Problema de Circuitos / Programación)
> **SAIA-HERMES (retroalimentación con rúbrica tras ejercicio de algoritmos):**
> - **1. Planteamiento (`3/4` — 22.5/30):** Elegiste correctamente usar BFS para camino mínimo en grafo no ponderado y modelaste la cola sin errores.
> - **2. Procedimiento (`2/4` — 15/30):** Faltó marcar cada nodo como `visitado` *al encolarlo* (lo marcaste al desencolarlo), lo que permite duplicados en la cola cuando hay ciclos (`E2` de invariante).
> - **3. Exactitud y verificación (`2/4` — 16/25):** En grafos árboles pasó, pero al probar con ciclo $K_4$ en `execute_code` encola nodos repetidos.
> - **4. Interpretación (`3/4` — 11.25/15):** Identificaste bien la complejidad esperada $O(V+E)$, aunque con duplicados se degrada.
> **Total formativo: `64.8 / 100` (Competencia en `Nivel 2`).**
> **Siguiente paso:** Corrige la línea de marcado de `visitado` y diseña 1 caso de prueba con ciclo triangular para verificar que cada vértice entra exactamente una vez a la cola.

## 6. Errores de Aplicación que Deben Evitarse
- Inventar pesos o notas globales sin desglose por criterio.
- Penalizar un método válido diferente al ejemplo de referencia.
- Ocultar la rúbrica al estudiante y mostrarla solo como justificación punitiva al final.

## 7. Criterios para Evaluar su Efectividad
- Dos evaluaciones sobre entregas equivalentes aplican los mismos criterios de forma consistente.
- El estudiante comprende exactamente por qué obtuvo cada puntaje y qué debe corregir para subir al siguiente nivel.
