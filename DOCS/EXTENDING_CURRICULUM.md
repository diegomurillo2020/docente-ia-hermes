# EXTENDING_CURRICULUM.md — Guía para Añadir Materias, Skills y Conocimientos

**SAIA-HERMES** está diseñado para incorporar nuevas carreras, asignaturas y temas sin modificar `SOUL.md`, `AGENTS.md` ni `CORE/`.

---

## 1. Cuándo Crear una `SKILL.md` vs. un Documento `KNOWLEDGE/`

| Necesidad académica | Dónde va | Qué debe contener |
|---|---|---|
| Nueva asignatura o subdisciplina (*cómo enseñarla, errores típicos, verificación*) | `skills/<area>/<materia>/SKILL.md` | Frontmatter YAML + 15 secciones operativas de [../skills/_TEMPLATE_SKILL.md](../skills/_TEMPLATE_SKILL.md) |
| Contenido teórico de un tema (*definiciones, teoremas, ejemplos resueltos, ejercicios*) | `KNOWLEDGE/<area>/<materia>/<tema>.md` | 10 secciones uniformes de [../KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md](../KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md) |

> **Regla de oro:** Si estás escribiendo más de una página de teoría pura o muchos problemas resueltos dentro de una `SKILL.md`, muévelo a `KNOWLEDGE/` y deja en la `SKILL.md` únicamente la instrucción de consultarlo.

---

## 2. Cómo Crear una Nueva Skill Disciplinar

1. **Elegir categoría y nombre único:**
   - Ubícala en `skills/<area>/<nombre-kebab>/SKILL.md` (ej. `skills/engineering/chemical-engineering/SKILL.md`).
   - El campo `name` en el frontmatter YAML debe ser **único en todo el sistema**, minúsculas *kebab-case* y `≤ 64` caracteres.
   - El campo `description` (`≤ 1024` caracteres) debe incluir palabras clave exactas que permitan a Hermes reconocer cuándo activarla desde el índice del system prompt.
2. **Copiar y completar la plantilla:**
   - Usa el bloque maestro de [../skills/_TEMPLATE_SKILL.md](../skills/_TEMPLATE_SKILL.md).
   - Completa las **15 secciones** sin dejar marcadores vacíos.
   - En la Sección 7, especifica qué debe verificar Hermes con `execute_code` o `terminal` antes de responder.
   - En la Sección 13, incluye únicamente bibliografía real y verificable.
3. **Validar con el analizador real de Hermes:**
   ```bash
   # Sustituye SITE_PKG por el site-packages de tu entorno virtual de Hermes
   python3 -c '
   import sys, site
   from pathlib import Path
   # Si corres dentro del venv de Hermes, `from tools.skills_tool import _parse_frontmatter` funciona directo
   from tools.skills_tool import _parse_frontmatter
   fm, body = _parse_frontmatter(Path("skills/<area>/<materia>/SKILL.md").read_text())
   print("OK:", fm["name"], len(fm["description"]))
   '
   ```

---

## 3. Cómo Incorporar un Nuevo Documento en `KNOWLEDGE/`

1. Crea el archivo en `KNOWLEDGE/<area>/<materia>/<tema-kebab>.md` respetando las **10 secciones** de [../KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md](../KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md).
2. **Verifica computacionalmente todos los ejemplos y claves de ejercicios** con Python (`math`, `numpy`, `sqlite3`, `g++`) antes de hacer commit.
3. Registra la nueva ruta en [../KNOWLEDGE/INDEX.md](../KNOWLEDGE/INDEX.md) bajo su área correspondiente para que `search_files` y el docente humano lo localicen al instante.
4. Si aplica, añade la referencia directa en la Sección 14 de la `SKILL.md` de esa materia.

---

## 4. Cómo Añadir una Carrera Completa Nueva (Ejemplo: Ingeniería Química o Ambiental)

1. Crea una skill coordinadora o subdisciplina en `skills/engineering/<nueva-carrera>/SKILL.md` enlazando en `related_skills` sus ciencias básicas prerrequisito (`general-chemistry`, `thermodynamics`, `calculus`, etc.).
2. Añade al menos 1–2 documentos pilares en `KNOWLEDGE/engineering/<nueva-carrera>/` con los temas de mayor reprobación o dificultad inicial.
3. Añade 1 caso de prueba disciplinar en [../TESTS/DISCIPLINARY_TESTS.md](../TESTS/DISCIPLINARY_TESTS.md) y verifica enlaces en todo el repositorio.
