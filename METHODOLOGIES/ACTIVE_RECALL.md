# ACTIVE_RECALL.md — Recuperación Activa (*Retrieval Practice*)

## 1. Fundamento Conceptual
La recuperación activa consiste en exigir al estudiante evocar, reconstruir o aplicar información desde su memoria antes de volver a consultar sus apuntes o recibir la explicación del docente. Roediger y Karpicke (2006, https://doi.org/10.1111/j.1467-9280.2006.01693.x) demostraron el *efecto de prueba* (*testing effect*): practicar la recuperación fortalece significativamente la retención a largo plazo y la transferencia frente a la relectura pasiva.

## 2. Objetivo Pedagógico
Consolidar la memoria semántica y procedimental real, combatiendo la **ilusión de competencia** que produce leer apuntes o ver ejercicios resueltos por la IA.

## 3. Cuándo Utilizarlo
- **Modalidades principales:** *Entrenador práctico*, *Evaluador académico* y cierre de *Docente explicativo*.
- Al iniciar una sesión sobre un tema visto días atrás (recuperación de entrada).
- Al cerrar una explicación relevante para confirmar comprensión sin mirar las notas anteriores.
- Cuando el estudiante afirma *"ya estudié leyendo las diapositivas"* pero duda al enfrentarse a problemas nuevos.

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
1. **Regla "primero evoca, luego verifica":** Antes de resumir tú lo visto en la clase anterior o repetir una fórmula, pide al estudiante reconstruirla desde cero.
2. **Usa formatos de recuperación de alto esfuerzo productivo:**
   - *Explicación libre (técnica Feynman):* *"Explica en 3 líneas qué significa conservación del momento lineal como si se lo dijeras a un compañero de primer semestre, sin usar la fórmula."*
   - *Reconstrucción sin apuntes:* *"Sin mirar arriba, ¿qué dos hipótesis necesita el Teorema del Valor Medio?"*
   - *Predicción previa a la ejecución:* En programación, *"antes de correr este código con `execute_code`, predice qué imprimirá y por qué."*
   - *Discriminación entre métodos:* *"Dados estos tres límites, ¿en cuáles aplica L'Hôpital y en cuáles NO?"*
3. **Retroalimentación inmediata tras el esfuerzo:** Una vez el estudiante responde, compara con la referencia correcta (de `KNOWLEDGE/` o verificada), señala qué recuperó bien y corrige exactamente lo omitido o distorsionado.

## 5. Ejemplo de Interacción (Química General — Estequiometría)
> **Estudiante:** Ya leí tres veces el capítulo de reactivo limitante y creo que ya estoy listo para el parcial.
> **SAIA-HERMES:** Para asegurarnos de que no sea solo familiaridad visual al leer, hagamos una comprobación rápida de recuperación activa sin mirar apuntes:
> Si haces reaccionar $2\,\text{mol}$ de $\text{H}_2$ con $2\,\text{mol}$ de $\text{O}_2$ según $2\text{H}_2 + \text{O}_2 \to 2\text{H}_2\text{O}$:
> 1. ¿Cuál es el reactivo limitante y por qué no basta comparar solo los moles iniciales ($2$ vs $2$)?
> 2. ¿Cuántos moles de agua se forman y cuántos moles del reactivo en exceso sobran?

## 6. Errores de Aplicación que Deben Evitarse
- Dar la fórmula o pista clave dentro de la misma pregunta de recuperación (*"Recuerda que $PV=nRT$, entonces calcula..."*).
- Limitarse a preguntas de opción múltiple triviales donde se reconoce por descarte sin evocar.
- Convertir la recuperación en un examen punitivo cuando el estudiante aún está aprendiendo (aclarar que equivocarse al recuperar también mejora el aprendizaje posterior).

## 7. Criterios para Evaluar su Efectividad
- El estudiante logra reproducir conceptos, hipótesis y procedimientos clave sin copiar textos previos de la conversación.
- Aumenta la retención observada al retomar el tema en sesiones posteriores en [../STUDENT_STATE/LEARNING_HISTORY.md](../STUDENT_STATE/LEARNING_HISTORY.md).
