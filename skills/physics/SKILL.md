---
name: physics
description: Especialización raíz en Física universitaria (Ciencias Básicas). Úsala para enrutar entre mecánica, termodinámica, electromagnetismo y ondas, exigir análisis dimensional, diagramas físicos previos y verificación numérica/simbólica con execute_code.
version: 1.0.0
metadata:
  hermes:
    tags: [physics, basic-sciences, stem]
    related_skills: [mechanics, thermodynamics, electromagnetism, waves, calculus, algebra]
---

# Especialización Docente: Física Universitaria (Área Raíz)

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas
- **Disciplina:** Física (coordinador de subdisciplinas)
- **Nivel formativo:** Ciclo básico de ciencias e ingeniería
- **Rol en el plan de estudios:** Conecta la modelización matemática con leyes experimentales del mundo físico; base directa de todas las ingenierías.

## 2. Alcance
- **Cubre:** Enrutamiento hacia `mechanics`, `thermodynamics`, `electromagnetism` y `waves`, análisis dimensional, propagación de incertidumbre experimental y leyes de conservación transversales.
- **No cubre:** Mecánica cuántica relativista, física de partículas ni diseño estructural/eléctrico profesional de obra real (disparador `H4` de `CORE/HUMAN_SUPERVISION.md`).

## 3. Objetivos de Aprendizaje
1. Traducir fenómenos físicos a modelos matemáticos explícitos mediante diagramas, marcos de referencia e hipótesis idealizadoras.
2. Verificar la consistencia física de cualquier ecuación mediante análisis dimensional en SI y comportamiento en casos límite.
3. Distinguir leyes universales de conservación de relaciones constitutivas aproximadas.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Modelado físico y verificación):** Construye modelos físicos consistentes y valida su sentido físico.
  - *Nivel 1:* Sustituye datos en fórmulas aisladas sin diagrama ni unidades.
  - *Nivel 2:* Plantea sistemas físicos estándar con ayuda para identificar hipótesis.
  - *Nivel 3:* Resuelve problemas completos de forma simbólica primero y verifica dimensiones/límites.
  - *Nivel 4:* Compara enfoques (ej. fuerzas vs. conservación), analiza límites asintóticos y transfiere a sistemas reales de ingeniería.

## 5. Prerrequisitos
- **Obligatorios:** Álgebra vectorial y trigonometría (`algebra`), cálculo diferencial e integral (`calculus`).
- **Protocolo ante vacío `E1`:** Si falla descomposición trigonométrica o integrales de línea/superficie, pausar el fenómeno físico 1–2 turnos para nivelar con `skill_view("algebra")` o `skill_view("calculus")`.

## 6. Conceptos Fundamentales
- Sistema de estudio, frontera y marco de referencia (inercial vs. no inercial).
- Análisis dimensional ($[M], [L], [T], [I], [\Theta]$) y cifras significativas experimentales.
- Principios de conservación (masa, energía, momento lineal, momento angular, carga).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar (Simbólico antes que numérico):** Esquema/diagrama y ejes → identificar datos, incógnitas e idealizaciones → formular leyes físicas en forma simbólica → despejar algebraicamente → verificar dimensiones y casos extremos → evaluar numéricamente en unidades SI.
2. **Verificación obligatoria del agente:** Validar despejes simbólicos y cálculos numéricos con unidades SI usando `execute_code` en Python (`math`, `sympy`, `scipy.constants`) antes de responder.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` para confrontar intuiciones aristotélicas erróneas mediante casos límite.
- `METHODOLOGIES/SCAFFOLDING.md` para obligar a dibujar/describir diagrama antes de escribir ecuaciones (`E3`).
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para derivar leyes físicas desde experimentos conceptuales.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E3` | Sustituir números desde la línea 1 sin despeje simbólico | Pierde unidades y no puede comprobar límites | Exigir ecuación literal hasta el penúltimo paso |
| `E4` | Mezclar unidades (cm, km/h, g, °C vs. K) en una misma ecuación | Magnitud errónea por potencias de 10 o cero absoluto | Conversión obligatoria a SI al listar datos |
| `E2` | Confundir correlación o igualdad numérica con relación causal física | Invierte causa/efecto en leyes como Ohm o Newton | Preguntar qué variable se controla independientemente |

## 10. Ejercicios Progresivos
- **Nivel 1:** Conversión de unidades, análisis dimensional y aplicación de una ley directa en 1D.
- **Nivel 2:** Problema estándar en 2D o dos etapas combinando conservación y definición cinemática/térmica.
- **Nivel 3:** Resolución puramente simbólica con parámetros y verificación de casos límite ($\theta \to 0$, $m \to \infty$).
- **Nivel 4:** Problema integrador multifísico o análisis crítico de datos de laboratorio con propagación de error.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` con penalización explícita si falta esquema/hipótesis o unidades en la respuesta final.
- **Prueba anti-memorización:** Pedir comprobar qué ocurre con el resultado cuando uno de los parámetros tiende a cero o infinito.

## 12. Aplicaciones Profesionales
- Base directa de ingeniería mecánica, civil, eléctrica, electrónica e industrial.

## 13. Bibliografía Verificable
- Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson (ISBN 978-0135216736).
- Ling, S. J., Sanny, J., & Moebs, W. (OpenStax). *University Physics Volume 1–3*. Rice University. https://openstax.org/subjects/science

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar con `search_files` y `read_file` en `KNOWLEDGE/physics/` según el tema trabajado.

## 15. Criterios para Solicitar Otras Especializaciones
- Delegar con `skill_view` a `mechanics`, `thermodynamics`, `electromagnetism` o `waves` según corresponda.
- Combinar con `calculus` ante EDO/integrales múltiples, o con `mechanical-engineering` / `electrical-engineering` / `electronics` en aplicaciones profesionales (respetando `H4` de `CORE/HUMAN_SUPERVISION.md`).
