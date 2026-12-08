# Teorema de Thevenin, Amplificadores Operacionales y Polarización de BJT

## 1. Nombre y Definición
- **Tema:** Equivalente de Thevenin, modelado ideal con realimentación negativa de amplificadores operacionales y análisis DC de transistores BJT.
- **Definiciones formales:**
  - **Teorema de Thevenin:** Toda red lineal bilateral vista desde dos terminales $A$-$B$ equivale a una fuente ideal de tensión $V_{\text{th}}$ en serie con una resistencia/impedancia equivalente $R_{\text{th}}$ (calculada anulando fuentes independientes).
  - **Cortocircuito virtual en Op-Amp ideal:** Bajo **realimentación negativa** y operación en zona lineal ($|V_{\text{out}}| < V_{\text{sat}}$), la ganancia diferencial infinita fuerza $V_+ \approx V_-$ con corriente de entrada nula ($I_+ = I_- = 0$).

## 2. Objetivos de Aprendizaje
1. Reducir redes resistivas con fuentes independientes/dependientes a su equivalente de Thevenin para analizar cualquier carga $R_L$.
2. Resolver etapas amplificadoras con Op-Amp verificando saturación contra los rieles de alimentación $\pm V_{CC}$.
3. Calcular el punto de operación DC ($Q: I_C, V_{CE}$) de un BJT con divisor de tensión y comprobar explícitamente si opera en región activa o saturación.

## 3. Prerrequisitos
- Leyes de Kirchhoff y análisis nodal/mallas (`skills/physics/electromagnetism/SKILL.md`).
- Habilidad docente asociada: `skills/engineering/electronics/SKILL.md`.

## 4. Desarrollo Conceptual
La idea unificadora de la electrónica analógica es la **abstracción mediante modelos equivalentes válidos bajo hipótesis**:
- Un divisor de tensión solo mantiene su razón $\frac{R_2}{R_1+R_2}$ si no hay carga conectada (o si $R_L \gg R_{\text{th}}$); reducir primero a Thevenin hace obvio el efecto de carga.
- El modelo de "tierra virtual" en un Op-Amp **no es una ley física universal**: es consecuencia directa de la realimentación negativa. Si el lazo está abierto o realimentado positivamente, o si la salida requerida excede $\pm V_{CC}$, el Op-Amp satura y $V_+ \neq V_-$.
- En transistores BJT, el modelo $I_C = \beta I_B$ es válido **únicamente en región activa directa** ($V_{BE} \approx 0.7\,\text{V}$ y $V_{CE} > V_{CE,\text{sat}} \approx 0.2\,\text{V}$). Siempre debe asumirse activa, resolver y verificar $V_{CE} > 0.2\,\text{V}$.

## 5. Fundamento Matemático o Científico
- **Amplificador inversor ideal:** $V_{\text{out}} = -\frac{R_f}{R_{\text{in}}} V_{\text{in}}$, impedancia de entrada vista $= R_{\text{in}}$.
- **Amplificador no inversor ideal:** $V_{\text{out}} = \left(1 + \frac{R_f}{R_1}\right) V_{\text{in}}$.
- **BJT NPN en activa:** $I_C = \beta I_B$, $I_E = (\beta + 1)I_B$, $V_{BE} \approx 0.7\,\text{V}$ (silicio), condición $V_{CE} > 0.2\,\text{V}$ (si resulta $V_{CE} \le 0.2\,\text{V}$, el transistor está en **saturación** y $I_C \neq \beta I_B$).

## 6. Ejemplos Resueltos
### Ejemplo 1 — Thevenin y efecto de carga
Una fuente de $12\,\text{V}$ alimenta un divisor $R_1 = 3.0\,\text{k}\Omega$ (arriba) y $R_2 = 6.0\,\text{k}\Omega$ (abajo). Si se conecta una carga $R_L = 2.0\,\text{k}\Omega$ en paralelo con $R_2$, calcula $V_L$.

1. **Equivalente de Thevenin sin $R_L$:**
   - Tensión a circuito abierto: $V_{\text{th}} = 12 \cdot \frac{6.0}{3.0 + 6.0} = 8.0\,\text{V}$.
   - Resistencia equivalente (cortocircuitando fuente de $12\,\text{V}$): $R_{\text{th}} = R_1 \parallel R_2 = \frac{3.0 \times 6.0}{3.0 + 6.0} = 2.0\,\text{k}\Omega$.
2. **Conexión de la carga $R_L = 2.0\,\text{k}\Omega$:**
   $$V_L = V_{\text{th}} \frac{R_L}{R_{\text{th}} + R_L} = 8.0 \cdot \frac{2.0}{2.0 + 2.0} = 4.0\,\text{V}.$$
   *(Nota: cayó a la mitad del voltaje en vacío; máxima transferencia de potencia ocurre precisamente cuando $R_L = R_{\text{th}}$).*

### Ejemplo 2 — Polarización de BJT por divisor de tensión y verificación de región
Dado un BJT NPN con $V_{CC} = 12\,\text{V}$, $R_1 = 30\,\text{k}\Omega$, $R_2 = 10\,\text{k}\Omega$, $R_C = 2.0\,\text{k}\Omega$, $R_E = 1.0\,\text{k}\Omega$, $\beta = 100$ y $V_{BE} = 0.7\,\text{V}$. Halla $I_C$ y $V_{CE}$ verificando la región de operación.

1. **Thevenin en la base:**
   $$V_{\text{th}} = 12 \cdot \frac{10}{30 + 10} = 3.00\,\text{V}, \qquad R_{\text{th}} = 30\,\text{k}\Omega \parallel 10\,\text{k}\Omega = 7.50\,\text{k}\Omega.$$
2. **Suponer región activa directa y aplicar KVL en malla base–emisor:**
   $$V_{\text{th}} - I_B R_{\text{th}} - V_{BE} - (\beta + 1)I_B R_E = 0$$
   $$I_B = \frac{3.00 - 0.70}{7500 + 101(1000)} = \frac{2.30}{108\,500} \approx 21.20\,\mu\text{A}.$$
3. **Corrientes y voltaje colector–emisor:**
   $$I_C = \beta I_B \approx 2.120\,\text{mA}, \qquad I_E = 101 I_B \approx 2.141\,\text{mA}.$$
   $$V_{CE} = V_{CC} - I_C R_C - I_E R_E = 12 - (2.120)(2.0) - (2.141)(1.0) \approx 5.62\,\text{V}.$$
4. **Verificación obligatoria de hipótesis:** Como $I_B > 0$ y $V_{CE} = 5.62\,\text{V} > 0.2\,\text{V}$, se **confirma región activa directa** ($V_{CE}$ cerca de $V_{CC}/2$, buena excursión simétrica).

## 7. Aplicaciones Reales
- **Instrumentación y sensores:** Acondicionamiento de puentes de Wheatstone con amplificadores operacionales para celdas de carga y termopares.
- **Electrónica de potencia y control:** Etapas *driver* por transistor y acoplamiento de impedancias en audio y adquisición de datos.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Calcula la ganancia y $V_{\text{out}}$ de un amplificador inversor con $R_{\text{in}}=2\,\text{k}\Omega$, $R_f=10\,\text{k}\Omega$, alimentado a $\pm 12\,\text{V}$ para $V_{\text{in}} = +1.5\,\text{V}$. *(Clave: $V_{\text{out}} = -7.5\,\text{V}$, no satura).*
- **Nivel 2 (Intermedio):** Con los mismos rieles $\pm 12\,\text{V}$, ¿qué ocurre si $V_{\text{in}} = +3.0\,\text{V}$? ¿Sigue valiendo $V_- = 0\,\text{V}$? *(Clave: $V_{\text{out}}$ satura en $\approx -12\,\text{V}$ y $V_- \neq 0\,\text{V}$).*
- **Nivel 3 (Autónomo):** En el Ejemplo 2, si cambiamos $R_C$ a $5.0\,\text{k}\Omega$, determina qué ocurre con la hipótesis de región activa y calcula el nuevo $I_C$ aproximado ($V_{CE,\text{sat}}=0.2\,\text{V}$). *(Clave: activa da $V_{CE} < 0$ imposible $\implies$ entra en saturación!).*
- **Nivel 4 (Reto / Transferencia):** Diseña un sumador ponderado con Op-Amp que realice $V_{\text{out}} = -(2V_1 + 5V_2)$ con impedancia de entrada mínima de $10\,\text{k}\Omega$ en cada entrada, y verifica potencia disipada en resistencias para $|V_{1,2}| \le 1\,\text{V}$. *(Criterio: $R_f = 50\,\text{k}\Omega, R_1 = 25\,\text{k}\Omega, R_2 = 10\,\text{k}\Omega$).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2`):** Usar $V_- = V_+$ en comparadores sin realimentación negativa o cuando el Op-Amp está saturado.
- **Error 2 (`E2`):** Aceptar $V_{CE} = -2.4\,\text{V}$ como resultado en un BJT sin detectar que violó la suposición de región activa y entró en saturación.

## 10. Bibliografía Verificable
- Sedra, A. S., Smith, K. C., Carusone, T. C., & Gaudet, V. (2020). *Microelectronic Circuits* (8th ed.). Oxford University Press (ISBN 978-0190853464).
- Alexander, C. K., & Sadiku, M. N. O. (2021). *Fundamentals of Electric Circuits* (7th ed.). McGraw-Hill (ISBN 978-1260226409).
