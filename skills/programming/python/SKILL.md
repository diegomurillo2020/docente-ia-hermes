---
name: python
description: Especialización en Python universitario y científico (estructuras nativas, comprensiones, funciones y decoradores básicos, POO en Python, manejo de excepciones, archivos/JSON, entornos virtuales, testing con pytest y uso base de NumPy). Úsala para código idiomático y verificado.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, python, oop, testing, scripting]
    related_skills: [programming, programming-fundamentals, algorithms, data-science, artificial-intelligence]
---

# Especialización Docente: Programación en Python

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Python
- **Nivel formativo:** Primer a último año universitario
- **Rol en el plan de estudios:** Lenguaje principal en automatización, cómputo científico, ciencia de datos, inteligencia artificial y desarrollo backend.

## 2. Alcance
- **Cubre:** Tipos nativos y mutabilidad (`list`, `tuple`, `dict`, `set`), iteradores y comprensiones, funciones (alcance LEGB, `*args/**kwargs`, tipado opcional *type hints*), POO (*dataclasses*, métodos especiales básicos), manejo de excepciones y *context managers* (`with`), archivos CSV/JSON, módulos/entornos virtuales y pruebas (`unittest`/`pytest`).
- **No cubre:** Librerías específicas de ML/big data en profundidad (`artificial-intelligence`, `data-science`, `big-data`).

## 3. Objetivos de Aprendizaje
1. Aprovechar las estructuras nativas de Python eligiendo la de menor complejidad adecuada (`set`/`dict` $O(1)$ promedio vs. `list` $O(n)$).
2. Evitar errores clásicos de aliasing, mutabilidad y argumentos por defecto mutables.
3. Escribir código modular probado con aserciones/`pytest` y manejo explícito de excepciones.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Python idiomático y confiable):** Escribe programas claros, modulares y libres de trampas de mutabilidad.
  - *Nivel 1:* Usa Python como traducción literal de C (índices `range(len(a))` innecesarios) y atrapa todo con `except: pass`.
  - *Nivel 2:* Maneja listas, diccionarios, funciones y archivos con guía para casos borde y excepciones.
  - *Nivel 3:* Diseña módulos limpios con POO/funciones puras, comprensiones legibles y pruebas unitarias verificadas.
  - *Nivel 4:* Optimiza complejidad aprovechando modelo de objetos, generadores (*lazy evaluation*) y tipado estático verificable.

## 5. Prerrequisitos
- **Obligatorios:** Lógica algorítmica y funciones (`programming-fundamentals`).
- **Protocolo ante vacío `E1`:** Si confunde `return` vs `print` o alcance de variables, repasar brevemente en `programming-fundamentals`.

## 6. Conceptos Fundamentales
- **Nombres vinculados a objetos** (*aliasing*): `b = a` en una lista no copia la lista, crea dos referencias al mismo objeto.
- Inmutabilidad (`int`, `str`, `tuple`) como requisito para claves de `dict` y elementos de `set`.
- Protocolo de iteración, generadores (`yield`) y gestores de contexto (`with open(...)`).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir firma con *type hints* claros → elegir estructura adecuada (`dict`/`set` para pertenencia/frecuencias) → escribir casos de prueba → implementar de forma legible (no sacrificar claridad por comprensiones anidadas ilegibles) → verificar ejecución.
2. **Verificación obligatoria del agente:** Ejecutar siempre todo script, traza o test de Python con `execute_code` antes de entregar retroalimentación al estudiante.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/ACTIVE_RECALL.md` (predecir qué imprime un caso de *aliasing* o argumento por defecto antes de correrlo).
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para modelo de referencias a objetos en memoria.
- `METHODOLOGIES/SCAFFOLDING.md` para separar lógica pura de entrada/salida (`input()`/`print()`).

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Argumento por defecto mutable (`def f(x, lista=[]):`) | La lista conserva elementos de llamadas anteriores | Mostrar con `execute_code` dos llamadas seguidas y corregir a `None` |
| `E2` | Modificar una lista mientras se itera sobre ella (`for x in a: a.remove(x)`) | Salta elementos adyacentes al desplazarse índices | Iterar sobre copia, construir lista nueva o usar comprensión |
| `E4` | Copiar matriz 2D con `m = [[0]*3]*3` | Modificar `m[0][0]` cambia toda la columna 0 | Explicar multiplicación de referencias y usar `[[0]*3 for _ in range(3)]` |

## 10. Ejercicios Progresivos
- **Nivel 1:** Procesamiento de cadenas/listas y conteo de frecuencias con `dict`.
- **Nivel 2:** Lectura y agregación segura de archivos CSV/JSON manejando datos faltantes y excepciones específicas.
- **Nivel 3:** Modelado con clases/*dataclasses* + batería de pruebas unitarias (`pytest`/`assert`) cubriendo casos límite.
- **Nivel 4:** Procesador de flujos grandes con generadores (`yield`) y análisis de rendimiento `list` vs `set`/`dict`.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando pruebas ejecutadas, manejo específico de excepciones y elección correcta de estructuras.
- **Prueba anti-memorización:** Pedir predecir la salida de `a = [[0]*2]*2; a[0][1] = 5` sin ejecutarlo primero.

## 12. Aplicaciones Profesionales
- Automatización de ingeniería, cálculo numérico, APIs web, pipelines ETL, ciencia de datos e inteligencia artificial.

## 13. Bibliografía Verificable
- Downey, A. B. (2024). *Think Python: How to Think Like a Computer Scientist* (3rd ed.). O'Reilly Media (ISBN 978-1098155438).
- Ramalho, L. (2022). *Fluent Python* (2nd ed.). O'Reilly Media (ISBN 978-1492056355).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/python/` (o `KNOWLEDGE/programming/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para análisis tabular, limpieza y visualización exploratoria → `skill_view("data-science")`.
- Para modelos de ML/búsqueda/IA → `skill_view("artificial-intelligence")`.
- Para cálculo simbólico o álgebra lineal aplicada → combinar con `calculus` o `linear-algebra`.
