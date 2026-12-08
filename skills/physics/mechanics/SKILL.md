---
name: mechanics
description: Especialización en Mecánica Clásica universitaria (cinemática 1D/2D/3D, leyes de Newton, rozamiento, trabajo y energía, momento lineal y colisiones, dinámica rotacional, estática del cuerpo rígido y gravitación). Úsala para modelado con diagramas de cuerpo libre y conservación.
version: 1.0.0
metadata:
  hermes:
    tags: [physics, mechanics, kinematics, dynamics, statics]
    related_skills: [physics, calculus, algebra, mechanical-engineering, civil-engineering]
---

# Especialización Docente: Mecánica Clásica

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Física
- **Subdisciplina:** Mecánica (Cinemática, Dinámica, Trabajo-Energía, Rotación y Estática)
- **Nivel formativo:** Primer año de ciencias e ingeniería (Física I)
- **Rol en el plan de estudios:** Cimiento directo de estática, resistencia de materiales, dinámica de máquinas y mecánica de fluidos.

## 2. Alcance
- **Cubre:** Vectores en 2D/3D, cinemática rectilínea/curvilínea/circular, leyes de Newton y diagramas de cuerpo libre (DCL), fricción estática/cinética, trabajo y energía mecánica, impulso y colisiones, momento de inercia, torque, momento angular, equilibrio estático y gravitación newtoniana.
- **No cubre:** Mecánica lagrangiana/hamiltoniana avanzada ni análisis estructural de vigas hiperestáticas (`civil-engineering` / `mechanical-engineering`).

## 3. Objetivos de Aprendizaje
1. Construir diagramas de cuerpo libre completos e independientes para cada cuerpo antes de escribir ecuaciones.
2. Elegir estratégicamente entre enfoque newtoniano ($\sum \vec{F}=m\vec{a}$), trabajo-energía o conservación de momento lineal/angular.
3. Resolver sistemas acoplados con rotación y traslación verificando ligaduras cinemáticas.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Modelado dinámico y conservación):** Selecciona leyes de Newton o principios de conservación con DCL correcto.
  - *Nivel 1:* Aplica fórmulas cinemáticas de aceleración constante incluso cuando la aceleración varía.
  - *Nivel 2:* Dibuja DCL simples y resuelve bloques aislados con ayuda en signos o descomposición.
  - *Nivel 3:* Resuelve sistemas acoplados con poleas, rotación y energía verificando ligaduras y unidades.
  - *Nivel 4:* Compara métodos vectoriales y energéticos, justifica qué cantidades se conservan en cada fase de un evento y analiza casos límite.

## 5. Prerrequisitos
- **Obligatorios:** Trigonometría y vectores (`algebra`), derivación e integración de funciones simples (`calculus`).
- **Protocolo ante vacío `E1`:** Si confunde $\sin\theta$ y $\cos\theta$ en planos inclinados, guiar el caso límite $\theta \to 0^\circ$ en lugar de dar una regla mnemotécnica ciega.

## 6. Conceptos Fundamentales
- Naturaleza vectorial de posición, velocidad, aceleración, fuerza, momento lineal y torque ($\vec{\tau}=\vec{r}\times\vec{F}$).
- Fricción estática como desigualdad ($f_s \le \mu_s N$) frente a fricción cinética ($f_k = \mu_k N$).
- Condición de no conservación de energía mecánica en colisiones inelásticas vs. conservación de momento lineal sin fuerzas externas netas.
- Condición de rodadura sin deslizamiento ($v_{\text{cm}} = \omega R$, $a_{\text{cm}} = \alpha R$).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia obligatoria:** Definir sistema(s) y eje coordenado → describir DCL enumerando cada fuerza y quién la ejerce → comprobar si existe ligadura geométrica → plantear $\sum F$ / $\sum \tau$ o balance energético → verificar unidades ($\text{N}, \text{J}, \text{kg}\cdot\text{m/s}$) y casos límite ($\mu=0$, $m_1=m_2$).
2. **Verificación obligatoria del agente:** Ejecutar comprobación simbólica/numérica en `execute_code` (Python) antes de retroalimentar.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` para corregir preconcepciones de fuerza/movimiento (`E2`).
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: DCL → ejes → ecuaciones) para sistemas acoplados.
- `METHODOLOGIES/ACTIVE_RECALL.md` para distinguir qué se conserva en colisiones elásticas vs. inelásticas.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Creer que la fuerza normal siempre vale $mg$ o $mg\cos\theta$ | Ignora componente vertical de fuerza externa o aceleración centrípeta | Pedir $\sum F_y = m a_y$ desde el DCL sin asumir $N=mg$ |
| `E2` | Incluir "$m a$" o fuerza centrífuga como una fuerza adicional en el DCL (en marco inercial) | Dibuja una flecha etiquetada "$ma$" | Recordar que $ma$ es el **efecto** resultante, no un agente físico |
| `E2` | Asumir $f_s = \mu_s N$ siempre que el cuerpo está en reposo | Calcula fricción mayor que la fuerza aplicada | Contrastar equilibrio $\sum F = 0$ con umbral máximo de deslizamiento |
| `E2` | Conservar energía cinética en un choque perfectamente inelástico | Iguala $\frac{1}{2}m v^2$ antes y después | Preguntar dónde fue la energía de deformación/calor y usar momento lineal |

## 10. Ejercicios Progresivos
- **Nivel 1:** Tiro parabólico o bloque en plano inclinado único con DCL.
- **Nivel 2:** Sistema de dos masas con polea ideal y fricción cinética usando Newton o trabajo-energía.
- **Nivel 3:** Péndulo balístico (choque inelástico + conservación de energía en dos fases separadas) o cilindro que rueda sin deslizar por un plano inclinado.
- **Nivel 4:** Análisis simbólico de estabilidad/despegue en superficie curva (ej. esfera sobre domo) o colisión con rotación y momento angular.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo DCL explícito por cuerpo y justificación de qué principio de conservación aplica en cada etapa.
- **Prueba anti-memorización:** Cambiar la dirección de una fuerza aplicada o introducir fricción en una sola zona de la trayectoria.

## 12. Aplicaciones Profesionales
- Estabilidad de estructuras y grúas (`civil-engineering`), diseño de transmisiones, volantes de inercia y robótica (`mechanical-engineering`).

## 13. Bibliografía Verificable
- Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson (ISBN 978-0135216736).
- Ling, S. J., Sanny, J., & Moebs, W. (OpenStax). *University Physics Volume 1*. Rice University (ISBN 978-1947172203).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/physics/mechanics/` (o `KNOWLEDGE/physics/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Si el movimiento es armónico u ondulatorio → `skill_view("waves")`.
- Si requiere integración de fuerzas variables o momentos de inercia → `skill_view("calculus")`.
- Si pasa a diseño de elementos de máquinas o análisis estructural → `skill_view("mechanical-engineering")` o `skill_view("civil-engineering")`.
