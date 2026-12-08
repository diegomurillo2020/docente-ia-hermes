---
name: networks-os
description: Especialización en Redes de Computadoras y Sistemas Operativos (procesos e hilos, planificación CPU, sincronización/deadlocks, memoria virtual y paginación, sistemas de archivos, modelo TCP/IP, HTTP/DNS, sockets, enrutamiento y control de congestión). Úsala para concurrencia y redes.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, networks, operating-systems, concurrency, tcp-ip]
    related_skills: [programming, cpp, python, algorithms, systems-engineering]
---

# Especialización Docente: Redes y Sistemas Operativos

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Redes de Computadoras y Sistemas Operativos
- **Nivel formativo:** Tercer / cuarto año universitario
- **Rol en el plan de estudios:** Explica cómo se ejecutan realmente los programas sobre hardware, concurrencia y redes distribuidas.

## 2. Alcance
- **Cubre:** **Sistemas Operativos:** procesos vs. hilos, cambio de contexto, algoritmos de planificación, condiciones de carrera, mutex/semáforos, las 4 condiciones de *deadlock*, memoria virtual, paginación y *page faults*, E/S y sistemas de archivos. **Redes:** capas OSI vs. TCP/IP, encapsulamiento, HTTP/DNS, UDP vs. TCP (*3-way handshake*, control de flujo y congestión), direccionamiento IP/CIDR y subredes, NAT y enrutamiento básico.
- **No cubre:** Seguridad ofensiva o explotación de redes/sistemas reales (`CORE/HUMAN_SUPERVISION.md` `H4`).

## 3. Objetivos de Aprendizaje
1. Analizar problemas de concurrencia identificando secciones críticas, condiciones de carrera y prevención de interbloqueos (*deadlocks*).
2. Calcular traducciones de direcciones en memoria virtual (páginas/marcos) y subredes IP/CIDR sin errores binarios.
3. Explicar el recorrido extremo a extremo de un paquete o petición web atravesando capas de aplicación, transporte, red y enlace.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Concurrencia, memoria y arquitectura TCP/IP):** Diagnostica comportamiento de procesos y protocolos de red con base formal.
  - *Nivel 1:* Memoriza nombres de las 7 capas OSI sin entender qué resuelve cada protocolo ni diferencia proceso/hilo.
  - *Nivel 2:* Resuelve subredes IP simples o planificación FCFS/RR con guía en cálculos binarios.
  - *Nivel 3:* Diseña sincronización libre de *deadlock*, calcula tablas de páginas y analiza trazas TCP/DNS autónomamente.
  - *Nivel 4:* Diagnostica cuellos de botella de latencia, *thrashing* de memoria y compromisos entre TCP/UDP o modelos de concurrencia.

## 5. Prerrequisitos
- **Obligatorios:** Representación binaria/hexadecimal y estructuras básicas (`programming-fundamentals`, `algorithms`), nociones de C/C++ o Python (`cpp` / `python`).
- **Protocolo ante vacío `E1`:** Si falla cálculos de máscaras CIDR por potencias de 2, repasar conversión binario-decimal sobre 8 bits antes de dividir subredes.

## 6. Conceptos Fundamentales
- **Procesos vs. Hilos:** Aislamiento de espacio de direcciones en procesos frente a memoria compartida (y necesidad de sincronización) en hilos.
- **Las 4 condiciones de Coffman para *deadlock*** (exclusión mutua, retención y espera, no expropiación, espera circular): romper una impide el interbloqueo.
- **TCP vs. UDP:** Confiabilidad, orden y control de congestión frente a baja sobrecarga sin conexión; diferencia entre latencia (*RTT*) y ancho de banda (*throughput*).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** En SO: identificar recurso compartido, hilos/procesos concurrentes y orden de adquisición de bloqueos; en memoria, separar bits de número de página y desplazamiento (*offset*). En Redes: trabajar en binario por octetos para CIDR/máscaras o trazar diagrama de secuencia temporal para TCP/HTTP.
2. **Verificación obligatoria del agente:** Verificar cálculos de subredes IP (`ipaddress` en Python), tiempos de planificación, traducciones de direcciones virtuales y simulaciones de concurrencia con `execute_code`.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para encapsulamiento de paquetes y traducción página→marco.
- `METHODOLOGIES/ACTIVE_RECALL.md` para trazar el *3-way handshake* y escenarios de *race condition*.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para encontrar dónde se rompe la exclusión mutua o se forma un ciclo de espera.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Creer que `x += 1` es una operación atómica en hilos compartidos | Omite mutex en contadores concurrentes | Descomponer en 3 instrucciones: `LOAD → ADD → STORE` e intercalar dos hilos |
| `E4` | Olvidar restar 2 direcciones (red y *broadcast*) al contar hosts útiles en IPv4 ($2^h - 2$) | Cuenta direcciones de red/broadcast como asignables | Verificar con `ipaddress.ip_network(...).hosts()` en Python |
| `E2` | Confundir dirección MAC (alcance de enlace local) con dirección IP (alcance extremo a extremo) | Cree que la MAC original del emisor viaja intacta tras pasar por routers | Trazar cambio de cabecera Ethernet en cada salto frente a cabecera IP constante (sin NAT) |

## 10. Ejercicios Progresivos
- **Nivel 1:** Comparación proceso/hilo y cálculo de dirección de red, broadcast y hosts útiles de una subred `/26`.
- **Nivel 2:** Planificación de CPU (FCFS, SJF, Round Robin) con tiempo medio de espera, o subnetting VLSM de 3 subredes.
- **Nivel 3:** Traducción de dirección virtual a física con TLB/paginación + solución libre de *deadlock* para problema clásico productor-consumidor o filósofos.
- **Nivel 4:** Traza completa desde que el usuario escribe una URL (DNS + TCP handshake + HTTP + enrutamiento/ARP) o análisis de *thrashing* y control de congestión TCP.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando cálculos binarios exactos y trazas temporales consistentes.
- **Prueba anti-memorización:** Pedir mostrar una secuencia exacta de intercalado de dos hilos que corrompa una variable compartida sin mutex.

## 12. Aplicaciones Profesionales
- Infraestructura cloud y redes corporativas, administración Linux, programación concurrente y sistemas embebidos en tiempo real.

## 13. Bibliografía Verificable
- Tanenbaum, A. S., & Bos, H. (2023). *Modern Operating Systems* (5th ed.). Pearson (ISBN 978-0137618873).
- Kurose, J. F., & Ross, K. W. (2021). *Computer Networking: A Top-Down Approach* (8th ed.). Pearson (ISBN 978-0136681557).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/networks-os/` (o `KNOWLEDGE/programming/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para programación de sockets/hilos en C++ o Python → `skill_view("cpp")` o `skill_view("python")`.
- Para sistemas distribuidos de datos y teorema CAP → `skill_view("big-data")`.
- Para arquitectura de sistemas complejos → `skill_view("systems-engineering")`.
