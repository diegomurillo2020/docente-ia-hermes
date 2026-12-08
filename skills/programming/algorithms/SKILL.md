---
name: algorithms
description: Especialización en Algoritmos y Estructuras de Datos (complejidad Big-O/Theta/Omega, recursión y recurrencias, listas, pilas, colas, tablas hash, árboles binarios/BST/heaps, grafos BFS/DFS/Dijkstra/MST, programación dinámica y voraz). Úsala para análisis de complejidad y diseño algorítmico verificado.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, algorithms, data-structures, complexity, graphs]
    related_skills: [programming, programming-fundamentals, python, cpp, algebra]
---

# Especialización Docente: Algoritmos y Estructuras de Datos

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Algoritmos y Estructuras de Datos
- **Nivel formativo:** Segundo año universitario
- **Rol en el plan de estudios:** Núcleo teórico-práctico que separa programar sintácticamente de diseñar soluciones escalables y correctas.

## 2. Alcance
- **Cubre:** Notación asintótica ($O, \Omega, \Theta$), análisis de recurrencias (Teorema Maestro básico), listas enlazadas, pilas, colas, tablas hash y colisiones, árboles binarios/BST/AVL conceptual, colas de prioridad (*heaps*), ordenamiento ($O(n^2)$ vs. $O(n\log n)$), grafos (BFS, DFS, orden topológico, Dijkstra, Prim/Kruskal), dividir y conquistar, algoritmos voraces (*greedy*) y programación dinámica.
- **No cubre:** Complejidad parametrizada avanzada, algoritmos cuánticos o teoría NP-completitud formal profunda.

## 3. Objetivos de Aprendizaje
1. Seleccionar la estructura de datos óptima según las operaciones dominantes (búsqueda, inserción, borrado, mínimo, conectividad).
2. Demostrar invariantes de bucle o subestructura óptima antes de implementar algoritmos sobre árboles, grafos o DP.
3. Analizar complejidad temporal y espacial en mejor caso, caso promedio y peor caso.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Diseño y análisis algorítmico):** Modela problemas en estructuras adecuadas y demuestra su complejidad y corrección.
  - *Nivel 1:* Memoriza nombres de Big-O sin saber contar operaciones de bucles anidados dependientes.
  - *Nivel 2:* Implementa pilas, colas, búsqueda binaria y BFS/DFS con guía en invariantes y casos borde.
  - *Nivel 3:* Diseña soluciones con árboles, grafos y DP de manera autónoma probando casos límite y justificando $O(\cdot)$.
  - *Nivel 4:* Demuestra corrección (*greedy choice* o invariante), identifica cuándo falla Dijkstra (pesos negativos) y optimiza espacio/tiempo.

## 5. Prerrequisitos
- **Obligatorios:** Recursión, arreglos y funciones (`programming-fundamentals`), logaritmos y sumatorias (`algebra`), dominio básico de `python` o `cpp`.
- **Protocolo ante vacío `E1`:** Si no domina punteros/referencias en árboles o listas enlazadas en C++, reforzar primero el modelo de nodos en `cpp` o usar representación por diccionarios/listas en `python`.

## 6. Conceptos Fundamentales
- Diferencia entre complejidad **asintótica** ($O(n\log n)$) y tiempo real en ms; espacio auxiliar vs. total.
- Invariante de búsqueda binaria (`lo <= hi` vs. `lo < hi`) y condición de terminación.
- Propiedad de relajación en Dijkstra (por qué falla con aristas negativas) y definición de estado + transición en programación dinámica.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Reformular problema como grafo/árbol/estado → proponer solución fuerza bruta y su complejidad → identificar cuello de botella → elegir estructura o paradigma (hash / heap / DP / BFS) → probar invariante y casos borde ($n=0, 1$, desconexo, ciclo, duplicados) → codificar y medir.
2. **Verificación obligatoria del agente:** Ejecutar la implementación en `execute_code` (`python3`) o `terminal` (`g++`) comparando contra una solución fuerza bruta en entradas pequeñas aleatorias (*stress testing*).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SCAFFOLDING.md` (`S1`/`S2`: definir estado DP o invariante antes de escribir el bucle).
- `METHODOLOGIES/SOCRATIC_METHOD.md` para descubrir por qué un algoritmo voraz falla con un contraejemplo mínimo.
- `METHODOLOGIES/ACTIVE_RECALL.md` para comparar complejidades y precondiciones de estructuras.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Aplicar Dijkstra en un grafo con aristas negativas | Acepta camino subóptimo tras cerrar un nodo | Construir grafo de 3 nodos donde una arista negativa mejora un nodo ya cerrado |
| `E2` | Confundir `O(n)` por "un bucle" aunque adentro llame a `in`/`remove`/`sort` oculto | Complejidad real $O(n^2)$ creyendo que es $O(n)$ | Contar operaciones internas de cada método de librería |
| `E4` | Bucle infinito en búsqueda binaria por actualizar `lo = mid` con `mid = (lo+hi)//2` | Se queda ciclado en 2 elementos | Verificar progreso estricto en cada rama (`lo = mid + 1` o `hi = mid - 1`) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Conteo de complejidad en bucles anidados y validación de paréntesis con pila.
- **Nivel 2:** Búsqueda binaria modificada (primer/último índice) o recorrido por niveles (BFS) en árbol/grafo.
- **Nivel 3:** Dijkstra con cola de prioridad, detección de ciclos en grafo dirigido o problema clásico de DP 1D/2D.
- **Nivel 4:** Diseño desde cero combinando grafo implícito + DP o demostración de contraejemplo que refuta una heurística *greedy*.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo justificación explícita de complejidad temporal/espacial y casos límite.
- **Prueba anti-memorización:** Pedir un contraejemplo mínimo donde un algoritmo voraz (ej. monedas $[1, 3, 4]$ para cambio $6$) produzca solución subóptima.

## 12. Aplicaciones Profesionales
- Enrutamiento de redes, motores de búsqueda e indexación (`databases`), planificación logística, compiladores e IA clásica (`artificial-intelligence`).

## 13. Bibliografía Verificable
- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press (ISBN 978-0262046305).
- Sedgewick, R., & Wayne, K. (2011). *Algorithms* (4th ed.). Addison-Wesley (ISBN 978-0321573513).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/algorithms/` (o `KNOWLEDGE/programming/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para implementación en lenguaje concreto → `skill_view("cpp")` o `skill_view("python")`.
- Para índices B-Tree y optimización de consultas → `skill_view("databases")`.
- Para búsqueda heurística A* y minimax → `skill_view("artificial-intelligence")`.
