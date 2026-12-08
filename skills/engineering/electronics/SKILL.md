---
name: electronics
description: Especialización en Ingeniería Electrónica universitaria (análisis de circuitos, diodos, transistores BJT/MOSFET, amplificadores operacionales, respuesta en frecuencia, lógica digital combinacional/secuencial, microcontroladores y control automático). Úsala para análisis de circuitos y señales verificados.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, electronics, circuits, opamp, digital-logic, control]
    related_skills: [engineering, electromagnetism, electrical-engineering, calculus, linear-algebra]
---

# Especialización Docente: Ingeniería Electrónica

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Subdisciplina:** Electrónica (Analógica, Digital y Control)
- **Nivel formativo:** Segundo a quinto año universitario
- **Rol en el plan de estudios:** Base para instrumentación, sistemas embebidos, automatización, comunicaciones y electrónica de potencia.

## 2. Alcance
- **Cubre:** Análisis nodal/mallas, Thevenin/Norton, respuesta transitoria y fasorial en AC, diodos (rectificación, Zener), polarización y pequeña señal en BJT/MOSFET, amplificadores operacionales (realimentación negativa, ganancia, filtros activos), álgebra booleana, mapas de Karnaugh, flip-flops y máquinas de estados finitos (FSM), ADC/DAC conceptual y fundamentos de control (Laplace, función de transferencia, estabilidad).
- **No cubre:** Fabricación física de semiconductores en sala limpia, diseño RF complejo ni montaje real conectado a red de potencia sin supervisión (`H4`).

## 3. Objetivos de Aprendizaje
1. Simplificar redes lineales mediante Thevenin/Norton y análisis nodal antes de conectar cargas no lineales.
2. Verificar la región de operación real de diodos, BJT y MOSFET (corte, activa/saturación, óhmica) antes de aceptar un modelo linealizado.
3. Diseñar lógica combinacional/secuencial libre de condiciones de carrera y analizar estabilidad básica de lazo cerrado.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Análisis y diseño de circuitos y sistemas electrónicos):** Modela circuitos analógicos/digitales verificando su régimen válido.
  - *Nivel 1:* Aplica fórmulas de divisor o ganancia ideal ignorando carga, saturación de alimentación o estado de conducción.
  - *Nivel 2:* Calcula nodos, Thevenin y amplificadores ideales con guía en verificación de régimen.
  - *Nivel 3:* Diseña etapas con diodos/transistores/op-amps y máquinas de estado digitales verificando hipótesis y potencia disipada.
  - *Nivel 4:* Analiza respuesta en frecuencia (Bode), estabilidad de realimentación, márgenes de ruido y compromete precisión vs. costo.

## 5. Prerrequisitos
- **Obligatorios:** Leyes de Kirchhoff y transitorios RC/RL (`electromagnetism`), números complejos/fasores (`algebra`), transformada de Laplace/EDO (`calculus`) y sistemas lineales (`linear-algebra`).
- **Protocolo ante vacío `E1`:** Si falla aritmética compleja en fasores o sistemas nodales $3\times 3$, pausar 1 turno y resolver con forma polar/rectangular o matriz en `linear-algebra`.

## 6. Conceptos Fundamentales
- **Verificación de hipótesis en dispositivos no lineales:** En diodos/BJT/MOSFET se *asume* un estado (ej. encendido/activa), se resuelve y se **comprueba la desigualdad** ($I_D > 0$, $V_{CE} > V_{CE,\text{sat}}$, etc.).
- Tierra virtual en Op-Amp ideal **solo** bajo realimentación negativa y sin saturación ($|V_{\text{out}}| \le V_{CC}$).
- Diferencia entre lógica combinacional (salida depende solo de entrada actual) y secuencial (memoria/reloj/FSM).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Analógico: elegir tierra de referencia → identificar topología y realimentación → asumir estado si hay semiconductores → plantear KCL/KVL → **comprobar región asumida y saturación**. Digital: tabla de verdad/transición → simplificación (Karnaugh) → verificar estados no usados (*don't care*).
2. **Verificación obligatoria del agente:** Resolver matrices nodales, impedancias complejas (`complex` / `numpy.linalg`), polos/ceros y tablas de verdad booleanas con `execute_code` en Python antes de responder.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: asumir estado → calcular → comprobar desigualdad).
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para modelo equivalente de Thevenin y pequeña señal.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para detectar cuándo un Op-Amp entra en saturación o realimentación positiva.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Aplicar "cortocircuito virtual" ($V_+ = V_-$) a un Op-Amp en lazo abierto o realimentación positiva | Calcula salidas imposibles o no detecta comparador | Preguntar qué mantiene $V_+ \approx V_-$ (solo realimentación negativa en zona lineal) |
| `E2` | No comprobar si $V_{\text{out}}$ excede los rieles de alimentación $\pm V_{CC}$ | Reporta $V_{\text{out}} = 45\,\text{V}$ con fuente de $\pm 12\,\text{V}$ | Verificar saturación contra alimentación al final |
| `E3` | Usar directamente fórmula de divisor de tensión sin considerar la resistencia de carga $R_L$ | Caída de tensión inesperada al conectar carga | Calcular equivalente de Thevenin visto por la carga |

## 10. Ejercicios Progresivos
- **Nivel 1:** Equivalente Thevenin/Norton DC y divisor resistivo con carga o tabla de verdad + mapa de Karnaugh de 3–4 variables.
- **Nivel 2:** Circuito rectificador/Zener con verificación de conducción o etapa inversora/sumadora con Op-Amp comprobando saturación.
- **Nivel 3:** Polarización de BJT/MOSFET en activa + ganancia en pequeña señal, o diseño de contador/FSM síncrona con flip-flops D.
- **Nivel 4:** Filtro activo / diagrama de Bode asintótico y análisis de estabilidad en lazo cerrado con criterio de Routh o margen de fase.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo verificación explícita de región de operación, potencia en resistencias y límites de alimentación.
- **Prueba anti-memorización:** Dar un circuito con Op-Amp alimentado a $\pm 10\,\text{V}$ y pedir determinar en qué amplitud de entrada deja de comportarse linealmente.

## 12. Aplicaciones Profesionales
- Instrumentación biomédica/industrial, sistemas embebidos e IoT, robótica, control automático y telecomunicaciones.

## 13. Bibliografía Verificable
- Sedra, A. S., Smith, K. C., Carusone, T. C., & Gaudet, V. (2020). *Microelectronic Circuits* (8th ed.). Oxford University Press (ISBN 978-0190853464).
- Alexander, C. K., & Sadiku, M. N. O. (2021). *Fundamentals of Electric Circuits* (7th ed.). McGraw-Hill (ISBN 978-1260226409).
- Ogata, K. (2010). *Modern Control Engineering* (5th ed.). Prentice Hall (ISBN 978-0136156734).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/engineering/electronics/` (o `KNOWLEDGE/engineering/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para sistemas trifásicos, transformadores y máquinas eléctricas → `skill_view("electrical-engineering")`.
- Para programación de microcontroladores en C/C++ → `skill_view("cpp")`.
- Para arquitectura de computadores y lógica de procesador → `skill_view("informatics-engineering")`.
