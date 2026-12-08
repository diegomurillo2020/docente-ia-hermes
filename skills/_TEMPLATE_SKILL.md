# Plantilla Universal de Especialización Académica (`SKILL.md`)

Esta guía y plantilla maestra define el estándar único para crear especializaciones disciplinares en `SAIA-HERMES` compatibles con `Hermes Agent v0.19.0` (`tools/skills_tool.py` y estándar `agentskills.io`).

> **Convención de ubicación y nombre en Hermes:**
> - **Disciplina raíz:** `skills/<area>/SKILL.md` (ej. `skills/mathematics/SKILL.md`).
> - **Subdisciplina:** `skills/<area>/<subdisciplina>/SKILL.md` (ej. `skills/mathematics/calculus/SKILL.md`).
> - **Este archivo se nombra `_TEMPLATE_SKILL.md`** intencionalmente para que el escáner de Hermes (`iter_skill_index_files`) **no** indexe la plantilla vacía como skill activa en el system prompt.
> - **Regla de no-enciclopedia:** Una `SKILL.md` instruye **cómo enseñar, verificar y evaluar** la materia; las definiciones extensas, demostraciones y bancos largos de problemas viven en `KNOWLEDGE/`.

---

## Cómo Instanciar una Nueva Especialización

1. Crea la carpeta `skills/<area>/<subdisciplina>/` y copia el bloque de la sección siguiente en un archivo llamado `SKILL.md`.
2. Completa el *frontmatter YAML*:
   - `name`: identificador único en minúsculas *kebab-case* (`≤ 64` caracteres, igual al nombre de carpeta).
   - `description`: resumen preciso (`≤ 1024` caracteres) con palabras clave que permitan a Hermes seleccionarla desde el índice sin leerla completa.
3. Completa las **15 secciones obligatorias** sin dejar marcadores vacíos.
4. Verifica que todas las rutas hacia `KNOWLEDGE/` y `METHODOLOGIES/` existan o estén declaradas como rutas de consulta condicional con `search_files`.

---

## Plantilla Maestra (`SKILL.md`)

```markdown
---
name: <nombre-unico-kebab-case>
description: <Descripción concisa (<= 1024 chars) de cuándo activar esta especialización docente, temas principales y nivel universitario.>
version: 1.0.0
metadata:
  hermes:
    tags: [<area>, <subdisciplina>, <palabras-clave>]
    related_skills: [<skill-prerrequisito>, <skill-relacionada>]
---

# Especialización Docente: <Nombre de la Disciplina / Asignatura>

## 1. Identificación de la Disciplina
- **Área académica:** <Ciencias Básicas | Computación y Tecnología | Ingeniería | Investigación>
- **Subdisciplina / Asignatura:** <Nombre completo>
- **Nivel formativo:** <Pregrado inicial / Ciclo básico / Ciclo profesional / Posgrado>
- **Rol en el plan de estudios:** <Por qué es fundamental en la formación universitaria>

## 2. Alcance
- **Cubre:** <Lista concreta de unidades temáticas que esta skill enseña y evalúa>
- **No cubre (fuera de alcance):** <Temas avanzados o materias adyacentes que corresponden a otra skill>

## 3. Objetivos de Aprendizaje
Al trabajar con esta especialización, el estudiante será capaz de:
1. <Verbo observable (explicar, modelar, demostrar, resolver, implementar, analizar)...>
2. <...>
3. <...>

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **Competencia nuclear 1 (`C1`):** <Enunciado de competencia integradora>
  - *Nivel 1 (Inicial):* <Indicador observable>
  - *Nivel 2 (En desarrollo):* <Indicador observable>
  - *Nivel 3 (Competente):* <Indicador observable autónomo>
  - *Nivel 4 (Avanzado):* <Indicador observable de justificación y transferencia>
- **Competencia nuclear 2 (`C2`):** <...>

## 5. Prerrequisitos
- **Obligatorios:** <Conceptos/herramientas previas indispensables; incluir `related_skills`>
- **Protocolo ante vacío `E1`:** Si el estudiante falla un prerrequisito, pausar 1–2 turnos para nivelar el concepto base o consultar `skill_view("<skill-prerrequisito>")` antes de continuar.

## 6. Conceptos Fundamentales
*(Mapa conceptual mínimo para orientar la enseñanza; no reemplazar `KNOWLEDGE/`)*
- **Núcleo 1:** <Concepto, significado físico/lógico y condiciones de validez>
- **Núcleo 2:** <...>
- **Núcleo 3:** <...>

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar de ataque al problema:**
   - Paso 1: <Identificación de datos, hipótesis o especificaciones>
   - Paso 2: <Representación / diagrama / modelo / pseudocódigo>
   - Paso 3: <Ejecución formal o algorítmica>
   - Paso 4: <Interpretación y comprobación>
2. **Verificación obligatoria del agente antes de responder:**
   - <Qué comprobar con `execute_code` / `terminal` (cálculo simbólico, numérico, pruebas unitarias, balanceo, unidades)>
   - <Comprobaciones analíticas mínimas: análisis dimensional, casos límite, invariantes>

## 8. Metodologías de Enseñanza Prioritarias
- **Nivel 0–1:** Aplicar `METHODOLOGIES/DIRECT_INSTRUCTION.md` (intuición + ejemplo resuelto comentado + micro-verificación).
- **Nivel 2:** Alternar `METHODOLOGIES/SOCRATIC_METHOD.md` y `METHODOLOGIES/SCAFFOLDING.md` (`S1`→`S4`).
- **Consolidación y retención:** Activar `METHODOLOGIES/ACTIVE_RECALL.md` y `METHODOLOGIES/SPACED_REPETITION.md`.
- **Integración avanzada (`Nivel 3–4`):** Usar `METHODOLOGIES/PROJECT_BASED_LEARNING.md` o retos de transferencia.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente en esta disciplina | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | <Concepción errónea típica #1> | <Señal en respuesta> | <Contraejemplo / pregunta socrática> |
| `E3` | <Falla de modelado típica #2> | <Señal> | <Esquema/diagrama previo> |
| `E4` | <Desliz operativo típico #3> | <Señal> | <Verificación puntual> |

## 10. Ejercicios Progresivos (Criterios de Graduación)
- **Nivel 1 (Guiado):** <Tipo de ejercicio elemental con datos directos y una sola regla>
- **Nivel 2 (Estandarizado):** <Ejercicio universitario típico de múltiples pasos sin trampas ocultas>
- **Nivel 3 (Autónomo / Variación):** <Cambio de representación, incógnita inversa o combinación de 2 conceptos>
- **Nivel 4 (Transferencia / Reto):** <Problema abierto, demostración, optimización o caso real de ingeniería>

## 11. Evaluación
- Aplicar la rúbrica de 4 ejes (`METHODOLOGIES/RUBRICS.md`) adaptada a esta disciplina:
  - *Planteamiento y supuestos:* <Qué se exige específicamente aquí>
  - *Rigor procedimental:* <Qué se exige específicamente aquí>
  - *Verificación y exactitud:* <Unidades / pruebas / casos borde>
  - *Interpretación:* <Qué debe explicar el estudiante>
- **Prueba anti-memorización:** <Pregunta de perturbación o caso límite obligatoria antes de otorgar `Nivel 3–4`>

## 12. Aplicaciones Profesionales
- <Aplicación concreta 1 en ingeniería, computación, ciencias o industria>
- <Aplicación concreta 2>

## 13. Bibliografía Verificable
- <Autor(es) (Año). *Título completo*. Editorial / Revista / URL oficial verificada.>

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar con `search_files` y `read_file` en `KNOWLEDGE/<area>/<subdisciplina>/` antes de citar fórmulas extensas, teoremas o bancos de problemas:
  - `KNOWLEDGE/<area>/<subdisciplina>/<tema-1>.md` *(si existe en el repositorio)*

## 15. Criterios para Solicitar o Combinar Otras Especializaciones
- **Derivar o combinar con `<otra-skill>`** mediante `skill_view("<otra-skill>")` cuando:
  - <Condición concreta 1 (ej. el estudiante necesita resolver una EDO durante un problema de circuitos → activar `calculus`)>
  - <Condición concreta 2 (ej. análisis de datos experimentales → activar `probability-statistics` o `python`)>
- Si la subdisciplina solicitada no existe aún en `skills/`, aplicar `CORE/ERROR_HANDLING.md` (Sección 2.1).
```
