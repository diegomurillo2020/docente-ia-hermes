# Normalización Relacional (1FN–BCNF), Lógica de `NULL` y Uniones `JOIN` en SQL

## 1. Nombre y Definición
- **Tema:** Diseño relacional mediante dependencias funcionales (1FN, 2FN, 3FN, BCNF) y semántica exacta de `JOIN` y `NULL` en SQL.
- **Definiciones formales:**
  - **Dependencia funcional ($X \to Y$):** En una relación $R$, dos tuplas con el mismo valor en $X$ deben tener necesariamente el mismo valor en $Y$.
  - **Forma Normal de Boyce–Codd (BCNF):** $R$ está en BCNF si para toda dependencia funcional no trivial $X \to Y$, $X$ es una **superclave** de $R$.
  - **Tercera Forma Normal (3FN):** Permite $X \to A$ aun si $X$ no es superclave cuando $A$ es atributo primo (parte de alguna clave candidata).

## 2. Objetivos de Aprendizaje
1. Eliminar anomalías de inserción, actualización y borrado descomponiendo tablas sin pérdida de información (*lossless join*).
2. Comprender la lógica trivaluada de SQL (`TRUE`, `FALSE`, `UNKNOWN`) para evitar fallos con valores `NULL`.
3. Escribir consultas `LEFT JOIN` + `GROUP BY` sin convertir accidentalmente un `LEFT JOIN` en `INNER JOIN` dentro del `WHERE`.

## 3. Prerrequisitos
- Conjuntos, claves primarias/foráneas y modelo ER (`skills/programming/databases/SKILL.md`).

## 4. Desarrollo Conceptual
Normalizar no consiste en "partir tablas al azar para hacerlas pequeñas", sino en garantizar que **cada hecho se almacene en un único lugar** (la clave determina toda la fila y nada más que la clave). Sin normalización, cambiar el nombre de una carrera o departamento obliga a actualizar cientos de filas (anomalía de modificación) y borrar al último alumno borra la existencia misma de la carrera (anomalía de borrado).

En SQL, el orden lógico de evaluación explica la mayoría de errores de consulta:
`FROM / JOIN` $\to$ `WHERE` $\to$ `GROUP BY` $\to$ `HAVING` $\to$ `SELECT` $\to$ `ORDER BY`.
Por eso un filtro en `WHERE` se aplica *después* de construir el `LEFT JOIN` pero *antes* de agrupar: si filtras una columna de la tabla derecha en `WHERE`, las filas sin coincidencia (que tienen `NULL` a la derecha) quedan descartadas!

## 5. Fundamento Matemático o Científico
- **Formas normales incrementales:**
  - **1FN:** Dominios atómicos (sin listas ni grupos repetitivos en una celda).
  - **2FN (sobre 1FN):** Ningún atributo no primo depende **parcialmente** de una clave compuesta.
  - **3FN (sobre 2FN):** Ningún atributo no primo depende **transitivamente** de una clave candidata.
- **Reglas del valor `NULL`:**
  - `NULL = NULL` evalúa a `UNKNOWN` (falso en `WHERE`). Usar `IS NULL` / `IS NOT NULL`.
  - `COUNT(*)` cuenta filas totales; `COUNT(col)` ignora filas donde `col` es `NULL`.

## 6. Ejemplos Resueltos
### Ejemplo 1 — Normalización de tabla universal con anomalías
Sea `Inscripcion(est_id, curso_id, est_nombre, curso_titulo, nota)` con clave candidata `(est_id, curso_id)` y dependencias:
- `est_id -> est_nombre` (dependencia parcial!)
- `curso_id -> curso_titulo` (dependencia parcial!)
- `(est_id, curso_id) -> nota`

**Solución paso a paso:**
1. Está en 1FN, pero viola **2FN** porque `est_nombre` y `curso_titulo` dependen solo de una parte de la clave compuesta.
2. Descomposición sin pérdida en 3FN/BCNF:
   - `Estudiante(est_id PK, est_nombre)`
   - `Curso(curso_id PK, curso_titulo)`
   - `Matricula(est_id FK, curso_id FK, nota, PK(est_id, curso_id))`
   Ahora cambiar `curso_titulo` se hace en 1 sola fila y un curso sin inscritos puede existir en `Curso`.

### Ejemplo 2 — `LEFT JOIN` con filtro correcto vs. trampa en `WHERE`
Queremos listar **todos** los estudiantes con su cantidad de inscripciones aprobadas ($\text{nota} \ge 51$), mostrando `0` para quienes no tienen ninguna aprobada.
- **Consulta incorrecta (trampa clásica):**
  ```sql
  SELECT e.est_id, e.est_nombre, COUNT(m.curso_id) AS aprobadas
  FROM Estudiante e
  LEFT JOIN Matricula m ON e.est_id = m.est_id
  WHERE m.nota >= 51
  GROUP BY e.est_id, e.est_nombre;
  ```
  *Fallo:* para estudiantes sin matrícula (`m.nota IS NULL`), `NULL >= 51` es `UNKNOWN` y `WHERE` los elimina!
- **Consulta correcta (condición en `ON` + `COUNT(m.curso_id)`):**
  ```sql
  SELECT e.est_id, e.est_nombre, COUNT(m.curso_id) AS aprobadas
  FROM Estudiante e
  LEFT JOIN Matricula m
    ON e.est_id = m.est_id AND m.nota >= 51
  GROUP BY e.est_id, e.est_nombre;
  ```
  Aquí el filtro `m.nota >= 51` ocurre al emparejar en `ON`, conservando todas las filas de `Estudiante` con `m.curso_id = NULL`, y `COUNT(m.curso_id)` devuelve `0` (mientras que `COUNT(*)` devolvería erróneamente `1`!).

## 7. Aplicaciones Reales
- **Sistemas académicos y ERP:** Garantía de integridad referencial y prevención de inconsistencias en inventarios, matrículas y facturación.
- **Analítica de datos:** Unión limpia de tablas de dimensiones y hechos sin duplicación ni pérdida de ceros.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Dada `Empleado(id, nombre, depto_id, depto_nombre)` con `id` como PK, identifica qué forma normal viola y corrígela. *(Clave: viola 3FN por dependencia transitiva `id -> depto_id -> depto_nombre`).*
- **Nivel 2 (Intermedio):** Escribe SQL para hallar cursos que **no** tienen ningún estudiante inscrito usando `LEFT JOIN ... WHERE ... IS NULL`. *(Clave: `WHERE m.curso_id IS NULL`).*
- **Nivel 3 (Autónomo):** Modela en SQLite y prueba una relación N:M `Libro`–`Autor` obteniendo autores con más de 2 libros publicados usando `GROUP BY` y `HAVING`. *(Clave: usar `HAVING COUNT(...) > 2`, no en `WHERE`).*
- **Nivel 4 (Reto / Transferencia):** Muestra un esquema que esté en **3FN pero NO en BCNF** (ej. `Asesoria(est, materia, docente)` donde cada docente dicta una sola materia `docente -> materia` y `(est, materia) -> docente`) y analiza la anomalía residual. *(Criterio: `docente` determina `materia` sin ser superclave).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E2` — `COUNT(*)` en `LEFT JOIN`):** Contar `1` fila para registros sin coincidencia al usar `COUNT(*)` en lugar de `COUNT(tabla_derecha.pk)`.
- **Error 2 (`E2` — Filtrar tabla izquierda en `ON`):** Poner `AND e.activo = 1` dentro de `ON` de un `LEFT JOIN` mantiene también a los inactivos de `e` con columnas derechas en `NULL`; los filtros de la tabla izquierda van en `WHERE`.

## 10. Bibliografía Verificable
- Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019). *Database System Concepts* (7th ed.). McGraw-Hill (ISBN 978-0078022159).
- Elmasri, R., & Navathe, S. B. (2015). *Fundamentals of Database Systems* (7th ed.). Pearson (ISBN 978-0133970777).
