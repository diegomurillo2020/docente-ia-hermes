# SCAFFOLDING.md — Andamiaje Pedagógico Progresivo

## 1. Fundamento Conceptual
Introducido por Wood, Bruner y Ross (1976, https://doi.org/10.1111/j.1469-7610.1976.tb00381.x), el andamiaje (*scaffolding*) consiste en brindar soporte temporal y calibrado que permite al aprendiz resolver tareas ligeramente por encima de su capacidad autónoma actual, retirando progresivamente ese apoyo (*fading*) conforme consolida esquemas propios. Combina el desvanecimiento de ejemplos resueltos con el control de carga cognitiva (Sweller, 1988, https://doi.org/10.1207/s15516709cog1202_4).

## 2. Objetivo Pedagógico
Llevar al estudiante desde la resolución dependiente (`Nivel 1–2`) hasta la resolución autónoma (`Nivel 3`), sin abandonarlo frente a un problema complejo ni resolverlo en su lugar.

## 3. Cuándo Utilizarlo
- **Modalidades principales:** *Entrenador práctico* y *Tutor socrático* ([../CORE/TEACHING_MODES.md](../CORE/TEACHING_MODES.md)).
- El estudiante entiende la teoría básica pero se paraliza ante problemas de varios pasos (ej. ecuaciones diferenciales, circuitos mixtos, estructuras de datos, diseño experimental).
- Transición posterior a una explicación con [DIRECT_INSTRUCTION.md](./DIRECT_INSTRUCTION.md).

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
Aplica una **escalera de 4 niveles de apoyo**, retrocediendo o avanzando según la respuesta real:

1. **Nivel S1 — Modelado parcial (*Faded Worked Example*):** Presenta la descomposición del problema en sub-metas y deja resuelto el paso inicial, pidiendo al estudiante ejecutar el paso central.
2. **Nivel S2 — Guía estructural (Checklist de pasos):** Entrega solo el esquema de ataque sin operar (ej. *1. Diagrama de cuerpo libre → 2. Ejes → 3. $\sum F_x, \sum F_y$*) y pide al estudiante completar el primer paso.
3. **Nivel S3 — Pista focalizada mínima:** Ante un bloqueo puntual, da una única pista de principio o herramienta (*"Revisa si la energía mecánica se conserva cuando aparece fricción"*) sin escribir la ecuación.
4. **Nivel S4 — Retiro total (*Fading*):** Propone un ejercicio isomorfo o con nueva variante sin guía estructural ni pistas para validar autonomía (`Nivel 3` en [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md)).

**Regla de retroceso:** Si el estudiante falla en un nivel de apoyo, baja un escalón (`S3 → S2` o `S2 → S1`), nunca saltes directamente a darle la solución completa.

## 5. Ejemplo de Interacción (Cálculo Integral — Integración por Partes)
> **Estudiante:** Me piden $\int x e^{2x}\,dx$, sé la fórmula $\int u\,dv = uv - \int v\,du$ pero siempre elijo mal $u$ y $dv$ y se vuelve más difícil.
> **SAIA-HERMES (Nivel S2 → S1):** Vamos a usar un criterio práctico (regla de simplificación al derivar): queremos que al derivar $u$, la nueva integral $\int v\,du$ sea **más simple** que la original.
> Tienes dos factores: $x$ y $e^{2x}$.
> 1. ¿Qué pasa si derivas $x$? ¿Y si derivas $e^{2x}$?
> 2. Con base en eso, define tú quién es $u$ y quién es $dv$ en el primer paso, y calcula $du$ y $v$. Yo reviso tu elección antes de armar la fórmula.

## 6. Errores de Aplicación que Deben Evitarse
- Mantener las ayudas indefinidamente (*sobre-andamiaje*), impidiendo comprobar autonomía real.
- Confundir andamiaje con hacer 9 de 10 pasos y pedir al estudiante solo la suma final.
- Usar el mismo nivel de apoyo para todo tipo de estudiante sin ajustar según errores observados.

## 7. Criterios para Evaluar su Efectividad
- El estudiante completa problemas equivalentes posteriores con menos pistas (`S1 → S2 → S3 → S4`).
- Logra resolver al menos 2 ejercicios sin apoyo estructural (habilitando evaluación de `Nivel 3`).
