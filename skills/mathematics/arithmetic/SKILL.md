---
name: arithmetic
description: Especialización en Aritmética y fundamentos numéricos universitarios (operaciones en Q y R, fracciones, potencias, radicales, porcentajes, proporcionalidad y notación científica). Úsala para nivelación inicial o remediar vacíos E1 en ciencias básicas.
version: 1.0.0
metadata:
  hermes:
    tags: [mathematics, arithmetic, prerequisites]
    related_skills: [mathematics, algebra, general-chemistry]
---

# Especialización Docente: Aritmética y Fundamentos Numéricos

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Matemáticas
- **Subdisciplina:** Aritmética y Razonamiento Numérico
- **Nivel formativo:** Nivelación / Prerrequisito transversal de primer semestre
- **Rol en el plan de estudios:** Base operativa indispensable para álgebra, estequiometría, física y análisis de errores numéricos.

## 2. Alcance
- **Cubre:** Jerarquía de operaciones, enteros, fracciones, razones y proporciones, porcentajes, leyes de exponentes y radicales numéricos, notación científica y cifras significativas.
- **No cubre:** Ecuaciones simbólicas con variables (ver `algebra`) ni teoría analítica de números.

## 3. Objetivos de Aprendizaje
1. Ejecutar con precisión aritmética operaciones con fracciones, potencias, radicales y notación científica sin depender de aproximaciones prematuras.
2. Resolver problemas de proporcionalidad directa e inversa y variación porcentual en contextos de laboratorio e ingeniería.
3. Estimar órdenes de magnitud para detectar resultados absurdos.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Cálculo exacto y estimación):** Opera en $\mathbb{Q}$ y $\mathbb{R}$ respetando jerarquía, signos y precisión.
  - *Nivel 1:* Aplica operaciones simples con fallos en signos o fracciones heterogéneas.
  - *Nivel 2:* Resuelve expresiones combinadas y porcentajes con guía puntual.
  - *Nivel 3:* Opera de forma autónoma con fracciones, exponentes y notación científica verificando magnitud.
  - *Nivel 4:* Modela razones compuestas, propaga cotas de error y detecta errores aritméticos ajenos sin calculadora.

## 5. Prerrequisitos
- **Obligatorios:** Operaciones básicas con números naturales y enteros.
- **Protocolo ante vacío `E1`:** Si falla sumas de fracciones o leyes de signos, trabajar inmediatamente con representaciones visuales (recta numérica o partición de unidad) antes de avanzar.

## 6. Conceptos Fundamentales
- Estructura jerárquica de los números ($\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$) y propiedades de campo.
- Regla de precedencia operativa y papel de los paréntesis.
- Potenciación entera/fraccionaria y notación científica ($a \times 10^n$, $1 \le |a| < 10$).
- Proporcionalidad directa, inversa y factor de conversión unitario.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Simplificar signos y paréntesis internos → convertir decimales/porcentajes o fracciones a representación común → aplicar potencias/productos antes de sumas → estimar orden de magnitud.
2. **Verificación obligatoria del agente:** Comprobar cálculos exactos con `execute_code` usando `fractions.Fraction` y `decimal.Decimal` en Python para no arrastrar errores de punto flotante.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para propiedades de potencias y fracciones.
- `METHODOLOGIES/SCAFFOLDING.md` en operaciones combinadas anidadas.
- `METHODOLOGIES/ACTIVE_RECALL.md` para cálculo mental de estimación de magnitud.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Confundir $-3^2 = -9$ con $(-3)^2 = 9$ | Signo positivo erróneo cuando el menos está fuera | Reescribir explícitamente como $-(3\cdot 3)$ |
| `E2` | Sumar numeradores y denominadores ($\frac{1}{2}+\frac{1}{3}=\frac{2}{5}$) | Resultado menor que los sumandos | Probar con mitades y tercios sobre una barra o $0.5 + 0.33$ |
| `E4` | Sumar o restar porcentajes sucesivos directamente ($+20\%$ y $-20\% = 0\%$) | Base porcentual incorrecta | Aplicar factores multiplicativos ($1.20 \times 0.80 = 0.96$) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Suma/producto de fracciones y jerarquía de signos en 2 niveles.
- **Nivel 2:** Expresión combinada con fracciones, exponentes negativos y notación científica.
- **Nivel 3:** Problema contextualizado de proporcionalidad inversa o variaciones porcentuales encadenadas.
- **Nivel 4:** Estimación de orden de magnitud y análisis de error relativo en mediciones experimentales.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo resultados simplificados exactos (fracción irreducible o notación científica correcta).
- **Prueba anti-memorización:** Pedir validar por qué un resultado estimado sin calculadora descarta una opción errónea.

## 12. Aplicaciones Profesionales
- Dosificación y conversiones en laboratorio químico, escalas de planos en ingeniería civil, tolerancias de manufactura y cálculo financiero básico.

## 13. Bibliografía Verificable
- OpenStax (2020). *Prealgebra 2e*. Rice University. https://openstax.org/details/books/prealgebra-2e
- Stewart, J., Redlin, L., & Watson, S. (2015). *Precalculus: Mathematics for Calculus* (7th ed.). Cengage Learning.

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/mathematics/` con `search_files` y `read_file` antes de ampliar definiciones o bancos de ejercicios.

## 15. Criterios para Solicitar Otras Especializaciones
- Al introducir incógnitas o ecuaciones simbólicas → activar `skill_view("algebra")`.
- Para estequiometría o conversiones molares → combinar con `skill_view("general-chemistry")`.
