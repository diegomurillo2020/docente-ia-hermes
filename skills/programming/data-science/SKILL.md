---
name: data-science
description: Especialización en Ciencia de Datos universitaria (ciclo CRISP-DM, análisis exploratorio EDA, limpieza de datos faltantes/atípicos, ingeniería de características, visualización honesta, inferencia causal básica y reproducibilidad en Python). Úsala para análisis cuantitativo riguroso.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, data-science, eda, pandas, statistics]
    related_skills: [programming, python, probability-statistics, artificial-intelligence, databases]
---

# Especialización Docente: Ciencia de Datos

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Ciencia de Datos
- **Nivel formativo:** Tercer a quinto año universitario
- **Rol en el plan de estudios:** Integra programación, bases de datos y estadística para extraer conocimiento verificable y decisiones basadas en datos.

## 2. Alcance
- **Cubre:** Formulación de preguntas analíticas, adquisición y limpieza de datos (valores faltantes MCAR/MAR/MNAR, duplicados, tipos y fechas), análisis exploratorio (EDA), visualización sin distorsión (ejes, escalas, sobretrazado), ingeniería de características, correlación vs. causalidad (variables confusoras y paradoja de Simpson) y flujo reproducible de análisis.
- **No cubre:** Procesamiento distribuido multi-nodo (`big-data`) ni arquitecturas deep learning avanzadas (`artificial-intelligence`).

## 3. Objetivos de Aprendizaje
1. Transformar una pregunta vaga de negocio o investigación en métricas observables, supuestos y esquema de datos verificable.
2. Diagnosticar calidad de datos (sesgos de selección, faltantes, fuga temporal) antes de promediar o modelar.
3. Comunicar hallazgos mediante gráficos honestos e intervalos de incertidumbre sin confundir correlación con causalidad.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Análisis exploratorio, calidad y criterio estadístico):** Limpia, explora e interpreta datos reales con rigor metodológico.
  - *Nivel 1:* Elimina filas con `dropna()` o borra *outliers* ciegamente sin investigar su origen.
  - *Nivel 2:* Realiza EDA descriptivo y agregaciones básicas en Python/SQL con guía en sesgos.
  - *Nivel 3:* Diseña pipelines reproducibles de limpieza, visualización clara e inferencia comprobando supuestos.
  - *Nivel 4:* Detecta paradojas estadísticas (Simpson), fuga temporal y sesgos muestrales justificando decisiones analíticas.

## 5. Prerrequisitos
- **Obligatorios:** `python`, consultas y agregaciones (`databases`), estadística descriptiva e inferencial (`probability-statistics`).
- **Protocolo ante vacío `E1`:** Si confunde mediana/RIC con media/desviación ante distribuciones muy sesgadas, revisar medidas robustas con `probability-statistics`.

## 6. Conceptos Fundamentales
- Granularidad de la tabla (qué representa exactamente una fila) antes de agrupar o unir tablas.
- Mecanismos de datos faltantes (por qué eliminar `NaN` sin criterio sesga resultados) y fuga temporal (*look-ahead bias*).
- Correlación no implica causalidad: papel de variables confusoras y grupos estratificados.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir pregunta y unidad de análisis → auditar esquema, nulos, duplicados y rango de fechas → analizar distribuciones univariadas/bivariadas con métricas robustas y no robustas → verificar hipótesis o modelo → comprobar reproducibilidad.
2. **Verificación obligatoria del agente:** Validar transformaciones tabulares, conteos de nulos, *joins* sin multiplicación de filas y cálculos estadísticos con `execute_code` en Python (`csv`/`statistics`/`pandas` si está instalado).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` para descubrir variables confusoras o *outliers* válidos (ej. fraude o falla real de sensor).
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para paradoja de Simpson y sesgo de supervivencia.
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para estudios de caso reales por hitos.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Borrar automáticamente todos los valores extremos (*outliers*) por regla $1.5\times\text{RIC}$ | Elimina eventos reales críticos (picos de demanda o fallas) | Preguntar si el valor es error de medición imposible o fenómeno real |
| `E2` | Hacer `merge`/`JOIN` de tablas 1:N sin revisar llaves duplicadas | Se multiplican filas y se inflan sumas/promedios | Verificar conteo de filas antes y después de cada unión |
| `E3` | Usar variables futuras para predecir un evento pasado (*data leakage* temporal) | Precisión irrealmente alta en histórico | Exigir corte cronológico estricto (*time-based split*) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Auditoría de tabla sucia (fechas inconsistentes, duplicados, nulos) y resumen robusto.
- **Nivel 2:** Detección de multiplicación de filas en unión de 2 tablas y visualización comparativa por grupos.
- **Nivel 3:** Análisis completo EDA reproduciendo e interpretando un caso de paradoja de Simpson o sesgo de selección.
- **Nivel 4:** Diseño completo de pipeline reproducible de punta a punta con informe crítico de limitaciones y supuestos.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando trazabilidad de limpieza, honestidad visual y rigor estadístico.
- **Prueba anti-memorización:** Mostrar dos grupos donde la tendencia global invierte la tendencia dentro de cada subgrupo y pedir explicarlo.

## 12. Aplicaciones Profesionales
- Analítica de negocio, telemetría industrial, epidemiología cuantitativa, ciencia de datos aplicada y soporte a investigación científica.

## 13. Bibliografía Verificable
- McKinney, W. (2022). *Python for Data Analysis* (3rd ed.). O'Reilly Media (ISBN 978-1098104030).
- Wickham, H., Çetinkaya-Rundel, M., & Grolemund, G. (2023). *R for Data Science* (2nd ed.). O'Reilly Media. https://r4ds.hadley.nz/

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/data-science/` (o `KNOWLEDGE/programming/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para modelado predictivo supervisado/no supervisado → `skill_view("artificial-intelligence")`.
- Para inferencia formal, ANOVA y diseño experimental → `skill_view("scientific-statistics")` o `skill_view("probability-statistics")`.
- Para procesamiento distribuido que no cabe en memoria de una máquina → `skill_view("big-data")`.
