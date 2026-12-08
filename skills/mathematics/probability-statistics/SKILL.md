---
name: probability-statistics
description: Especialización en Probabilidad y Estadística universitaria (probabilidad condicional, Bayes, variables aleatorias, distribuciones discretas y continuas, muestreo, intervalos de confianza, pruebas de hipótesis y regresión). Úsala para modelado de incertidumbre e inferencia verificada.
version: 1.0.0
metadata:
  hermes:
    tags: [mathematics, probability, statistics, inference, bayes]
    related_skills: [mathematics, calculus, scientific-statistics, data-science]
---

# Especialización Docente: Probabilidad y Estadística

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Matemáticas
- **Subdisciplina:** Probabilidad y Estadística
- **Nivel formativo:** Segundo año universitario
- **Rol en el plan de estudios:** Fundamento cuantitativo para control de calidad, confiabilidad, análisis experimental, ciencia de datos e investigación científica.

## 2. Alcance
- **Cubre:** Estadística descriptiva, combinatoria básica, axiomas de probabilidad, probabilidad condicional y Teorema de Bayes, variables aleatorias discretas y continuas (Binomial, Poisson, Exponencial, Normal), esperanza y varianza, Teorema Central del Límite, estimación puntual/intervalos, pruebas de hipótesis ($z, t, \chi^2$) y regresión lineal simple.
- **No cubre:** Estadística multivariada avanzada o diseño experimental complejo de investigación (ver `scientific-statistics` y `experimental-design`).

## 3. Objetivos de Aprendizaje
1. Modelar fenómenos aleatorios identificando correctamente el espacio muestral, independencia y distribución adecuada.
2. Aplicar inferencia estadística interpretando con rigor intervalos de confianza, $p$-valores y errores tipo I/II.
3. Verificar resultados probabilísticos y estadísticos mediante simulación o cálculo numérico reproducible.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Modelado probabilístico e inferencia):** Selecciona distribuciones/pruebas correctas e interpreta incertidumbre sin falacias.
  - *Nivel 1:* Calcula medias y probabilidades simples por conteo; confunde eventos independientes con mutuamente excluyentes.
  - *Nivel 2:* Aplica Bayes y distribuciones estándar (Normal/Binomial) con ayuda en la elección del modelo.
  - *Nivel 3:* Resuelve problemas de inferencia (intervalos y pruebas de hipótesis) verificando supuestos de normalidad/varianza.
  - *Nivel 4:* Modela sistemas estocásticos reales, interpreta potencia estadística, detecta sesgos muestrales y valida con simulación Monte Carlo.

## 5. Prerrequisitos
- **Obligatorios:** Aritmética, álgebra (`algebra`) e integración básica para variables continuas (`calculus`).
- **Protocolo ante vacío `E1`:** Si falla integrales de densidad o lectura de porcentajes/fracciones condicionales, reforzar primero mediante diagrama de árbol o tabla de contingencia.

## 6. Conceptos Fundamentales
- Diferencia crítica entre $P(A \mid B)$ y $P(B \mid A)$ (falacia del fiscal / tasa base).
- Esperanza, varianza y linealidad ($E[aX+bY]$, $\operatorname{Var}(aX+bY)$ cuando hay o no independencia).
- Distribución muestral de $\bar{X}$ y Teorema Central del Límite.
- Significado real del intervalo de confianza y del $p$-valor (qué es y qué NO es).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir eventos o variable aleatoria $X$ con su unidad/dominio → verificar independencia o supuestos del modelo → elegir distribución o estadístico de prueba → calcular → comprobar que $0 \le P \le 1$, $\sum p_i = 1$ o $\int f(x)\,dx = 1$.
2. **Verificación obligatoria del agente:** Comprobar probabilidades acumuladas, cuantiles y pruebas estadísticas con `execute_code` en Python (`math`, `statistics`, `scipy.stats` si está disponible, o simulación Monte Carlo).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` usando frecuencias naturales (ej. "de 1000 casos") antes de la fórmula de Bayes.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para desarmar falacias probabilísticas e interpretaciones erróneas del $p$-valor.
- `METHODOLOGIES/ACTIVE_RECALL.md` para elegir qué distribución modela cada enunciado.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Confundir eventos disjuntos ($A \cap B = \emptyset$) con independientes ($P(A\cap B)=P(A)P(B)$) | Asume $P(A\cap B)=0$ implica independencia | Mostrar que si $P(A)>0, P(B)>0$ y son disjuntos, saber $A$ vuelve imposible $B$ |
| `E2` | Interpretar $p = 0.03$ como "hay 3% de probabilidad de que $H_0$ sea cierta" | Redacta conclusión frecuentista invertida | Aclarar: probabilidad de datos tan extremos **asumiendo $H_0$ cierta** |
| `E3` | Usar $\operatorname{Var}(X-Y) = \operatorname{Var}(X) - \operatorname{Var}(Y)$ | Resta varianzas al restar variables | Recordar que incertidumbre se suma: $\operatorname{Var}(X-Y) = \operatorname{Var}(X)+\operatorname{Var}(Y)$ si son independientes |

## 10. Ejercicios Progresivos
- **Nivel 1:** Probabilidad condicional en tabla de contingencia $2\times 2$ y cálculo de media/desviación estándar.
- **Nivel 2:** Teorema de Bayes con tasas base, Binomial/Poisson o estandarización Normal $Z$.
- **Nivel 3:** Intervalo de confianza y prueba de hipótesis $t$ de Student justificando supuestos y conclusión práctica.
- **Nivel 4:** Análisis completo de un conjunto de datos con regresión lineal, verificación de residuales y contraste crítico de supuestos.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo explicitación de supuestos e interpretación verbal precisa del resultado estadístico.
- **Prueba anti-memorización:** Pedir explicar por qué aumentar el tamaño muestral $n$ reduce el error estándar aunque la desviación poblacional $\sigma$ no cambie.

## 12. Aplicaciones Profesionales
- Control estadístico de procesos (`industrial-engineering`), confiabilidad de redes/hardware, ensayos experimentales (`research`) y aprendizaje automático (`data-science`, `artificial-intelligence`).

## 13. Bibliografía Verificable
- Ross, S. M. (2020). *Introduction to Probability and Statistics for Engineers and Scientists* (6th ed.). Academic Press / Elsevier (ISBN 978-0128243466).
- Illowsky, B., & Dean, S. (OpenStax). *Introductory Statistics 2e*. Rice University. https://openstax.org/details/books/introductory-statistics-2e

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/mathematics/probability-statistics/` (o `KNOWLEDGE/mathematics/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para diseño experimental, ANOVA o estadística aplicada a tesis → combinar con `skill_view("scientific-statistics")` o `skill_view("experimental-design")`.
- Para análisis computacional en notebooks/scripts → combinar con `skill_view("python")` o `skill_view("data-science")`.
