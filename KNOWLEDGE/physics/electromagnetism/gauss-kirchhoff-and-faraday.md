# Ley de Gauss, Leyes de Kirchhoff y Ley de Faraday–Lenz

## 1. Nombre y Definición
- **Tema:** Simetría electrostática (Gauss), análisis de circuitos (Kirchhoff y transitorios RC) e inducción electromagnética (Faraday–Lenz).
- **Definiciones formales:**
  - **Ley de Gauss:** $\Phi_E = \oint_S \vec{E}\cdot d\vec{A} = \frac{Q_{\text{enc}}}{\varepsilon_0}$.
  - **Leyes de Kirchhoff (régimen cuasiestacionario):** KCL $\sum I_{\text{entra}} = \sum I_{\text{sale}}$ (conservación de carga); KVL $\sum_{\text{malla}} \Delta V = 0$ (conservación de energía en campo conservativo).
  - **Ley de Faraday–Lenz:** $\mathcal{E} = \oint_C \vec{E}\cdot d\vec{l} = -\frac{d\Phi_B}{dt}$, donde $\Phi_B = \int_S \vec{B}\cdot d\vec{A}$.

## 2. Objetivos de Aprendizaje
1. Identificar cuándo la simetría permite despejar $|\vec{E}|$ de la Ley de Gauss (simetría esférica, cilíndrica infinita o planar infinita).
2. Resolver circuitos DC por nodos/mallas y obtener la respuesta transitoria $v_C(t)$ de circuitos RC.
3. Determinar magnitud y sentido de la corriente inducida ante variaciones de $\vec{B}$, área o ángulo aplicando la Ley de Lenz.

## 3. Prerrequisitos
- Producto escalar, integrales simples y exponenciales (`skills/mathematics/calculus/SKILL.md`).
- Habilidad docente asociada: `skills/physics/electromagnetism/SKILL.md`.

## 4. Desarrollo Conceptual
La **Ley de Gauss** es siempre válida para el *flujo* eléctrico neto $\Phi_E$ sobre cualquier superficie cerrada, pero solo sirve para calcular el *campo* $\vec{E}$ cuando podemos construir una superficie gaussiana donde $E$ sea constante en módulo y paralelo (o perpendicular) a $d\vec{A}$ en cada cara.

En **inducción electromagnética**, el signo negativo (Ley de Lenz) significa que el sistema reacciona generando un campo magnético inducido $\vec{B}_{\text{ind}}$ que se opone al **cambio** del flujo $\Delta\Phi_B$, no al campo $\vec{B}$ original: si $\Phi_B$ disminuye, $\vec{B}_{\text{ind}}$ apunta en el mismo sentido que $\vec{B}$ para sostenerlo.

## 5. Fundamento Matemático o Científico
- **Constante eléctrica:** $\varepsilon_0 \approx 8.854 \times 10^{-12}\,\text{C}^2/(\text{N}\cdot\text{m}^2)$.
- **Carga y descarga RC** (fuente $\mathcal{E}$, resistencia $R$, capacitancia $C$, constante $\tau = RC$):
  - Carga desde $v_C(0) = 0$: $v_C(t) = \mathcal{E}\left(1 - e^{-t/\tau}\right)$, $i(t) = \frac{\mathcal{E}}{R}e^{-t/\tau}$.
  - Descarga desde $v_C(0) = V_0$: $v_C(t) = V_0 e^{-t/\tau}$.
- **Fuerza electromotriz inducida en espira de $N$ vueltas:** $\mathcal{E} = -N\frac{d}{dt}(B A \cos\theta)$.

## 6. Ejemplos Resueltos
### Ejemplo 1 — Esfera aislante cargada uniformemente (Ley de Gauss)
Una esfera no conductora de radio $R$ contiene carga total positiva $Q$ distribuida uniformemente ($\rho = \frac{Q}{\frac{4}{3}\pi R^3}$). Halla $E(r)$ para $r < R$ y $r > R$.

1. **Simetría:** Por simetría esférica, $\vec{E}$ es radial y $|\vec{E}| = E(r)$ constante sobre toda esfera concéntrica de radio $r$.
2. **Para $r < R$:** La carga encerrada dentro de la esfera gaussiana de radio $r$ es proporcional al volumen:
   $$Q_{\text{enc}} = \rho \left(\frac{4}{3}\pi r^3\right) = Q\frac{r^3}{R^3}.$$
   Aplicando Gauss:
   $$E(4\pi r^2) = \frac{Q r^3}{\varepsilon_0 R^3} \implies E(r) = \frac{Q r}{4\pi \varepsilon_0 R^3} \quad (r < R).$$
3. **Para $r > R$:** Toda la carga queda dentro ($Q_{\text{enc}} = Q$):
   $$E(r) = \frac{Q}{4\pi \varepsilon_0 r^2} \quad (r > R).$$
   *(Comprobación en frontera $r = R$: ambas expresiones coinciden en $\frac{Q}{4\pi\varepsilon_0 R^2}$ y en $r=0$ da $E(0)=0$).*

### Ejemplo 2 — Transitorio en circuito RC
Se conecta en serie una fuente $\mathcal{E} = 12\,\text{V}$, una resistencia $R = 2.0\,\text{k}\Omega$ y un capacitor inicialmente descargado $C = 50\,\mu\text{F}$. Calcula la constante de tiempo $\tau$, el voltaje $v_C$ en $t = \tau$ y la corriente inicial en $t = 0^+$.

1. **Constante de tiempo:** $\tau = RC = (2000\,\Omega)(50 \times 10^{-6}\,\text{F}) = 0.100\,\text{s}$.
2. **Corriente en $t=0^+$:** El capacitor descargado se comporta instantáneamente como corto ($v_C(0^+)=0$):
   $$i(0^+) = \frac{12\,\text{V}}{2000\,\Omega} = 6.0\,\text{mA}.$$
3. **Voltaje en $t = \tau = 0.100\,\text{s}$:**
   $$v_C(\tau) = 12\left(1 - e^{-1}\right) \approx 12(0.63212) \approx 7.585\,\text{V}.$$
4. **Límite $t \to \infty$:** El capacitor se abre ($i \to 0$) y $v_C \to 12\,\text{V}$.

## 7. Aplicaciones Reales
- **Electrónica y potencia:** Filtros RC, temporizadores, blindaje coaxial (Gauss/Ampère), transformadores y generadores eléctricos (Faraday).
- **Instrumentación:** Sensores capacitivos de nivel/presión y bobinas captadoras magnéticas.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Calcula la carga total encerrada si el flujo neto que sale de una caja cerrada es $+4.5\times 10^3\,\text{N}\cdot\text{m}^2/\text{C}$. *(Clave: $Q_{\text{enc}} = \varepsilon_0 \Phi_E \approx 3.98\times 10^{-8}\,\text{C}$).*
- **Nivel 2 (Intermedio):** En el circuito del Ejemplo 2, ¿en qué instante alcanza el capacitor $v_C = 9.0\,\text{V}$ ($75\%$ de carga)? *(Clave: $t = -\tau \ln(0.25) \approx 0.1386\,\text{s}$).*
- **Nivel 3 (Autónomo):** Una espira circular de $r = 0.10\,\text{m}$ y $R_{\text{esp}} = 2\,\Omega$ es perpendicular a un campo $B(t) = 0.50 - 0.10t$ (T). Halla magnitud de la corriente inducida y si el campo inducido refuerza o se opone a $\vec{B}$. *(Clave: $|\mathcal{E}| = \pi(0.1)^2(0.10) \approx 3.14\times 10^{-3}\,\text{V}$, $I \approx 1.57\,\text{mA}$; como $B$ disminuye para $t<5\,\text{s}$, $\vec{B}_{\text{ind}}$ refuerza a $\vec{B}$).*
- **Nivel 4 (Reto / Transferencia):** Una esfera aislante sólida de radio $R$ tiene una cavidad esférica vacía de radio $R/2$ centrada en $x = R/2$. Demuestra mediante superposición que el campo eléctrico dentro de la cavidad es **uniforme**. *(Criterio: esfera llena $+\rho$ más esfera pequeña $-\rho$ cancelan términos dependientes de $\vec{r}$).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2`):** Intentar calcular el campo de un cubo o segmento finito usando Gauss asumiendo que $E$ es uniforme en todas las caras.
- **Error 2 (`E2`):** Suponer que la corriente en un capacitor salta instantáneamente igual que su voltaje: en un capacitor el **voltaje** $v_C$ es continuo en $t=0$ (sin impulsos de corriente), mientras que la corriente sí puede saltar.

## 10. Bibliografía Verificable
- Griffiths, D. J. (2017). *Introduction to Electrodynamics* (4th ed.). Cambridge University Press (ISBN 978-1108420419).
- Ling, S. J., Sanny, J., & Moebs, W. (OpenStax). *University Physics Volume 2*. Rice University (ISBN 978-1947172210).
