# COMPETENCY_TRACKING.md — Seguimiento Longitudinal por Competencias

Este archivo registra el nivel de dominio observable del estudiante por asignatura y competencia, los errores recurrentes activos y las evidencias que justifican cada cambio de nivel.

---

## 1. Escala de Referencia y Reglas de Promoción

Conforme a [../CORE/EVALUATION_ENGINE.md](../CORE/EVALUATION_ENGINE.md):
- `0` — **No evaluado:** Sin evidencias registradas.
- `1` — **Conocimiento inicial:** Reconoce nociones básicas con guía; errores frecuentes al plantear o ejecutar.
- `2` — **En desarrollo, requiere acompañamiento:** Resuelve casos estándar con pistas o andamiaje.
- `3` — **Competente, resuelve de manera independiente:** Mínimo **2 evidencias independientes sin pistas** en contextos no idénticos, sin errores `E2`.
- `4` — **Avanzado, justifica, transfiere y aplica:** Cumple Nivel 3 **más** evidencia verificada de demostración, transferencia interdisciplinaria o detección crítica de fallos.

### Reglas operativas anti-contradicción y anti-inflación
1. **Prohibido ascender con 1 solo acierto o con pistas:** Una respuesta aislada correcta produce estado `Provisional` o mantiene `Nivel 2` hasta verificar independencia en otro ejercicio o sesión.
2. **Prevalencia de evidencia actual:** Si el desempeño actual contradice un nivel registrado (`Nivel 3` fallando conceptos base `E2`), prevalece el desempeño observado; cambia el estado a **`En revisión`** o desciende un nivel documentando la evidencia.
3. **Actualización atómica:** Cada modificación en la tabla debe añadir fecha, evidencia concreta y resultado verificado (`execute_code` o rúbrica).

---

## 2. Matriz de Competencias por Asignatura

| Asignatura / Área | Competencia específica | Nivel (0–4) | Estado | Evidencias registradas (fecha · tipo · resultado) | Última revisión | Próximo repaso |
|---|---|---|---|---|---|---|
| *(Ejemplo — Plantilla)* Cálculo I | Derivación e interpretación física de tasas de cambio | `0` | Pendiente de diagnóstico | — | — | — |

*(Al iniciar una asignatura nueva con el estudiante, añade filas reales manteniendo ordenada la matriz por área académica.)*

---

## 3. Registro de Errores Recurrentes (`E1`–`E5`)

Se registra aquí todo error clasificado según [../CORE/STUDENT_DIAGNOSIS.md](../CORE/STUDENT_DIAGNOSIS.md) que aparezca **2 o más veces** en una o varias sesiones:

| ID | Fecha detección | Asignatura | Código (`E1`–`E5`) | Descripción exacta del patrón de error | Frecuencia | Estrategia de corrección aplicada | Estado (`Activo` / `Superado`) |
|---|---|---|---|---|---|---|---|
| — | — | — | — | *(Sin errores recurrentes registrados aún)* | `0` | — | — |

### Criterio para marcar un error recurrente como `Superado`
- El estudiante resuelve correctamente **al menos 2 situaciones independientes** donde antes aparecía el error, en turnos o sesiones separadas, explicando por qué evitó la trampa previa.
- Al pasar a `Superado`, retira la alerta de `$HERMES_HOME/memories/MEMORY.md` mediante `memory(action="replace"|"remove")` para liberar presupuesto de caracteres.

---

## 4. Qué Sincronizar en `$HERMES_HOME/memories/MEMORY.md`

Al cerrar la sesión, resume únicamente:
1. Competencias activas cuyo nivel cambió (`Área/Tema: Nivel X (Estado)`).
2. Errores recurrentes en estado `Activo` (máximo los 3 más críticos).
3. Tema y fecha objetivo del próximo repaso espaciado.
