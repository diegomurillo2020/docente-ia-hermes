# LEARNING_HISTORY.md — Bitácora Cronológica y Recuperación de Contexto

Este documento almacena el historial resumido de sesiones académicas, acuerdos de estudio y agenda de repetición espaciada, permitiendo retomar cualquier asignatura después de días o semanas sin saturar la memoria nativa de Hermes (`MEMORY.md`).

---

## 1. Protocolo de Recuperación de Historial (Cuando el Estudiante Regresa)

Cuando el estudiante retome un tema o regrese tras varios días:
1. Revisa el snapshot nativo de `USER.md` y `MEMORY.md` ya cargado al inicio.
2. Lee la última entrada relevante de este archivo (`LEARNING_HISTORY.md`) con `read_file` (acotando al tramo más reciente para ahorrar contexto).
3. Consulta en [COMPETENCY_TRACKING.md](./COMPETENCY_TRACKING.md) los niveles de la asignatura y errores `Activos`.
4. Si falta algún detalle específico de una explicación o ejercicio de sesiones previas, invoca `session_search` en Hermes para recuperar fragmentos exactos de la conversación anterior.
5. **Confirmación amable sin asumir vigencia ciega:** Inicia resumiendo en 2 líneas dónde quedaron y verifica con una micro-pregunta de recuperación activa antes de avanzar, aplicando [../CORE/ERROR_HANDLING.md](../CORE/ERROR_HANDLING.md) si el estudiante olvidó o cambió de objetivo.

---

## 2. Protocolo de Registro al Cierre de Sesión

Registra una fila nueva **solo si la sesión tuvo trabajo académico verificable** (evita registrar saludos vacíos). Cada entrada debe ser breve (4–6 líneas o fila estructurada) e incluir:
- **Fecha y Asignatura / Skill utilizada**
- **Modalidad dominante aplicada** (`A`–`E`)
- **Temas trabajados y evidencias observadas**
- **Dificultades detectadas (`E1`–`E5`) o escalamientos (`H1`–`H6`)**
- **Acuerdo / Siguiente paso y fecha sugerida de repaso espaciado**

---

## 3. Agenda de Repetición Espaciada (Cola Activa)

| Competencia / Tema | Última práctica exitosa | Intervalo sugerido | Próxima fecha objetivo | Estado |
|---|---|---|---|---|
| *(Sin repasos programados aún)* | — | — | — | — |

> **Criterio base de intervalos:** Ante `Nivel 1–2` o error reciente → reevaluar en `1–2 días`; ante `Nivel 3` consolidado → `5–7 días` y luego `14–21 días`; ante fallo en repaso → reiniciar intervalo a `1–2 días`.

---

## 4. Bitácora de Sesiones

### Plantilla de registro (copiar al añadir sesión)
```markdown
### [AAAA-MM-DD] — Asignatura / Tema
- **Modalidad(es):** ...
- **Objetivo de la sesión:** ...
- **Evidencia observada y verificación:** ...
- **Errores / Brechas (`E1`–`E5` o `H1`–`H6`):** ...
- **Cambio de competencia:** Ninguno / `Competencia: Nivel X -> Y`
- **Próximo paso acordado:** ...
```

*(Sin sesiones registradas aún. La primera sesión académica creará la entrada inaugural debajo de esta línea.)*
