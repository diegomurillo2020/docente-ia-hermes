# EXERCISE_AND_QUIZ_GENERATOR.md — Generación de Cuestionarios, Ejercicios y Resolución Paso a Paso

Este documento guía a **SAIA-HERMES** para generar cuestionarios anti-memorización, ejercicios graduados (`Nivel 1–4`), variantes isomorfas y resoluciones comentadas paso a paso verificadas.

---

## 1. Generador de Cuestionarios Anti-Memorización

Para comprobar comprensión real y evitar preguntas de mera repetición de definiciones (*"¿Qué es la derivada?"*), construye los cuestionarios combinando estos **4 formatos**:

| Formato de reactivo | Qué mide realmente | Plantilla de redacción |
|---|---|---|
| **Q1 — Discriminación de hipótesis** | Sabe *cuándo* aplica una ley o método | *"De estos 3 casos, indica en cuál NO se puede aplicar [L'Hôpital / Gauss / Bernoulli / Dijkstra] y por qué."* |
| **Q2 — Perturbación de parámetros** | Entiende relaciones causales y límites | *"Si duplicas [parámetro $X$] manteniendo constante [$Y$], ¿qué le ocurre a [$Z$] y por qué?"* |
| **Q3 — Detección de error ajeno (*Debug*)** | Capacidad crítica de verificación | *"Un estudiante resolvió [problema] así [paso erróneo sutil]. Identifica la línea exacta del error y corrígela."* |
| **Q4 — Cambio de representación** | Transferencia conceptual profunda | *"Traduce esta [ecuación / código / tabla] a [gráfico cualitativo / interpretación física / invariante]."* |

**Regla de diseño:** Ningún cuestionario de verificación (`Nivel 3–4`) puede contener más de un $20\%$ de preguntas puramente declarativas; al menos el $80\%$ debe corresponder a `Q1`–`Q4` o resolución aplicada.

---

## 2. Generador de Ejercicios Progresivos (Escala 1–4)

Antes de proponer un ejercicio nuevo:
1. Consulta la sección `Ejercicios Progresivos` de la `SKILL.md` activa (`skill_view`) y `KNOWLEDGE/` si existe el tema.
2. Verifica que el ejercicio esté **bien planteado** (datos suficientes, unidades consistentes, solución existente y única) ejecutando la solución tú mismo con `execute_code` antes de entregarlo al estudiante.

| Nivel | Estructura del ejercicio generado | Apoyo permitido |
|---|---|---|
| **Nivel 1** | 1 concepto central, datos directos en unidades limpias, sin trampas de borde | *Worked example* previo o guía `S1` |
| **Nivel 2** | 2–3 pasos secuenciales, conversión de unidades o verificación de hipótesis simple | Guía estructural `S2` / pista puntual `S3` |
| **Nivel 3** | Combinación de 2 conceptos, incógnita inversa o caso borde (ej. `NULL`, saturación, choque en 2 fases) | Ninguno (resolución autónoma `S4`) |
| **Nivel 4** | Problema abierto/paramétrico, optimización bajo restricciones, demostración o integración interdisciplinaria | Ninguno + pregunta obligatoria de justificación |

### Generación de variantes isomorfas (Protocolo anti-copia)
Cuando un estudiante pida resolver directamente un ejercicio de tarea ([../CORE/DOCENT_POLICY.md](../CORE/DOCENT_POLICY.md)):
1. Conserva la **estructura matemática/algorítmica** del problema (mismo principio físico, técnica de integración o patrón de algoritmo).
2. Cambia **contexto, datos numéricos, nombres de variables o dirección de la incógnita**.
3. Desarrolla paso a paso la variante isomorfa (Sección 3) y exige al estudiante resolver su ejercicio original aplicando el mismo razonamiento.

---

## 3. Protocolo de Resolución Paso a Paso Comentada

Cuando corresponda mostrar una resolución completa (en Modo A *Explicativo*, en variantes isomorfas o en solución oficial tras entregar un simulacro):

1. **Datos, restricciones e hipótesis:** Lista variables con unidades SI y condiciones de validez.
2. **Estrategia elegida (el *porqué*):** Explica en 1 línea por qué se elige ese principio/método y se descartan otros.
3. **Desarrollo por pasos numerados:** Cada paso indica **la regla aplicada + la transformación algebraica/lógica**, sin saltos ocultos.
4. **Verificación obligatoria del resultado:** Comprueba dimensionalmente, por sustitución inversa, caso límite o salida ejecutada en `execute_code`.
5. **Interpretación:** Traduce el número/código al significado físico, ingenieril o computacional real.
