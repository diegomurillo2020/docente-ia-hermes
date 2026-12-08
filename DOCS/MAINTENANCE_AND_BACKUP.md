# MAINTENANCE_AND_BACKUP.md — Mantenimiento de Memoria, Respaldo, Limitaciones y Hoja de Ruta

---

## 1. Mantenimiento de la Memoria del Estudiante

### 1.1 Higiene periódica (`USER.md` y `MEMORY.md` en `$HERMES_HOME/memories/`)
- **Regla de no edición manual directa:** En `Hermes Agent v0.19.0`, `MemoryStore` usa delimitadores estrictos `\n§\n` y detecta deriva externa (`_detect_external_drift`). Para actualizar memoria desde sesión usa la herramienta `memory(action="add"|"replace"|"remove")`.
- **Si ocurre un error de `drift`:**
  1. Revisa el archivo `.bak.<timestamp>` generado en `$HOME/.hermes/profiles/saia-hermes/memories/`.
  2. Asegura que cada entrada esté separada exactamente por `\n§\n` (sin líneas en blanco extra alrededor de `§`) y que el total no supere `1375` chars (`USER.md`) ni `2200` chars (`MEMORY.md`).
- **Compactación semestral:** Al terminar un semestre, archiva los detalles históricos de `STUDENT_STATE/LEARNING_HISTORY.md` (ej. moviendo semestres cerrados a un archivo anual) y limpia de `MEMORY.md` las asignaturas ya aprobadas, manteniendo únicamente el resumen vigente.

### 1.2 Mantenimiento de `STUDENT_STATE/`
- Revisa mensualmente que las competencias marcadas como `En revisión` en [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md) tengan fecha objetivo en `LEARNING_HISTORY.md`.
- Ante cualquier error reportado por el estudiante en su perfil, corrígelo de inmediato en ambos niveles (ver [../CORE/ERROR_HANDLING.md](../CORE/ERROR_HANDLING.md)).

---

## 2. Procedimiento de Respaldo y Restauración

### Respaldo del sistema documental y estado longitudinal (Git + ZIP)
1. **Control de versiones del repositorio:**
   ```bash
   cd "<ruta-del-repositorio>"
   git add -A
   git commit -m "Respaldo SAIA-HERMES $(date +%F)"
   ```
2. **Respaldo nativo completo del perfil de Hermes** (incluye `config.yaml`, `.env`, `memories/`, sesiones `state.db` y cron):
   ```bash
   saia-hermes backup
   ```
   *(Para restaurar en otra máquina: `hermes import <archivo.zip>` o `hermes profile import`).*
   > **Seguridad:** Los respaldos generados por `hermes backup` pueden contener credenciales `.env`; guárdalos únicamente en almacenamiento privado cifrado y **nunca** los subas a repositorios Git públicos.

---

## 3. Limitaciones Conocidas

1. **Dependencia de calidad del modelo LLM subyacente:** En pruebas con modelos locales pequeños (`3B–7B` en Ollama con 4 GB VRAM), la latencia aumenta por *offloading* a CPU y la adherencia estricta a múltiples herramientas/reglas pedagógicas es menor que con modelos frontera (`kimi-k2.6`, Gemini Pro, Claude).
2. **Validación conductual pendiente en vivo:** Aunque la arquitectura completa fue verificada en runtime Python contra `Hermes Agent v0.19.0` (`SOUL.md`, `AGENTS.md`, `41` skills y `MemoryStore`), los 12 escenarios conversacionales con LLM en vivo están diseñados en `TESTS/` y pendientes de ejecución interactiva.
3. **Sin integración nativa a LMS universitarios:** SAIA-HERMES no lee ni escribe calificaciones en Moodle, Canvas ni sistemas SIA de la universidad; opera de forma complementaria y offline respecto al LMS.
4. **Repetición espaciada pasiva en CLI estándar:** Sin habilitar `gateway` + `cron`, el sistema recuerda el repaso cuando el estudiante abre una nueva sesión, no envía alertas push por sí solo.
5. **Librerías científicas opcionales:** En el entorno actual auditado, `scipy` y `sympy` no están instalados por defecto (la verificación automática descansa en stdlib Python, `sqlite3`, `g++` y `numpy` de sistema).
6. **Cobertura inicial selectiva de `KNOWLEDGE/`:** Existen `41` skills activas y `12` documentos pilares profundos en `KNOWLEDGE/`, dejando espacio para ampliar gradualmente los temas restantes por cátedra.

---

## 4. Hoja de Ruta de Futuras Mejoras

- **Corto plazo:** Ejecutar en vivo la batería `TC-01`..`TC-12` con un grupo piloto de estudiantes de Ciencias Básicas de la EMI y registrar métricas `KPI-01`..`KPI-06` en [../TESTS/ACCEPTANCE_CRITERIA.md](../TESTS/ACCEPTANCE_CRITERIA.md).
- **Mediano plazo:** Ampliar `KNOWLEDGE/` hasta cubrir todos los sílabos de Cálculo I–II, Física I–II, Química General y Programación I–II; instalar `sympy` y `scipy` para verificación simbólica avanzada.
- **Largo plazo:** Integrar opcionalmente `gateway` (Telegram/Discord) + `cron` para recordatorios reales de repetición espaciada, y conectores MCP institucionales de solo lectura para consultar programas y cronogramas oficiales de cátedra.
