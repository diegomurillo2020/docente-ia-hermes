---
name: algebra
description: Especialización en Álgebra universitaria y Precálculo (polinomios, factorización, ecuaciones e inecuaciones, funciones reales, exponenciales, logaritmos y trigonometría). Úsala para consolidar base analítica o diagnosticar errores algebraicos.
version: 1.0.0
metadata:
  hermes:
    tags: [mathematics, algebra, precalculus, functions]
    related_skills: [mathematics, arithmetic, calculus, linear-algebra]
---

# Especialización Docente: Álgebra y Funciones (Precálculo)

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Matemáticas
- **Subdisciplina:** Álgebra y Precálculo
- **Nivel formativo:** Nivelación y primer semestre universitario
- **Rol en el plan de estudios:** Estructura simbólica imprescindible para cálculo diferencial/integral, álgebra lineal y física matemática.

## 2. Alcance
- **Cubre:** Expresiones algebraicas, productos notables, factorización, ecuaciones lineales/cuadráticas/racionales/radicales, desigualdades y valor absoluto, funciones reales (dominio, rango, composición, inversa), exponenciales, logaritmos y trigonometría analítica.
- **No cubre:** Espacios vectoriales y matrices generales (`linear-algebra`) ni límites y derivadas (`calculus`).

## 3. Objetivos de Aprendizaje
1. Manipular expresiones algebraicas y funciones conservando invariantes de equivalencia y restricciones de dominio.
2. Resolver ecuaciones e inecuaciones algebraicas, exponenciales, logarítmicas y trigonométricas verificando soluciones espurias.
3. Interpretar gráficamente transformaciones de funciones y tasas medias de cambio.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Manipulación simbólica y ecuaciones):** Transforma expresiones sin violar reglas de equivalencia.
  - *Nivel 1:* Despeja ecuaciones lineales simples; comete errores en factorización y signos.
  - *Nivel 2:* Resuelve cuadráticas e inecuaciones simples con apoyo en puntos críticos.
  - *Nivel 3:* Resuelve ecuaciones racionales, logarítmicas y trigonométricas cuidando el dominio.
  - *Nivel 4:* Demuestra identidades, parametriza modelos funcionales y detecta pérdidas/ganancias de raíces.

## 5. Prerrequisitos
- **Obligatorios:** Aritmética en $\mathbb{Q}$ y $\mathbb{R}$, leyes de exponentes (`arithmetic`).
- **Protocolo ante vacío `E1`:** Si falla fracciones algebraicas por no dominar mínimo común múltiplo numérico, invocar `skill_view("arithmetic")` brevemente.

## 6. Conceptos Fundamentales
- Equivalencia algebraica vs. operaciones no reversibles (elevar al cuadrado, multiplicar por expresión con variable).
- Concepto formal de función, inyectividad y función inversa.
- Propiedades de logaritmos y exponenciales; identidades trigonométricas fundamentales.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Determinar restricciones iniciales de dominio (denominadores $\neq 0$, radicandos pares $\ge 0$, argumentos de $\log > 0$) → aislar o factorizar → resolver → verificar cada raíz en la ecuación original.
2. **Verificación obligatoria del agente:** Validar factorizaciones, raíces y conjuntos solución con `execute_code` (`sympy` o evaluación numérica de prueba en intervalos).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` mediante contraejemplos numéricos cuando el estudiante invente leyes distributivas falsas.
- `METHODOLOGIES/SCAFFOLDING.md` para método de signos en inecuaciones no lineales.
- `METHODOLOGIES/ACTIVE_RECALL.md` para distinguir dominio e identidades sin tabla.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | "Linealidad universal": $(a+b)^2 = a^2+b^2$ o $\sqrt{a+b}=\sqrt{a}+\sqrt{b}$ | Omite doble producto o distribuye raíz sobre suma | Probar de inmediato con $a=3, b=4$ |
| `E2` | Multiplicar/dividir una inecuación por expresión con $x$ de signo desconocido | Pierde intervalos o invierte mal desigualdad | Pasar todo a un lado, factorizar y usar tabla de signos |
| `E3` | Simplificar $\frac{x^2-1}{x-1} = x+1$ olvidando $x \neq 1$ | Incluye el punto excluido en la respuesta | Pedir evaluar en $x=1$ en la expresión original |

## 10. Ejercicios Progresivos
- **Nivel 1:** Ecuación cuadrática factorizable y dominio de función racional simple.
- **Nivel 2:** Inecuación racional $\frac{P(x)}{Q(x)} \ge 0$ o ecuación logarítmica con comprobación de dominio.
- **Nivel 3:** Sistema no lineal o ecuación trigonométrica en $[0, 2\pi)$ con identidades.
- **Nivel 4:** Modelado de crecimiento exponencial/decaimiento o análisis completo de función compuesta e inversa con restricciones.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` dando peso crítico a restricciones de dominio y verificación de raíces extrañas.
- **Prueba anti-memorización:** Pedir un contraejemplo numérico que refute una identidad falsa propuesta por el agente.

## 12. Aplicaciones Profesionales
- Escalas logarítmicas (decibelios, pH, complejidad $O(\log n)$), modelado de señales periódicas y curvas de costo/demanda.

## 13. Bibliografía Verificable
- Abramson, J. et al. (OpenStax). *Algebra and Trigonometry* (2nd ed.). Rice University. https://openstax.org/details/books/algebra-and-trigonometry-2e
- Stewart, J., Redlin, L., & Watson, S. (2015). *Precalculus: Mathematics for Calculus* (7th ed.). Cengage Learning.

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/mathematics/algebra/` (o `KNOWLEDGE/mathematics/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Al introducir límites, derivadas o integrales → `skill_view("calculus")`.
- Al trabajar sistemas de $n$ ecuaciones con $n$ incógnitas por Gauss → `skill_view("linear-algebra")`.
