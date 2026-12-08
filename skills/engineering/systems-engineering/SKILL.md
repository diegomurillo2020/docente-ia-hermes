---
name: systems-engineering
description: Especialización en Ingeniería de Sistemas universitaria (pensamiento sistémico, modelado de sistemas complejos, ciclos de vida, requisitos, simulación, teoría de control conceptual, arquitectura TI y optimización de sistemas). Úsala para análisis holístico e integración.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, systems-engineering, modeling, architecture, simulation]
    related_skills: [engineering, software-engineering, industrial-engineering, informatics-engineering, databases]
---

# Especialización Docente: Ingeniería de Sistemas

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Subdisciplina:** Ingeniería de Sistemas
- **Nivel formativo:** Tercer a quinto año universitario
- **Rol en el plan de estudios:** Enfoque transversal para concebir, integrar, modelar, simular y gestionar sistemas socio-técnicos y computacionales complejos.

## 2. Alcance
- **Cubre:** Teoría general de sistemas (entradas, procesos, realimentación, emergencia, entropía sistémica), ingeniería de requisitos de sistema, análisis funcional y descomposición, modelado y simulación discreta/continua básica, evaluación de alternativas (análisis multicriterio/ciclo de vida), integración y verificación/validación (V&V).
- **No cubre:** Codificación detallada de bajo nivel en C++ (`cpp`) ni administración física de redes (`networks-os`) como único foco.

## 3. Objetivos de Aprendizaje
1. Definir fronteras de un sistema, sus subsistemas, interfaces, bucles de realimentación y propiedades emergentes.
2. Distinguir claramente entre **Verificación** (*¿construimos bien el sistema según requisitos?*) y **Validación** (*¿construimos el sistema correcto para la necesidad real?*).
3. Modelar y simular sistemas dinámicos o de colas para evaluar cuellos de botella antes de implementar.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Pensamiento sistémico e integración V&V):** Modela sistemas complejos con trazabilidad extremo a extremo.
  - *Nivel 1:* Enumera partes aisladas sin identificar interfaces ni bucles de realimentación.
  - *Nivel 2:* Construye diagramas de contexto/bloques y matrices de trazabilidad simples con guía.
  - *Nivel 3:* Modela subsistemas, métricas de desempeño, riesgos y matriz V&V autónomamente.
  - *Nivel 4:* Simula escenarios con incertidumbre, evalúa efectos secundarios no previstos (*feedback loops*) y optimiza ciclo de vida.

## 5. Prerrequisitos
- **Obligatorios:** Probabilidad y estadística (`probability-statistics`), fundamentos de programación (`programming-fundamentals`), bases de datos (`databases`) y nociones de `software-engineering`.
- **Protocolo ante vacío `E1`:** Si no distingue variables de estado de flujos o tasas en un modelo sistémico, ilustrar primero con un diagrama simple de tanque (nivel vs. caudal entrada/salida).

## 6. Conceptos Fundamentales
- Bucles de realimentación positiva (refuerzo/inestabilidad) y negativa (autorregulación/estabilidad) con retardos (*delays*).
- Ciclo en V: descomposición de necesidades → especificaciones → subsistemas → integración y pruebas V&V.
- Análisis de costo de ciclo de vida (LCC) frente a costo inicial de adquisición.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Delimitar frontera del sistema y *stakeholders* → identificar entradas, estados, salidas y perturbaciones → descomponer subsistemas e interfaces → definir métricas de eficacia (MOEs) → construir modelo o matriz multicriterio → planificar V&V.
2. **Verificación obligatoria del agente:** Validar modelos de simulación discreta/dinámica de sistemas (Ecuaciones en diferencias / Euler / colas) y matrices de decisión ponderadas con `execute_code` en Python.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` para descubrir efectos secundarios y retardos ocultos en un sistema.
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para proyectos integradores universitarios.
- `METHODOLOGIES/RUBRICS.md` para evaluar documentación de arquitectura y trazabilidad.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Reducir Ingeniería de Sistemas solo a "programar software" | Omite actores humanos, procesos, hardware, mantenimiento y costos | Preguntar qué falla si el software es perfecto pero falla el proceso operativo o la red |
| `E2` | Confundir Verificación con Validación (V&V) | Usa ambos términos como sinónimos en el plan de pruebas | Contraste: cumplir el contrato técnico vs. resolver el problema real del usuario |
| `E3` | Optimizar un subsistema local degradando el sistema completo | Acelera un módulo saturando la base de datos o al operador | Trazar el flujo extremo a extremo y medir el cuello de botella global |

## 10. Ejercicios Progresivos
- **Nivel 1:** Diagrama de contexto, actores, interfaces y bucles de realimentación de un sistema universitario real.
- **Nivel 2:** Matriz de trazabilidad requisitos → componentes → casos de verificación/validación.
- **Nivel 3:** Simulación numérica en Python de sistema dinámico con retardo o línea de espera y análisis de sensibilidad.
- **Nivel 4:** Evaluación multicriterio de alternativas arquitectónicas considerando confiabilidad, costo de ciclo de vida y riesgos operativos.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando coherencia de fronteras, interfaces explícitas y trazabilidad V&V.
- **Prueba anti-memorización:** Preguntar por qué optimizar la velocidad de una estación previa a un cuello de botella empeora el inventario en proceso del sistema completo.

## 12. Aplicaciones Profesionales
- Arquitectura empresarial y TI, integración de sistemas críticos, ingeniería de confiabilidad, consultoría tecnológica y gestión de proyectos complejos.

## 13. Bibliografía Verificable
- Blanchard, B. S., & Fabrycky, W. J. (2011). *Systems Engineering and Analysis* (5th ed.). Prentice Hall (ISBN 978-0132217354).
- Meadows, D. H. (2008). *Thinking in Systems: A Primer*. Chelsea Green Publishing (ISBN 978-1603580557).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/engineering/systems-engineering/` (o `KNOWLEDGE/engineering/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para diseño de código, patrones y CI/CD → `skill_view("software-engineering")`.
- Para investigación de operaciones y procesos productivos → `skill_view("industrial-engineering")`.
- Para infraestructura computacional y redes → `skill_view("informatics-engineering")` o `skill_view("networks-os")`.
