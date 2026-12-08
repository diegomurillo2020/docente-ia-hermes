# Matriz de Consistencia, Escalas de Medición y Validez Experimental

## 1. Nombre y Definición
- **Tema:** Coherencia metodológica (matriz de consistencia), operacionalización de variables y control de validez en diseños experimentales y proyectivos.
- **Definiciones formales:**
  - **Matriz de consistencia:** Instrumento lógico que alinea en una sola tabla problema, objetivos, hipótesis/proposiciones, variables/categorías, metodología, instrumentos y análisis.
  - **Validez interna:** Grado en que un estudio permite atribuir los cambios observados en la variable dependiente a la intervención/factor manipulado y no a variables confusoras.
  - **Diseño factorial $2^k$:** Experimento que evalúa simultáneamente $k$ factores en $2$ niveles cada uno (bajo $-1$, alto $+1$), permitiendo estimar efectos principales e interacciones.

## 2. Objetivos de Aprendizaje
1. Auditar cualquier perfil de investigación o monografía verificando correspondencia exacta entre problema, objetivos específicos, desarrollo y conclusiones.
2. Seleccionar pruebas estadísticas válidas según la escala de medición de cada variable y la independencia de observaciones.
3. Diferenciar diseños preexperimentales débiles de diseños con grupo control, aleatorización o análisis factorial $2^k$.

## 3. Prerrequisitos
- Estadística descriptiva e inferencial básica (`skills/mathematics/probability-statistics/SKILL.md`).
- Habilidades docentes asociadas: `skills/research/research-methodology/SKILL.md`, `experimental-design/SKILL.md`, `thesis-projects/SKILL.md`.

## 4. Desarrollo Conceptual
Gran parte de los trabajos académicos universitarios falla no por el tema elegido, sino por **ruptura de consistencia**: un título promete "evaluar el impacto", los objetivos solo describen un diseño de software, la metodología copia texto de otro estudio y las conclusiones afirman eficacia sin haber medido datos comparativos.

Cuando sí existe experimentación o evaluación empírica, la validez interna exige controlar amenazas clásicas (historia, maduración, sesgo de selección, efecto prueba, instrumentación). Los tres principios de Fisher —**aleatorización, replicación independiente y bloqueo**— neutralizan esas amenazas mucho mejor que "probar una variable a la vez" (OFAT).

## 5. Fundamento Matemático o Científico
- **Escalas de medición (Stevens):**
  - *Nominal:* Categorías sin orden (ej. carrera, sexo) $\to$ moda, frecuencias, $\chi^2$.
  - *Ordinal:* Orden sin distancia uniforme (ej. escala de competencia `0–4`, Likert) $\to$ mediana, RIC, Mann-Whitney / Wilcoxon / Spearman.
  - *Intervalo / Razón:* Distancia métrica constante (razón tiene cero absoluto, ej. tiempo, masa, puntaje porcentual) $\to$ media, $t$-Student, ANOVA, Pearson (verificando supuestos).
- **Cálculo de efectos en factorial $2^2$** (factores $A, B$ con niveles $-1, +1$ y medias de respuesta $(1), a, b, ab$):
  $$\text{Efecto } A = \frac{(a + ab) - ((1) + b)}{2}, \quad \text{Efecto } B = \frac{(b + ab) - ((1) + a)}{2}, \quad \text{Interacción } AB = \frac{((1) + ab) - (a + b)}{2}.$$

## 6. Ejemplos Resueltos
### Ejemplo 1 — Auditoría de matriz de consistencia de un proyecto tecnológico-educativo
Un estudiante propone: *"Sistema de asistencia inteligente para mejorar el rendimiento en Cálculo I"*. Sus objetivos específicos originales son: (1) Leer libros de cálculo; (2) Instalar un agente en Python; (3) Demostrar que todos los alumnos aprueban.
- **Diagnóstico de fallas:**
  - *Objetivo 1 y 2* son actividades operativas, no objetivos investigativos.
  - *Objetivo 3* incurre en sesgo confirmatorio e hipótesis determinista irreal ("todos aprueban").
- **Corrección consistente:**
  - *OE1:* Identificar las brechas de aprendizaje frecuentes y requisitos técnico-pedagógicos del curso de Cálculo I (Instrumento: análisis documental y sonda diagnóstica).
  - *OE2:* Diseñar e implementar la arquitectura modular del prototipo en Hermes Agent integrando estrategias adaptativas y seguimiento de competencias (Instrumento: repositorio validado por arquitectura).
  - *OE3:* Evaluar el desempeño técnico-pedagógico del prototipo mediante casos de prueba estructurados y rúbrica objetiva (Instrumento: matriz de pruebas y criterios de aceptación).

### Ejemplo 2 — Análisis de diseño factorial $2^2$ (Tiempo de respuesta según Modelo y Estrategia)
Se mide una métrica de calidad pedagógica ($0$–$100$, mayor es mejor) combinando factor $A$ (Andamiaje: $-1$ ausente, $+1$ activo) y factor $B$ (Memoria de errores: $-1$ ausente, $+1$ activa), obteniendo medias: $(1)=58$, $a=74$, $b=60$, $ab=88$.
1. **Efecto principal de $A$:** $\frac{(74+88)-(58+60)}{2} = \frac{162-118}{2} = +22.0$ puntos.
2. **Efecto principal de $B$:** $\frac{(60+88)-(58+74)}{2} = \frac{148-132}{2} = +8.0$ puntos.
3. **Interacción $AB$:** $\frac{(58+88)-(74+60)}{2} = \frac{146-134}{2} = +6.0$ puntos.
   *(Interpretación: el efecto de la memoria de errores $B$ es pequeño sin andamiaje [$60-58=+2$], pero se potencia cuando $A$ está activo [$88-74=+14$]; hay sinergia positiva $AB$).*

## 7. Aplicaciones Reales
- **Tesis de ingeniería y ciencias:** Alineación de objetivos con pruebas empíricas de prototipos y evaluación de algoritmos.
- **Investigación educativa e industrial:** Evaluación factorial de intervenciones didácticas o parámetros de manufactura.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Clasifica según Stevens: (a) código de estudiante, (b) nivel de competencia `0–4`, (c) latencia en ms. *(Clave: nominal, ordinal, razón).*
- **Nivel 2 (Intermedio):** Detecta y corrige el error en el objetivo *"Aplicar Python para demostrar que nuestro modelo es el mejor del mundo"*. *(Clave: actividad + sesgo no falsable $\to$ "Evaluar el desempeño de [modelo] frente a [baseline] bajo métrica [X]").*
- **Nivel 3 (Autónomo):** Dado un factorial $2^2$ con $(1)=10, a=18, b=16, ab=12$, calcula efectos principales e interacción e interpreta el cruce. *(Clave: $A=+2, B=+0, AB=-6$; efectos promedio pequeños ocultan interacción negativa fuerte).*
- **Nivel 4 (Reto / Transferencia):** Diseña un protocolo de evaluación pre-post con grupo control equivalente para probar una herramienta educativa evitando contaminación entre grupos y efecto novedad. *(Criterio: aleatorización por conglomerado/sesión, misma evaluación ciega y registro de línea base).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2` — Pseudorreplicación):** Tratar 30 interacciones repetidas del mismo estudiante como $n=30$ participantes independientes.
- **Error 2 (`E3` — Confundir diseño con validación):** Afirmar en conclusiones que un sistema "demostró mejorar el aprendizaje" cuando solo se realizó el diseño de archivos sin pruebas empíricas en estudiantes.

## 10. Bibliografía Verificable
- Creswell, J. W., & Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (6th ed.). SAGE Publications (ISBN 978-1071817940).
- Montgomery, D. C. (2019). *Design and Analysis of Experiments* (10th ed.). Wiley (ISBN 978-1119634256).
- Booth, W. C., Colomb, G. G., Williams, J. M., Bizup, J., & FitzGerald, W. T. (2024). *The Craft of Research* (5th ed.). University of Chicago Press (ISBN 978-0226833880).
