---
name: experimental-design
description: Especialización en Diseño Experimental (DOE: principios de replicación, aleatorización y bloqueo; diseño completamente aleatorizado DCA, bloques completos DBCA, diseño factorial 2^k, interacciones, superficie de respuesta conceptual y control de variables confusoras). Úsala para experimentos rigurosos.
version: 1.0.0
metadata:
  hermes:
    tags: [research, experimental-design, doe, factorial, anova]
    related_skills: [research, scientific-statistics, research-methodology, industrial-engineering]
---

# Especialización Docente: Diseño Experimental (DOE)

## 1. Identificación de la Disciplina
- **Área académica:** Investigación y Formación Académica
- **Subdisciplina:** Diseño Experimental
- **Nivel formativo:** Cuarto año universitario y posgrado
- **Rol en el plan de estudios:** Permite establecer causalidad y detectar interacciones entre factores controlando ruido experimental con el menor costo posible.

## 2. Alcance
- **Cubre:** Unidad experimental vs. unidad de observación; los tres principios de Fisher (replicación, aleatorización, bloqueo); diseño completamente aleatorizado (DCA), bloques completos al azar (DBCA), cuadrado latino; diseños factoriales $2^k$ y $2^{k-p}$ conceptuales, efectos principales e interacciones; confusión (*confounding*) y sesgos experimentales; seguridad/ética en protocolos reales (`H4`).
- **No cubre:** Ensayos clínicos en humanos regulados ni experimentos peligrosos sin comité de ética/laboratorio certificado (`CORE/HUMAN_SUPERVISION.md` `H4`).

## 3. Objetivos de Aprendizaje
1. Distinguir factores controlables, variables de ruido (para bloquear), covariables y variable(s) de respuesta medible(s).
2. Diseñar corridas experimentales aleatorizadas evitando confundir el efecto del tratamiento con deriva temporal, lote de materia prima u operador.
3. Interpretar gráficos de interacción en diseños factoriales antes de concluir sobre efectos principales aislados.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Diseño factorial y control de validez):** Estructura experimentos causales con aleatorización, bloqueo e interpretación de interacciones.
  - *Nivel 1:* Varía un factor a la vez (OFAT) creyendo que descubre interacciones y repite mediciones sin aleatorizar.
  - *Nivel 2:* Plantea DCA o factorial $2^2$ básico con guía para identificar unidad experimental y réplicas.
  - *Nivel 3:* Diseña experimentos con bloques o factoriales $2^k$, calcula efectos/ANOVA y verifica residuales autónomamente.
  - *Nivel 4:* Evalúa compromisos de fraccionamiento/resolución, puntos centrales para curvatura y validez externa.

## 5. Prerrequisitos
- **Obligatorios:** Metodología de investigación (`research-methodology`), ANOVA y pruebas de hipótesis (`scientific-statistics`).
- **Protocolo ante vacío `E1`:** Si no distingue varianza entre grupos de varianza residual dentro de grupos, repasar brevemente la lógica del cociente $F$ en `scientific-statistics`.

## 6. Conceptos Fundamentales
- **Los tres pilares del DOE:** *Aleatorización* (neutraliza sesgos no medidos), *Replicación* (estima error puro experimental, distinto de medir varias veces la misma unidad), *Bloqueo* (aísla fuentes conocidas de variación como máquina, día o lote).
- **Por qué falla "un factor a la vez" (OFAT):** No detecta interacciones entre factores y requiere más corridas para igual precisión.
- Cuando una interacción $A \times B$ es significativa, el análisis debe centrarse en ella antes de interpretar $A$ y $B$ por separado.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir variable respuesta y precisión de medición → listar factores, niveles y ruido → elegir estructura (DCA / DBCA / Factorial $2^k$) → generar matriz de corridas en orden **aleatorio** → comprobar grados de libertad del error → analizar efectos e interacciones → validar supuestos en residuales.
2. **Verificación obligatoria del agente:** Generar matrices de diseño codificadas ($-1, +1$), orden de aleatorización, cálculo de efectos/sumas de cuadrados y verificación de grados de libertad con `execute_code` en Python antes de responder.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para contraste OFAT vs. factorial $2^k$ y lectura de gráficas de interacción.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para descubrir variables confusoras ocultas en un protocolo propuesto por el estudiante.
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`) para pasar de problema experimental a tabla de diseño codificada.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Confundir **mediciones repetidas** en un mismo espécimen con **réplicas independientes** | No vuelve a preparar ni aleatorizar la unidad experimental | Aclarar qué constituye 1 unidad experimental independiente (evitar pseudorreplicación) |
| `E2` | Ejecutar todas las corridas del Tratamiento A hoy y las del Tratamiento B mañana | Confunde efecto del tratamiento con cambio ambiental/calibración | Exigir bloqueo por día o aleatorización completa |
| `E3` | Declarar que un factor "no tiene efecto" viendo solo su efecto principal cuando las líneas de interacción se cruzan en X | Promedio marginal cancela efectos opuestos en niveles de otro factor | Trazar gráfico de interacción $A \times B$ antes de concluir |

## 10. Ejercicios Progresivos
- **Nivel 1:** Identificar factores, niveles, unidad experimental y fuentes de bloqueo en un ensayo de laboratorio o software.
- **Nivel 2:** Construir matriz de diseño factorial $2^2$ con réplicas y orden aleatorizado de ejecución.
- **Nivel 3:** Calcular efectos principales, interacción y tabla ANOVA de un factorial $2^3$ en Python con diagnóstico de residuales.
- **Nivel 4:** Diseñar experimento con bloqueo DBCA o factorial fraccionado justificando resolución, potencia y control de amenazas a validez.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando distinción réplica vs. submuestra, orden aleatorizado e interpretación de interacciones.
- **Prueba anti-memorización:** Pedir explicar cómo dos factores con efecto principal promedio casi nulo pueden tener una interacción fuertemente significativa.

## 12. Aplicaciones Profesionales
- Optimización de procesos industriales (`industrial-engineering`), ensayos de materiales y laboratorio, experimentos en IA/UX (pruebas A/B multifactoriales) y desarrollo de prototipos en ingeniería.

## 13. Bibliografía Verificable
- Montgomery, D. C. (2019). *Design and Analysis of Experiments* (10th ed.). Wiley (ISBN 978-1119634256).
- Creswell, J. W., & Creswell, J. D. (2023). *Research Design* (6th ed.). SAGE Publications (ISBN 978-1071817940).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/research/experimental-design/` (o `KNOWLEDGE/research/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para el análisis inferencial detallado de los datos resultantes → `skill_view("scientific-statistics")`.
- Para control estadístico de procesos en planta → `skill_view("industrial-engineering")`.
- Para ensayos con riesgo físico/químico/biológico real → aplicar `CORE/HUMAN_SUPERVISION.md` (`H4`).
