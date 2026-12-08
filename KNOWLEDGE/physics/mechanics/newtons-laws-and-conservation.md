# Leyes de Newton, Diagramas de Cuerpo Libre y Principios de Conservación

## 1. Nombre y Definición
- **Tema:** Leyes del movimiento de Newton, trabajo-energía y conservación de momento lineal en Mecánica Clásica.
- **Definiciones formales:**
  - **Segunda Ley de Newton (marco inercial):** $\sum \vec{F}_{\text{ext}} = \frac{d\vec{p}}{dt}$; para masa constante, $\sum \vec{F}_{\text{ext}} = m\vec{a}$.
  - **Teorema Trabajo–Energía Cinética:** $W_{\text{neto}} = \int \sum \vec{F}\cdot d\vec{r} = \Delta K = K_f - K_i$.
  - **Conservación del momento lineal:** Si $\sum \vec{F}_{\text{ext}} = \vec{0}$ (o durante un impacto breve donde fuerzas externas son despreciables frente a impulsivas), $\vec{P}_{\text{sist}} = \sum m_i \vec{v}_i = \text{cte}$.

## 2. Objetivos de Aprendizaje
1. Construir diagramas de cuerpo libre (DCL) independientes por cuerpo en marcos inerciales sin incluir fuerzas ficticias ni "$ma$".
2. Elegir entre enfoque vectorial (fuerzas/aceleración) y escalar (trabajo/energía mecánica) según si la incógnita involucra tiempo/fuerza interna o rapidez/altura.
3. Separar problemas multifase (choque inelástico seguido de ascenso o frenado) respetando qué magnitud se conserva en cada fase.

## 3. Prerrequisitos
- Descomposición vectorial y trigonometría (`skills/mathematics/algebra/SKILL.md`).
- Derivadas e integrales de trabajo variable (`skills/mathematics/calculus/SKILL.md`).
- Habilidad docente asociada: `skills/physics/mechanics/SKILL.md`.

## 4. Desarrollo Conceptual
Todo bloque en Mecánica requiere responder primero **qué fuerzas reales actúan** sobre el cuerpo aislado (gravedad, contacto normal, fricción, tensión, resorte) identificando el agente externo que ejerce cada una. Un error clásico es asumir que la fuerza normal siempre vale $mg$: en realidad la normal es una fuerza de ligadura que se ajusta dinámicamente para impedir atravesar la superficie, por lo que su valor surge siempre de $\sum F_{\perp} = m a_{\perp}$.

Por otro lado, en colisiones e impactos rápidos la energía mecánica casi nunca se conserva debido a deformación plástica, calor y sonido; sin embargo, el **momento lineal** sí se conserva cuando el sistema está aislado de fuerzas externas netas en la dirección del movimiento.

## 5. Fundamento Matemático o Científico
- **Fricción seca:** Estática $0 \le f_s \le \mu_s N$ (solo iguala $\mu_s N$ en movimiento inminente); cinética $f_k = \mu_k N$ opuesta al movimiento relativo.
- **Energía mecánica con fuerzas no conservativas:**
  $$K_i + U_i + W_{\text{no cons}} = K_f + U_f, \quad U_g = mgh,\; U_e = \frac{1}{2}kx^2.$$
- **Colisiones en 1D:**
  - *Elástica:* se conservan $\vec{P}$ y $K$ ($v_{1i} - v_{2i} = -(v_{1f} - v_{2f})$).
  - *Perfectamente inelástica:* los cuerpos quedan unidos ($v_{1f}=v_{2f}=V$); se conserva $\vec{P}$, pero $\Delta K < 0$.

## 6. Ejemplos Resueltos
### Ejemplo 1 — Dos bloques acoplados con plano inclinado y fricción cinética
Un bloque $m_1 = 4.0\,\text{kg}$ sobre un plano inclinado $\theta = 30^\circ$ ($\mu_k = 0.20$) está unido por una cuerda ideal y polea sin masa/fricción a un bloque colgante $m_2 = 3.0\,\text{kg}$. Si el sistema parte moviéndose de modo que $m_2$ desciende y $m_1$ sube por el plano, halla la aceleración $a$ y la tensión $T$ ($g = 9.81\,\text{m/s}^2$).

1. **Verificación de sentido y DCL:**
   - Componente del peso paralelo de $m_1$: $m_1 g \sin 30^\circ = 4.0(9.81)(0.5) = 19.62\,\text{N}$.
   - Peso de $m_2$: $m_2 g = 3.0(9.81) = 29.43\,\text{N}$. Como $29.43 > 19.62 + \mu_k m_1 g\cos 30^\circ$, $m_2$ acelera hacia abajo y $m_1$ sube por el plano.
2. **Ecuaciones por cuerpo:**
   - Para $m_1$ (eje $+x$ plano arriba, $+y$ perpendicular):
     $$N - m_1 g\cos 30^\circ = 0 \implies N = m_1 g \cos 30^\circ.$$
     $$T - m_1 g \sin 30^\circ - \mu_k N = m_1 a.$$
   - Para $m_2$ (eje positivo hacia abajo para coincidir con la ligadura):
     $$m_2 g - T = m_2 a.$$
3. **Resolución simbólica y numérica:** Sumando ambas ecuaciones se cancela $T$:
   $$a = \frac{m_2 g - m_1 g \sin 30^\circ - \mu_k m_1 g \cos 30^\circ}{m_1 + m_2} = \frac{29.43 - 19.62 - 0.20(4.0)(9.81)(0.8660)}{7.0} \approx 0.4305\,\text{m/s}^2.$$
   $$T = m_2(g - a) = 3.0(9.81 - 0.4305) \approx 28.14\,\text{N}.$$
   *(Comprobación límite: $m_1 g\sin 30^\circ + f_k = 26.42\,\text{N} < T = 28.14\,\text{N} < m_2 g = 29.43\,\text{N}$, consistente con la dirección de aceleración).*

### Ejemplo 2 — Péndulo balístico (separación estricto de fases)
Una bala de $m = 0.020\,\text{kg}$ impacta horizontalmente en un bloque de madera suspendido de $M = 1.980\,\text{kg}$ y queda incrustada. Tras el choque, el conjunto sube una altura máxima $h = 0.20\,\text{m}$. Halla la rapidez inicial $v_0$ de la bala.

1. **Fase 1 (Choque instantáneo):** Se conserva momento lineal horizontal (NO la energía cinética):
   $$m v_0 = (m + M) V.$$
2. **Fase 2 (Ascenso pendular tras el choque):** Solo actúa gravedad y tensión perpendicular al desplazamiento ($W_T = 0$), por lo que aquí **sí** se conserva la energía mecánica:
   $$\frac{1}{2}(m+M)V^2 = (m+M)gh \implies V = \sqrt{2gh} = \sqrt{2(9.81)(0.20)} \approx 1.9809\,\text{m/s}.$$
3. **Rapidez de la bala:**
   $$v_0 = \frac{m+M}{m} V = \frac{2.000}{0.020}(1.9809) \approx 198.09\,\text{m/s}.$$

## 7. Aplicaciones Reales
- **Ingeniería mecánica y automotriz:** Sistemas de frenado ABS, cálculo de cables/polipastos y seguridad de impactos (zonas de deformación programada).
- **Ingeniería civil:** Estabilidad de taludes y equilibrio de estructuras.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Un bloque de $5\,\text{kg}$ es empujado horizontalmente con $30\,\text{N}$ sobre piso rugoso ($\mu_k = 0.25$). Halla $a$. *(Clave: $a = (30 - 0.25\cdot 5\cdot 9.81)/5 \approx 3.5475\,\text{m/s}^2$).*
- **Nivel 2 (Intermedio):** Un bloque cae desde $h=2\,\text{m}$ por rampa lisa y desliza por piso horizontal con $\mu_k = 0.40$ hasta detenerse. Halla la distancia horizontal recorrida. *(Clave: $d = h/\mu_k = 5.0\,\text{m}$).*
- **Nivel 3 (Autónomo):** Repite el Ejemplo 1 si una fuerza externa empuja $m_1$ hacia abajo perpendicular al plano con $F_p = 20\,\text{N}$. *(Clave: aumenta $N$ y $f_k$, reduciendo $a$).*
- **Nivel 4 (Reto / Transferencia):** Una esfera sólida de masa $m$ y radio $R$ ($I = \frac{2}{5}mR^2$) parte del reposo y rueda sin deslizar por un plano inclinado de ángulo $\theta$. Demuestra que $a_{\text{cm}} = \frac{5}{7}g\sin\theta$ y halla el $\mu_s$ mínimo requerido. *(Criterio: $\mu_{s,\min} = \frac{2}{7}\tan\theta$).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2` — "$N = mg$" por costumbre):** En planos inclinados, elevadores acelerados o fuerzas inclinadas, $N \neq mg$. Siempre despejar $N$ desde $\sum F_\perp = m a_\perp$.
- **Error 2 (`E2` — Conservar energía en choque inelástico):** Igualar $\frac{1}{2}mv_0^2 = (m+M)gh$ en el péndulo balístico subestima drásticamente $v_0$ (en el Ejemplo 2 daría $19.8\,\text{m/s}$, error de factor 10).

## 10. Bibliografía Verificable
- Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson (ISBN 978-0135216736).
- Ling, S. J., Sanny, J., & Moebs, W. (OpenStax). *University Physics Volume 1*. Rice University (ISBN 978-1947172203).
