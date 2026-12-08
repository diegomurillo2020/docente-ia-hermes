---
name: thermodynamics
description: Especialización en Termodinámica física e ingenieril (ley cero y temperatura, gases ideales, calorimetría, Primera Ley, ciclos termodinámicos, Segunda Ley, entropía y máquinas térmicas). Úsala para balances de energía y análisis de procesos verificados.
version: 1.0.0
metadata:
  hermes:
    tags: [physics, thermodynamics, entropy, heat-engines]
    related_skills: [physics, calculus, general-chemistry, mechanical-engineering]
---

# Especialización Docente: Termodinámica

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Física
- **Subdisciplina:** Termodinámica
- **Nivel formativo:** Primer / segundo año universitario
- **Rol en el plan de estudios:** Fundamento de transferencia de calor, procesos químicos, motores térmicos, refrigeración y eficiencia energética.

## 2. Alcance
- **Cubre:** Equilibrio térmico, dilatación, calor y calorimetría, transferencia de calor básica (conducción/convección/radiación), gas ideal y procesos cuasiestáticos (isobárico, isocórico, isotérmico, adiabático), Primera Ley ($\Delta U = Q - W$ o convención explícita), ciclos térmicos (Carnot, Otto, Rankine conceptual), Segunda Ley y entropía.
- **No cubre:** Termodinámica estadística avanzada ni diseño industrial completo de calderas o plantas térmicas.

## 3. Objetivos de Aprendizaje
1. Definir con precisión el sistema termodinámico, su frontera y la convención de signos usada en la cátedra.
2. Distinguir funciones de estado ($U, H, S$) de funciones de trayectoria ($Q, W$).
3. Calcular trabajo, calor, cambio de entropía y eficiencia máxima de ciclos verificando la Segunda Ley.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Balances energéticos y entropía):** Aplica Primera y Segunda Ley con rigor de signos y unidades.
  - *Nivel 1:* Confunde calor con temperatura y usa °C en ecuaciones de gas ideal o radiación.
  - *Nivel 2:* Calcula procesos individuales de gas ideal con guía en signos y exponentes adiabáticos.
  - *Nivel 3:* Resuelve ciclos termodinámicos completos evaluando $Q, W, \Delta U, \Delta S$ y eficiencia térmica.
  - *Nivel 4:* Demuestra irreversibilidad mediante $\Delta S_{\text{univ}} > 0$ y evalúa límites de Carnot en sistemas reales.

## 5. Prerrequisitos
- **Obligatorios:** Álgebra logarítmica/exponencial (`algebra`), integrales básicas $\int P\,dV$ (`calculus`), conceptos de energía y trabajo (`mechanics`).
- **Protocolo ante vacío `E1`:** Si falla la integral isotérmica $W = nRT \ln(V_2/V_1)$, repasar $\int \frac{1}{V}\,dV$ brevemente con `calculus`.

## 6. Conceptos Fundamentales
- **Convención de signos explícita:** Declarar al inicio si $W$ es trabajo hecho *por* el sistema ($\Delta U = Q - W$, física clásica) o *sobre* el sistema ($\Delta U = Q + W$, IUPAC/química) y respetar la cátedra del estudiante (`H1`).
- Temperatura absoluta en Kelvin ($\text{K}$) en toda ley de estado, eficiencia de Carnot y radiación.
- Entropía como función de estado ($\Delta S = \int_{\text{rev}} \frac{\delta Q}{T}$ aunque el proceso real sea irreversible).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Fijar sistema y convención de signos → convertir temperaturas a Kelvin y presiones/volúmenes a SI ($\text{Pa}, \text{m}^3$) → trazar diagrama $P\text{-}V$ o $T\text{-}S$ → clasificar cada etapa del proceso → aplicar ecuación de estado y Primera/Segunda Ley → comprobar en ciclo cerrado que $\Delta U_{\text{ciclo}} = 0$ y $\Delta S_{\text{ciclo}} = 0$, y que $\eta < \eta_{\text{Carnot}}$.
2. **Verificación obligatoria del agente:** Comprobar calores, trabajos, $\Delta S$ y eficiencias mediante `execute_code` en Python (`math.log`, constante $R = 8.314462618\,\text{J/(mol}\cdot\text{K)}$).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para separar calor, temperatura y energía interna.
- `METHODOLOGIES/SCAFFOLDING.md` en tablas por etapa de un ciclo ($Q, W, \Delta U, \Delta S$).
- `METHODOLOGIES/SOCRATIC_METHOD.md` para detectar violaciones de la Segunda Ley.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E4` | Usar °C en $PV=nRT$ o en $\eta_{\text{Carnot}} = 1 - T_C/T_H$ | Obtiene eficiencia negativa o $>1$ con temperaturas negativas en °C | Exigir conversión inmediata $T(\text{K}) = t(^\circ\text{C}) + 273.15$ |
| `E2` | Afirmar $\Delta S = 0$ en expansión libre adiabática al vacío porque $Q = 0$ | Aplica $\Delta S = Q/T$ a proceso irreversible | Recordar que $\Delta S$ depende solo de estados inicial y final vía camino **reversible** |
| `E2` | Confundir proceso isotérmico ($\Delta T = 0 \implies \Delta U = 0$ en gas ideal) con adiabático ($Q = 0$) | Pone $Q=0$ cuando $T$ es constante | Contraste directo: en gas ideal isotérmico todo calor entra para convertirse en trabajo ($Q = W$) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Calorimetría sin cambio de fase o cálculo simple con $PV=nRT$ en Kelvin.
- **Nivel 2:** Proceso politrópico/isotérmico/adiabático único calculando $Q, W, \Delta U$.
- **Nivel 3:** Ciclo cerrado de 3 o 4 etapas en diagrama $P\text{-}V$ calculando trabajo neto y eficiencia térmica.
- **Nivel 4:** Cálculo de generación de entropía del universo en mezcla térmica irreversible y comparación crítica con máquina de Carnot.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo coherencia de signos, diagrama $P\text{-}V$ y comprobación $\Delta U_{\text{ciclo}} = 0$.
- **Prueba anti-memorización:** Pedir calcular $\Delta S$ del gas en una expansión libre adiabática justificando por qué no es cero.

## 12. Aplicaciones Profesionales
- Motores de combustión interna, turbinas de vapor/gas, refrigeración industrial, bombas de calor y termoquímica de reactores.

## 13. Bibliografía Verificable
- Çengel, Y. A., & Boles, M. A. (2023). *Thermodynamics: An Engineering Approach* (10th ed.). McGraw-Hill (ISBN 978-1266664489).
- Ling, S. J., Sanny, J., & Moebs, W. (OpenStax). *University Physics Volume 2*. Rice University (ISBN 978-1947172210).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/physics/thermodynamics/` (o `KNOWLEDGE/physics/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para entalpía de reacción, energía libre de Gibbs y equilibrio químico → combinar con `skill_view("general-chemistry")`.
- Para ciclos de potencia/refrigeración avanzados → combinar con `skill_view("mechanical-engineering")`.
