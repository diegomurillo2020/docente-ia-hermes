# Estequiometría, Reactivo Limitante y Equilibrio Ácido–Base

## 1. Nombre y Definición
- **Tema:** Cálculos estequiométricos con reactivo limitante, rendimiento y equilibrio químico en disolución acuosa (tablas ICE y pH).
- **Definiciones formales:**
  - **Reactivo limitante:** El reactivo que se consume por completo primero en una reacción química, determinando el máximo rendimiento teórico de producto.
  - **Constante de disociación ácida ($K_a$):** Para un ácido monoprótico débil $\text{HA}(ac) + \text{H}_2\text{O}(l) \rightleftharpoons \text{H}_3\text{O}^+(ac) + \text{A}^-(ac)$:
    $$K_a = \frac{[\text{H}_3\text{O}^+][\text{A}^-]}{[\text{HA}]}, \quad \text{pH} = -\log_{10}[\text{H}_3\text{O}^+].$$

## 2. Objetivos de Aprendizaje
1. Determinar reactivo limitante, reactivo en exceso y rendimiento porcentual a partir de ecuaciones balanceadas en moles.
2. Resolver equilibrios de ácidos/bases débiles mediante tablas ICE comprobando cuándo es válida la aproximación del $5\%$.
3. Evitar errores típicos de diluciones extremas y balanceo por alteración de subíndices.

## 3. Prerrequisitos
- Proporciones, porcentajes y logaritmos decimales (`skills/mathematics/arithmetic/SKILL.md`, `algebra/SKILL.md`).
- Habilidad docente asociada: `skills/chemistry/general-chemistry/SKILL.md`.

## 4. Desarrollo Conceptual
En una reacción química los átomos se reordenan en proporciones discretas de **moléculas o moles**, nunca en proporciones directas de gramos. Por ello, todo problema estequiométrico sigue el puente obligatorio $\text{masa/volumen} \to \text{moles} \to \text{razón estequiométrica} \to \text{masa/volumen}$.

En el equilibrio de ácidos débiles, la ionización es parcial y reversible. Cuando $C_0 / K_a$ es grande, la fracción disociada $x/C_0$ es menor al $5\%$ y puede aproximarse $C_0 - x \approx C_0$. Si dicha verificación falla ($> 5\%$), debe resolverse la ecuación cuadrática exacta sin aproximación.

## 5. Fundamento Matemático o Científico
- **Rendimiento porcentual:** $\%\text{Rendimiento} = \frac{\text{Rendimiento real}}{\text{Rendimiento teórico}} \times 100\%$.
- **Autoionización del agua a $25^\circ\text{C}$:** $K_w = [\text{H}_3\text{O}^+][\text{OH}^-] = 1.0 \times 10^{-14}$; $\text{pH} + \text{pOH} = 14.00$.
- **Ecuación de Henderson–Hasselbalch (disoluciones amortiguadoras / buffers):**
  $$\text{pH} = \text{p}K_a + \log_{10}\left(\frac{[\text{A}^-]}{[\text{HA}]}\right), \quad \text{p}K_a = -\log_{10} K_a.$$

## 6. Ejemplos Resueltos
### Ejemplo 1 — Reactivo limitante y exceso sobrante
Se hacen reaccionar $10.0\,\text{g}$ de $\text{H}_2$ ($M = 2.016\,\text{g/mol}$) con $64.0\,\text{g}$ de $\text{O}_2$ ($M = 31.998\,\text{g/mol}$) para formar agua: $2\text{H}_2(g) + \text{O}_2(g) \to 2\text{H}_2\text{O}(l)$. Halla los moles de agua producidos y los moles sobrantes del reactivo en exceso.

1. **Conversión a moles:**
   $$n_{\text{H}_2} = \frac{10.0}{2.016} \approx 4.9603\,\text{mol}, \qquad n_{\text{O}_2} = \frac{64.0}{31.998} \approx 2.0001\,\text{mol}.$$
2. **Identificación del reactivo limitante (dividir entre coeficiente estequiométrico):**
   - $\text{H}_2$: $4.9603 / 2 = 2.4802$
   - $\text{O}_2$: $2.0001 / 1 = 2.0001$ *(menor $\implies$ **$\text{O}_2$ es el reactivo limitante**).*
3. **Producto y exceso:**
   - Agua formada: $n_{\text{H}_2\text{O}} = 2 \times 2.0001 = 4.0003\,\text{mol}$ ($\approx 72.07\,\text{g}$).
   - $\text{H}_2$ consumido: $2 \times 2.0001 = 4.0003\,\text{mol}$.
   - $\text{H}_2$ sobrante: $4.9603 - 4.0003 = 0.9601\,\text{mol}$ ($\approx 1.936\,\text{g}$).

### Ejemplo 2 — Tabla ICE y verificación de aproximación en ácido débil
Calcula el pH de una disolución acuosa de ácido acético ($\text{CH}_3\text{COOH}$) $0.10\,\text{M}$ a $25^\circ\text{C}$ ($K_a = 1.8 \times 10^{-5}$).

1. **Tabla ICE:**
   - Inicial: $[\text{HA}]=0.10$, $[\text{H}_3\text{O}^+] \approx 0$, $[\text{A}^-]=0$.
   - Cambio: $-x$, $+x$, $+x$.
   - Equilibrio: $0.10 - x$, $x$, $x$.
2. **Aproximación y verificación del $5\%$:**
   $$\frac{x^2}{0.10 - x} = 1.8\times 10^{-5} \approx \frac{x^2}{0.10} \implies x \approx \sqrt{1.8\times 10^{-6}} \approx 1.3416 \times 10^{-3}\,\text{M}.$$
   Comprobación: $\frac{1.3416\times 10^{-3}}{0.10} \times 100\% = 1.34\% < 5\%$ (aproximación válida; la cuadrática exacta da $x = 1.3327\times 10^{-3}\,\text{M}$).
3. **Cálculo de pH:** $\text{pH} = -\log_{10}(1.3327\times 10^{-3}) \approx 2.88$.

## 7. Aplicaciones Reales
- **Ingeniería química y ambiental:** Dosificación de reactivos en tratamiento de aguas y control de acidez en efluentes.
- **Biotecnología y farmacéutica:** Diseño de soluciones *buffer* fisiológicas para estabilidad de proteínas.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Balancea $\text{Fe} + \text{O}_2 \to \text{Fe}_2\text{O}_3$ y calcula cuántos moles de óxido se forman desde $6\,\text{mol}$ de $\text{Fe}$. *(Clave: $4\text{Fe}+3\text{O}_2\to 2\text{Fe}_2\text{O}_3$; $3\,\text{mol}$).*
- **Nivel 2 (Intermedio):** Si $20.0\,\text{g}$ de $\text{CaCO}_3$ ($100.09\,\text{g/mol}$) producen $9.50\,\text{g}$ reales de $\text{CaO}$ ($56.08\,\text{g/mol}$) por descomposición $\text{CaCO}_3 \to \text{CaO}+\text{CO}_2$, calcula rendimiento porcentual. *(Clave: teórico $11.21\,\text{g}$, rendimiento $\approx 84.8\%$).*
- **Nivel 3 (Autónomo):** Calcula el pH de $\text{HF}$ $0.020\,\text{M}$ ($K_a = 6.8\times 10^{-4}$), comprobando si aplica la regla del $5\%$. *(Clave: aproximación da $18.4\% > 5\%$, requiere cuadrática $\implies x \approx 3.36\times 10^{-3}\,\text{M}$, $\text{pH} \approx 2.47$).*
- **Nivel 4 (Reto / Transferencia):** Calcula el pH de una disolución de $\text{HCl}$ $1.0\times 10^{-8}\,\text{M}$ a $25^\circ\text{C}$ incluyendo el equilibrio del agua ($K_w = 10^{-14}$). *(Criterio: balance de carga $[H^+] = 10^{-8} + 10^{-14}/[H^+] \implies \text{pH} \approx 6.98 < 7$).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2`):** Elegir el reactivo limitante comparando directamente gramos iniciales sin dividir moles entre coeficientes.
- **Error 2 (`E4`):** Aceptar $x$ aproximado cuando $x/C_0 > 5\%$ o ignorar la autoionización del agua en ácidos ultra-diluidos ($\le 10^{-6}\,\text{M}$).

## 10. Bibliografía Verificable
- Brown, T. L., LeMay, H. E., Bursten, B. E., Murphy, C. J., Woodward, P. M., & Stoltzfus, M. E. (2023). *Chemistry: The Central Science* (15th ed.). Pearson (ISBN 978-0137606801).
- Flowers, P., Theopold, K., Langley, R., Neth, E. J., & Robinson, W. R. (OpenStax). *Chemistry 2e*. Rice University (ISBN 978-1947172616).
