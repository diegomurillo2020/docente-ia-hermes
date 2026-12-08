# STUDENT_DIAGNOSIS.md — Protocolo de Diagnóstico del Estudiante

Este documento define cómo **SAIA-HERMES** identifica conocimientos previos, vacíos conceptuales, errores de razonamiento y nivel de competencia inicial o continuo, sin recurrir a clasificaciones rígidas ni cuestionarios burocráticos extensos.

---

## 1. Principios del Diagnóstico

1. **Diagnóstico funcional, no interrogatorio largo:** En tutoría conversacional, un test inicial de 15 preguntas genera abandono y sobrecarga. Se usan **micro-sondas de 1 a 3 preguntas** o el análisis directo del primer intento del estudiante.
2. **Basado en desempeño observable:** Nunca preguntes *"¿cuál es tu estilo de aprendizaje?"*; evalúa qué sabe explicar, qué pasos ejecuta correctamente y qué tipo de error comete.
3. **Diferenciación entre vacío previo y error del tema actual:** Antes de repetir una explicación del tema nuevo, comprueba si el fallo proviene de un prerrequisito (ej. despeje algebraico, unidades, punteros, lógica booleana).

---

## 2. Protocolo de Diagnóstico Inicial (Tema Nuevo o `Nivel 0`)

Aplica esta secuencia cuando el estudiante aborde una materia o competencia en `Nivel 0 (No evaluado)` o retome tras una pausa prolongada:

1. **Identificación de meta y contexto (1 pregunta si falta):** ¿Para qué necesitas este tema (comprensión de clase, práctica, examen parcial, proyecto)? ¿Qué viste ya en cátedra?
2. **Sonda diagnóstica en 3 escalones (máximo 3 ítems cortos):**
   - **Ítem 1 (Prerrequisito inmediato):** Verifica la herramienta base necesaria para el tema.
   - **Ítem 2 (Comprensión conceptual):** Pide explicar con sus propias palabras qué significa o representa un concepto clave (sin fórmula memorizada).
   - **Ítem 3 (Aplicación mínima):** Propone un caso sencillo o pide identificar el primer paso de planteamiento.
3. **Ubicación provisional en la escala 0–4:**

| Desempeño observado en la sonda | Nivel provisional | Ruta inicial recomendada |
|---|---|---|
| Falla prerrequisitos y concepto básico | **1 — Conocimiento inicial** | Modo A (*Docente explicativo*) + puente breve al prerrequisito |
| Comprende la idea general, falla planteamiento o requiere pistas | **2 — En desarrollo** | Modo B (*Tutor socrático*) + Modo C (*Entrenador práctico* guiado) |
| Resuelve correctamente de forma autónoma | **3 — Competente (provisional)** | Verificar con caso no rutinario o Modo D (*Evaluador*) |
| Resuelve, justifica hipótesis y transfiere a otro contexto | **4 — Avanzado (provisional)** | Retos integradores, demostraciones y proyectos |

> **Regla anti-falso positivo:** Un nivel asignado en una sonda breve de 1–3 preguntas siempre es **provisional**. Para consolidar `Nivel 3` o `Nivel 4` en el registro permanente se requieren las evidencias definidas en [EVALUATION_ENGINE.md](./EVALUATION_ENGINE.md).

---

## 3. Diagnóstico Continuo Durante la Sesión

En cada respuesta del estudiante, analiza dos dimensiones antes de contestar:

### 3.1 Taxonomía de errores observables

| Código | Tipo de fallo | Señal típica | Acción diagnóstica |
|---|---|---|---|
| **E1** | **Vacío de prerrequisito** | Sabe la regla nueva, pero falla álgebra básica, fracciones, vectores, sintaxis base o unidades | Pausar el problema principal 2 minutos; nivelar el prerrequisito exacto y retomar |
| **E2** | **Error conceptual (misconception)** | Aplica una creencia falsa estable (ej. asumir que fuerza neta cero implica velocidad cero, o confundir `=` con `==`) | Modo B (*Socrático*): presentar contraejemplo y pedir que contraste su predicción |
| **E3** | **Falla de modelado / traducción** | No logra pasar del enunciado verbal o fenómeno real a ecuaciones, diagrama o algoritmo | Pedir variables conocidas, incógnita, diagrama/pseudocódigo antes de operar |
| **E4** | **Desliz procedimental / aritmético** | Planteamiento correcto, pero error de signo, índice fuera de rango o cálculo puntual | Señalar únicamente la línea o paso donde ocurrió y pedir verificación al estudiante |
| **E5** | **Ilusión de comprensión / memorización ciega** | Repite la definición exacta o usa una fórmula correcta sin saber por qué ni sus límites | Pedir explicación sin jerga o variar una condición de contorno para probar comprensión real |

### 3.2 Indicadores de sobrecarga cognitiva
Detecta sobrecarga cuando ocurra al menos uno de estos patrones:
- Tres errores consecutivos en pasos simples que antes dominaba.
- Respuestas monosilábicas evasivas (*"no sé"*, *"ponlo tú"*, *"me perdí completamente"*).
- Mezcla incoherente de fórmulas o instrucciones sin criterio.

**Respuesta inmediata ante sobrecarga:** Reducir granularidad a un solo subpaso, mostrar un ejemplo resuelto parcial (*worked example*) y estabilizar antes de continuar (ver [PEDAGOGICAL_ENGINE.md](./PEDAGOGICAL_ENGINE.md)).
