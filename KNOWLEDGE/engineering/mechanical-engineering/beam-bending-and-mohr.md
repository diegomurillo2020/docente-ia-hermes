# Flexión en Vigas (Diagramas $V$-$M$) y Círculo de Mohr

## 1. Nombre y Definición
- **Tema:** Esfuerzo normal por flexión en vigas, relaciones diferenciales carga–cortante–momento y transformación de esfuerzos planos mediante el Círculo de Mohr.
- **Definiciones formales:**
  - **Fórmula de flexión elástica:** $\sigma_x = -\frac{M y}{I}$, donde $M$ es el momento flector interno, $y$ la distancia medida desde el eje neutro centroidal e $I$ el segundo momento de área respecto al eje neutro.
  - **Círculo de Mohr (esfuerzo plano $\sigma_x, \sigma_y, \tau_{xy}$):** Lugar geométrico de los estados de esfuerzo $(\sigma_{x'}, \tau_{x'y'})$ al rotar el elemento un ángulo $\theta$, con centro $C = \frac{\sigma_x+\sigma_y}{2}$ y radio $R = \sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2 + \tau_{xy}^2}$.

## 2. Objetivos de Aprendizaje
1. Construir diagramas de fuerza cortante $V(x)$ y momento flector $M(x)$ verificando saltos, pendientes y extremos.
2. Evaluar esfuerzos normales y cortantes en puntos críticos reales de una sección transversal verificando consistencia de unidades ($\text{MPa}$).
3. Determinar esfuerzos principales $\sigma_1, \sigma_2$, cortante máximo en el plano $\tau_{\max}$ y planos principales usando el Círculo de Mohr.

## 3. Prerrequisitos
- Estática de cuerpo rígido y DCL (`skills/physics/mechanics/SKILL.md`).
- Cálculo integral para centroides y momentos de inercia (`skills/mathematics/calculus/SKILL.md`).
- Habilidad docente asociada: `skills/engineering/mechanical-engineering/SKILL.md` (y `civil-engineering`).

## 4. Desarrollo Conceptual
Cuando una viga se flexiona bajo momento positivo (concavidad hacia arriba, "sonrisa"), las fibras superiores están en **compresión** y las inferiores en **tracción**, pasando por un **eje neutro** donde el esfuerzo normal de flexión vale cero. Al revés que la flexión, el esfuerzo cortante transversal ($\tau = \frac{VQ}{It}$) es nulo en los bordes superior e inferior libres y alcanza su máximo precisamente en el eje neutro.

El **Círculo de Mohr** recuerda que la falla de un material no depende del sistema coordenado elegido por el diseñador: un elemento sometido a flexión + torsión o a carga biaxial experimenta en ciertos planos inclinados esfuerzos normales mayores ($\sigma_1$) o esfuerzos cortantes máximos ($\tau_{\max}$) que gobiernan los criterios de Tresca o Von Mises.

## 5. Fundamento Matemático o Científico
- **Relaciones diferenciales en vigas** (con carga distribuida $w(x)$ hacia abajo positiva):
  $$\frac{dV}{dx} = -w(x), \qquad \frac{dM}{dx} = V(x).$$
- **Momento de inercia rectangular ($b \times h$):** $I = \frac{1}{12} b h^3$.
- **Esfuerzos principales y cortante máximo en el plano:**
  $$\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}, \qquad \tau_{\max,\text{plano}} = R, \qquad \tan(2\theta_p) = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}.$$
- *(Aviso `H4`)*: Todo cálculo aquí tiene carácter exclusivamente académico; diseños estructurales reales requieren norma vigente y firma de ingeniero habilitado.

## 6. Ejemplos Resueltos
### Ejemplo 1 — Viga simplemente apoyada con carga uniforme
Una viga simplemente apoyada de luz $L = 6.0\,\text{m}$ soporta una carga distribuida uniforme $w = 4.0\,\text{kN/m}$. Su sección transversal es rectangular sólida de ancho $b = 100\,\text{mm} = 0.10\,\text{m}$ y altura $h = 200\,\text{mm} = 0.20\,\text{m}$. Calcula el momento máximo y el esfuerzo normal máximo por flexión.

1. **Reacciones por simetría:** $R_A = R_B = \frac{wL}{2} = \frac{4.0(6.0)}{2} = 12.0\,\text{kN}$.
2. **Cortante y momento:** $V(x) = 12.0 - 4.0x$ ($\text{kN}$), que cruza cero en $x = 3.0\,\text{m}$. El momento máximo en el centro es el área bajo $V(x)$ de $0$ a $3\,\text{m}$:
   $$M_{\max} = \frac{1}{2}(3.0)(12.0) = 18.0\,\text{kN}\cdot\text{m} = 18\,000\,\text{N}\cdot\text{m} \quad \left(=\frac{wL^2}{8}\right).$$
3. **Inercia y esfuerzo máximo ($c = h/2 = 0.10\,\text{m}$):**
   $$I = \frac{1}{12}(0.10)(0.20)^3 = 6.6667 \times 10^{-5}\,\text{m}^4.$$
   $$\sigma_{\max} = \frac{M_{\max} c}{I} = \frac{18\,000 \times 0.10}{6.6667 \times 10^{-5}} = 2.70 \times 10^7\,\text{Pa} = 27.0\,\text{MPa}.$$
   *(Fibra superior en compresión $-27.0\,\text{MPa}$; fibra inferior en tracción $+27.0\,\text{MPa}$).*

### Ejemplo 2 — Esfuerzos principales con Círculo de Mohr
En un punto crítico de un eje mecánico el estado de esfuerzo plano es $\sigma_x = +80\,\text{MPa}$, $\sigma_y = -40\,\text{MPa}$ y $\tau_{xy} = +30\,\text{MPa}$. Halla $\sigma_1$, $\sigma_2$ y $\tau_{\max,\text{plano}}$.

1. **Centro y radio del círculo:**
   $$C = \frac{80 + (-40)}{2} = 20.0\,\text{MPa}, \qquad R = \sqrt{\left(\frac{80 - (-40)}{2}\right)^2 + 30^2} = \sqrt{60^2 + 30^2} = \sqrt{4500} \approx 67.082\,\text{MPa}.$$
2. **Esfuerzos principales y cortante máximo en el plano:**
   $$\sigma_1 = C + R \approx +87.08\,\text{MPa}, \qquad \sigma_2 = C - R \approx -47.08\,\text{MPa}, \qquad \tau_{\max,\text{plano}} = R \approx 67.08\,\text{MPa}.$$
   *(Comprobación invariante: $\sigma_1 + \sigma_2 = 40.0\,\text{MPa} = \sigma_x + \sigma_y$).*

## 7. Aplicaciones Reales
- **Ingeniería mecánica:** Dimensionamiento de ejes de transmisión sometidos a flexión y torsión simultánea, y análisis de fatiga.
- **Ingeniería civil:** Revisión de vigas metálicas y de madera bajo flexión pura y verificación de tensiones principales.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Calcula $I$ y $\sigma_{\max}$ de una viga rectangular $b=80\,\text{mm}, h=160\,\text{mm}$ bajo momento $M=8.0\,\text{kN}\cdot\text{m}$. *(Clave: $I=2.7307\times 10^{-5}\,\text{m}^4$, $\sigma_{\max} \approx 23.44\,\text{MPa}$).*
- **Nivel 2 (Intermedio):** Traza $V(x)$ y $M(x)$ para una viga en voladizo de $3\,\text{m}$ con carga puntual $P=10\,\text{kN}$ en el extremo libre. *(Clave: $V=-10\,\text{kN}$ cte, $M_{\max}=-30\,\text{kN}\cdot\text{m}$ en el empotramiento).*
- **Nivel 3 (Autónomo):** Un eje macizo de diámetro $d=40\,\text{mm}$ transmite torque $T=600\,\text{N}\cdot\text{m}$ y soporta flexión $M=500\,\text{N}\cdot\text{m}$. Calcula $\sigma_x, \tau_{xy}$ en el borde exterior y halla $\sigma_1, \sigma_2$ por Mohr. *(Clave: $\sigma_x = \frac{32M}{\pi d^3} \approx 79.58\,\text{MPa}$, $\tau = \frac{16T}{\pi d^3} \approx 47.75\,\text{MPa}$, $\sigma_1 \approx 101.95\,\text{MPa}$).*
- **Nivel 4 (Reto / Transferencia):** Compara el esfuerzo equivalente de Von Mises ($\sigma' = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2}$) frente al criterio de Tresca ($\sigma_1 - \sigma_2$) para el estado del Ejemplo 2 con límite elástico $\sigma_y = 250\,\text{MPa}$ y determina cuál es más conservador. *(Criterio: Tresca da $134.16\,\text{MPa} \implies FS = 1.86$, más conservador que Von Mises).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E4` — Unidades mezcladas):** Insertar $M$ en $\text{kN}\cdot\text{m}$ e $I$ en $\text{mm}^4$ sin convertir. Regla segura: usar siempre $\text{N}, \text{m}, \text{Pa}$ o $\text{N}, \text{mm}, \text{MPa}$.
- **Error 2 (`E2` — Ángulo doble en Mohr):** Girar el elemento físico $2\theta$ en lugar de $\theta$ (un giro de $\theta$ en la pieza equivale a $2\theta$ en el Círculo de Mohr).

## 10. Bibliografía Verificable
- Hibbeler, R. C. (2022). *Mechanics of Materials* (11th ed.). Pearson (ISBN 978-0137605385).
- Budynas, R. G., & Nisbett, J. K. (2019). *Shigley's Mechanical Engineering Design* (11th ed.). McGraw-Hill (ISBN 978-1260569995).
