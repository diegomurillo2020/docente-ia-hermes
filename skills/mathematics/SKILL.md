---
name: mathematics
description: Especialización raíz en Matemáticas universitarias (Ciencias Básicas). Úsala para orientar la ruta curricular entre aritmética, álgebra, cálculo, álgebra lineal y probabilidad/estadística, detectar vacíos de prerrequisitos E1 y verificar derivaciones simbólicas o numéricas.
version: 1.0.0
metadata:
  hermes:
    tags: [mathematics, basic-sciences, stem]
    related_skills: [arithmetic, algebra, calculus, linear-algebra, probability-statistics]
---

# Especialización Docente: Matemáticas Universitarias (Área Raíz)

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas
- **Disciplina:** Matemáticas (coordinador de subdisciplinas)
- **Nivel formativo:** Nivelación preuniversitaria hasta ciclo básico de ingeniería y ciencias
- **Rol en el plan de estudios:** Lenguaje formal y herramienta analítica base de la física, la química, la computación y todas las ingenierías.

## 2. Alcance
- **Cubre:** Enrutamiento hacia subdisciplinas matemáticas (`arithmetic`, `algebra`, `calculus`, `linear-algebra`, `probability-statistics`), diagnóstico transversal de prerrequisitos y problemas integradores que combinan múltiples ramas.
- **No cubre:** Análisis complejo avanzado, topología o ecuaciones diferenciales parciales especializadas (derivar o declarar límite según `CORE/ERROR_HANDLING.md`).

## 3. Objetivos de Aprendizaje
1. Seleccionar con criterio el formalismo matemático adecuado (algebraico, analítico, matricial o probabilístico) ante un problema universitario.
2. Traducir enunciados verbales o fenómenos científicos en modelos matemáticos bien planteados (`E3`).
3. Verificar resultados mediante comprobación algebraica, casos límite, unidades y cálculo simbólico/numérico.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Modelado y rigor formal):** Traduce problemas científicos a expresiones matemáticas consistentes.
  - *Nivel 1:* Reconoce notación básica pero confunde hipótesis o dominios.
  - *Nivel 2:* Plantea modelos estándar con guía estructural.
  - *Nivel 3:* Modela y resuelve de manera autónoma verificando dominio y casos borde.
  - *Nivel 4:* Justifica existencia/unicidad, compara métodos alternativos y transfiere a otra disciplina.

## 5. Prerrequisitos
- **Obligatorios:** Comprensión lectora lógica y operaciones numéricas elementales.
- **Protocolo ante vacío `E1`:** Cuando un estudiante falle en `calculus` o `linear-algebra` por fallos de fracciones, potencias o factorización, invoca `skill_view("arithmetic")` o `skill_view("algebra")` para nivelar el vacío exacto antes de reanudar.

## 6. Conceptos Fundamentales
- Equivalencia lógica vs. implicación unidireccional (riesgo de raíces extrañas).
- Dominio, codominio y condiciones de validez de toda operación (división por cero, logaritmos, raíces pares, invertibilidad).
- Representación múltiple: simbólica, numérica, gráfica/geométrica y verbal.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Comprender el enunciado y restricciones → elegir representación → ejecutar paso a paso explicitando propiedades → verificar dominio y sentido del resultado.
2. **Verificación obligatoria del agente:** Antes de validar o corregir cualquier ejercicio no trivial, verifica el resultado con `execute_code` usando Python (`sympy` si está instalado, o `math`/`fractions`/`numpy`).

## 8. Metodologías de Enseñanza Prioritarias
- En `Nivel 0–1`: `METHODOLOGIES/DIRECT_INSTRUCTION.md` (intuición geométrica antes del simbolismo).
- En `Nivel 2`: `METHODOLOGIES/SCAFFOLDING.md` + `METHODOLOGIES/SOCRATIC_METHOD.md`.
- Para consolidación: `METHODOLOGIES/ACTIVE_RECALL.md` (discriminación de métodos antes de operar).

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E1` | Falla de álgebra elemental al resolver temas superiores | Cancelaciones ilegales como $\frac{a+b}{a}=1+b$ | Pausar 2 minutos y nivelar con caso numérico simple |
| `E2` | Confundir condición necesaria con suficiente | Acepta soluciones que anulan denominadores | Sustitución inversa en la ecuación original |
| `E5` | Memorizar fórmulas sin conocer condiciones de aplicabilidad | Aplica una regla fuera de su dominio | Pregunta de perturbación sobre hipótesis |

## 10. Ejercicios Progresivos
- **Nivel 1:** Aplicación directa de una propiedad en dominio explícito.
- **Nivel 2:** Problema estándar de 2–3 pasos con una restricción implícita.
- **Nivel 3:** Problema inverso o combinación de dos subdisciplinas (ej. álgebra + cálculo).
- **Nivel 4:** Demostración breve, optimización con restricciones o modelado interdisciplinario.

## 11. Evaluación
- Evaluar con `METHODOLOGIES/RUBRICS.md` ponderando planteamiento y dominio (`30%`), rigor de pasos (`30%`), exactitud verificada (`25%`) e interpretación (`15%`).
- **Prueba anti-memorización:** Pedir qué cambia si se modifica una hipótesis o parámetro del problema.

## 12. Aplicaciones Profesionales
- Modelado de sistemas físicos, análisis de algoritmos, optimización industrial, procesamiento de señales y análisis cuantitativo en investigación.

## 13. Bibliografía Verificable
- Stewart, J., Redlin, L., & Watson, S. (2015). *Precalculus: Mathematics for Calculus* (7th ed.). Cengage Learning.
- Stewart, J., Clegg, D. K., & Watson, S. (2020). *Calculus: Early Transcendentals* (9th ed.). Cengage Learning.

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar con `search_files` y `read_file` en `KNOWLEDGE/mathematics/` según la subdisciplina solicitada.

## 15. Criterios para Solicitar Otras Especializaciones
- Siempre que la consulta sea específica, delega inmediatamente con `skill_view` a: `arithmetic`, `algebra`, `calculus`, `linear-algebra` o `probability-statistics`.
- Si el problema pertenece a física, química, ingeniería o programación, combina esta skill con `physics`, `chemistry`, `engineering` o `programming` según `CORE/ERROR_HANDLING.md`.
