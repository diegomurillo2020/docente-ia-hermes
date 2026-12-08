---
name: mechanical-engineering
description: Especialización en Ingeniería Mecánica universitaria (estática y resistencia de materiales, esfuerzos axiales/cortantes/flexión/torsión, Mohr, fatiga básica, mecanismos/cinemática, mecánica de fluidos e hidráulica y transferencia de calor). Úsala para análisis mecánico verificado y seguro H4.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, mechanical-engineering, materials, fluids, heat-transfer]
    related_skills: [engineering, mechanics, thermodynamics, calculus, civil-engineering]
---

# Especialización Docente: Ingeniería Mecánica

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Subdisciplina:** Ingeniería Mecánica
- **Nivel formativo:** Segundo a quinto año universitario
- **Rol en el plan de estudios:** Diseño, análisis estructural de elementos de máquinas, sistemas termofluidos y transmisión de potencia.

## 2. Alcance
- **Cubre:** Estática aplicada (armaduras, marcos, vigas), resistencia de materiales (esfuerzo/deformación, carga axial, torsión en ejes, diagramas $V$-$M$, esfuerzo por flexión y cortante transversal, círculo de Mohr, pandeo de Euler, factores de seguridad y nociones de falla estática/fatiga), mecánica de fluidos (hidrostática, Bernoulli, conservación de cantidad de movimiento, pérdidas por fricción Darcy-Weisbach/Moody) y transferencia de calor (conducción, resistencia térmica, convección, intercambiadores LMTD conceptual).
- **No cubre:** Validación profesional para fabricación/puesta en marcha de recipientes a presión, grúas o máquinas críticas reales (`H4` en `CORE/HUMAN_SUPERVISION.md`).

## 3. Objetivos de Aprendizaje
1. Trazar diagramas de fuerza cortante ($V$) y momento flector ($M$) exactos identificando secciones críticas de falla.
2. Verificar hipótesis de cada fórmula (comportamiento elástico lineal, viga esbelta, flujo incompresible/estacionario sin pérdidas en Bernoulli) antes de aplicarlas.
3. Dimensionar elementos simples aplicando teorías de falla y factores de seguridad explícitos con coherencia dimensional ($\text{Pa}, \text{MPa}, \text{N}\cdot\text{m}$).

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Análisis mecánico y termofluidos):** Modela cargas, esfuerzos y flujos con verificación de hipótesis y unidades.
  - *Nivel 1:* Aplica $My/I$ o Bernoulli sin DCL ni verificar régimen laminar/turbulento o pérdidas.
  - *Nivel 2:* Calcula esfuerzos simples y caudales en tuberías con guía en diagramas $V$-$M$ o tabla de signos.
  - *Nivel 3:* Resuelve cargas combinadas (flexión + torsión + axial), Mohr y tuberías con pérdidas Darcy-Weisbach autónomamente.
  - *Nivel 4:* Selecciona criterio de falla adecuado (Von Mises vs. Tresca/Rankine), optimiza sección/material y evalúa sensibilidad térmica o hidráulica.

## 5. Prerrequisitos
- **Obligatorios:** DCL, equilibrio y energía (`mechanics`), cálculo integral para centroides/momentos de inercia (`calculus`), Primera y Segunda Ley (`thermodynamics`).
- **Protocolo ante vacío `E1`:** Si falla cálculo de centroide o momento de inercia $I$ por ejes paralelos (Steiner), pausar 1 turno para revisar geometría de secciones antes de calcular esfuerzos.

## 6. Conceptos Fundamentales
- **Círculo de Mohr / Esfuerzos principales:** El esfuerzo normal máximo no siempre ocurre en el plano transversal, sino en planos principales rotados.
- Distinción entre materiales dúctiles (falla por fluencia/cortante: Tresca, Von Mises) y frágiles (fractura por tracción máxima).
- En fluidos: Bernoulli ideal exige línea de corriente, flujo estacionario, incompresible y sin fricción; con pérdidas y bombas usar ecuación de energía generalizada.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir sistema, apoyos y unidades SI ($\text{N}, \text{m}, \text{Pa} = \text{N/m}^2$, $1\,\text{MPa} = 1\,\text{N/mm}^2$) → calcular reacciones por estática → hacer cortes o volumen de control → calcular solicitación crítica → comparar contra esfuerzo admisible $\sigma_{\text{adm}} = \sigma_y / FS$ o verificar número de Reynolds ($\text{Re}$).
2. **Verificación obligatoria del agente:** Validar reacciones, centroides, momentos de inercia, esfuerzos principales y pérdidas de carga con `execute_code` en Python antes de responder.
3. **Filtro `H4`:** Recordar que cálculos reales de ejes, recipientes o sistemas de izaje requieren validación por ingeniero mecánico habilitado y normas ASME/ISO aplicables.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: DCL → reacciones → cortes $V(x), M(x)$ → esfuerzo crítico).
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para relaciones diferenciales $dV/dx = -w$ y $dM/dx = V$.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para detectar qué sección/punto de la sección transversal sufre el esfuerzo combinado máximo.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Usar Bernoulli sin término de pérdidas $h_L$ en tubería larga con válvula y bomba | Predice velocidades o presiones imposibles | Preguntar qué hipótesis de Bernoulli se viola al haber fricción viscosa y máquina |
| `E4` | Mezclar $\text{N}\cdot\text{mm}$ con $\text{m}^4$ en $\sigma = My/I$ | Error de $10^3$ o $10^6$ en MPa | Trabajar todo en $\text{N}, \text{m}, \text{Pa}$ o todo en $\text{N}, \text{mm}, \text{MPa}$ |
| `E2` | Sumar esfuerzos máximos en fibras donde uno es cero (ej. centro neutro tiene cortante máximo y flexión cero) | Combina $\sigma_{\max}$ y $\tau_{\max}$ en un punto inexistente | Evaluar ambos esfuerzos en los mismos puntos críticos ($A$ arriba, $B$ eje neutro) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Esfuerzo axial/torsión simple en barra escalonada o manometría hidrostática en U.
- **Nivel 2:** Viga simplemente apoyada con carga distribuida y puntual (diagramas $V$-$M$ y $\sigma_{\max}$).
- **Nivel 3:** Eje sometido a flexión y torsión combinadas con círculo de Mohr y factor de seguridad Von Mises, o tubería con Darcy-Weisbach.
- **Nivel 4:** Diseño térmico-fluido o mecánico acoplado evaluando pandeo, fatiga preliminar o resistencia térmica multicapa convección-conducción.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo DCL completo, verificación de unidades y análisis en puntos críticos coherentes.
- **Prueba anti-memorización:** Preguntar por qué en una viga rectangular el cortante transversal máximo ocurre en el eje neutro donde el esfuerzo de flexión es nulo.

## 12. Aplicaciones Profesionales
- Diseño de maquinaria, sistemas HVAC y térmicos, hidráulica industrial, automotriz, minería y manufactura.

## 13. Bibliografía Verificable
- Hibbeler, R. C. (2022). *Mechanics of Materials* (11th ed.). Pearson (ISBN 978-0137605385).
- Budynas, R. G., & Nisbett, J. K. (2019). *Shigley's Mechanical Engineering Design* (11th ed.). McGraw-Hill (ISBN 978-1260569995).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/engineering/mechanical-engineering/` (o `KNOWLEDGE/engineering/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para estática inicial y dinámica de cuerpo rígido → `skill_view("mechanics")`.
- Para análisis de ciclos térmicos base → `skill_view("thermodynamics")`.
- Para análisis estructural de vigas/pórticos civiles → `skill_view("civil-engineering")`.
