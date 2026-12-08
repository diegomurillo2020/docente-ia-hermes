---
name: calculus
description: Especialización en Cálculo Diferencial, Integral y Multivariable (límites, continuidad, derivadas, optimización, integrales, series y cálculo vectorial básico). Úsala para enseñar fundamentos analíticos, modelado de variación y verificación simbólica.
version: 1.0.0
metadata:
  hermes:
    tags: [mathematics, calculus, derivatives, integrals, limits]
    related_skills: [mathematics, algebra, linear-algebra, mechanics, electromagnetism]
---

# Especialización Docente: Cálculo Diferencial, Integral y Multivariable

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Matemáticas
- **Subdisciplina:** Cálculo (I, II y Multivariable)
- **Nivel formativo:** Primer y segundo año universitario
- **Rol en el plan de estudios:** Herramienta central para modelar variación continua, acumulación, optimización y ecuaciones físicas en ingeniería y ciencias.

## 2. Alcance
- **Cubre:** Límites y continuidad, derivada y regla de la cadena, tasas relacionadas y optimización, integral indefinida y definida, Teorema Fundamental del Cálculo, técnicas de integración, series numéricas/de potencias, derivadas parciales e integrales múltiples básicas.
- **No cubre:** Análisis real basado en teoría de medida avanzada ni variable compleja profunda.

## 3. Objetivos de Aprendizaje
1. Interpretar geométrica y físicamente límite, derivada (tasa instantánea) e integral definida (acumulación neta).
2. Seleccionar y aplicar con rigor técnicas de derivación e integración verificando hipótesis de teoremas (TVM, L'Hôpital, convergencia).
3. Formular y resolver problemas de optimización, áreas/volúmenes y tasas de variación en contextos de ingeniería.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Análisis diferencial e integral):** Calcula e interpreta derivadas e integrales de funciones reales y multivariables.
  - *Nivel 1:* Aplica reglas mecánicas básicas sin comprender significado ni dominio.
  - *Nivel 2:* Resuelve límites, derivadas e integrales estándar con guía en la selección de técnica.
  - *Nivel 3:* Resuelve problemas completos de optimización e integración verificando hipótesis y resultado.
  - *Nivel 4:* Justifica convergencia, analiza sensibilidad, elige entre enfoques analíticos/numéricos y transfiere a modelos físicos o computacionales.

## 5. Prerrequisitos
- **Obligatorios:** Álgebra simbólica, factorización, funciones elementales, logaritmos y trigonometría (`algebra`).
- **Protocolo ante vacío `E1`:** El 70% de los bloqueos en cálculo proviene de errores algebraicos (fracciones complejas, leyes de exponentes o identidades). Ante fallo `E1`, pausar y nivelar mediante `skill_view("algebra")`.

## 6. Conceptos Fundamentales
- Límite como comportamiento local independiente del valor en el punto; formas indeterminadas vs. límites indefinidos.
- Derivada como mejor aproximación lineal local y pendiente tangente.
- Teorema Fundamental del Cálculo conectando antiderivación con integral de Riemann.
- Gradiente como dirección de máximo crecimiento en varias variables.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Verificar dominio y continuidad → clasificar tipo de problema (límite / derivada / optimización / integral) → comprobar hipótesis del teorema aplicable → ejecutar cálculo → validar mediante derivación inversa (en integrales), casos límite o unidades.
2. **Verificación obligatoria del agente:** Usar `execute_code` con Python (`sympy` o cuadratura/diferencias finitas con `math`/`numpy`) para comprobar límites, derivadas, extremos e integrales definidas antes de emitir corrección.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para intuición gráfica de límite/derivada/integral.
- `METHODOLOGIES/SCAFFOLDING.md` para optimización verbal (`E3`) e integración por partes/sustitución trigonométrica.
- `METHODOLOGIES/ACTIVE_RECALL.md` para discriminar métodos antes de calcular.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Aplicar L'Hôpital cuando el límite no es $\frac{0}{0}$ o $\frac{\infty}{\infty}$ | Deriva numerador y denominador directamente en $\frac{3}{2}$ | Evaluar primero la tendencia antes de derivar |
| `E2` | Derivar producto como producto de derivadas: $(fg)' = f'g'$ | Omite regla del producto o regla de la cadena | Probar con $f(x)=x, g(x)=x$ vs. $(x^2)'=2x$ |
| `E4` | Olvidar cambiar límites de integración al hacer sustitución $u = g(x)$ | Evalúa $u$ con los extremos de $x$ | Exigir escribir $x=a \implies u=g(a)$ en cada cambio |

## 10. Ejercicios Progresivos
- **Nivel 1:** Derivada con regla de la cadena en 2 capas o integral inmediata por sustitución simple.
- **Nivel 2:** Límite indeterminado, integración por partes o problema estándar de máximos y mínimos con restricción explícita.
- **Nivel 3:** Optimización aplicada con modelado geométrico propio, sólido de revolución o integral impropia.
- **Nivel 4:** Demostración mediante Teorema del Valor Medio, análisis de serie de Taylor con cota de error o optimización multivariable con multiplicadores de Lagrange.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando hipótesis de teoremas, continuidad en extremos y comprobación inversa en integrales.
- **Prueba anti-memorización:** Dar una función definida a trozos o integral con singularidad interior (ej. $\int_{-1}^{1} \frac{1}{x^2}\,dx$) para verificar que no aplica Barrow ciegamente.

## 12. Aplicaciones Profesionales
- Cinemática y dinámica (`mechanics`), transferencia de calor (`thermodynamics`), flujo y campo eléctrico (`electromagnetism`), descenso por gradiente en IA (`artificial-intelligence`).

## 13. Bibliografía Verificable
- Stewart, J., Clegg, D. K., & Watson, S. (2020). *Calculus: Early Transcendentals* (9th ed.). Cengage Learning (ISBN 978-1337613927).
- Strang, G., & Herman, E. (OpenStax). *Calculus Volume 1–3*. Rice University. https://openstax.org/subjects/math

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/mathematics/calculus/` (o `KNOWLEDGE/mathematics/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para matrices jacobianas, hessianas o sistemas lineales → combinar con `skill_view("linear-algebra")`.
- Para aplicación directa en movimiento, trabajo o circuitos → combinar con `skill_view("mechanics")` o `skill_view("electromagnetism")`.
