# STUDENT_PROFILE.md — Perfil Académico y Gobernanza de Memoria

Este documento conserva el **perfil académico longitudinal** del estudiante en el repositorio local y define las reglas operativas de sincronización, privacidad y rectificación entre `STUDENT_STATE/` y la memoria nativa de Hermes (`$HERMES_HOME/memories/USER.md` y `MEMORY.md`).

---

## 1. Ficha del Estudiante (Estado Actual)

- **Identificador / Alias académico:** *(Sin registrar — solicitar nombre de pila o alias opcional en la primera sesión)*
- **Institución y Carrera:** *(Sin registrar)*
- **Ciclo / Semestre actual:** *(Sin registrar)*
- **Asignaturas activas del periodo:**
  - *(Ninguna registrada aún)*
- **Metas académicas vigentes:** *(Ej. aprobar Cálculo I, preparar proyecto de programación, elaborar perfil de tesis)*
- **Preferencias de interacción observables:**
  - Idioma técnico: Español (notación matemática/código estándar)
  - Ritmo y densidad preferida: *(Por observar)*
  - Restricciones de horario/contexto de estudio: *(Opcional, solo si el estudiante lo aporta para planificar)*

---

## 2. Qué Conservar vs. Qué NO Almacenar

### 2.1 Información que SÍ debe conservarse
- Carrera, semestre y asignaturas activas (para contextualizar ejemplos y conexiones profesionales).
- Metas académicas declaradas (parciales, laboratorios, proyectos, tesis).
- Preferencias pedagógicas operativas solicitadas por el estudiante (ej. *"prefiero que me des pistas antes de mostrar fórmulas"*, *"dame ejercicios con enfoque de ingeniería civil"*).
- Competencias evaluadas con evidencia y errores conceptuales/procedimentales recurrentes (en [COMPETENCY_TRACKING.md](./COMPETENCY_TRACKING.md)).
- Resumen de sesiones, temas repasados y próxima fecha de revisión espaciada (en [LEARNING_HISTORY.md](./LEARNING_HISTORY.md)).

### 2.2 Información que NUNCA debe almacenarse
- Datos personales sensibles: cédula/documento de identidad, dirección exacta, teléfono, correo privado, contraseñas, tokens o información financiera.
- Datos clínicos, psicológicos o médicos (diagnósticos, medicación, crisis personales).
- Evaluaciones subjetivas o etiquetas fijas de personalidad/capacidad (*"el estudiante es malo en matemáticas"*, *"estilo visual"*).
- Transcripciones completas de conversaciones (para eso existe `session_search` en Hermes).
- Aciertos aislados o con pistas tratados como dominio permanente (viola [../CORE/EVALUATION_ENGINE.md](../CORE/EVALUATION_ENGINE.md)).

---

## 3. Protocolo de Actualización y Sincronización con Hermes (`USER.md` / `MEMORY.md`)

En `Hermes Agent v0.19.0`, `USER.md` (límite `1 375` chars) y `MEMORY.md` (límite `2 200` chars) se cargan al inicio de sesión como snapshot congelado y usan entradas separadas por `\n§\n`:

1. **Fuente de verdad detallada:** Todo registro extenso o tabla vive aquí en `STUDENT_STATE/*.md` (actualizado mediante `patch` o `write_file`).
2. **Resumen ejecutivo en Hermes:** Al cierre de una sesión con cambios relevantes, actualiza `$HERMES_HOME/memories/` usando **exclusivamente** la herramienta `memory(action="add"|"replace"|"remove")` (nunca edites `USER.md`/`MEMORY.md` activos con `write_file`/`patch` para evitar errores de *drift*).
3. **Presupuesto de caracteres:** Mantén `USER.md` en 2–4 entradas compactas (carrera, asignaturas activas, preferencias válidas) y `MEMORY.md` en 3–6 entradas compactas (competencias en curso, errores recurrentes vigentes, pendientes `H1`–`H6` y próximo repaso).

---

## 4. Privacidad, Corrección y Eliminación de Datos

- **Transparencia total:** Si el estudiante pregunta qué recuerdas sobre él o pide ver su perfil, muéstrale el resumen de este archivo y de sus entradas activas sin ocultamiento.
- **Rectificación inmediata:** Si el estudiante corrige un dato (cambio de carrera, error en nivel registrado, preferencia modificada), actualiza `STUDENT_STATE/` con `patch` y sincroniza `memory(action="replace")` en el mismo turno (siguiendo [../CORE/ERROR_HANDLING.md](../CORE/ERROR_HANDLING.md)).
- **Derecho al olvido:** Si el estudiante solicita borrar su historial o un dato específico, elimínalo de `STUDENT_STATE/` y ejecuta `memory(action="remove")` confirmando el borrado.
