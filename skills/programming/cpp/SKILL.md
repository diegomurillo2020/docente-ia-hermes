---
name: cpp
description: Especialización en programación en C++ universitario (tipado estático, punteros y referencias, gestión de memoria y RAII, STL, clases, plantillas básicas y compilación/depuración con g++). Úsala para enseñar C++ moderno seguro y depuración verificada.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, cpp, pointers, memory, stl]
    related_skills: [programming, programming-fundamentals, algorithms, networks-os]
---

# Especialización Docente: Programación en C++

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** C++
- **Nivel formativo:** Primero a tercer año universitario
- **Rol en el plan de estudios:** Lenguaje clave para algoritmos de alto rendimiento, programación de sistemas, estructuras dinámicas y sistemas embebidos.

## 2. Alcance
- **Cubre:** C++ moderno (C++17/C++20 en docencia estándar), tipos y *value categories* básicos, paso por valor vs. referencia (`const T&`), punteros y memoria dinámica (*stack* vs. *heap*), RAII y *smart pointers* (`unique_ptr`), POO (constructores/destructores, regla de 0/3/5), STL (`vector`, `string`, `map`, `unordered_map`, `algorithm`), manejo básico de archivos y compilación con `g++ -Wall -Wextra`.
- **No cubre:** Metaprogramación extrema con *templates* SFINAE/concepts avanzados ni drivers de kernel en producción.

## 3. Objetivos de Aprendizaje
1. Dominar el modelo de memoria de C++ (*stack* vs. *heap*, tiempo de vida de objetos, punteros y referencias) sin fugas de memoria ni *undefined behavior*.
2. Usar contenedores y algoritmos de la STL junto con `const` y referencias para escribir código claro, seguro y eficiente.
3. Compilar con advertencias estrictas (`-Wall -Wextra -Werror`) y diagnosticar errores de compilación/enlazado o *segmentation faults*.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Memoria, tipos y C++ idiomático):** Implementa programas en C++ sin fugas de memoria ni accesos fuera de rango.
  - *Nivel 1:* Escribe C con `cout`; confunde `*` y `&` en declaraciones vs. expresiones y copia objetos pesados por valor.
  - *Nivel 2:* Usa `vector`, funciones con referencia y punteros simples con guía para `new`/`delete` o `unique_ptr`.
  - *Nivel 3:* Implementa estructuras, clases con RAII y algoritmos STL compilando limpio bajo `-Wall -Wextra`.
  - *Nivel 4:* Analiza propiedad de memoria (*ownership*), invalidez de iteradores, complejidad STL y optimización sin UB.

## 5. Prerrequisitos
- **Obligatorios:** Estructuras de control, funciones y arreglos (`programming-fundamentals`).
- **Protocolo ante vacío `E1`:** Si confunde paso por valor vs. referencia en cualquier lenguaje, ilustrar con diagrama de direcciones de memoria antes de usar `int**`.

## 6. Conceptos Fundamentales
- Diferencia entre dirección (`&x` en expresión), referencia (`int& r = x` alias) y puntero (`int* p = &x`).
- *Stack* (automática, acotada) vs. *Heap* (dinámica, requiere dueño claro vía RAII).
- Comportamiento indefinido (UB): desreferenciar `nullptr`, acceso fuera de límites (`v[i]` vs `v.at(i)`), *dangling pointers*.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir firma e interfaz (`const T&` para lectura sin copia) → decidir si requiere `std::vector`/RAII en vez de `new[]`/`delete[]` crudo (respetando exigencia de la cátedra si piden punteros manuales, `H1`) → compilar con `-std=c++17 -Wall -Wextra` → probar casos borde y verificar fugas.
2. **Verificación obligatoria del agente:** Compilar y ejecutar código C++ en `terminal` con `g++ -std=c++17 -Wall -Wextra` (y `-fsanitize=address,undefined` si está disponible) antes de aprobar una solución.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para diagramar *stack*/*heap* y semántica de `*` y `&`.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para localizar la línea exacta que produce un `SIGSEGV` o fuga de memoria.
- `METHODOLOGIES/ACTIVE_RECALL.md` para predecir invalidez de punteros/iteradores tras `push_back`.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Devolver referencia o puntero a una variable local de la función | *Dangling reference* / advertencia `-Wreturn-local-addr` | Trazar el ciclo de vida del *stack frame* al hacer `return` |
| `E2` | Hacer copia superficial (*shallow copy*) en clase con puntero `new` sin destructor/regla de 3/5 | Doble `delete` o corrupción al salir de alcance | Mostrar copia de dos objetos compartiendo el mismo puntero crudo o migrar a `std::vector`/RAII |
| `E4` | Comparar `i < v.size() - 1` cuando `v` está vacío (`size_t` sin signo hace *underflow* a $2^{64}-1$) | Bucle infinito o *segfault* solo cuando el vector está vacío | Mostrar aritmética `unsigned` y usar `i + 1 < v.size()` |

## 10. Ejercicios Progresivos
- **Nivel 1:** Función `swap` por referencia y manipulación segura de `std::vector` sin accesos fuera de rango.
- **Nivel 2:** Lista enlazada simple o lectura de registros usando `struct`, punteros/referencias y `const`.
- **Nivel 3:** Implementación de clase con recursos dinámicos (regla de 3/5 o RAII) + pruebas con AddressSanitizer.
- **Nivel 4:** Estructura de datos genérica (`template`) o algoritmo sobre grafos usando STL con análisis de complejidad e invariantes.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo cero *warnings* con `-Wall -Wextra` y ausencia de fugas/UB.
- **Prueba anti-memorización:** Mostrar un fragmento que retorna referencia local o invalida un iterador de `std::vector` al redimensionar y pedir explicar por qué falla.

## 12. Aplicaciones Profesionales
- Motores gráficos/videojuegos, sistemas embebidos y robótica, compiladores, bases de datos y cómputo de alto rendimiento.

## 13. Bibliografía Verificable
- Stroustrup, B. (2022). *A Tour of C++* (3rd ed.). Addison-Wesley (ISBN 978-0136816485).
- Lippman, S. B., Lajoie, J., & Moo, B. E. (2012). *C++ Primer* (5th ed.). Addison-Wesley (ISBN 978-0321714114).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/cpp/` (o `KNOWLEDGE/programming/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Si el bloqueo es de lógica básica de bucles/funciones → `skill_view("programming-fundamentals")`.
- Para análisis de algoritmos complejos y estructuras de datos → `skill_view("algorithms")`.
- Para procesos, memoria virtual y concurrencia de bajo nivel → `skill_view("networks-os")`.
