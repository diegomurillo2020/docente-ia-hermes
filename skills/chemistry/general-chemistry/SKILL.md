---
name: general-chemistry
description: Especialización en Química General universitaria (estructura atómica, enlace químico, estequiometría, gases ideales, disoluciones, termoquímica, cinética, equilibrio químico, ácido-base/pH y electroquímica). Úsala para enseñanza paso a paso verificada con Python.
version: 1.0.0
metadata:
  hermes:
    tags: [chemistry, general-chemistry, stoichiometry, equilibrium, ph]
    related_skills: [chemistry, arithmetic, algebra, thermodynamics]
---

# Especialización Docente: Química General

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Química
- **Subdisciplina:** Química General
- **Nivel formativo:** Primer año universitario (Ciencias Básicas EMI / Ingenierías)
- **Rol en el plan de estudios:** Fundamento cuantitativo para química inorgánica/orgánica, ciencia de materiales, corrosión y procesos.

## 2. Alcance
- **Cubre:** Materia y medición, estructura atómica y tabla periódica, enlace iónico/covalente y geometría VSEPR, nomenclatura básica, estequiometría y reactivo limitante, leyes de los gases, disoluciones y propiedades coligativas, entalpía (Hess), velocidad de reacción, equilibrio ($K_c, K_p$), ácidos/bases/amortiguadores y celdas electroquímicas.
- **No cubre:** Química cuántica ab initio ni síntesis orgánica avanzada (`organic-chemistry`).

## 3. Objetivos de Aprendizaje
1. Resolver problemas de estequiometría, gases y disoluciones aplicando análisis dimensional riguroso sin omitir reactivo limitante ni pureza.
2. Analizar equilibrios químicos y ácido-base mediante tablas ICE (Inicial–Cambio–Equilibrio), evaluando cuándo son válidas aproximaciones de $x$ pequeño.
3. Predecir espontaneidad redox y potencial estándar de celda ($E^\circ_{\text{celda}}$) con ecuaciones balanceadas por semi-reacciones.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Cuantificación química y equilibrio):** Modela reacciones y equilibrios conservando masa, carga y unidades.
  - *Nivel 1:* Calcula masas molares y diluciones simples $C_1V_1 = C_2V_2$ sin verificar aplicabilidad.
  - *Nivel 2:* Resuelve reactivo limitante y pH de ácidos fuertes con guía en factores unitarios.
  - *Nivel 3:* Resuelve equilibrio $K_c$, ácidos débiles/tampones y balance redox autónomamente verificando aproximaciones.
  - *Nivel 4:* Integra estequiometría con termoquímica/gases reales y justifica tendencias periódicas o desplazamientos de equilibrio.

## 5. Prerrequisitos
- **Obligatorios:** Proporciones, porcentajes y notación científica (`arithmetic`), ecuaciones cuadráticas y logaritmos base 10 (`algebra`).
- **Protocolo ante vacío `E1`:** Si confunde $pH = -\log[H^+]$ o despeje inverso $[H^+]=10^{-pH}$, nivelar 1 turno en `algebra` antes de seguir con tampones.

## 6. Conceptos Fundamentales
- Relación estequiométrica en moles (nunca en gramos directos).
- Tabla ICE y cociente de reacción $Q$ frente a $K$ para predecir sentido de evolución.
- Aproximación $5\%$ en ácidos débiles ($x \ll C_0$) y cuándo resolver la cuadrática exacta.
- Ánodo (oxidación) vs. Cátodo (reducción) y conservación electrónica en redox.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Escribir y balancear ecuación → convertir todas las especies a moles → identificar reactivo limitante comparando $\text{moles}/{\text{coeficiente}}$ → para equilibrios, construir tabla ICE y comprobar regla del $5\%$ → verificar balance de masa/carga y cifras significativas.
2. **Verificación obligatoria del agente:** Validar masas molares, reactivo limitante, raíces de tablas ICE y $\text{pH}$ con `execute_code` en Python (`math.log10`, `sympy` o cuadrática exacta).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para método de factores de conversión y tabla ICE.
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`) en estequiometría con pureza y rendimiento.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para comparar $Q$ vs. $K$ y Le Chatelier.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Elegir como reactivo limitante el de menor masa en gramos sin pasar a moles | Compara $10\,\text{g}$ vs $12\,\text{g}$ directo | Calcular moles y dividir entre coeficiente estequiométrico |
| `E2` | Usar $C_1V_1 = C_2V_2$ cuando hay reacción química 1:2 (titulación) en vez de simple dilución | Iguala molaridades de ácido diprótico y base monoprótica | Exigir estequiometría en moles: $n_{\text{base}} = 2 n_{\text{ácido}}$ |
| `E4` | Calcular pH de ácido muy diluido ($10^{-8}\,\text{M}$ de HCl) dando $\text{pH} = 8$ | Ignora autoionización del agua ($10^{-7}\,\text{M}$) | Recordar que un ácido en agua a $25^\circ\text{C}$ no puede dar solución básica ($\text{pH}>7$) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Balanceo simple, conversión masa-moles-moléculas y molaridad de solución.
- **Nivel 2:** Reactivo limitante con rendimiento porcentual y cálculo con $PV=nRT$ en Kelvin.
- **Nivel 3:** Cálculo de pH de tampón / ácido débil con tabla ICE o balance redox por ion-electrón.
- **Nivel 4:** Problema integrado gas húmedo + estequiometría + termoquímica o titulación completa ácido débil–base fuerte.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` comprobando verificación de aproximación $5\%$ y balance exacto.
- **Prueba anti-memorización:** Preguntar qué cambia en $K_c$ al duplicar la presión frente a cambiar la temperatura.

## 12. Aplicaciones Profesionales
- Tratamiento de aguas, control de corrosión, baterías y pilas de combustible, dosificación en plantas químicas.

## 13. Bibliografía Verificable
- Brown, T. L. et al. (2023). *Chemistry: The Central Science* (15th ed.). Pearson (ISBN 978-0137606801).
- Flowers, P. et al. (OpenStax). *Chemistry 2e*. Rice University (ISBN 978-1947172616).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/chemistry/general-chemistry/` (o `KNOWLEDGE/chemistry/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para gases, entalpía y entropía desde enfoque físico → `skill_view("thermodynamics")`.
- Para compuestos de coordinación y simetría → `skill_view("inorganic-chemistry")`.
- Para compuestos del carbono → `skill_view("organic-chemistry")`.
