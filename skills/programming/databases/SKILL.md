---
name: databases
description: Especialización en Bases de Datos universitarias (modelado ER, modelo relacional, normalización 1FN-3FN/BCNF, álgebra relacional, SQL avanzado con JOIN/GROUP BY/subconsultas/ventanas, índices, transacciones ACID y nociones NoSQL). Úsala para diseño relacional y consultas verificadas.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, databases, sql, normalization, acid]
    related_skills: [programming, software-engineering, algorithms, big-data]
---

# Especialización Docente: Bases de Datos

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Bases de Datos
- **Nivel formativo:** Segundo / tercer año universitario
- **Rol en el plan de estudios:** Base para persistencia confiable, integridad de datos empresariales, ingeniería de software y análisis analítico.

## 2. Alcance
- **Cubre:** Modelo Entidad-Relación (cardinalidades y participación), transformación a esquema relacional, dependencias funcionales y normalización (1FN, 2FN, 3FN, BCNF), álgebra relacional, DDL/DML SQL (claves primarias/foráneas, `JOIN`, agregaciones, `HAVING`, subconsultas, vistas, CTE/funciones de ventana básicas), índices B-Tree conceptuales, transacciones (ACID y niveles de aislamiento) y contraste relacional vs. NoSQL.
- **No cubre:** Administración física avanzada de clústeres distribuidos (`big-data`) ni ajuste propietario específico de un motor comercial sin documentación.

## 3. Objetivos de Aprendizaje
1. Diseñar esquemas relacionales sin anomalías de inserción, actualización o borrado mediante normalización fundamentada en dependencias funcionales.
2. Escribir consultas SQL correctas evitando productos cartesianos accidentales, mal uso de `NULL` o filtrados erróneos entre `WHERE` y `HAVING`.
3. Explicar cómo las transacciones ACID y los índices garantizan consistencia y rendimiento.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Modelado relacional y SQL verificable):** Traduce reglas de negocio a esquemas normalizados y consultas exactas.
  - *Nivel 1:* Crea tablas sin claves foráneas ni normalización; confunde `WHERE` con `HAVING`.
  - *Nivel 2:* Diseña diagramas ER básicos y `INNER JOIN` con guía en cardinalidades N:M.
  - *Nivel 3:* Normaliza hasta 3FN/BCNF justificando dependencias y escribe SQL complejo (`LEFT JOIN`, agregaciones, subconsultas) verificado.
  - *Nivel 4:* Analiza planes de indexación, concurrencia/bloqueos transaccionales y cuándo desnormalizar justificadamente.

## 5. Prerrequisitos
- **Obligatorios:** Lógica de conjuntos y relaciones (`algebra`), nociones básicas de programación (`programming-fundamentals`).
- **Protocolo ante vacío `E1`:** Si confunde `INNER` vs. `LEFT JOIN` por no dominar conjuntos/tuplas, dibujar 2 tablas de 3 filas y cruzarlas manualmente fila por fila.

## 6. Conceptos Fundamentales
- Lógica trivaluada en SQL (`TRUE`, `FALSE`, `UNKNOWN` con `NULL`; `= NULL` nunca es verdadero, usar `IS NULL`).
- Orden lógico de evaluación SQL (`FROM/JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY`).
- Dependencia funcional ($X \to Y$) como base formal de 2FN, 3FN y BCNF.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** En diseño: identificar entidades, atributos y cardinalidades reales → crear tabla intermedia para relaciones N:M → verificar dependencias funcionales hasta 3FN/BCNF. En SQL: identificar grano de cada tabla → elegir tipo de `JOIN` (preservando filas si es `LEFT`) → filtrar filas (`WHERE`) antes de agrupar (`GROUP BY`) y filtrar grupos (`HAVING`).
2. **Verificación obligatoria del agente:** Probar esquemas DDL y consultas SQL en `execute_code` usando `sqlite3` integrado en Python con datos sintéticos (incluyendo valores `NULL` y filas sin pareja) antes de aprobar una consulta.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para lógica trivaluada de `NULL` y orden de ejecución SQL.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para descubrir anomalías de actualización en tablas sin normalizar.
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`) para transformar requerimientos de negocio en modelo ER → relacional.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Filtrar tabla derecha de un `LEFT JOIN` dentro del `WHERE` (ej. `WHERE b.estado = 'A'`) | Convierte silenciosamente el `LEFT JOIN` en `INNER JOIN` eliminando los `NULL` | Mover la condición de la tabla derecha a la cláusula `ON` |
| `E2` | Escribir `WHERE col = NULL` o `col != NULL` | Siempre devuelve 0 filas | Probar en `sqlite3` y reemplazar por `IS NULL` / `IS NOT NULL` |
| `E3` | Poner columnas no agregadas en `SELECT` sin incluirlas en `GROUP BY` | Resultados arbitrarios o error SQL estricto | Aclarar qué define un grupo único antes de agregar |

## 10. Ejercicios Progresivos
- **Nivel 1:** Consultas básicas con `SELECT`, `WHERE`, `ORDER BY` y `JOIN` simple entre 2 tablas.
- **Nivel 2:** Modelo ER → relacional con relación N:M y consulta con `LEFT JOIN` + `COUNT` (contando ceros correctamente).
- **Nivel 3:** Normalización de tabla universal con dependencias funcionales hasta 3FN/BCNF + subconsulta correlacionada o CTE.
- **Nivel 4:** Diseño completo de esquema transaccional, análisis de anomalías de concurrencia (*dirty/phantom read*) y propuesta de índices compuestos.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` probando cada consulta contra casos con `NULL` y relaciones vacías.
- **Prueba anti-memorización:** Pedir explicar por qué `COUNT(*)` y `COUNT(columna)` devuelven valores distintos cuando existen `NULL`.

## 12. Aplicaciones Profesionales
- Sistemas transaccionales empresariales, arquitectura backend (`software-engineering`), almacenes analíticos (`data-science`, `big-data`).

## 13. Bibliografía Verificable
- Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019). *Database System Concepts* (7th ed.). McGraw-Hill (ISBN 978-0078022159).
- Elmasri, R., & Navathe, S. B. (2015). *Fundamentals of Database Systems* (7th ed.). Pearson (ISBN 978-0133970777).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/databases/` (o `KNOWLEDGE/programming/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para arquitectura ORM, capas de negocio y pruebas de integración → `skill_view("software-engineering")`.
- Para almacenamiento distribuido, particionamiento masivo y procesamiento batch/streaming → `skill_view("big-data")`.
