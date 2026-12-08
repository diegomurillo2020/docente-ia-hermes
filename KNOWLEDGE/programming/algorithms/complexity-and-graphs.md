# Análisis Asintótico, Recorridos de Grafos (BFS/DFS) y Camino Mínimo (Dijkstra)

## 1. Nombre y Definición
- **Tema:** Complejidad asintótica ($O, \Omega, \Theta$), búsqueda en amplitud (BFS), búsqueda en profundidad (DFS) y algoritmo de Dijkstra.
- **Definiciones formales:**
  - **Cota superior asintótica ($O$):** $f(n) \in O(g(n))$ si existen constantes $c > 0$ y $n_0$ tales que $0 \le f(n) \le c\,g(n)$ para todo $n \ge n_0$.
  - **BFS (*Breadth-First Search*):** Recorrido por capas mediante cola FIFO que halla caminos mínimos en grafos **no ponderados** en $O(V + E)$.
  - **Dijkstra:** Algoritmo voraz con cola de prioridad que halla caminos mínimos desde un origen $s$ en grafos con pesos **no negativos** ($w(u,v) \ge 0$) en $O((V + E)\log V)$.

## 2. Objetivos de Aprendizaje
1. Calcular complejidad temporal y espacial evitando asumir que un único bucle equivale siempre a $O(n)$.
2. Garantizar terminación sin revisitas ni duplicados en BFS/DFS mediante marcado correcto de visitados.
3. Demostrar con contraejemplo por qué Dijkstra falla ante aristas de peso negativo.

## 3. Prerrequisitos
- Recursión, colas, pilas y diccionarios/listas de adyacencia (`skills/programming/programming-fundamentals/SKILL.md`, `python/SKILL.md` o `cpp/SKILL.md`).
- Habilidad docente asociada: `skills/programming/algorithms/SKILL.md`.

## 4. Desarrollo Conceptual
El análisis asintótico mide cómo **escala** el costo al crecer la entrada $n$, abstrayendo constantes de hardware. Un error común es contar únicamente las palabras clave `for` visibles, ignorando operaciones ocultas $O(n)$ dentro del cuerpo (como `x in lista` o `lista.pop(0)` en Python, o concatenación repetida de cadenas inmutables).

En grafos, la diferencia crítica entre BFS y Dijkstra reside en el peso de las aristas: BFS asume costo uniforme ($1$ por arista) y descubre primero los nodos más cercanos en saltos; Dijkstra generaliza ese frente de onda a costos no negativos $w \ge 0$, manteniendo el invariante de que el nodo extraído de menor distancia acumulada ya alcanzó su distancia mínima definitiva.

## 5. Fundamento Matemático o Científico
- **Jerarquía asintótica usual:** $O(1) \subset O(\log n) \subset O(n) \subset O(n\log n) \subset O(n^2) \subset O(2^n) \subset O(n!)$.
- **Invariante de marcado en BFS:** Todo vértice debe marcarse en `visitado` **en el instante en que se encola**, nunca al desencolarse, para impedir que el mismo vértice entre múltiples veces a la cola.
- **Relajación en Dijkstra:** Para arista $(u, v)$ de peso $w \ge 0$, si $d[u] + w < d[v]$, actualizar $d[v] = d[u] + w$ y reinsertar en el *min-heap*.

## 6. Ejemplos Resueltos
### Ejemplo 1 — Complejidad oculta vs. estructura correcta
Analiza dos versiones para contar si existen duplicados en un arreglo de tamaño $n$:
- **Versión A:**
  ```python
  def tiene_duplicados_A(arr):
      vistos = []
      for x in arr:
          if x in vistos:  # O(k) búsqueda lineal
              return True
          vistos.append(x)
      return False
  ```
  En el peor caso (sin duplicados), realiza $\sum_{k=0}^{n-1} k = \frac{n(n-1)}{2} \in \Theta(n^2)$ comparaciones pese a tener **un solo `for`**.
- **Versión B:** Reemplazando `vistos = set()`, `x in vistos` cuesta $O(1)$ promedio, reduciendo el algoritmo a **$O(n)$ tiempo esperado** y $O(n)$ espacio.

### Ejemplo 2 — Dijkstra verificado y contraejemplo con peso negativo
1. **Dijkstra correcto (grafo con pesos $\ge 0$):**
   ```python
   import heapq

   def dijkstra(grafo, origen):
       dist = {u: float("inf") for u in grafo}
       dist[origen] = 0
       pq = [(0, origen)]
       while pq:
           d, u = heapq.heappop(pq)
           if d > dist[u]:  # Entrada obsoleta en heap
               continue
           for v, w in grafo[u]:
               if d + w < dist[v]:
                   dist[v] = d + w
                   heapq.heappush(pq, (dist[v], v))
       return dist
   ```
2. **Contraejemplo con peso negativo:** Sean aristas $A \xrightarrow{2} B$, $A \xrightarrow{5} C$ y $C \xrightarrow{-10} B$.
   Desde $A$, la cola extrae primero $(2, B)$ y da $d[B]=2$ como definitivo. Luego extrae $(5, C)$ y descubre $5 + (-10) = -5 < 2$, pero en Dijkstra clásico (con cierre estricto de visitados) $B$ ya fue cerrado con costo subóptimo $2$ (si reabrimos nodos, pierde la cota $O((V+E)\log V)$ y puede degradar a exponencial). Para pesos negativos se usa **Bellman–Ford** en $O(VE)$.

## 7. Aplicaciones Reales
- **Redes y mapas:** Enrutamiento OSPF (Dijkstra), navegación GPS con pesos dinámicos y búsqueda de grado de separación en grafos sociales (BFS).
- **Compiladores e IA:** Detección de ciclos en dependencias de compilación (DFS / orden topológico) y base de búsqueda heurística A*.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Determina el orden exacto de complejidad de `for i in range(n): j = 1; while j < n: j *= 2`. *(Clave: $\Theta(n\log n)$).*
- **Nivel 2 (Intermedio):** Implementa BFS que devuelva la longitud mínima de saltos desde un nodo $s$ hasta todos los demás (o `-1` si es inalcanzable). *(Clave: usar `collections.deque` y marcar al encolar).*
- **Nivel 3 (Autónomo):** Modifica Dijkstra para reconstruir no solo la distancia mínima, sino también la lista del **camino óptimo** usando diccionario `padre`. *(Clave: seguir `padre` desde destino hasta origen e invertir).*
- **Nivel 4 (Reto / Transferencia):** Dada una matriz binaria $m \times n$ con celdas libres (`0`) y muros (`1`), halla el camino más corto de $(0,0)$ a $(m-1,n-1)$ pudiendo derribar a lo sumo $k$ muros. *(Criterio: modelar estado como `(fila, col, muros_restantes)` en BFS con complejidad $O(m \cdot n \cdot k)$).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2` — Marcar visitado al desencolar en BFS):** En un grafo denso o con ciclos, encola el mismo nodo exponencialmente antes de procesarlo.
- **Error 2 (`E2` — Olvidar `if d > dist[u]: continue` en Dijkstra con *lazy deletion*):** Reprocesa aristas de entradas viejas del heap empeorando rendimiento.

## 10. Bibliografía Verificable
- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press (ISBN 978-0262046305).
- Sedgewick, R., & Wayne, K. (2011). *Algorithms* (4th ed.). Addison-Wesley (ISBN 978-0321573513).
