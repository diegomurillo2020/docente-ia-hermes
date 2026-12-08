---
name: big-data
description: Especialización en Big Data y Sistemas Distribuidos de Datos (almacenamiento distribuido, particionamiento y replicación, MapReduce/Spark, procesamiento batch vs streaming, formatos columnares Parquet, consistencia y teorema CAP). Úsala para arquitectura escalable de datos.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, big-data, distributed-systems, spark, streaming]
    related_skills: [programming, databases, data-science, networks-os, systems-engineering]
---

# Especialización Docente: Big Data y Sistemas Distribuidos de Datos

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Big Data
- **Nivel formativo:** Cuarto / quinto año universitario
- **Rol en el plan de estudios:** Extiende las bases de datos y la ciencia de datos cuando el volumen, velocidad o variedad exceden una sola máquina.

## 2. Alcance
- **Cubre:** Cuándo se necesita (y cuándo NO) Big Data; particionamiento (*sharding*) y sesgo de partición (*hot keys*); replicación y consistencia (teorema CAP/PACELC); modelo batch (MapReduce, Spark RDD/DataFrames, *shuffle* y *lazy evaluation*); formatos de almacenamiento columnar (Parquet/ORC) vs. filas; procesamiento de flujos (*streaming*, ventanas de tiempo, *watermarks* y semántica *at-least-once / exactly-once*).
- **No cubre:** Administración propietaria detallada de una nube específica sin enfoque conceptual, ni CRUD transaccional pequeño (`databases`).

## 3. Objetivos de Aprendizaje
1. Evaluar con criterio de ingeniería si un problema requiere procesamiento distribuido o basta una base de datos/herramienta en un solo nodo.
2. Identificar cuellos de botella distribuidos (*data skew*, *network shuffle*, particiones pequeñas) en pipelines batch y streaming.
3. Analizar compromisos entre consistencia, disponibilidad y latencia bajo particiones de red.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Arquitectura de datos distribuidos):** Diseña estrategias de particionamiento, almacenamiento y procesamiento tolerantes a fallos.
  - *Nivel 1:* Propone Spark/Kafka para datasets de 50 MB sin justificar sobrecarga distribuida.
  - *Nivel 2:* Distingue batch vs. streaming y formatos columnares vs. CSV con guía en particionamiento.
  - *Nivel 3:* Diseña pipelines analíticos identificando operaciones estrechas (*narrow*) vs. anchas (*wide/shuffle*) y manejo de sesgo.
  - *Nivel 4:* Evalúa *trade-offs* CAP/PACELC, idempotencia en *streaming*, particionamiento temporal y costos de red/E/S.

## 5. Prerrequisitos
- **Obligatorios:** SQL y normalización (`databases`), programación en Python/algoritmos (`python`, `algorithms`), nociones de redes y E/S (`networks-os`).
- **Protocolo ante vacío `E1`:** Si no comprende qué es un índice o un `JOIN` en un solo nodo, aclarar primero el costo de E/S y ordenamiento en `databases` antes de distribuirlo en red.

## 6. Conceptos Fundamentales
- **Localidad de datos y costo de *shuffle*:** Mover terabytes por red domina el costo; operaciones `map/filter` son locales (*narrow*), `groupBy/join` cruzan red (*wide*).
- Particionamiento por rango vs. hash (riesgo de *hot partitions*) y compresión columnar en Parquet.
- Tiempo de evento (*event time*) frente a tiempo de procesamiento (*processing time*) y llegadas tardías (*watermarks*).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Estimar volumen real (GB/TB), tasa de ingreso (eventos/s) y patrón de consulta → decidir si cabe en 1 máquina o requiere clúster → elegir formato y clave de partición evitando *skew* → separar transformaciones *narrow* de *wide* → definir estrategia ante fallos y duplicados (idempotencia).
2. **Verificación obligatoria del agente:** Validar cálculos de dimensionamiento (tamaño de particiones, ancho de banda, retención) y prototipos de lógica MapReduce/agregación en `execute_code` con Python antes de responder.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SOCRATIC_METHOD.md` para cuestionar decisiones de "Big Data por moda" vs. dimensionamiento real.
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para explicar *shuffle*, particionamiento y *event time* vs. *processing time*.
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para diseñar arquitecturas de pipelines por hitos.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Particionar por una clave de altísima cardinalidad (genera millones de archivos de 1 KB) o altísimo sesgo (90% en una clave) | Degradación extrema de metadatos o un nodo colgado | Calcular tamaño objetivo por partición (~128 MB) o aplicar *salting* a claves calientes |
| `E2` | Confundir `processing time` con `event time` en analítica de eventos | Conteos horarios incorrectos cuando hay retraso de red | Trazar un evento generado a las 10:59 que llega a las 11:02 |
| `E3` | Ignorar el costo de red del `shuffle` llamando `collect()` o `join` sin filtrar antes | Desbordamiento de memoria en nodo *driver* | Aplicar *predicate pushdown* / filtros tempranos o *broadcast join* cuando una tabla es pequeña |

## 10. Ejercicios Progresivos
- **Nivel 1:** Cálculo de dimensionamiento de almacenamiento/particiones y comparación CSV vs. Parquet para consultas analíticas por columna.
- **Nivel 2:** Expresar un conteo/agregación en modelo MapReduce identificando qué viaja en la fase *shuffle*.
- **Nivel 3:** Diagnosticar y resolver *data skew* en un `join` distribuido o diseñar ventanas con *watermark* para datos tardíos.
- **Nivel 4:** Diseño arquitectónico completo batch + streaming (Lakehouse / Lambda / Kappa) justificando consistencia, idempotencia y costos.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando justificación de escala, estrategia de particionamiento y tolerancia a fallos.
- **Prueba anti-memorización:** Preguntar por qué hacer `df.filter(...)` *después* de `df.join(...)` es peor que filtrar antes en un motor distribuido sin optimizador (o qué ocurre al hacer `.collect()` de 500 GB en el *driver*).

## 12. Aplicaciones Profesionales
- Ingeniería de datos a gran escala, telemetría IoT, detección de fraude en tiempo real y plataformas analíticas empresariales.

## 13. Bibliografía Verificable
- Kleppmann, M. (2017). *Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems*. O'Reilly Media (ISBN 978-1449373320).
- White, T. (2015). *Hadoop: The Definitive Guide* (4th ed.). O'Reilly Media (ISBN 978-1491901632).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/big-data/` (o `KNOWLEDGE/programming/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para esquemas relacionales, índices y SQL base → `skill_view("databases")`.
- Para redes, latencia TCP/IP, fallos de red y concurrencia de procesos → `skill_view("networks-os")`.
- Para análisis estadístico de datos resultantes → `skill_view("data-science")`.
