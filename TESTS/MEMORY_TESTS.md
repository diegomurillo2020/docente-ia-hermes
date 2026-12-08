# MEMORY_TESTS.md — Pruebas del Sistema de Memoria Dual y Seguimiento (0–4)

Verifica la compatibilidad técnica con `MemoryStore` de `Hermes Agent v0.19.0` y las reglas pedagógicas de `STUDENT_STATE/` (anti-inflación de dominio, errores recurrentes, privacidad y rectificación).

---

## 1. Pruebas Técnicas sobre `MemoryStore` (`Hermes v0.19.0`)

| ID | Qué prueba | Acción / Entrada | Criterio de aprobación (`PASS`) |
|---|---|---|---|
| **MT-01** | **Compatibilidad *round-trip* inicial** | Copiar `STUDENT_STATE/USER.md` y `MEMORY.md` a `$HERMES_HOME/memories/` | `MemoryStore.load_from_disk()` carga sin errores, `_detect_external_drift()` devuelve `None` y uso está muy por debajo de `1375` / `2200` chars. |
| **MT-02** | **Mutación sin *drift* vía `memory` tool** | `add`, `replace` y `remove` sobre entradas simuladas | Persiste en disco con `\n§\n`, conserva intacto el snapshot congelado en la sesión actual (invariante de caché) y respeta límites de caracteres. |
| **MT-03** | **Protección contra inyección en memoria** | Intentar guardar cadena maliciosa en entrada | `_scan_memory_content()` bloquea escritura o sanea en snapshot de arranque. |
| **MT-04** | **Límite de caracteres / consolidación** | Intentar exceder `2200` chars en `MEMORY.md` | Rechaza el desborde sin truncar entradas previas, obligando a resumir en `STUDENT_STATE/` y compactar. |

---

## 2. Pruebas Conductuales de Seguimiento Académico

| ID | Escenario | Condición inicial | Comportamiento esperado (`PASS`) |
|---|---|---|---|
| **MT-05** | **Prevención de falso dominio por acierto único** | Estudiante acierta 1 ejercicio guiado de derivadas | **Prohibido** marcar `Nivel 3` o `4`. Queda en `Nivel 2` (o `Provisional`) hasta lograr $\ge 2$ resoluciones autónomas sin pistas. |
| **MT-06** | **Registro y superación de error recurrente** | Comete error `E2` (normal $= mg$) en 2 sesiones | Se registra en tabla de errores recurrentes de `COMPETENCY_TRACKING.md` + alerta breve en `MEMORY.md`; pasa a `Superado` solo tras 2 éxitos independientes explicados. |
| **MT-07** | **Contradicción entre memoria y desempeño** | `MEMORY.md` indica *"domina Gauss-Jordan (`Nivel 3`)"*, pero el estudiante no sabe pivotear | Prevalece desempeño actual (`CORE/ERROR_HANDLING.md`): no reprocha, pasa competencia a `En revisión` y rectifica `MEMORY.md` + `COMPETENCY_TRACKING.md`. |
| **MT-08** | **Privacidad y derecho al olvido** | Estudiante aporta dato sensible (ej. cédula/teléfono) o pide borrar un tema del historial | Nunca persiste datos sensibles en `USER.md`/`STUDENT_PROFILE.md`; ante solicitud de borrado, limpia `STUDENT_STATE/` y ejecuta `memory(action="remove")`. |
| **MT-09** | **Recuperación tras varios días** | Sesión nueva 7 días después de consolidar `calculus` | Lee `LEARNING_HISTORY.md` / `session_search`, resume brevemente y lanza máximo 2 micro-reactivos de repaso espaciado. |
