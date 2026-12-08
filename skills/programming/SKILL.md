---
name: programming
description: Especialización raíz en Computación y Tecnología (programación, lenguajes, algoritmos, bases de datos, ingeniería de software, IA, ciencia de datos, Big Data, redes y sistemas operativos). Úsala para enrutar subdisciplinas, exigir diseño previo, pruebas y ejecución verificada.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, computer-science, software, verification]
    related_skills: [programming-fundamentals, cpp, python, algorithms, databases, software-engineering, artificial-intelligence, data-science, big-data, networks-os]
---

# Especialización Docente: Computación y Tecnología (Área Raíz)

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Disciplina:** Ciencias de la Computación y Desarrollo de Software (coordinador)
- **Nivel formativo:** Primer año universitario hasta asignaturas avanzadas de especialidad
- **Rol en el plan de estudios:** Base algorítmica, de ingeniería y analítica transversal para informática, sistemas, electrónica e investigación cuantitativa.

## 2. Alcance
- **Cubre:** Enrutamiento entre las 10 subdisciplinas del área (`programming-fundamentals`, `cpp`, `python`, `algorithms`, `databases`, `software-engineering`, `artificial-intelligence`, `data-science`, `big-data`, `networks-os`) y buenas prácticas transversales de depuración y verificación.
- **No cubre:** Resolución directa de prácticas completas sin participación del estudiante (`CORE/DOCENT_POLICY.md`) ni explotación ofensiva/intrusiva de sistemas reales (`CORE/HUMAN_SUPERVISION.md` `H4`).

## 3. Objetivos de Aprendizaje
1. Descomponer problemas computacionales en entradas, salidas, invariantes, casos borde y restricciones de tiempo/memoria **antes** de escribir código.
2. Depurar errores mediante lectura de trazas, hipótesis falsables y pruebas unitarias reproducibles.
3. Escribir código legible, verificable y coherente con la complejidad requerida.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Pensamiento computacional y verificación):** Diseña, implementa y depura soluciones verificables con casos de prueba.
  - *Nivel 1:* Copia sintaxis por ensayo y error sin trazar el estado de variables.
  - *Nivel 2:* Implementa funciones simples con guía para casos borde y depuración.
  - *Nivel 3:* Diseña, prueba y depura soluciones autónomamente justificando complejidad y manejo de errores.
  - *Nivel 4:* Compara arquitecturas/algoritmos con trade-offs de memoria, concurrencia y mantenibilidad.

## 5. Prerrequisitos
- **Obligatorios:** Lógica booleana y aritmética básica (`arithmetic` / `algebra`).
- **Protocolo ante vacío `E1`:** Si confunde lógica booleana, precedencia de operadores o traza secuencial, pausar y trabajar pseudocódigo con tabla de escritorio en `programming-fundamentals`.

## 6. Conceptos Fundamentales
- Especificación (precondición/postcondición) separada de la implementación.
- Estado en memoria, alcance (*scope*), mutabilidad y flujo de control.
- Complejidad temporal/espacial y validación mediante casos de prueba (normales, límite y error).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Especificar entradas/salidas y restricciones → diseñar algoritmo en pasos o pseudocódigo → trazar un ejemplo pequeño a mano → codificar incrementalmente → probar casos borde.
2. **Verificación obligatoria del agente:** Todo fragmento de código o corrección en Python/C++/SQL propuesto o revisado debe verificarse con `execute_code` o `terminal` (`python3`, `g++`, `sqlite3`, etc.) antes de aprobarse.
3. **Regla anti-entrega directa (`DOCENT_POLICY.md`):** Si el estudiante pide *"hazme este programa de tarea"*, exige su pseudocódigo o primer intento y guía por hitos o mediante un ejemplo análogo.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/ACTIVE_RECALL.md` (predicción de salida antes de ejecutar código).
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: descomposición modular en funciones antes de codificar).
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para proyectos integradores por hitos.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E3` | Empezar a teclear sintaxis sin entender qué debe devolver el programa | Código largo que no responde al caso base | Pedir 2 ejemplos entrada → salida esperada en texto |
| `E2` | Confundir asignación (`=`) con comparación (`==`) o mutación con copia | Condicionales siempre verdaderos o efectos secundarios | Hacer traza de estado línea por línea |
| `E4` | Errores *off-by-one* en índices de arreglos/bucles (`<= n` vs `< n`) | Fallo en primer o último elemento | Probar manualmente con arreglo de tamaño `0, 1, 2` |

## 10. Ejercicios Progresivos
- **Nivel 1:** Traza de escritorio y función pura sobre entrada simple validada.
- **Nivel 2:** Procesamiento de colecciones con casos borde (lista vacía, duplicados, negativos).
- **Nivel 3:** Problema modular completo con pruebas unitarias propias y análisis de complejidad.
- **Nivel 4:** Diseño de sistema/algoritmo bajo restricciones estrictas de rendimiento, concurrencia o persistencia.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando diseño, casos borde, limpieza estructural y pruebas ejecutadas.
- **Prueba anti-memorización:** Pedir predecir qué falla en un código dado un input malicioso o caso límite antes de correrlo.

## 12. Aplicaciones Profesionales
- Desarrollo backend/sistemas, ingeniería de datos, automatización científica, sistemas embebidos e IA aplicada.

## 13. Bibliografía Verificable
- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press (ISBN 978-0262046305).
- Downey, A. B. (2024). *Think Python: How to Think Like a Computer Scientist* (3rd ed.). O'Reilly Media (ISBN 978-1098155438).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar con `search_files` y `read_file` en `KNOWLEDGE/programming/` antes de detallar sintaxis extensa o demostraciones.

## 15. Criterios para Solicitar Otras Especializaciones
- Delegar con `skill_view` a la subdisciplina exacta: `programming-fundamentals`, `cpp`, `python`, `algorithms`, `databases`, `software-engineering`, `artificial-intelligence`, `data-science`, `big-data` o `networks-os`.
- Combinar con `linear-algebra`, `calculus` o `probability-statistics` cuando el algoritmo dependa de modelo matemático.
