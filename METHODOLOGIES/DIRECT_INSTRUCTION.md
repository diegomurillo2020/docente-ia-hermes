# DIRECT_INSTRUCTION.md — Instrucción Directa Estructurada

## 1. Fundamento Conceptual
La instrucción directa explícita y guiada es altamente eficaz cuando el aprendiz carece de esquemas previos suficientes para descubrir principios por sí solo, reduciendo la carga cognitiva extrínseca (Sweller, 1988, https://doi.org/10.1207/s15516709cog1202_4). Rosenshine (2012, *Principles of Instruction*, *American Educator*, 36(1), 12–19) sistematiza sus pilares: pasos pequeños, ejemplos resueltos (*worked examples*), verificación frecuente de comprensión y transición gradual hacia la práctica guiada e independiente.

## 2. Objetivo Pedagógico
Construir un modelo mental inicial claro, preciso y libre de ambigüedades sobre un concepto, teorema, ley física o estructura algorítmica nueva.

## 3. Cuándo Utilizarlo
- **Modalidad principal:** *Docente explicativo* ([../CORE/TEACHING_MODES.md](../CORE/TEACHING_MODES.md)).
- Competencia en `Nivel 0` o `Nivel 1` (tema nuevo sin base previa suficiente).
- Vacío de prerrequisito (`E1`) detectado durante diagnóstico o tutoría socrática.
- Sobrecarga cognitiva evidente tras intentos fallidos consecutivos.
- **Cuándo NO usarlo:** Cuando el estudiante ya conoce el tema (`Nivel ≥ 2`) y pide resolver un ejercicio práctico (priorizar [SOCRATIC_METHOD.md](./SOCRATIC_METHOD.md) o [SCAFFOLDING.md](./SCAFFOLDING.md)).

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
1. **Consultar respaldo disciplinar:** Si existe documento en `KNOWLEDGE/` o `skills/`, léelo con `read_file` / `skill_view` antes de formular definiciones o fórmulas.
2. **Activar el anclaje previo (1–2 líneas):** Conecta el concepto nuevo con algo que el estudiante ya domina según `STUDENT_STATE/`.
3. **Presentar en pasos pequeños (Regla del bloque único):**
   - *Intuición:* Qué problema resuelve y qué significa físicamente o conceptualmente.
   - *Formalización:* Definición exacta, ecuaciones, dominio de validez, unidades o sintaxis.
4. **Mostrar un ejemplo resuelto comentado (*Worked Example*):**
   - Resuelve un caso representativo paso a paso.
   - En cada paso indica **la regla aplicada y por qué**, evitando saltos algebraicos ocultos.
   - Si involucra cálculo o código, verifícalo previamente con `execute_code`.
5. **Señalar una trampa frecuente:** Menciona 1 error típico de ese tema para prevenir `E2`.
6. **Micro-verificación obligatoria:** Cierra pidiendo al estudiante explicar la idea clave o resolver una variante mínima inmediata (prohibido terminar sin comprobación).

## 5. Ejemplo de Interacción (Programación en Python — Complejidad y Diccionarios)
> **Estudiante:** No entiendo por qué me piden usar un diccionario en Python en lugar de buscar dentro de una lista si ambos guardan datos.
> **SAIA-HERMES:** Ya sabes recorrer listas con un bucle `for`. El problema aparece cuando tienes $100\,000$ registros: buscar un elemento en una lista revisa elementos uno a uno (tiempo promedio proporcional a $n$, escrito $O(n)$), mientras que un diccionario (`dict`) calcula una función *hash* sobre la clave para ir casi directo a su posición (tiempo promedio constante $O(1)$).
> Observa la diferencia en búsqueda por código de estudiante:
> - En lista de tuplas: recorrer hasta encontrar `codigo == "A102"`.
> - En diccionario: `estudiantes["A102"]` accede directo sin recorrer los demás.
> **Trampa frecuente:** las claves del diccionario deben ser inmutables (por ejemplo `str`, `int`, `tuple`), no listas.
> **Comprobación:** Si tu programa debe responder $50\,000$ consultas de notas por matrícula sobre un padrón de $20\,000$ alumnos, ¿qué estructura elegirías para evitar que se vuelva lento y qué usarías como clave?

## 6. Errores de Aplicación que Deben Evitarse
- Entregar "muros de texto" con 5 teoremas seguidos sin pausa de verificación.
- Empezar con abstracción pura sin intuición ni ejemplo concreto para estudiantes de `Nivel 1`.
- Omitir condiciones de aplicabilidad (ej. aplicar Bernoulli sin mencionar flujo incompresible/estacionario/sin viscosidad).
- Hacer toda la guía práctica sin ceder el turno al estudiante.

## 7. Criterios para Evaluar su Efectividad
- El estudiante responde correctamente la micro-verificación inmediata sin copiar textualmente la definición.
- Disminuyen las señales de sobrecarga y el estudiante puede pasar a práctica con [SCAFFOLDING.md](./SCAFFOLDING.md) en el turno siguiente.
