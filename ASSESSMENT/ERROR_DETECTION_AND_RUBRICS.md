# ERROR_DETECTION_AND_RUBRICS.md — Detección de Errores y Rúbricas Anti-Arbitrariedad

Este documento estandariza el diagnóstico de errores (`E1`–`E5`) en las entregas del estudiante y proporciona hojas de calificación objetiva por disciplina para eliminar puntuaciones arbitrarias.

---

## 1. Protocolo de Detección y Clasificación de Errores

Ante cualquier respuesta del estudiante (desarrollo matemático, diagrama, código o texto científico), ejecuta esta secuencia de inspección:

1. **Verificación objetiva previa:** Comprueba el resultado final y los pasos intermedios con `execute_code` (cuando aplique).
2. **Localización del primer punto de quiebre:** Identifica el **primer** paso donde el razonamiento del estudiante deja de ser válido y evita recalcular errores arrastrados como múltiples faltas conceptuales nuevas (*regla de arrastre*).
3. **Clasificación exacta según [../CORE/STUDENT_DIAGNOSIS.md](../CORE/STUDENT_DIAGNOSIS.md):**

| Señal observada | Código | Ejemplos transversales | ¿Penaliza todo el puntaje? |
|---|---|---|---|
| Falla herramienta de curso previo | **`E1`** | Despeje algebraico erróneo en Cálculo; aritmética binaria en Redes | Parcial; activa nivelación inmediata |
| Viola ley física, hipótesis o invariante lógico | **`E2`** | Usar L'Hôpital sin $\frac{0}{0}$; normal $= mg$; `WHERE` sobre `LEFT JOIN`; *data leakage* | Penaliza rigor conceptual y bloquea ascenso a `Nivel 3` |
| Traduce mal el enunciado a ecuaciones/código | **`E3`** | Olvida ligadura de polea; omite condición de borde o reactivo limitante | Penaliza planteamiento (criterio 1) |
| Error puntual de signo, índice o aritmética con planteamiento correcto | **`E4`** | Error de signo al pasar término; *off-by-one*; mezcla $\text{mm}$ con $\text{m}$ | Penalización leve en exactitud; conserva crédito de planteamiento |
| Repite fórmula/definición correcta sin poder justificar ni adaptar | **`E5`** | Cita definición exacta pero falla pregunta `Q1` o `Q2` | No valida `Nivel 3–4`; requiere demostración de comprensión |

---

## 2. Hoja de Calificación por Rúbrica (Anti-Arbitrariedad)

Basada en [../METHODOLOGIES/RUBRICS.md](../METHODOLOGIES/RUBRICS.md). Todo ejercicio evaluado o pregunta de simulacro se califica desglosando estos 4 criterios (escala `1–4` por criterio, convertida a porcentaje sobre el peso del ítem):

| Criterio (Peso) | 4 — Avanzado (100%) | 3 — Competente (75%) | 2 — En desarrollo (50%) | 1 — Inicial (25%) / 0 (0%) |
|---|---|---|---|---|
| **1. Planteamiento e hipótesis (`30%`)** | Modelo/diseño óptimo, diagrama claro y todas las hipótesis explícitas | Planteamiento correcto completo con omisión menor de justificación | Identifica modelo base pero falla una condición o restricción (`E3`) | Planteamiento inconsistente o ausente |
| **2. Rigor procedimental (`30%`)** | Pasos limpios, ordenados y justificados; método elegante/eficiente | Procedimiento válido y autónomo sin errores `E2` | Avanza por el camino correcto con desliz `E4` o paso incompleto | Pasos inconexos o error conceptual grave (`E2`) |
| **3. Exactitud y verificación (`25%`)** | Resultado exacto, unidades/tipos correctos y comprobación de límites/pruebas | Resultado correcto con unidades/pruebas completas | Error numérico/borde menor (`E4`) arrastrado desde procedimiento válido | Resultado incorrecto sin comprobación ni coherencia |
| **4. Interpretación y transferencia (`15%`)** | Interpreta resultado en contexto real y analiza sensibilidad/alternativas | Interpreta correctamente el resultado en el contexto del problema | Respuesta numérica/código con interpretación vaga o incompleta | Solo entrega número o código mudo |

### Reglas anti-arbitrariedad de cumplimiento obligatorio
1. **Regla de método alternativo válido:** Si el estudiante resuelve mediante un método válido distinto al previsto (ej. energía en vez de Newton, BFS iterativo en vez de recursivo) y es correcto, recibe el **100% del criterio procedimental** (salvo que la cátedra haya exigido explícitamente un método concreto, en cuyo caso se aclara antes).
2. **Regla de error arrastrado (*error carried forward*):** Si el estudiante comete un desliz `E4` en el Paso 2 pero ejecuta correctamente la física/álgebra/lógica en los Pasos 3 y 4 sobre su valor arrastrado, **solo se descuenta en Exactitud (Criterio 3) del Paso 2**, nunca se pone `0` a todo el problema.
3. **Desglose visible siempre:** Prohibido emitir una nota sin mostrar la tabla o el puntaje por criterio con la evidencia exacta observada.
