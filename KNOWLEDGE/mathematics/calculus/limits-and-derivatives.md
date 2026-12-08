# Límites, Continuidad, Derivada y Optimización

## 1. Nombre y Definición
- **Tema:** Límites, Continuidad, Derivación, Regla de la Cadena y Optimización en una variable real.
- **Definición formal:**
  - **Límite:** $\lim_{x \to a} f(x) = L$ significa que para todo $\varepsilon > 0$ existe $\delta > 0$ tal que si $0 < |x - a| < \delta$, entonces $|f(x) - L| < \varepsilon$.
  - **Derivada:** $f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}$, siempre que este límite exista finito; mide la tasa de variación instantánea y la pendiente de la recta tangente a $y=f(x)$ en $x=a$.

## 2. Objetivos de Aprendizaje
1. Distinguir entre el comportamiento local $\lim_{x\to a} f(x)$ y el valor puntual $f(a)$ para diagnosticar discontinuidades evitables, de salto o infinitas.
2. Aplicar con rigor las reglas de producto, cociente y cadena en funciones compuestas, verificando diferenciabilidad.
3. Plantear y resolver problemas aplicados de optimización identificando dominio factible, puntos críticos y criterio de extremo global.

## 3. Prerrequisitos
- Álgebra de polinomios, factorización, racionalización y dominio de funciones (`skills/mathematics/algebra/SKILL.md`).
- Trigonometría en radianes, exponenciales y logaritmos.

## 4. Desarrollo Conceptual
El concepto de límite resuelve la paradoja de medir el cambio **en un instante**: en física clásica, la velocidad media $\frac{\Delta x}{\Delta t}$ requiere dos instantes distintos ($\Delta t \neq 0$), pero el límite permite estudiar qué tendencia tiene el cociente incremental cuando $\Delta t$ se vuelve arbitrariamente pequeño sin dividir por cero.

La **continuidad** en $x=a$ exige tres condiciones simultáneas: (1) $f(a)$ está definida, (2) $\lim_{x\to a} f(x)$ existe y (3) $\lim_{x\to a} f(x) = f(a)$. Todo punto derivable es necesariamente continuo, pero la recíproca es falsa (ejemplo clásico: $f(x)=|x|$ en $x=0$ es continua, pero no derivable por tener derivadas laterales $-1 \neq +1$).

En **optimización**, buscar $f'(x)=0$ encuentra puntos estacionarios, pero un extremo global en $[a, b]$ puede ocurrir en un punto estacionario, en un punto donde $f'(x)$ no existe o en los extremos del intervalo cerrado.

## 5. Fundamento Matemático o Científico
- **Reglas básicas de derivación:**
  - Producto: $(fg)' = f'g + fg'$.
  - Cociente ($g(x)\neq 0$): $\left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}$.
  - Cadena: $(f \circ g)'(x) = f'(g(x))\,g'(x)$.
- **Teorema de Fermat (extremos locales):** Si $f$ tiene un extremo local en $c$ interior y $f'(c)$ existe, entonces $f'(c) = 0$.
- **Criterio de segunda derivada:** Si $f'(c) = 0$ y $f''(c) > 0$, $c$ es mínimo local; si $f''(c) < 0$, máximo local; si $f''(c) = 0$, el criterio no decide (evaluar cambio de signo de $f'$).
- **Regla de L'Hôpital (hipótesis estrictas):** Solo válida si $\lim \frac{f(x)}{g(x)}$ presenta forma indeterminada $\frac{0}{0}$ o $\frac{\pm\infty}{\pm\infty}$, $g'(x)\neq 0$ en entorno perforado y $\lim \frac{f'(x)}{g'(x)}$ existe (o diverge a $\pm\infty$).

## 6. Ejemplos Resueltos
### Ejemplo 1 — Límite con discontinuidad evitable y derivada compuesta
Calcula $L = \lim_{x \to 2} \frac{x^2 - 4}{x - 2}$ y halla $h'(x)$ para $h(x) = \ln(x^2 + 3x + 1)$ en $x=1$.

1. **Límite:** Al sustituir $x=2$ resulta $\frac{0}{0}$ (indeterminado). Factorizando:
   $$\frac{x^2 - 4}{x - 2} = \frac{(x-2)(x+2)}{x-2} = x + 2 \quad (x \neq 2).$$
   Como el límite en $x\to 2$ no depende de $x=2$, $L = 2 + 2 = 4$. (La función no está definida en $x=2$, es discontinuidad evitable).
2. **Derivada por regla de la cadena:** Sea $u(x) = x^2 + 3x + 1 > 0$ cerca de $x=1$. Entonces:
   $$h'(x) = \frac{1}{u(x)} \cdot u'(x) = \frac{2x + 3}{x^2 + 3x + 1}.$$
   Evaluando en $x=1$: $h'(1) = \frac{2(1)+3}{1+3+1} = \frac{5}{5} = 1$.

### Ejemplo 2 — Optimización geométrica con restricción física
Se desea fabricar un recipiente cilíndrico metálico **abierto en la parte superior** con volumen fijo $V = 1000\,\text{cm}^3$. Halla el radio $r$ y la altura $h$ que minimizan el área superficial total de lámina $A$.

1. **Variables y dominio:** $r > 0$, $h > 0$ en $\text{cm}$.
2. **Restricción:** $V = \pi r^2 h = 1000 \implies h = \frac{1000}{\pi r^2}$.
3. **Función objetivo (base + pared lateral):**
   $$A(r) = \pi r^2 + 2\pi r h = \pi r^2 + \frac{2000}{r}, \quad r \in (0, \infty).$$
4. **Puntos críticos:**
   $$A'(r) = 2\pi r - \frac{2000}{r^2} = 0 \implies 2\pi r^3 = 2000 \implies r = \left(\frac{1000}{\pi}\right)^{1/3} \approx 6.8278\,\text{cm}.$$
5. **Verificación de mínimo global:** $A''(r) = 2\pi + \frac{4000}{r^3} > 0$ para todo $r > 0$ (función estrictamente convexa en $(0,\infty)$). Por tanto, es mínimo absoluto.
6. **Altura y área mínima:**
   $$h = \frac{1000}{\pi r^2} = \frac{\pi r^3}{\pi r^2} = r \approx 6.8278\,\text{cm}, \quad A_{\min} \approx 439.3776\,\text{cm}^2.$$
   *(Observación física: para un cilindro abierto, la relación óptima es $h = r$; si tuviera tapa, sería $h = 2r$).*

## 7. Aplicaciones Reales
- **Ingeniería mecánica y civil:** Minimización de material en recipientes, tanques y perfiles estructurales; análisis de tasas de deformación.
- **Computación e IA:** Descenso por gradiente para minimizar funciones de pérdida en entrenamiento de modelos.
- **Física:** Velocidad y aceleración instantáneas, flujo térmico y potencia máxima transferida.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Calcula $f'(x)$ para $f(x) = (3x^2 - 1)^4$ y evalúa en $x=1$. *(Clave: $f'(1) = 4(2)^3(6) = 192$).*
- **Nivel 2 (Intermedio):** Halla $\lim_{x \to 0} \frac{\sin(5x)}{2x}$ justificando el límite fundamental usado. *(Clave: $5/2$).*
- **Nivel 3 (Autónomo):** Encuentra máximos y mínimos absolutos de $g(x) = x^3 - 3x^2 + 2$ en $[-1, 3]$. *(Clave: máx $= 2$ en $x=0$ y $x=3$; mín $= -2$ en $x=-1$ y $x=2$).*
- **Nivel 4 (Reto / Transferencia):** Un cable debe ir por tierra (costo $c_1$) y cruzar un río de ancho $W$ bajo el agua (costo $c_2 > c_1$) hasta una estación aguas abajo a distancia $L$. Determina la condición de ángulo óptimo (análoga a la Ley de Snell) y analiza cuándo conviene cruzar directo o caminar por la orilla. *(Criterio: derivar costo total y comprobar caso límite $L$ pequeño vs. grande).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2` — L'Hôpital fuera de hipótesis):** Aplicar L'Hôpital a $\lim_{x\to 1}\frac{x^2+1}{x+1}$. No es $\frac{0}{0}$ ni $\frac{\infty}{\infty}$; por continuidad vale directo $\frac{2}{2}=1$ (derivar daría $\frac{2}{1}=2$, falso).
- **Error 2 (`E2` — Olvidar la regla de la cadena):** Derivar $\sin(3x)$ como $\cos(3x)$ olvidando multiplicar por $3$.
- **Error 3 (`E3` — Olvidar extremos del intervalo):** Buscar solo $f'(x)=0$ en optimización sobre $[a, b]$ y omitir comparar $f(a)$ y $f(b)$.

## 10. Bibliografía Verificable
- Stewart, J., Clegg, D. K., & Watson, S. (2020). *Calculus: Early Transcendentals* (9th ed.). Cengage Learning (ISBN 978-1337613927).
- Strang, G., & Herman, E. (OpenStax). *Calculus Volume 1*. Rice University. https://openstax.org/details/books/calculus-volume-1
