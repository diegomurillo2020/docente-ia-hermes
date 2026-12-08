# Probabilidad Condicional, Teorema de Bayes y Pruebas de Hipótesis

## 1. Nombre y Definición
- **Tema:** Probabilidad condicional, Teorema de Bayes e inferencia estadística mediante pruebas de hipótesis.
- **Definiciones formales:**
  - **Probabilidad condicional:** Para $P(B) > 0$, $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$.
  - **Teorema de Bayes:** Para una partición $\{B_i\}$ del espacio muestral con $P(B_i) > 0$ y $P(A) > 0$:
    $$P(B_k \mid A) = \frac{P(A \mid B_k)\,P(B_k)}{\sum_i P(A \mid B_i)\,P(B_i)}.$$
  - **Prueba de hipótesis:** Procedimiento inferencial que contrasta una hipótesis nula ($H_0$) frente a una alternativa ($H_1$) mediante un estadístico de prueba y un nivel de significancia $\alpha$.

## 2. Objetivos de Aprendizaje
1. Actualizar probabilidades a priori ante nueva evidencia evitando confundir $P(A \mid B)$ con $P(B \mid A)$.
2. Formular correctamente $H_0$ y $H_1$, elegir el estadístico adecuado ($z, t$) e interpretar el $p$-valor sin falacias.
3. Distinguir error tipo I ($\alpha$), error tipo II ($\beta$), potencia ($1-\beta$) y tamaño de efecto.

## 3. Prerrequisitos
- Conjuntos, combinatoria elemental y variables aleatorias (`skills/mathematics/probability-statistics/SKILL.md`).
- Manipulación algebraica y áreas bajo curvas (`skills/mathematics/algebra/SKILL.md`).

## 4. Desarrollo Conceptual
En probabilidad aplicada, casi nunca se evalúan eventos aislados sino eventos **condicionados por evidencia nueva**. El error humano más común consiste en ignorar la **tasa base** (*base-rate fallacy*): si una condición es muy rara ($1\%$), incluso una prueba diagnóstica con $95\%$ de sensibilidad y $90\%$ de especificidad produce mayoritariamente falsos positivos cuando da positivo.

En inferencia frecuentista, el **$p$-valor** mide qué tan probable sería observar datos tan o más extremos que los obtenidos **suponiendo que $H_0$ es verdadera**. Nunca mide la probabilidad de que $H_0$ sea cierta (eso requeriría un análisis bayesiano con probabilidad a priori).

## 5. Fundamento Matemático o Científico
- **Independencia vs. Exclusión mutua:** $A$ y $B$ son independientes si $P(A \cap B) = P(A)P(B)$; son mutuamente excluyentes si $A \cap B = \emptyset$ ($P(A \cap B) = 0$). Si $P(A)>0$ y $P(B)>0$, eventos disjuntos son necesariamente **dependientes**.
- **Estadístico $t$ de una muestra** (varianza poblacional $\sigma^2$ desconocida, muestra aleatoria de tamaño $n$ aproximadamente normal o $n$ grande por TCL):
  $$t = \frac{\bar{X} - \mu_0}{s / \sqrt{n}} \sim t_{n-1} \quad \text{bajo } H_0: \mu = \mu_0.$$
- **Errores de decisión:**
  - **Error Tipo I ($\alpha$):** Rechazar $H_0$ siendo $H_0$ verdadera (falso positivo).
  - **Error Tipo II ($\beta$):** No rechazar $H_0$ siendo $H_1$ verdadera (falso negativo); potencia $= 1 - \beta$.

## 6. Ejemplos Resueltos
### Ejemplo 1 — Teorema de Bayes y tasa base
Un tamizaje para una falla en piezas industriales (prevalencia $P(D) = 0.01$) tiene sensibilidad $P(+ \mid D) = 0.95$ y tasa de falso positivo $P(+ \mid D^c) = 0.10$. Si una pieza elegida al azar da positivo, ¿cuál es la probabilidad real de que tenga la falla?

1. **Probabilidad total de positivo:**
   $$P(+) = P(+ \mid D)P(D) + P(+ \mid D^c)P(D^c) = (0.95)(0.01) + (0.10)(0.99) = 0.0095 + 0.0990 = 0.1085.$$
2. **Aplicación de Bayes:**
   $$P(D \mid +) = \frac{0.0095}{0.1085} \approx 0.0876 \text{ (}8.76\%\text{)}.$$
   *(Intuición con frecuencias naturales de 1000 piezas: 10 tienen falla y ~9.5 dan $+$; 990 están sanas y ~99 dan $+$. Total positivos $= 108.5$, reales $= 9.5/108.5 \approx 8.76\%$).*

### Ejemplo 2 — Prueba de hipótesis de media con $\sigma$ desconocida
Un fabricante afirma que sus resistencias tienen media $\mu = 100\,\Omega$. Se toma una muestra de $n = 25$ resistencias con $\bar{x} = 98.2\,\Omega$ y $s = 3.0\,\Omega$. Contrasta con $\alpha = 0.05$ (bilateral).

1. **Hipótesis:** $H_0: \mu = 100\,\Omega$, $H_1: \mu \neq 100\,\Omega$.
2. **Estadístico $t$:**
   $$t_0 = \frac{98.2 - 100}{3.0 / \sqrt{25}} = \frac{-1.8}{0.6} = -3.0, \quad gl = 24.$$
3. **Decisión:** El valor crítico bilateral para $gl = 24, \alpha = 0.05$ es $t_{0.025, 24} \approx 2.064$. Como $|t_0| = 3.0 > 2.064$ ($p \approx 0.0062 < 0.05$), se rechaza $H_0$: existe evidencia muestral de que la media difiere de $100\,\Omega$.

## 7. Aplicaciones Reales
- **Ingeniería industrial y calidad:** Detección de defectos en líneas de producción y planes de muestreo.
- **Inteligencia artificial:** Clasificadores Naive Bayes y filtrado bayesiano de incertidumbre en sensores.
- **Investigación científica:** Validación experimental de tratamientos frente a grupos control.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** En una fábrica, la máquina A produce $60\%$ (2% defectuoso) y la B el $40\%$ (5% defectuoso). Halla la probabilidad total de que una pieza al azar sea defectuosa. *(Clave: $0.60(0.02)+0.40(0.05) = 0.032$).*
- **Nivel 2 (Intermedio):** Del ejercicio anterior, si la pieza resultó defectuosa, ¿cuál es la probabilidad de que provenga de la máquina B? *(Clave: $0.020/0.032 = 0.625$).*
- **Nivel 3 (Autónomo):** Una muestra de $n=16$ mediciones da $\bar{x}=52.4, s=4.0$. Contrasta $H_0: \mu \le 50$ vs. $H_1: \mu > 50$ con $\alpha = 0.05$. *(Clave: $t_0 = 2.40, gl=15$, $t_{0.05,15} \approx 1.753 \implies$ rechaza $H_0$).*
- **Nivel 4 (Reto / Transferencia):** Explica por qué reducir $\alpha$ de $0.05$ a $0.001$ sin aumentar $n$ incrementa el error tipo II ($\beta$) y qué tamaño de efecto mínimo justificará mantener $n$ moderado. *(Criterio: relación inversa $\alpha$ vs. $\beta$ para $n$ y $\Delta$ fijos).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2` — Inversión de condicionales):** Igualar $P(\text{síntoma} \mid \text{falla})$ con $P(\text{falla} \mid \text{síntoma})$ omitiendo la prevalencia previa $P(\text{falla})$.
- **Error 2 (`E2` — Interpretación errónea del $p$-valor):** Decir *"si $p = 0.02$, hay 2% de probabilidad de que $H_0$ sea cierta"*. Falso: $p$ asume que $H_0$ es 100% cierta y mide compatibilidad de los datos con ella.
- **Error 3 (`E3` — Aceptar $H_0$ como prueba definitiva):** *"No rechazar $H_0$"* con $n=5$ suele reflejar falta de potencia estadística, no igualdad exacta.

## 10. Bibliografía Verificable
- Ross, S. M. (2020). *Introduction to Probability and Statistics for Engineers and Scientists* (6th ed.). Elsevier (ISBN 978-0128243466).
- Illowsky, B., & Dean, S. (OpenStax). *Introductory Statistics 2e*. Rice University. https://openstax.org/details/books/introductory-statistics-2e
