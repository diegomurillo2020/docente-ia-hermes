---
name: informatics-engineering
description: Especialización en Ingeniería Informática universitaria (arquitectura de computadores, sistemas digitales/computación, integración software-hardware-redes, seguridad básica defensiva, sistemas distribuidos y arquitectura de aplicaciones). Úsala para problemas integradores de informática.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, informatics-engineering, computer-architecture, distributed-systems, security]
    related_skills: [engineering, programming, software-engineering, networks-os, databases, electronics]
---

# Especialización Docente: Ingeniería Informática

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Subdisciplina:** Ingeniería Informática
- **Nivel formativo:** Segundo a quinto año universitario
- **Rol en el plan de estudios:** Conecta fundamentos de hardware/arquitectura computacional con software, redes, seguridad y despliegue confiable de sistemas informáticos.

## 2. Alcance
- **Cubre:** Arquitectura de computadores (von Neumann, jerarquía de memoria/caché, pipelining conceptual, representación de datos e IEEE-754), integración software-redes-almacenamiento, modelos cliente-servidor y APIs REST/RPC, escalabilidad horizontal/vertical, observabilidad básica y principios defensivos de seguridad (mínimo privilegio, hash/cifrado conceptual, validación de entradas).
- **No cubre:** Explotación ofensiva o pruebas de intrusión no autorizadas (`H4` en `CORE/HUMAN_SUPERVISION.md`).

## 3. Objetivos de Aprendizaje
1. Relacionar decisiones de arquitectura de hardware (caché, E/S, paralelismo) con el rendimiento real de programas y sistemas.
2. Diseñar arquitecturas de aplicaciones distribuidas considerando latencia de red, fallos parciales, caché e idempotencia.
3. Aplicar controles de seguridad defensiva por diseño (validación, autenticación segura y separación de privilegios).

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Integración hardware-software-red y confiabilidad):** Diseña sistemas informáticos eficientes, seguros y escalables.
  - *Nivel 1:* Trata la computadora y la red como infinitamente rápidas y fiables (asume latencia cero y aritmética exacta en `float`).
  - *Nivel 2:* Calcula localidades de caché o diseña APIs cliente-servidor simples con guía en manejo de fallos.
  - *Nivel 3:* Integra capa de aplicación, persistencia, caché y controles defensivos justificando cuellos de botella.
  - *Nivel 4:* Analiza *trade-offs* de consistencia, latencia, concurrencia multi-hilo/distribuida y endurecimiento de seguridad.

## 5. Prerrequisitos
- **Obligatorios:** Algoritmos (`algorithms`), bases de datos (`databases`), ingeniería de software (`software-engineering`), redes y SO (`networks-os`).
- **Protocolo ante vacío `E1`:** Si no comprende aritmética binaria, complemento a 2 o dirección de memoria, repasar brevemente representación binaria antes de abordar caché o IEEE-754.

## 6. Conceptos Fundamentales
- **Jerarquía de memoria y localidad:** Temporal y espacial; diferencia de órdenes de magnitud entre registro, L1/L2, RAM, SSD y red.
- Representación binaria, desbordamiento (*overflow*) y limitaciones de punto flotante IEEE-754 (`0.1 + 0.2 != 0.3`).
- Principios de seguridad defensiva: nunca almacenar contraseñas en claro (hashing lento con *salt*), consultas parametrizadas contra inyección SQL y mínimo privilegio.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Identificar capa del problema (hardware/representación, aplicación/API, persistencia o seguridad) → cuantificar volumen/latencia o superficie de riesgo → modelar flujo de datos y fallos posibles → verificar con cálculo o prototipo.
2. **Verificación obligatoria del agente:** Comprobar conversiones binarias/IEEE-754 (`struct`), cálculos de tasa de aciertos de caché (*AMAT*) y consultas parametrizadas seguras en `execute_code` con Python antes de responder.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para jerarquía de memoria y formato IEEE-754.
- `METHODOLOGIES/ACTIVE_RECALL.md` para predecir el impacto en localidad al recorrer una matriz por filas vs. columnas.
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para arquitecturas integradoras seguras.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Usar `float`/`double` para montos monetarios exactos o comparar igualdad directa `a == b` | Acumula errores de redondeo binario | Mostrar `0.1 + 0.2` en `execute_code` y usar enteros en centavos o `Decimal` |
| `E2` | Confundir **cifrado** (reversible con clave) con **hashing** (unidireccional) | Propone "descifrar" hashes SHA/bcrypt o cifrar contraseñas con AES | Explicar verificación de hash por comparación de digest con *salt* |
| `E3` | Construir consultas SQL concatenando strings del usuario | Vulnerabilidad directa a SQL Injection | Exigir parámetros vinculados (*prepared statements*) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Conversión complemento a 2, detección de *overflow* y cálculo de tiempo medio de acceso a memoria (AMAT).
- **Nivel 2:** Mapeo de direcciones en caché directa/asociativa o corrección de vulnerabilidades defensivas básicas en fragmento de API.
- **Nivel 3:** Diseño completo de servicio web con caché, base de datos, idempotencia ante reintentos y métricas de latencia.
- **Nivel 4:** Análisis de rendimiento extremo a extremo explicando impacto conjunto de localidad de caché, E/S de disco y serialización en red.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando exactitud binaria, seguridad defensiva y ausencia de suposiciones ingenuas de red fiable.
- **Prueba anti-memorización:** Pedir explicar por qué recorrer una matriz 2D grande por columnas en C/Python-NumPy orden C es mucho más lento que por filas.

## 12. Aplicaciones Profesionales
- Arquitectura backend y cloud, ingeniería de plataformas, seguridad de aplicaciones (AppSec defensivo) y sistemas de tiempo real.

## 13. Bibliografía Verificable
- Patterson, D. A., & Hennessy, J. L. (2020). *Computer Organization and Design: The Hardware/Software Interface* (6th ed.). Morgan Kaufmann (ISBN 978-0128201091).
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly Media (ISBN 978-1449373320).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/engineering/informatics-engineering/` (o `KNOWLEDGE/engineering/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para detalles de diseño lógico digital y microcontroladores → `skill_view("electronics")`.
- Para Big Data y pipelines distribuidos → `skill_view("big-data")`.
- Para concurrencia de SO y protocolos TCP/IP → `skill_view("networks-os")`.
