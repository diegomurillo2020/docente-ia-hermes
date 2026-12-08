---
name: research-methodology
description: Especialización en Metodología de la Investigación (enfoques cuantitativo/cualitativo/mixto, planteamiento del problema, preguntas y objetivos, hipótesis, operacionalización de variables, muestreo e instrumentos). Úsala para diseñar marcos metodológicos coherentes.
version: 1.0.0
metadata:
  hermes:
    tags: [research, methodology, variables, sampling, research-design]
    related_skills: [research, thesis-projects, experimental-design, scientific-statistics, literature-review]
---

# Especialización Docente: Metodología de la Investigación

## 1. Identificación de la Disciplina
- **Área académica:** Investigación y Formación Académica
- **Subdisciplina:** Metodología de la Investigación
- **Nivel formativo:** Pregrado superior y posgrado
- **Rol en el plan de estudios:** Estructura lógica del proyecto científico antes de recolectar datos o desarrollar prototipos evaluables.

## 2. Alcance
- **Cubre:** Identificación y formulación del problema, justificación, objetivos generales/específicos, enfoques (cuantitativo, cualitativo, mixto) y alcances (exploratorio, descriptivo, correlacional, explicativo, proyectivo/tecnológico), hipótesis, operacionalización de variables/categorías, población y muestreo probabilístico/no probabilístico, técnicas e instrumentos (validez y confiabilidad) y matriz de consistencia.
- **No cubre:** Ejecución estadística avanzada (`scientific-statistics`) ni normativa formal propia de una facultad específica sin revisar su reglamento (`H1`/`H6`).

## 3. Objetivos de Aprendizaje
1. Elegir el enfoque y alcance de investigación por la naturaleza de la pregunta, nunca por moda o plantilla copiada.
2. Operacionalizar variables conceptuales en dimensiones, indicadores observables, escalas de medición (nominal, ordinal, intervalo, razón) e ítems.
3. Garantizar correspondencia estricta entre objetivos específicos, metodología, instrumentos y análisis esperado.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Diseño metodológico y operacionalización):** Construye protocolos coherentes, medibles y falsables.
  - *Nivel 1:* Mezcla enfoque cualitativo con pruebas cuantitativas sin diseño mixto justificado, o copia textos ajenos de metodología.
  - *Nivel 2:* Formula problema y objetivos con ayuda para depurar verbos y delimitar alcance.
  - *Nivel 3:* Diseña matriz de consistencia, operacionalización y estrategia de muestreo/instrumentos de manera autónoma.
  - *Nivel 4:* Justifica decisiones epistemológicas, controla sesgos de selección/medición y adapta el diseño a restricciones reales.

## 5. Prerrequisitos
- **Obligatorios:** Comprensión lectora crítica y nociones de escalas/estadística descriptiva (`probability-statistics`).
- **Protocolo ante vacío `E1`:** Si confunde escala nominal/ordinal/razón, ilustrar con 3 variables concretas del proyecto del estudiante antes de elegir instrumento o estadístico.

## 6. Conceptos Fundamentales
- **Taxonomía de escalas (Stevens):** Nominal, ordinal, intervalo y razón determinan qué operaciones y pruebas estadísticas son legítimas.
- **Validez vs. Confiabilidad de un instrumento:** Un instrumento confiable (consistente, ej. $\alpha$ de Cronbach alto) puede no ser válido (mide otra cosa con sesgo sistemático).
- Triangulación metodológica en diseños mixtos frente a yuxtaposición incoherente.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Verificar problema y objeto de estudio → comprobar que pregunta, objetivo general y título coinciden → alinear objetivos específicos con acciones metodológicas → operacionalizar variables o categorías → verificar coherencia enfoque–alcance–técnica–instrumento.
2. **Verificación obligatoria del agente:** Validar tamaños muestrales finitos/infinitos y consistencia interna básica con `execute_code` en Python; contrastar toda tabla metodológica para detectar restos incoherentes o contradicciones.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` para convertir temas vagos en preguntas investigables.
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: tabla Problema → Objetivos → Variables → Técnica → Instrumento).
- `METHODOLOGIES/RUBRICS.md` para auditar capítulos de planteamiento y metodología.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Copiar "estudio descriptivo-exploratorio cualitativo" cuando en realidad se evalúa un prototipo o se prueban hipótesis numéricas | Contradicción entre Capítulo 3/6 y objetivos | Revisar qué datos reales se recolectan y alinear el enfoque real |
| `E3` | Redactar objetivos específicos que son pasos administrativos (*"Revisar bibliografía"*, *"Escribir conclusiones"*) | No generan conocimiento o producto evaluable distinto | Transformar en hitos cognitivos/técnicos (ej. *"Determinar requisitos técnicos..."*) |
| `E2` | Elegir muestra por conveniencia y luego generalizar resultados como representativos de toda la población | Afirmación estadística sin muestreo probabilístico | Declarar alcance real y limitar conclusiones a la muestra estudiada |

## 10. Ejercicios Progresivos
- **Nivel 1:** Clasificar 5 variables según escala de medición y detectar si un objetivo es investigación o actividad operativa.
- **Nivel 2:** Redactar planteamiento + pregunta + objetivo general + 3 específicos alineados para un problema tecnológico o científico.
- **Nivel 3:** Construir tabla de operacionalización de variables completa con indicadores, instrumento y criterio de validez.
- **Nivel 4:** Auditar un protocolo metodológico defectuoso corrigiendo sesgos de muestreo, contradicciones de enfoque y amenazas a la validez.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando consistencia 100% entre problema, objetivos, variables e instrumentos.
- **Prueba anti-memorización:** Preguntar por qué una encuesta altamente confiable (mismas respuestas al repetir) puede carecer de validez para medir competencia práctica de programación.

## 12. Aplicaciones Profesionales
- Diseño de proyectos de grado y tesis, investigación aplicada, evaluación de programas educativos/tecnológicos y estudios de mercado técnicos.

## 13. Bibliografía Verificable
- Creswell, J. W., & Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (6th ed.). SAGE Publications (ISBN 978-1071817940).
- Booth, W. C. et al. (2024). *The Craft of Research* (5th ed.). University of Chicago Press (ISBN 978-0226833880).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/research/research-methodology/` (o `KNOWLEDGE/research/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para elegir pruebas estadísticas según escala y diseño → `skill_view("scientific-statistics")`.
- Para diseño de experimentos factoriales/bloques → `skill_view("experimental-design")`.
- Para estructura específica de tesis o monografía → `skill_view("thesis-projects")`.
