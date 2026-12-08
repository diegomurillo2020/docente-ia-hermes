# Autovalores, Autovectores y Diagonalización de Matrices

## 1. Nombre y Definición
- **Tema:** Valores propios (autovalores), vectores propios (autovectores) y diagonalización de operadores lineales en $\mathbb{R}^n$ / $\mathbb{C}^n$.
- **Definición formal:** Sea $A \in \mathbb{R}^{n\times n}$. Un escalar $\lambda$ es un **autovalor** de $A$ si existe un vector **no nulo** $v \neq \vec{0}$ tal que:
  $$A v = \lambda v.$$
  Todo vector no nulo $v$ que satisface esta ecuación es un **autovector** asociado a $\lambda$.

## 2. Objetivos de Aprendizaje
1. Interpretar geométricamente los autovectores como direcciones invariantes que solo se escalan (o invierten) bajo la transformación $A$.
2. Calcular el polinomio característico, los autovalores y las bases de cada subespacio propio $E_\lambda = \ker(A - \lambda I)$.
3. Determinar cuándo una matriz es diagonalizable ($A = P D P^{-1}$) y usar la diagonalización para calcular potencias $A^k$ o resolver sistemas dinámicos lineales.

## 3. Prerrequisitos
- Operaciones con matrices, determinantes y eliminación gaussiana (`skills/mathematics/linear-algebra/SKILL.md`).
- Resolución de polinomios característicos (`skills/mathematics/algebra/SKILL.md`).

## 4. Desarrollo Conceptual
Una matriz $A$ aplicada a un vector cualquiera suele **rotarlo y estirarlo**. Sin embargo, existen direcciones privilegiadas donde $A v$ queda exactamente sobre la misma recta que $v$: su dirección no gira, únicamente cambia de longitud (y de sentido si $\lambda < 0$) por un factor $\lambda$.

Es esencial distinguir la **multiplicidad algebraica** (cuántas veces aparece $\lambda$ como raíz del polinomio característico) de la **multiplicidad geométrica** ($\dim \ker(A - \lambda I)$, cuántos autovectores linealmente independientes existen para $\lambda$). Una matriz es diagonalizable sobre su cuerpo si y solo si tiene $n$ autovectores linealmente independientes — equivalentemente, cuando para todo autovalor ambas multiplicidades coinciden y el polinomio factoriza completamente.

## 5. Fundamento Matemático o Científico
- **Ecuación característica:** $A v = \lambda v \iff (A - \lambda I)v = \vec{0}$ tiene solución no trivial $v \neq \vec{0} \iff \det(A - \lambda I) = 0$.
- **Invariantes útiles de comprobación:**
  - $\operatorname{tr}(A) = \sum_{i=1}^n a_{ii} = \sum_{i=1}^n \lambda_i$.
  - $\det(A) = \prod_{i=1}^n \lambda_i$.
- **Teorema de diagonalización:** $A = P D P^{-1}$ con $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ y columnas de $P$ iguales a una base de autovectores $[v_1 \mid \dots \mid v_n]$. Entonces $A^k = P D^k P^{-1}$.
- **Teorema espectral (matrices simétricas reales):** Si $A = A^T \in \mathbb{R}^{n\times n}$, todos sus autovalores son reales, autovectores de autovalores distintos son ortogonales y $A$ siempre es ortogonalmente diagonalizable ($A = Q \Lambda Q^T$).

## 6. Ejemplos Resueltos
### Ejemplo 1 — Autovalores, autovectores y cálculo de $A^3$
Sea $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$. Halla sus autovalores, autovectores, diagonaliza $A$ y calcula $A^3$.

1. **Polinomio característico:**
   $$\det(A - \lambda I) = (4-\lambda)(3-\lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2) = 0.$$
   Autovalores: $\lambda_1 = 5$, $\lambda_2 = 2$. *(Comprobación: $\lambda_1+\lambda_2 = 7 = \operatorname{tr}(A)$ y $\lambda_1\lambda_2 = 10 = \det(A)$).*
2. **Autovectores:**
   - Para $\lambda_1 = 5$: $(A - 5I)v = \begin{pmatrix} -1 & 1 \\ 2 & -2 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix} \implies x = y \implies v_1 = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$.
   - Para $\lambda_2 = 2$: $(A - 2I)v = \begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix} \implies 2x + y = 0 \implies v_2 = \begin{pmatrix} 1 \\ -2 \end{pmatrix}$.
3. **Diagonalización y $A^3$:**
   $$P = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}, \quad D = \begin{pmatrix} 5 & 0 \\ 0 & 2 \end{pmatrix}, \quad P^{-1} = -\frac{1}{3}\begin{pmatrix} -2 & -1 \\ -1 & 1 \end{pmatrix} = \frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}.$$
   $$A^3 = P D^3 P^{-1} = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}\begin{pmatrix} 125 & 0 \\ 0 & 8 \end{pmatrix}\frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix} = \begin{pmatrix} 86 & 39 \\ 78 & 47 \end{pmatrix}.$$
   *(Verificado por multiplicación directa $A \cdot A \cdot A$).*

### Ejemplo 2 — Matriz invertible que NO es diagonalizable
Analiza $B = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ (cizalla horizontal).
1. $\det(B - \lambda I) = (1-\lambda)^2 = 0 \implies \lambda = 1$ (multiplicidad algebraica $2$).
2. Subespacio propio: $(B - I)v = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix} \implies y = 0$.
   La base de $E_1$ tiene dimensión $1$ (multiplicidad geométrica $1 < 2$).
3. **Conclusión:** Aunque $\det(B) = 1 \neq 0$ (es invertible), $B$ **no es diagonalizable** porque no posee 2 autovectores linealmente independientes.

## 7. Aplicaciones Reales
- **Ciencia de datos e IA:** Análisis de Componentes Principales (PCA) sobre la matriz de covarianza simétrica; PageRank como autovector dominante de una cadena de Markov.
- **Ingeniería mecánica y civil:** Modos naturales de vibración y frecuencias de resonancia; direcciones y esfuerzos principales del tensor de tensiones.
- **Sistemas dinámicos y control:** Estabilidad de sistemas $x_{k+1} = Ax_k$ ($|\lambda_i| < 1$) y $\dot{x}=Ax$ ($\operatorname{Re}(\lambda_i) < 0$).

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Verifica si $v = (2, -1)^T$ es autovector de $C = \begin{pmatrix} 3 & 2 \\ -1 & 0 \end{pmatrix}$ y halla su autovalor. *(Clave: $Cv = (4, -2)^T = 2v$, sí con $\lambda = 2$).*
- **Nivel 2 (Intermedio):** Halla autovalores, autovectores y $P, D$ para $M = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$. *(Clave: $\lambda = 2, 3$; $v_1=(1,-1)^T, v_2=(0,1)^T$).*
- **Nivel 3 (Autónomo):** Determina para qué valores de $k$ la matriz $\begin{pmatrix} 2 & k \\ 0 & 2 \end{pmatrix}$ es diagonalizable. *(Clave: únicamente para $k = 0$).*
- **Nivel 4 (Reto / Transferencia):** Modela una cadena de Markov $2\times 2$ con $M = \begin{pmatrix} 0.8 & 0.3 \\ 0.2 & 0.7 \end{pmatrix}$ y usa diagonalización para hallar la distribución estacionaria cuando $k \to \infty$. *(Criterio: $\lambda_1 = 1$ da $(0.6, 0.4)^T$ normalizado y $|\lambda_2| = 0.5 < 1$ decae a cero).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2`):** Aceptar el vector nulo $\vec{0}$ como autovector. Por definición todo autovector debe ser $v \neq \vec{0}$; si $\ker(A - \lambda I) = \{\vec{0}\}$, ese $\lambda$ no es autovalor.
- **Error 2 (`E2`):** Confundir invertibilidad con diagonalizabilidad (ver Ejemplo 2; o recíprocamente, la matriz nula es diagonalizable con $\lambda=0$ aunque no es invertible).
- **Error 3 (`E4`):** Resolver $\det(A - \lambda I) = 0$ y luego sustituir $A$ en vez de $(A - \lambda I)$ al buscar el núcleo, o alterar el orden entre columnas de $P$ y entradas diagonales de $D$.

## 10. Bibliografía Verificable
- Strang, G. (2023). *Introduction to Linear Algebra* (6th ed.). Wellesley-Cambridge Press (ISBN 978-1733146678).
- Lay, D. C., Lay, S. R., & McDonald, J. J. (2016). *Linear Algebra and Its Applications* (5th ed.). Pearson.
