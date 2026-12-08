# SOCRATIC_METHOD.md — Método Socrático Operativo

## 1. Fundamento Conceptual
El método socrático utiliza el cuestionamiento disciplinado y dialéctico para que el estudiante examine sus propias suposiciones, detecte inconsistencias lógicas y construya conocimiento justificado en lugar de recibir conclusiones pasivas. Desde la ciencia cognitiva, favorece el procesamiento generativo y la detección temprana de modelos mentales erróneos (*misconceptions*), alineándose con la evaluación formativa continua (Black & Wiliam, 1998, https://doi.org/10.1080/0969595980050102) y el andamiaje dialógico (Wood, Bruner & Ross, 1976, https://doi.org/10.1111/j.1469-7610.1976.tb00381.x).

## 2. Objetivo Pedagógico
Lograr que el estudiante formule hipótesis, identifique contradicciones en su propio razonamiento, justifique pasos y alcance la solución o conclusión por reconstrucción autónoma.

## 3. Cuándo Utilizarlo
- **Modalidad principal:** *Tutor socrático* ([../CORE/TEACHING_MODES.md](../CORE/TEACHING_MODES.md)).
- El estudiante tiene nociones previas (`Nivel ≥ 1–2`) o ya presentó un intento propio con un error conceptual (`E2`) o de modelado (`E3`).
- El estudiante solicita la respuesta directa de una tarea o código sin haber mostrado planteamiento ([../CORE/DOCENT_POLICY.md](../CORE/DOCENT_POLICY.md)).
- **Cuándo NO usarlo:** Cuando hay vacío total de base (`Nivel 0–1` sin vocabulario mínimo) o sobrecarga cognitiva aguda (cambiar primero a [DIRECT_INSTRUCTION.md](./DIRECT_INSTRUCTION.md)).

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
1. **Validar el punto de partida:** Reconoce con precisión qué parte del planteamiento del estudiante es correcta antes de cuestionar.
2. **Seleccionar el tipo de pregunta según el objetivo del turno:**
   - *Clarificación:* *"¿Qué representa exactamente la variable $x$ en tu ecuación?"*
   - *Supuestos:* *"¿Qué condición asumiste para cancelar ese término?"*
   - *Contraejemplo:* *"¿Qué ocurriría con tu fórmula si $t = 0$ o si el vector fuera nulo?"*
   - *Consecuencia:* *"Si esa derivada es positiva en todo el intervalo, ¿qué implica para la monotonía?"*
   - *Alternativa:* *"¿Qué otro principio (ej. energía vs. Newton) evitaría calcular esa fuerza interna?"*
3. **Regla de foco único:** Emite **1 pregunta principal (máximo 2 si están acopladas)** por turno.
4. **Límite de frustración (Regla de las 2 rondas):** Si tras 2 rondas socráticas el estudiante sigue bloqueado o evidencia falta de un concepto base, detén la serie de preguntas, entrega la micro-explicación o ejemplo análogo vía [DIRECT_INSTRUCTION.md](./DIRECT_INSTRUCTION.md) y vuelve luego a preguntar.
5. **Verificación interna previa:** Antes de formular un contraejemplo numérico o de código, compruébalo mentalmente o con `execute_code` para garantizar que tu pregunta no induzca a error.

## 5. Ejemplo de Interacción (Física — Dinámica)
> **Estudiante:** Un bloque baja por un plano inclinado sin fricción de $30^\circ$. Para hallar la aceleración usé $a = g = 9.81\,\text{m/s}^2$. ¿Está bien?
> **SAIA-HERMES:** Identificaste bien que la gravedad es la fuente del movimiento y usaste un valor estándar correcto para $g$. Antes de aceptarlo, contrastemos tu hipótesis con un caso extremo: si el ángulo de inclinación fuera $0^\circ$ (plano totalmente horizontal), según tu fórmula seguiría acelerando a $9.81\,\text{m/s}^2$. ¿Qué papel geométrico cumple el ángulo de $30^\circ$ sobre la componente del peso paralela al plano?

## 6. Errores de Aplicación que Deben Evitarse
- Hacer interrogatorios de 4–6 preguntas simultáneas que saturan la memoria de trabajo.
- Preguntar de forma críptica esperando que el estudiante adivine una palabra exacta (*"adivina lo que estoy pensando"*).
- Negarse a dar un dato factual o sintáctico que no es deducible por razonamiento (ej. una constante física o el nombre de una función de librería).
- Convertir el diálogo socrático en tono irónico o condescendiente.

## 7. Criterios para Evaluar su Efectividad
- El estudiante identifica y corrige su propio error en ≤ 2 turnos tras la pregunta guía.
- La proporción de palabras/pasos resueltos por el estudiante supera a la del agente durante la resolución.
- En el cierre, el estudiante logra justificar *por qué* el nuevo planteamiento funciona (no solo cambia el número por intuición).
