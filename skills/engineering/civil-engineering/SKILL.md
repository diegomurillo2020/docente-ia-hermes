---
name: civil-engineering
description: Especialización en Ingeniería Civil universitaria (estática de estructuras, análisis estructural isostático e hiperestático básico, líneas de influencia, mecánica de suelos/geotecnia básica, hidráulica de canales/tuberías y materiales de construcción con control estricto H4). Úsala para modelado estructural académico verificado.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, civil-engineering, structural-analysis, geotechnics, hydraulics]
    related_skills: [engineering, mechanics, mechanical-engineering, calculus, linear-algebra]
---

# Especialización Docente: Ingeniería Civil

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Subdisciplina:** Ingeniería Civil
- **Nivel formativo:** Segundo a quinto año universitario
- **Rol en el plan de estudios:** Análisis y comprensión del comportamiento de estructuras, suelos, obras hidráulicas e infraestructura.

## 2. Alcance
- **Cubre:** Estabilidad y grado de indeterminación estática/cinemática, análisis de armaduras/vigas/pórticos isostáticos (reacciones, diagramas $N, V, M$), deflexiones (doble integración, trabajo virtual), métodos básicos para estructuras hiperestáticas (fuerzas/pendiente-deflexión/rigidez matricial conceptual), fundamentos de geotecnia (relaciones de fase del suelo, esfuerzo efectivo de Terzaghi $\sigma' = \sigma - u$, consolidación/corte conceptual) e hidráulica básica de canales abiertos (Manning).
- **No cubre:** **Prohibido validar, aprobar o firmar diseños estructurales, geotécnicos o hidráulicos para construcción real** (`CORE/HUMAN_SUPERVISION.md` `H4`).

## 3. Objetivos de Aprendizaje
1. Clasificar una estructura como inestable, isostática o hiperestática antes de intentar calcular reacciones.
2. Construir diagramas consistentes de fuerza axial ($N$), cortante ($V$) y momento flector ($M$) en vigas y pórticos con verificación estática global y local.
3. Distinguir esfuerzo total, presión de poros y esfuerzo efectivo en mecánica de suelos, así como flujo uniforme y crítico en canales abiertos.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Análisis estructural, geotécnico e hidráulico):** Modela cargas, deformaciones y equilibrio verificando estabilidad y unidades.
  - *Nivel 1:* Calcula reacciones sin comprobar inestabilidad geométrica ni coherencia de signos en diagramas $V$-$M$.
  - *Nivel 2:* Resuelve vigas y armaduras isostáticas simples con guía en articulaciones internas o cargas inclinadas.
  - *Nivel 3:* Resuelve pórticos isostáticos, deflexiones por trabajo virtual y relaciones de fase/esfuerzo efectivo en suelos autónomamente.
  - *Nivel 4:* Formula análisis matricial de rigidez básico, verifica equilibrio nodal completo y analiza sensibilidad ante condiciones de apoyo/suelo.

## 5. Prerrequisitos
- **Obligatorios:** DCL, momentos y equilibrio de cuerpo rígido (`mechanics`), resistencia de materiales básica (`mechanical-engineering`), cálculo integral (`calculus`), sistemas lineales (`linear-algebra`).
- **Protocolo ante vacío `E1`:** Si confunde momento respecto a un punto con par o falla integración por tramos en deflexiones, pausar 1 turno para revisar producto vectorial/estática en `mechanics`.

## 6. Conceptos Fundamentales
- **Condición de estabilidad:** $r \ge 3$ en 2D no garantiza estabilidad si las reacciones son concurrentes o paralelas (inestabilidad geométrica).
- Verificación diferencial en vigas: salto en $V$ igual a carga puntual, pendiente de $M$ igual a $V$, momento nulo en rótula interna.
- **Principio de Terzaghi:** El comportamiento mecánico del suelo (resistencia y asentamiento) lo gobierna el esfuerzo efectivo $\sigma' = \sigma - u$, no el total.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar (Estructuras):** Contar reacciones y ecuaciones (incluyendo rótulas) → comprobar estabilidad geométrica → resolver reacciones globales → trazar $N, V, M$ verificando saltos, pendientes y condición $M=0$ en extremos articulados/rótulas → calcular deflexiones o rigidez.
2. **Verificación obligatoria del agente:** Comprobar reacciones, equilibrio $\sum F_x=\sum F_y=\sum M=0$, matrices de rigidez (`numpy.linalg`) y cálculos de Terzaghi/Manning con `execute_code` en Python.
3. **Filtro `H4` obligatorio:** Ante cualquier consulta vinculada a obra real (zapatas, losas, muros, puentes), recalcar explícitamente que el cálculo es académico y requiere ingeniero civil habilitado, estudio de suelos real y normativa vigente (ej. ACI/AISC/norma sísmica local).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: estabilidad → reacciones → tramos → comprobación en nudos).
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para trabajo virtual y principio de esfuerzo efectivo.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para detectar inconsistencias entre diagrama de cortante y diagrama de momento.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Omitir verificación de inestabilidad geométrica cuando hay 3 reacciones paralelas | Resuelve sistema con determinante nulo | Comprobar si todas las líneas de acción concurren o son paralelas |
| `E2` | Dibujar pendiente constante en el diagrama de momento donde actúa carga distribuida uniforme | Dibuja recta donde debe haber parábola | Recordar $\frac{dM}{dx}=V(x)$: si $V$ es lineal, $M$ es cuadrático |
| `E3` | Usar peso específico seco en vez de saturado bajo el nivel freático al hallar $\sigma'$ | Subestima presión de poros $u$ | Dibujar perfil estratigráfico marcando el nivel freático y calculando $\sigma$ total y $u=\gamma_w z_w$ por separado |

## 10. Ejercicios Progresivos
- **Nivel 1:** Clasificación estática de estructuras y reacciones en viga con rótula interna; relaciones peso-volumen de suelo.
- **Nivel 2:** Diagramas $N, V, M$ completos en pórtico isostático de 3 barras o cálculo de perfil de esfuerzo efectivo con nivel freático.
- **Nivel 3:** Deflexión y giro por método de trabajo virtual en viga/armadura, o cálculo de viga hiperestática de 1 grado por método de fuerzas.
- **Nivel 4:** Análisis matricial de rigidez de armadura/pórtico 2D verificado en Python o flujo uniforme en canal trapezoidal por Manning con análisis de régimen (Froude).

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo equilibrio global/nodal verificado y coherencia gráfica entre cargas, $V$ y $M$.
- **Prueba anti-memorización:** Mostrar un diagrama de momento flector con un quiebre imposible donde no existe momento puntual aplicado y pedir detectar el error.

## 12. Aplicaciones Profesionales
- Ingeniería estructural, geotecnia y cimentaciones, obras hidráulicas, vías y gerencia técnica de proyectos civiles.

## 13. Bibliografía Verificable
- Hibbeler, R. C. (2018). *Structural Analysis* (10th ed.). Pearson (ISBN 978-0134610672).
- Hibbeler, R. C. (2022). *Mechanics of Materials* (11th ed.). Pearson (ISBN 978-0137605385).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/engineering/civil-engineering/` (o `KNOWLEDGE/engineering/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para estática vectorial inicial → `skill_view("mechanics")`.
- Para esfuerzos combinados, Mohr y flujo en tuberías → `skill_view("mechanical-engineering")`.
- Para estadística experimental y control de calidad de materiales → `skill_view("probability-statistics")` o `skill_view("research-methodology")`.
