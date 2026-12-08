---
name: industrial-engineering
description: Especialización en Ingeniería Industrial universitaria (investigación de operaciones, programación lineal y Simplex/dualidad, control estadístico de calidad, capacidad y cuellos de botella, inventarios EOQ, teoría de colas y evaluación económica). Úsala para optimización y procesos.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, industrial-engineering, operations-research, quality-control, optimization]
    related_skills: [engineering, probability-statistics, linear-algebra, systems-engineering, python]
---

# Especialización Docente: Ingeniería Industrial

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Subdisciplina:** Ingeniería Industrial
- **Nivel formativo:** Tercer a quinto año universitario
- **Rol en el plan de estudios:** Optimiza sistemas productivos, cadenas de suministro, calidad, costos y toma de decisiones cuantitativas en organizaciones.

## 2. Alcance
- **Cubre:** Investigación de operaciones (formulación de programación lineal, método gráfico, Simplex/dualidad y sensibilidad, transporte/asignación), teoría de colas ($M/M/1, M/M/c$), gestión de inventarios (EOQ, punto de reorden, stock de seguridad), balanceo de líneas, cuellos de botella (Ley de Little), control estadístico de procesos (gráficos $\bar{X}\text{-}R$, $p$, $C_{pk}$) e ingeniería económica (VAN, TIR).
- **No cubre:** Normativa contable-tributaria local ni diseño mecánico de maquinaria (`mechanical-engineering`).

## 3. Objetivos de Aprendizaje
1. Formular problemas de asignación de recursos definiendo variables de decisión con unidades claras, función objetivo y restricciones lineales.
2. Distinguir variabilidad natural (causas comunes) de causas asignables en control estadístico de calidad e índices de capacidad $C_p, C_{pk}$.
3. Identificar el cuello de botella real de un proceso productivo y cuantificar inventario en proceso (WIP) con la Ley de Little ($L = \lambda W$).

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Optimización de operaciones y calidad):** Modela y resuelve sistemas productivos y logísticos verificando factibilidad y sensibilidad.
  - *Nivel 1:* Calcula fórmulas de EOQ o $C_p$ sin comprobar unidades ni si el proceso está centrado.
  - *Nivel 2:* Plantea programas lineales de 2–3 variables y gráficos de control básicos con guía.
  - *Nivel 3:* Formula y resuelve modelos de IO, colas y capacidad interpretando precios sombra y límites de control.
  - *Nivel 4:* Integra variabilidad estocástica, análisis de sensibilidad y *trade-offs* costo-servicio-calidad en cadenas completas.

## 5. Prerrequisitos
- **Obligatorios:** Álgebra lineal básica (`linear-algebra`), probabilidad y distribuciones (`probability-statistics`), cálculo básico (`calculus`).
- **Protocolo ante vacío `E1`:** Si falla la interpretación geométrica de inecuaciones lineales o la diferencia entre desviación muestral y error estándar $\sigma/\sqrt{n}$, pausar 1 turno para nivelar con `algebra` / `probability-statistics`.

## 6. Conceptos Fundamentales
- Precio sombra (*shadow price*) y holgura: solo una restricción activa ($\text{holgura}=0$) limita el óptimo actual.
- Diferencia entre **capacidad potencial** ($C_p$, dispersión) y **capacidad centrada real** ($C_{pk}$, descentraje respecto a especificaciones).
- Estabilidad de cola ($\rho = \lambda / (c\mu) < 1$) y crecimiento no lineal del tiempo de espera al acercarse a $100\%$ de utilización.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir unidades de tiempo/producto homogéneas → identificar variables de decisión, objetivo y restricciones (incluir no negatividad) → resolver modelo o gráfico → comprobar factibilidad de todas las restricciones y sentido económico del resultado.
2. **Verificación obligatoria del agente:** Validar programas lineales (`scipy.optimize.linprog` si está disponible o vértices/Simplex en Python), fórmulas de colas, EOQ, VAN/TIR y límites $\bar{X}\text{-}R$ con `execute_code` antes de responder.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: tabla variables → objetivo → restricciones antes de resolver).
- `METHODOLOGIES/SOCRATIC_METHOD.md` para contrastar $C_p$ alto con $C_{pk}$ bajo o colas saturadas ($\rho \to 1$).
- `METHODOLOGIES/ACTIVE_RECALL.md` para Ley de Little y costos de inventario vs. ordenamiento.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E3` | Omitir unidades consistentes en restricciones o EOQ (demanda anual con costo mensual) | Resultado absurdo en pedidos o tiempos | Exigir unidad explícita en cada coeficiente de la función objetivo y restricción |
| `E2` | Suponer que $C_p \ge 1.33$ garantiza bajo porcentaje de defectuosos | Ignora que el promedio está corrido hacia un límite | Calcular $C_{pk}$ mostrando un proceso angosto pero descentrado |
| `E2` | Planificar una línea/servidor al $100\%$ de utilización ($\rho = 1$) esperando cero cola | Ignora variabilidad estocástica de llegadas/servicio | Evaluar $W_q$ en $M/M/1$ para $\rho = 0.7, 0.9, 0.99$ con Python |

## 10. Ejercicios Progresivos
- **Nivel 1:** Cálculo de EOQ, tasa de utilización y Ley de Little en proceso determinístico simple.
- **Nivel 2:** Formulación y resolución gráfica de Programación Lineal de 2 variables con análisis de holguras.
- **Nivel 3:** Modelo PL multiperiodo/transporte con interpretación de precios sombra, o evaluación $C_p/C_{pk}$ + carta $\bar{X}\text{-}R$.
- **Nivel 4:** Diagnóstico integral de planta (colas + cuello de botella + inventario + evaluación VAN/TIR de mejora).

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando consistencia de unidades, factibilidad y análisis de sensibilidad.
- **Prueba anti-memorización:** Pedir explicar qué le ocurre al inventario óptimo EOQ si el costo de mantener sube 4 veces, y por qué $C_{pk} \le C_p$ siempre.

## 12. Aplicaciones Profesionales
- Logística y cadena de suministro, manufactura esbelta (*Lean* / *Six Sigma*), gestión de operaciones, planificación financiera de proyectos y analítica operativa.

## 13. Bibliografía Verificable
- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill (ISBN 978-1260575873).
- Montgomery, D. C. (2020). *Introduction to Statistical Quality Control* (8th ed.). Wiley (ISBN 978-1119399308).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/engineering/industrial-engineering/` (o `KNOWLEDGE/engineering/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para simulación y modelado de sistemas complejos → `skill_view("systems-engineering")`.
- Para análisis estadístico inferencial o DOE/ANOVA → `skill_view("scientific-statistics")` o `skill_view("probability-statistics")`.
- Para resolver modelos grandes en código → `skill_view("python")`.
