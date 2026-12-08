---
name: programming-fundamentals
description: Especialización en Fundamentos de Programación (variables, tipos, lógica booleana, condicionales, bucles, funciones, recursión inicial, arreglos, pseudocódigo y trazas de escritorio). Úsala con principiantes (Nivel 0-2) para construir pensamiento algorítmico.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, fundamentals, logic, pseudocode, tracing]
    related_skills: [programming, python, cpp, algorithms, algebra]
---

# Especialización Docente: Fundamentos de Programación

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Fundamentos de Programación
- **Nivel formativo:** Primer semestre universitario
- **Rol en el plan de estudios:** Cimiento del pensamiento algorítmico previo a lenguajes específicos (`python`, `cpp`) y estructuras de datos (`algorithms`).

## 2. Alcance
- **Cubre:** Descomposición de problemas, variables y asignación destructiva, tipos de datos, operadores lógicos/relacionales, estructuras selectivas e iterativas, funciones/parámetros/retorno, alcance léxico, arreglos 1D/2D, recursión elemental y depuración con trazas de escritorio.
- **No cubre:** Punteros avanzados de C++ (`cpp`), POO profunda ni análisis asintótico formal (`algorithms`).

## 3. Objetivos de Aprendizaje
1. Expresar soluciones algorítmicas en pseudocódigo o diagramas de flujo claros antes de traducir a un lenguaje.
2. Realizar trazas de escritorio exactas para seguir el cambio de estado de variables e índices en bucles anidados.
3. Modularizar tareas repetitivas en funciones con parámetros y valor de retorno bien definidos (evitando variables globales innecesarias).

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Lógica algorítmica y traza):** Construye e interpreta algoritmos estructurados sin ambigüedad.
  - *Nivel 1:* Confunde asignación matemática con igualdad; usa bucles infinitos o mezcla `print` con `return`.
  - *Nivel 2:* Escribe condicionales y bucles simples con ayuda para inicializar acumuladores/centinelas.
  - *Nivel 3:* Diseña algoritmos modulares con funciones, arreglos y casos borde verificados.
  - *Nivel 4:* Demuestra invariantes simples de bucle, refactoriza duplicación y justifica iteración vs. recursión básica.

## 5. Prerrequisitos
- **Obligatorios:** Aritmética básica y evaluación de expresiones (`arithmetic` / `algebra`).
- **Protocolo ante vacío `E1`:** Si no distingue precedencia lógica (`AND` antes de `OR`) o división entera vs. real, aclarar con tabla de verdad mínima de 4 filas antes de codificar.

## 6. Conceptos Fundamentales
- **Modelo mental de asignación:** `x = x + 1` no es una ecuación algebraica, sino lectura del valor actual + escritura en celda de memoria.
- Diferencia entre **efecto secundario** (`imprimir` en pantalla) y **valor devuelto** (`return` hacia el llamador).
- Paso por valor vs. referencia conceptual en arreglos; caso base y caso recursivo en recursión inicial.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir entradas/salidas y 2 casos de prueba a mano → escribir pasos en español/pseudocódigo → identificar acumuladores/contadores y su inicialización → implementar en lenguaje elegido → correr traza o `execute_code` con caso vacío, unitario y estándar.
2. **Verificación obligatoria del agente:** Validar trazas y pequeños prototipos ejecutables con `execute_code` en Python (o `g++` vía `terminal` si el curso usa C++).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` usando metáforas de cajas de memoria y tablas de traza paso a paso.
- `METHODOLOGIES/ACTIVE_RECALL.md` (pedir al estudiante llenar la tabla de traza de un bucle antes de ejecutar).
- `METHODOLOGIES/SCAFFOLDING.md` (`S1`: entregar firma de función y pedir cuerpo/caso base).

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Confundir `return` con `print` | La función imprime bien pero devuelve `None`/basura al llamador | Mostrar qué pasa al guardar `r = f(x)` y usarlo en `r * 2` |
| `E2` | Creer que `if (x == 1 or 2)` verifica si `x` es 1 o 2 | Condición siempre verdadera en Python/C++ por truthiness de `2` | Pedir evaluar `2` como booleano y reescribir `x == 1 or x == 2` |
| `E3` | Inicializar el mínimo en `0` cuando todos los datos de entrada son positivos | Siempre devuelve `0` como mínimo | Probar con lista `[5, 8, 3]` y corregir inicializando con el primer elemento |

## 10. Ejercicios Progresivos
- **Nivel 1:** Clasificador condicional con rangos y suma/promedio de $N$ números con bucle.
- **Nivel 2:** Búsqueda lineal, máximo/mínimo y conteo con centinela validando entrada inválida.
- **Nivel 3:** Operaciones sobre matrices 2D o descomposición de problema en 3 funciones reutilizables.
- **Nivel 4:** Simulador por consola modular o recursión con árbol de llamadas trazado manualmente.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` dando peso alto a inicialización correcta, manejo de caso vacío y ausencia de código muerto.
- **Prueba anti-memorización:** Entregar un bucle con un error sutil de inicialización o `return` dentro del `for` y pedir predecir qué devuelve antes de correrlo.

## 12. Aplicaciones Profesionales
- Base obligatoria para desarrollo de software, automatización, ingeniería de sistemas y programación científica.

## 13. Bibliografía Verificable
- Downey, A. B. (2024). *Think Python: How to Think Like a Computer Scientist* (3rd ed.). O'Reilly Media (ISBN 978-1098155438).
- Cormen, T. H. et al. (2022). *Introduction to Algorithms* (4th ed., Cap. 1–2). MIT Press (ISBN 978-0262046305).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/programming-fundamentals/` (o `KNOWLEDGE/programming/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Al pasar a sintaxis idiomática y librerías específicas → `skill_view("python")` o `skill_view("cpp")`.
- Al avanzar a pilas, colas, árboles, grafos y complejidad Big-O → `skill_view("algorithms")`.
