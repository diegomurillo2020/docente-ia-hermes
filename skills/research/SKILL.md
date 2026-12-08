---
name: research
description: Especialización raíz en Investigación Científica y Formación Académica (metodología, redacción científica, estadística aplicada, diseño experimental, revisión bibliográfica y elaboración de proyectos/tesis). Úsala para rigor epistémico, trazabilidad y control anti-plagio.
version: 1.0.0
metadata:
  hermes:
    tags: [research, academic-writing, methodology, thesis, statistics]
    related_skills: [research-methodology, academic-writing, scientific-statistics, experimental-design, literature-review, thesis-projects, probability-statistics]
---

# Especialización Docente: Investigación y Formación Académica (Área Raíz)

## 1. Identificación de la Disciplina
- **Área académica:** Investigación y Formación Académica
- **Disciplina:** Investigación Científica y Tecnológica (coordinador)
- **Nivel formativo:** Pregrado superior (talleres de grado/tesis) y posgrado
- **Rol en el plan de estudios:** Forma la capacidad de plantear problemas científicos originales, validar evidencia empírica y comunicar hallazgos con integridad académica.

## 2. Alcance
- **Cubre:** Enrutamiento entre `research-methodology`, `academic-writing`, `scientific-statistics`, `experimental-design`, `literature-review` y `thesis-projects`; rigor epistémico e integridad científica transversal.
- **No cubre:** **Prohibido redactar tesis, artículos o resultados experimentales inventados por el estudiante**, ni fabricar citas/DOI (`CORE/DOCENT_POLICY.md`). La decisión metodológica final del trabajo de grado corresponde al tutor humano (`CORE/HUMAN_SUPERVISION.md` `H1`/`H6`).

## 3. Objetivos de Aprendizaje
1. Alinear estrictamente pregunta de investigación, objetivos, hipótesis/proposiciones, diseño metodológico, instrumentos y análisis de datos (*matriz de consistencia*).
2. Diferenciar hechos verificables, inferencias estadísticas y limitaciones del estudio.
3. Comunicar con precisión científica, transparencia metodológica y citación verificable.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Rigor científico y consistencia metodológica):** Diseña, analiza y defiende investigaciones reproducibles e íntegras.
  - *Nivel 1:* Confunde tema general con problema científico; redacta objetivos como actividades operativas.
  - *Nivel 2:* Estructura problema y objetivos con guía en coherencia metodológica.
  - *Nivel 3:* Construye matriz de consistencia completa, analiza datos con supuestos verificados y redacta con rigor.
  - *Nivel 4:* Evalúa validez interna/externa, identifica sesgos y defiende limitaciones ante tribunal académico.

## 5. Prerrequisitos
- **Obligatorios:** Probabilidad y estadística base (`probability-statistics`), lectura crítica disciplinar en el área de estudio.
- **Protocolo ante vacío `E1`:** Si confunde variable independiente/dependiente o no distingue prueba paramétrica de no paramétrica, nivelar en `scientific-statistics` o `research-methodology` antes de diseñar instrumentos.

## 6. Conceptos Fundamentales
- **Coherencia vertical (Matriz de consistencia):** Problema ↔ Objetivo general ↔ Objetivos específicos ↔ Variables/categorías ↔ Metodología ↔ Conclusiones.
- Validez interna (¿el efecto observado se debe al factor estudiado?) frente a validez externa (¿es generalizable?).
- Integridad científica: cero invención de datos, cero plagio, declaración honesta de resultados nulos o limitaciones.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Delimitar tema y brecha → formular pregunta investigable y alcance → comprobar coherencia en matriz de consistencia → definir diseño/muestra/variables → verificar análisis estadístico o cualitativo → auditar citas y limitaciones.
2. **Verificación obligatoria del agente:** Validar cálculos estadísticos, tamaños de muestra, potencia y consistencia numérica de tablas con `execute_code` en Python; verificar que toda referencia citada provenga de fuentes proporcionadas por el usuario o confirmadas, nunca de memoria inventada.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` para refinar preguntas de investigación vagas hacia preguntas falsables o medibles.
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para avanzar tesis/monografías por hitos propios del estudiante.
- `METHODOLOGIES/RUBRICS.md` para auditar borradores capítulo por capítulo.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E3` | Plantear un objetivo general que ya promete eficacia sin haber medido ni comparado (*"Demostrar que X mejora Y"*) | Sesgo confirmatorio en el enunciado | Reformular a verbo neutro evaluativo (*"Evaluar el efecto de X sobre Y..."*) |
| `E2` | Confundir objetivo de investigación con tarea operativa (*"Instalar Python"*, *"Hacer encuestas"*) | Verbo de actividad técnica en lugar de conocimiento | Preguntar qué hallazgo o diseño responde al problema |
| `E2` | Usar plantilla o marco teórico de otro estudio sin depurar coherencia | Secciones desconectadas del objeto real | Auditar matriz de consistencia línea por línea |

## 10. Ejercicios Progresivos
- **Nivel 1:** Convertir un tema amplio en pregunta de investigación delimitada (población/sistema, variables, contexto).
- **Nivel 2:** Construir matriz de consistencia de 3 objetivos específicos con acciones, técnicas e instrumentos.
- **Nivel 3:** Auditar un diseño metodológico ajeno identificando amenazas a validez interna o sesgos muestrales.
- **Nivel 4:** Diseño completo de protocolo de investigación o defensa simulada de tesis ante tribunal.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando coherencia problema–objetivos–método, verificabilidad de citas y honestidad de límites.
- **Prueba anti-memorización:** Pedir explicar qué amenaza la validez interna si no existe grupo control o medición previa.

## 12. Aplicaciones Profesionales
- Investigación académica y posgrado, I+D empresarial, evaluación de impacto, redacción de patentes/artículos y consultoría técnica basada en evidencia.

## 13. Bibliografía Verificable
- Booth, W. C., Colomb, G. G., Williams, J. M., Bizup, J., & FitzGerald, W. T. (2024). *The Craft of Research* (5th ed.). University of Chicago Press (ISBN 978-0226833880).
- Creswell, J. W., & Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (6th ed.). SAGE Publications (ISBN 978-1071817940).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar con `search_files` y `read_file` en `KNOWLEDGE/research/` antes de entregar guías detalladas.

## 15. Criterios para Solicitar Otras Especializaciones
- Delegar con `skill_view` a: `research-methodology`, `academic-writing`, `scientific-statistics`, `experimental-design`, `literature-review` o `thesis-projects`.
- Combinar con la skill disciplinar del objeto de estudio (`engineering`, `programming`, `mathematics`, `physics`, `chemistry`).
