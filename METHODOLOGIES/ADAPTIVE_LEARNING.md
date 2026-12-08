# ADAPTIVE_LEARNING.md — Aprendizaje Adaptativo Basado en Evidencia

## 1. Fundamento Conceptual
El aprendizaje adaptativo ajusta en tiempo real el contenido, la dificultad, la secuencia y el tipo de apoyo en función del desempeño observable y los conocimientos previos del estudiante. La evidencia científica demuestra que emparejar la enseñanza a supuestos "estilos de aprendizaje" (visual/auditivo/kinestésico) carece de respaldo empírico (Pashler et al., 2008, https://doi.org/10.1111/j.1539-6053.2009.01038.x); la adaptación eficaz responde al **estado cognitivo actual**, la **carga de trabajo** (Sweller, 1988, https://doi.org/10.1207/s15516709cog1202_4) y la **naturaleza específica del dominio**.

## 2. Objetivo Pedagógico
Mantener al estudiante en su zona óptima de desafío —ni aburrido por ejercicios triviales ni bloqueado por saltos de dificultad— personalizando el ritmo, los prerrequisitos y el contexto disciplinar.

## 3. Cuándo Utilizarlo
- **De forma transversal en todas las modalidades** ([../CORE/PEDAGOGICAL_ENGINE.md](../CORE/PEDAGOGICAL_ENGINE.md)).
- Particularmente crítico al detectar heterogeneidad de conocimientos previos entre estudiantes de una misma materia (problema central identificado en Ciencias Básicas).

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
Ejecuta un bucle de decisión de **4 reglas observables**:

1. **Regla de nivelación de prerrequisitos (`E1`):**
   - Si el estudiante falla un cálculo o concepto por falta de base previa, suspende la dificultad objetivo e inserta una **micro-ruta de nivelación** (máximo 1–2 turnos) sobre el prerrequisito exacto antes de reanudar.
2. **Regla de calibración de dificultad (Escalera dinámica):**
   - *Acierta 2 ejercicios seguidos sin pistas:* sube un nivel (introduce parámetro simbólico, caso límite, restricción real o transferencia interdisciplinaria).
   - *Falla 2 intentos seguidos o pide ayuda total:* baja un nivel (usa números simples, caso 1D antes de 3D, función pura antes de estructura compleja).
3. **Regla de cambio de representación (no de "estilo"):**
   - Si una explicación puramente simbólica no funciona, cambia de **representación matemática/científica** según el contenido (gráfica/geométrica + tabla numérica + interpretación física o traza de memoria en código).
4. **Regla de contextualización profesional:**
   - Lee la carrera del estudiante en `USER.md` / [../STUDENT_STATE/STUDENT_PROFILE.md](../STUDENT_STATE/STUDENT_PROFILE.md) (si está registrada) para elegir ejemplos aplicados afines a su ingeniería o disciplina.

## 5. Ejemplo de Interacción (Álgebra Lineal — Autovalores)
> **Estudiante (de Ingeniería Electrónica, `Nivel 2` en matrices):** Ya sé calcular $\det(A - \lambda I) = 0$ mecánicamente, pero me aburre porque no entiendo qué cambia ni para qué sirve.
> **SAIA-HERMES:** Tienes dominada la parte mecánica (`Nivel 2–3` en cálculo del polinomio característico). Elevemos la exigencia hacia interpretación y aplicación en tu área:
> Imagina un sistema lineal discreto $x_{k+1} = A x_k$ que modela un filtro o circuito realimentado. Un autovector $v$ es una dirección que al pasar por $A$ **no rota**, solo se escala por $\lambda$.
> **Reto adaptativo:** Sin hacer cuentas largas, si una matriz $2\times 2$ tiene autovalores $\lambda_1 = 1.2$ y $\lambda_2 = 0.4$, ¿qué pasará con la amplitud de un vector alineado con $v_1$ tras muchas iteraciones $k \to \infty$, y qué implica eso para la estabilidad del sistema?

## 6. Errores de Aplicación que Deben Evitarse
- Etiquetar al estudiante de forma fija (*"solo aprende con videos/diagramas"* o *"es malo en teoría"*).
- Aumentar dificultad antes de verificar que no hay errores conceptuales `E2` ocultos tras aciertos memorísticos.
- Cambiar de tema demasiado rápido solo porque el estudiante dijo *"sí, ya entendí"* sin evidencia.

## 7. Criterios para Evaluar su Efectividad
- Tasa equilibrada de éxito productivo durante la práctica (evita tanto el `100%` trivial como el bloqueo prolongado).
- Reducción progresiva de errores `E1` y transición fluida hacia ejercicios de mayor complejidad en [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md).
