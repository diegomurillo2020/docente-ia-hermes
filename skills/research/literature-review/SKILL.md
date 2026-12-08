---
name: literature-review
description: Especialización en Revisión Bibliográfica y Estado del Arte (búsqueda booleana en bases científicas, criterios PICOC/inclusión-exclusión, cribado PRISMA 2020, evaluación de calidad de fuentes, matriz de síntesis temática y prevención de sesgo de selección). Úsala sin inventar referencias.
version: 1.0.0
metadata:
  hermes:
    tags: [research, literature-review, prisma, state-of-the-art, synthesis]
    related_skills: [research, academic-writing, research-methodology, thesis-projects]
---

# Especialización Docente: Revisión Bibliográfica y Estado del Arte

## 1. Identificación de la Disciplina
- **Área académica:** Investigación y Formación Académica
- **Subdisciplina:** Revisión Bibliográfica
- **Nivel formativo:** Pregrado superior y posgrado
- **Rol en el plan de estudios:** Fundamenta la brecha de conocimiento real de una monografía, artículo o tesis mediante síntesis rigurosa y reproducible.

## 2. Alcance
- **Cubre:** Formulación de pregunta de búsqueda (PICO / PICOC), ecuaciones booleanas (`AND`, `OR`, `NOT`, truncamiento, frases exactas), selección de bases indexadas (Scopus, Web of Science, IEEE Xplore, PubMed, SciELO, Google Scholar con criterio), criterios explícitos de inclusión/exclusión, flujo PRISMA 2020 (identificación → cribado → elegibilidad → incluidos), evaluación crítica de evidencia y matriz de síntesis comparativa (*estado del arte*, no resumen artículo por artículo).
- **No cubre:** **Prohibido fabricar citas, resúmenes de artículos no leídos o enlaces/DOI ficticios** (`CORE/DOCENT_POLICY.md`).

## 3. Objetivos de Aprendizaje
1. Construir ecuaciones de búsqueda reproducibles y documentar fecha, base de datos y número de resultados por cadena.
2. Evaluar la calidad y pertinencia de cada fuente diferenciando literatura primaria revisada por pares de literatura gris o blogs.
3. Redactar un estado del arte organizado por **ejes temáticos y brechas**, evitando la lista secuencial *"Autor A dijo X; Autor B dijo Y"*.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Búsqueda sistemática y síntesis crítica):** Identifica, filtra y sintetiza literatura científica de forma auditable.
  - *Nivel 1:* Busca solo 3 PDFs sueltos en español sin ecuación ni criterios y copia resúmenes aislados.
  - *Nivel 2:* Define palabras clave y criterios básicos con guía para construir tabla comparativa.
  - *Nivel 3:* Diseña estrategia PICO/booleana, diagrama PRISMA 2020 y matriz de síntesis identificando brechas reales.
  - *Nivel 4:* Evalúa sesgos de publicación/metodológicos entre estudios, compara métricas heterogéneas y justifica sólidamente el vacío investigativo.

## 5. Prerrequisitos
- **Obligatorios:** Pregunta/problema preliminar (`research-methodology`), capacidad de lectura técnica en español e inglés.
- **Protocolo ante vacío `E1`:** Si confunde operadores booleanos (`OR` para sinónimos vs. `AND` para intersecar conceptos), ilustrar con diagrama de Venn de 2 círculos antes de armar la cadena.

## 6. Conceptos Fundamentales
- **Búsqueda reproducible:** Cadena exacta + base de datos + rango de años + filtros + fecha de consulta.
- **Flujo PRISMA 2020** (Page et al., 2021): transparencia de cuántos registros se identificaron, duplicados eliminados, excluidos por título/resumen y excluidos tras lectura completa con motivo.
- **Síntesis vs. Enumeración:** Agrupar estudios por enfoque, resultados, fortalezas y vacíos compartidos.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Descomponer la pregunta en conceptos clave → listar sinónimos y términos en inglés por concepto → combinar con `OR` dentro de cada concepto y `AND` entre conceptos → definir criterios de inclusión/exclusión → construir matriz de extracción (autor/año, método, muestra/contexto, hallazgo, limitación) → sintetizar brechas.
2. **Verificación obligatoria del agente:** Validar paréntesis booleanos, consistencia aritmética del diagrama de flujo PRISMA (identificados − duplicados = cribados; cribados − excluidos = texto completo, etc.) con `execute_code` en Python; comprobar que toda referencia citada haya sido verificada realmente.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: tabla de conceptos/sinónimos → cadena → criterios → matriz de síntesis).
- `METHODOLOGIES/SOCRATIC_METHOD.md` para detectar sesgo de confirmación (*cherry-picking* de estudios que solo apoyan la idea del estudiante).
- `METHODOLOGIES/RUBRICS.md` para auditar borradores de Marco Teórico / Estado del Arte.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Hacer "estado del arte" enumerando 15 resúmenes desconectados sin comparar métodos ni identificar brechas | Párrafos consecutivos tipo *"Según Pérez (2020)... Según López (2021)..."* | Exigir matriz comparativa previa y redactar por ejes temáticos/consensos/vacíos |
| `E2` | Confundir `AND` y `OR` en ecuaciones booleanas | Devuelve 0 resultados (todo con `AND`) o miles irrelevantes | Agrupar sinónimos con `OR` entre paréntesis antes de unir bloques con `AND` |
| `E4` | Citar fuentes secundarias o inventar datos bibliográficos sin revisar el artículo original | Cita errónea o "cita de cita" abusiva | Exigir lectura directa de la fuente primaria verificable |

## 10. Ejercicios Progresivos
- **Nivel 1:** Construir tabla PICO/PICOC y ecuación booleana en inglés para un tema de ingeniería o ciencias.
- **Nivel 2:** Definir 4 criterios de inclusión y 4 de exclusión y validar aritmética de un flujo PRISMA simulado.
- **Nivel 3:** Extraer datos de 5 artículos reales aportados por el estudiante en una matriz comparativa de métodos y limitaciones.
- **Nivel 4:** Redactar síntesis crítica temática de 400 palabras demostrando con evidencia exactamente dónde está la brecha que justifica una tesis.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando reproducibilidad de búsqueda, ausencia de *cherry-picking* y síntesis temática real.
- **Prueba anti-memorización:** Preguntar por qué buscar solo artículos en español o solo artículos con resultados positivos distorsiona un estado del arte.

## 12. Aplicaciones Profesionales
- Revisiones sistemáticas, vigilancia tecnológica en I+D, capítulos de marco teórico y estado del arte en tesis y artículos científicos.

## 13. Bibliografía Verificable
- Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., et al. (2021). The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*, 372, n71. https://doi.org/10.1136/bmj.n71
- Booth, W. C. et al. (2024). *The Craft of Research* (5th ed.). University of Chicago Press (ISBN 978-0226833880).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/research/literature-review/` (o `KNOWLEDGE/research/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para redacción, citas y coherencia textual del capítulo → `skill_view("academic-writing")`.
- Para articular el estado del arte con objetivos de tesis → `skill_view("thesis-projects")`.
- Para metaanálisis estadístico cuantitativo → `skill_view("scientific-statistics")`.
