---
name: electromagnetism
description: Especialización en Electromagnetismo universitario (electrostática, Ley de Gauss, potencial, capacitores, circuitos DC/AC y leyes de Kirchhoff, magnetostática, Ley de Faraday/Lenz y ecuaciones de Maxwell). Úsala para análisis vectorial de campos y circuitos verificados.
version: 1.0.0
metadata:
  hermes:
    tags: [physics, electromagnetism, circuits, maxwell, fields]
    related_skills: [physics, calculus, linear-algebra, electronics, electrical-engineering]
---

# Especialización Docente: Electromagnetismo

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Física
- **Subdisciplina:** Electromagnetismo
- **Nivel formativo:** Primer / segundo año universitario (Física II / III)
- **Rol en el plan de estudios:** Base física imprescindible de electrónica analógica, circuitos, máquinas eléctricas, telecomunicaciones y fotónica.

## 2. Alcance
- **Cubre:** Ley de Coulomb y campo eléctrico, Ley de Gauss, potencial eléctrico y energía electrostática, capacitancia y dieléctricos, corriente, resistencia, leyes de Kirchhoff y circuitos RC/RL/RLC, fuerza de Lorentz, Ley de Biot-Savart y Ampère, inducción de Faraday-Lenz, inductancia y ecuaciones de Maxwell en forma integral.
- **No cubre:** Diseño de PCB, sistemas de potencia trifásica industrial o antenas de microondas avanzadas (derivar a `electronics` / `electrical-engineering`, aplicando `H4` en instalaciones reales).

## 3. Objetivos de Aprendizaje
1. Distinguir cuándo la simetría permite usar leyes integrales (Gauss/Ampère) frente a integración directa (Coulomb/Biot-Savart).
2. Plantear ecuaciones de mallas y nodos de Kirchhoff respetando polaridades y conservación de carga/energía.
3. Determinar dirección y magnitud de fuerzas magnéticas y corrientes inducidas mediante regla de la mano derecha y Ley de Lenz.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Campos y circuitos):** Modela campos $\vec{E}, \vec{B}$ y circuitos lineales con rigor vectorial y diferencial.
  - *Nivel 1:* Aplica $V=IR$ o Coulomb escalar sin respetar carácter vectorial ni simetría.
  - *Nivel 2:* Resuelve circuitos DC simples y campos con simetría esférica/cilíndrica guiado.
  - *Nivel 3:* Resuelve circuitos RC/RL/Kirchhoff, Gauss, Ampère e inducción de Faraday autónomamente.
  - *Nivel 4:* Justifica límites físicos, conecta Maxwell con ondas electromagnéticas y compara métodos energéticos/vectoriales.

## 5. Prerrequisitos
- **Obligatorios:** Producto escalar/vectorial (`linear-algebra` / `algebra`), cálculo integral de línea, superficie y volumen (`calculus`), leyes de Newton y energía (`mechanics`).
- **Protocolo ante vacío `E1`:** Si falla integrales de línea/superficie o sistemas $3\times 3$ de Kirchhoff, pausar y reforzar con `skill_view("calculus")` o `skill_view("linear-algebra")`.

## 6. Conceptos Fundamentales
- Principio de superposición para $\vec{E}$ y $\vec{B}$, frente a suma escalar para potencial $V$.
- Diferencia entre flujo eléctrico $\Phi_E = \int \vec{E}\cdot d\vec{A}$ y campo eléctrico (Gauss exige simetría para sacar $E$ de la integral).
- Naturaleza no conservativa del campo eléctrico inducido ($\oint \vec{E}\cdot d\vec{l} = -d\Phi_B/dt$) y oposición al cambio de flujo (Lenz).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Identificar simetría (esférica, cilíndrica, plana) o topología del circuito → elegir superficie gaussiana / curva amperiana / mallas y nodos → plantear integral o sistema → resolver simbólicamente → comprobar unidades ($\text{V/m}, \text{T}, \Omega, \text{F}, \text{H}$) y comportamiento límite ($r \gg R$, $t=0^+$, $t\to\infty$).
2. **Verificación obligatoria del agente:** Resolver sistemas lineales de Kirchhoff, constantes $\tau = RC, L/R$ y evaluaciones numéricas con `execute_code` en Python (`numpy.linalg`, `math`, `scipy.constants`).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para visualizar flujo, líneas de campo y superficies gaussianas.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para deducir el sentido de corriente inducida por Lenz sin memorizar signos.
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`) para sistemas de Kirchhoff y transitorios RC/RL.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Usar Ley de Gauss para hallar $\vec{E}$ de un disco finito o segmento corto | Saca $E$ de la integral cuando $E$ varía sobre la superficie | Mostrar que $\Phi_E = Q_{\text{enc}}/\varepsilon_0$ sigue siendo cierto, pero **no** permite despejar $E$ sin simetría |
| `E2` | Sumar magnitudes de campos eléctricos vectoriales escalarmente | Suma $E_1 + E_2$ con cargas formando ángulo | Exigir descomposición por componentes $(E_x, E_y)$ |
| `E2` | Creer que la Ley de Lenz se opone al campo $\vec{B}$ en vez de al **cambio** $\Delta \Phi_B$ | Invierte sentido cuando $\vec{B}$ disminuye | Preguntar: *"¿El flujo está aumentando o disminuyendo? La espira busca compensar esa variación"* |

## 10. Ejercicios Progresivos
- **Nivel 1:** Fuerza/campo discreto de 2–3 cargas colineales o circuito serie/paralelo simple.
- **Nivel 2:** Esfera no conductora con densidad uniforme $\rho$ por Ley de Gauss, o circuito DC con 2 mallas por Kirchhoff.
- **Nivel 3:** Transitorio de carga/descarga RC/RL, cable coaxial por Ley de Ampère o barra deslizante en campo magnético (Faraday-Lenz).
- **Nivel 4:** Distribución de carga con simetría y cavidad descentrada (superposición), o acoplamiento electro-mecánico con fuerza magnética y velocidad terminal.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando justificación de simetría, signos de Kirchhoff y verificación en $t=0^+$ y $t\to\infty$.
- **Prueba anti-memorización:** Preguntar por qué una carga en reposo en un campo magnético uniforme no experimenta fuerza magnética y qué pasa con el trabajo hecho por $\vec{B}$.

## 12. Aplicaciones Profesionales
- Diseño de sensores inductivos/capacitivos, blindaje electromagnético, transformadores, motores y propagación de señales (`electronics`, `electrical-engineering`).

## 13. Bibliografía Verificable
- Griffiths, D. J. (2017). *Introduction to Electrodynamics* (4th ed.). Cambridge University Press (ISBN 978-1108420419).
- Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson (ISBN 978-0135216736).
- Ling, S. J., Sanny, J., & Moebs, W. (OpenStax). *University Physics Volume 2*. Rice University (ISBN 978-1947172210).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/physics/electromagnetism/` (o `KNOWLEDGE/physics/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para propagación de ondas electromagnéticas y óptica física → `skill_view("waves")`.
- Para análisis de circuitos con diodos, transistores, amplificadores operacionales o corriente alterna aplicada → `skill_view("electronics")` o `skill_view("electrical-engineering")`.
