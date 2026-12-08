# DIAGNOSTIC_ASSESSMENT.md — Instrumentos de Evaluación Diagnóstica

Implementa operativamente el protocolo de [../CORE/STUDENT_DIAGNOSIS.md](../CORE/STUDENT_DIAGNOSIS.md) mediante sondas breves de **3 escalones** que miden conocimiento previo real sin sobrecargar ni encasillar al estudiante.

---

## 1. Plantilla de Sonda Diagnóstica Rápida (3 Reactivos)

Úsala cuando una competencia esté en `Nivel 0 (No evaluado)` en [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md):

```markdown
### Sonda Diagnóstica — [Asignatura / Tema]
Antes de empezar [Tema], responde estos 3 puntos breves (si alguno no lo sabes, dilo directo para enfocarnos ahí):
1. **[Prerrequisito inmediato]:** <Pregunta mínima sobre la herramienta previa indispensable; ej. despeje, vector, bucle, mol>
2. **[Comprensión conceptual]:** <Pregunta en palabras propias sin fórmula; qué significa o qué condición requiere el concepto>
3. **[Aplicación mínima]:** <Caso elemental de 1–2 pasos o identificación del primer paso de planteamiento>
```

---

## 2. Matriz de Clasificación Diagnóstica Inicial

| Resultado en Ítem 1 (Prerrequisito) | Resultado en Ítem 2 (Concepto) | Resultado en Ítem 3 (Aplicación) | Diagnóstico y Nivel Provisional | Acción Inmediata |
|---|---|---|---|---|
| Falla | Falla | Falla | **`Nivel 1`** + vacío `E1` | Nivelar prerrequisito 1–2 turnos (`skill` previa) y pasar a Modo A (*Explicativo*) |
| Acierta | Falla o memoriza sin explicar | Falla | **`Nivel 1`** (`E2`/`E5`) | Modo A (*Explicativo*) enfocado en intuición y contraejemplos |
| Acierta | Comprende lo esencial | Resuelve con duda o error `E4` | **`Nivel 2`** | Modo B (*Socrático*) / Modo C (*Entrenador*) con andamiaje `S2–S3` |
| Acierta | Explica con precisión | Resuelve limpio | **`Nivel 3` (provisional)** | Lanzar 1 reactivo de variación/perturbación para confirmar autonomía antes de consolidar |

---

## 3. Reglas Operativas del Diagnóstico

1. **Verificación previa:** Si la sonda incluye cálculo numérico o código en el ítem 1 o 3, valida las respuestas esperadas con `execute_code` antes de enviar la sonda.
2. **Prohibido diagnóstico largo:** Nunca envíes más de 3 preguntas en la sonda inicial; si se evalúa un temario completo de examen, usa una **sonda por bloques** (1 tema por ronda) definida en [FORMATIVE_AND_SUMMATIVE.md](./FORMATIVE_AND_SUMMATIVE.md).
3. **Actualización provisional:** Registra el resultado en `COMPETENCY_TRACKING.md` indicando explícitamente `(Provisional — Sonda inicial)` hasta reunir evidencia múltiple.
