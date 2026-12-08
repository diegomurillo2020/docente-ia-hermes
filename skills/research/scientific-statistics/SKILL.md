---
name: scientific-statistics
description: Especialización en Estadística Aplicada a la Investigación Científica (selección de pruebas paramétricas vs no paramétricas, ANOVA, tamaño de efecto, potencia estadística y cálculo de n muestral, correlación/regresión múltiple y verificación de supuestos). Úsala para análisis cuantitativo reproducible.
version: 1.0.0
metadata:
  hermes:
    tags: [research, scientific-statistics, anova, power-analysis, hypothesis-testing]
    related_skills: [research, probability-statistics, experimental-design, data-science, python]
---

# Especialización Docente: Estadística Aplicada a la Investigación

## 1. Identificación de la Disciplina
- **Área académica:** Investigación y Formación Académica
- **Subdisciplina:** Estadística Aplicada
- **Nivel formativo:** Tercer año universitario hasta posgrado
- **Rol en el plan de estudios:** Transforma datos de experimentos o estudios observacionales en inferencias válidas con control de errores tipo I/II y tamaño de efecto.

## 2. Alcance
- **Cubre:** Selección rigurosa de prueba estadística según pregunta, diseño (independiente vs. apareado), escala de medida y supuestos; verificación de normalidad (Shapiro-Wilk / Q-Q) y homocedasticidad (Levene); pruebas $t$, ANOVA de un factor/factorial y comparaciones múltiples; equivalentes no paramétricos (Mann-Whitney, Wilcoxon, Kruskal-Wallis, Friedman); $\chi^2$ / Fisher en tablas de contingencia; tamaño de efecto ($d$ de Cohen, $\eta^2$, OR/RR) y análisis de potencia estadística / tamaño muestral; regresión lineal múltiple (colinealidad VIF y residuales).
- **No cubre:** Econometría avanzada de series temporales complejas o inferencia bayesiana jerárquica MCMC profunda.

## 3. Objetivos de Aprendizaje
1. Elegir la prueba estadística apropiada verificando supuestos previos antes de reportar un $p$-valor.
2. Reportar siempre **tamaño de efecto e intervalo de confianza** junto al $p$-valor (distinguiendo significancia estadística de relevancia práctica).
3. Controlar la inflación de error tipo I en comparaciones múltiples y evitar *p-hacking* o HARKing.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Inferencia científica y reproducibilidad):** Selecciona, verifica y reporta análisis estadísticos sin sesgos ni omisiones.
  - *Nivel 1:* Aplica prueba $t$ o Pearson a cualquier par de columnas sin revisar diseño apareado, escala ordinal ni supuestos.
  - *Nivel 2:* Selecciona prueba estándar entre 2 grupos o ANOVA simple con guía en supuestos.
  - *Nivel 3:* Verifica supuestos, ejecuta pruebas paramétricas/no paramétricas y reporta $p$-valor + tamaño de efecto + IC.
  - *Nivel 4:* Calcula potencia a priori, diagnostica colinealidad/interacciones y detecta fallas metodológicas como *p-hacking* o pseudorreplicación.

## 5. Prerrequisitos
- **Obligatorios:** Probabilidad, TCL, intervalos y prueba $t$/$\chi^2$ base (`probability-statistics`), nociones de `python` o análisis tabular (`data-science`).
- **Protocolo ante vacío `E1`:** Si confunde desviación estándar ($s$) con error estándar ($s/\sqrt{n}$) o muestras dependientes vs. independientes, pausar 1 turno para revisar distribuciones muestrales en `probability-statistics`.

## 6. Conceptos Fundamentales
- **$p$-valor vs. Tamaño de efecto:** Con $n = 50\,000$, una diferencia irrelevante puede dar $p < 0.001$; con $n = 6$, un efecto enorme puede dar $p = 0.12$ por baja potencia ($1-\beta$).
- Independencia de observaciones (evitar **pseudorreplicación**, ej. tratar 100 mediciones del mismo sujeto como $n=100$ sujetos independientes).
- Corrección por comparaciones múltiples (Bonferroni / Holm / Tukey HSD).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Formular $H_0, H_1$ y nivel $\alpha$ a priori → identificar escala de variable respuesta y estructura de grupos (independiente/apareado, $\ge 2$ grupos) → revisar supuestos en residuales → ejecutar prueba y corrección post-hoc si aplica → reportar estadístico, gl, $p$-valor exacto, IC y tamaño de efecto.
2. **Verificación obligatoria del agente:** Ejecutar cálculos y scripts reproducibles con `execute_code` en Python (`scipy.stats`, `statsmodels` si disponible, o implementación explícita) sobre datos de ejemplo o del estudiante antes de concluir.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para árbol de decisión de pruebas estadísticas y tamaño de efecto.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para detectar pseudorreplicación o confusión entre relevancia práctica y estadística.
- `METHODOLOGIES/ACTIVE_RECALL.md` para elegir prueba correcta ante distintos escenarios experimentales.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Ejecutar 10 pruebas $t$ por pares sin corrección tras ignorar un ANOVA global | Error tipo I acumulado ($1 - 0.95^{10} \approx 40\%$) | Calcular probabilidad de al menos un falso positivo y usar ANOVA + Tukey/Holm |
| `E2` | Evaluar normalidad sobre toda la muestra junta en lugar de hacerlo por grupo o sobre los **residuales** | Rechaza normalidad cuando en realidad los grupos tienen medias distintas (bimodal) | Inspeccionar residuales del modelo |
| `E3` | Concluir "se demuestra que $H_0$ es verdadera" cuando $p = 0.25$ | Confunde ausencia de evidencia con evidencia de ausencia | Revisar potencia estadística y anchura del intervalo de confianza |

## 10. Ejercicios Progresivos
- **Nivel 1:** Elegir la prueba estadística correcta para 5 diseños distintos justificando escala y dependencia.
- **Nivel 2:** Comparación de 2 grupos (verificar supuestos, decidir $t$-Student/Welch/Mann-Whitney y calcular $d$ de Cohen).
- **Nivel 3:** ANOVA de un factor + verificación de residuales + post-hoc Tukey/Holm en Python.
- **Nivel 4:** Regresión múltiple con análisis de VIF, residuales, interacción y cálculo de potencia muestral a priori.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo verificación de supuestos, tamaño de efecto e interpretación cautelosa sin *p-hacking*.
- **Prueba anti-memorización:** Explicar qué pasa si repetimos mediciones en 5 pacientes 20 veces cada uno y ejecutamos un test con $n=100$ asumiendo independencia.

## 12. Aplicaciones Profesionales
- Análisis de tesis experimentales, ensayos de laboratorio e ingeniería, bioestadística, investigación educativa y evaluación A/B en tecnología.

## 13. Bibliografía Verificable
- Montgomery, D. C. (2019). *Design and Analysis of Experiments* (10th ed.). Wiley (ISBN 978-1119634256).
- Ross, S. M. (2020). *Introduction to Probability and Statistics for Engineers and Scientists* (6th ed.). Elsevier (ISBN 978-0128243466).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/research/scientific-statistics/` (o `KNOWLEDGE/research/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para diseñar aleatorización, bloques y arreglos factoriales → `skill_view("experimental-design")`.
- Para fundamentos de distribuciones y Bayes → `skill_view("probability-statistics")`.
- Para limpieza de datos y scripts reproducibles → `skill_view("data-science")` o `skill_view("python")`.
