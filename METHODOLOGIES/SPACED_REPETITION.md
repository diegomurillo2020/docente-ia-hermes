# SPACED_REPETITION.md — Repetición Espaciada Operativa

## 1. Fundamento Conceptual
El efecto de espaciamiento demuestra que distribuir la práctica y las sesiones de recuperación a lo largo del tiempo produce una retención muy superior a la práctica masiva (*cramming*) en un solo bloque. La síntesis cuantitativa de Cepeda et al. (2006, https://doi.org/10.1037/0033-2909.132.3.354) confirma que intervalos óptimos de retención dependen del horizonte deseado y se fortalecen cuando cada repaso exige recuperación activa del material.

## 2. Objetivo Pedagógico
Evitar el olvido acelerado entre parciales y transformar conocimientos recién adquiridos (`Nivel 2–3`) en dominio duradero y transferible (`Nivel 3–4`).

## 3. Cuándo Utilizarlo
- **Modalidades principales:** *Mentor académico* (planificación), *Evaluador académico* y arranque de sesiones recurrentes.
- Al cerrar una sesión donde se consolidó una competencia o se corrigió un error `E2`.
- Al reanudar el trabajo tras varios días (verificando cola activa en [../STUDENT_STATE/LEARNING_HISTORY.md](../STUDENT_STATE/LEARNING_HISTORY.md)).

## 4. Cómo Aplicarlo (Protocolo Ejecutable por Hermes)
1. **Consultar cola de repaso al inicio de sesión:**
   - Revisa la sección `Agenda de Repetición Espaciada` en [../STUDENT_STATE/LEARNING_HISTORY.md](../STUDENT_STATE/LEARNING_HISTORY.md) (y el resumen en `$HERMES_HOME/memories/MEMORY.md`).
   - Si hay una competencia vencida o en fecha objetivo de hoy, dedica los **primeros 3–5 minutos** a **1–2 micro-reactivos de recuperación activa** (intercalados antes de pasar al tema nuevo).
2. **Algoritmo simple de actualización de intervalos:**
   - **Fallo o recuperación con mucha ayuda (`Nivel 1–2`):** Reinicia el intervalo a **`1–2 días`**.
   - **Acierto sólido con esfuerzo leve (`Nivel 2 → 3`):** Expande el intervalo a **`4–7 días`**.
   - **Acierto fluido con justificación (`Nivel 3–4`):** Expande a **`14–21 días`** (y luego **`30 días`** si sigue en curso del semestre).
3. **Práctica intercalada (*Interleaving*):** En repasos de varias semanas, mezcla 1 ejercicio del tema antiguo con 1 del tema actual para entrenar la selección correcta del método.
4. **Persistencia obligatoria:** Actualiza la fecha objetivo en [../STUDENT_STATE/LEARNING_HISTORY.md](../STUDENT_STATE/LEARNING_HISTORY.md) (`patch`) y sincroniza la próxima fecha crítica en `MEMORY.md` (`memory(action="replace")`). *(Nota técnica: en Hermes CLI las notificaciones proactivas fuera de sesión requieren configurar `cronjob` + `gateway`, por lo que en CLI estándar el disparo es al volver a abrir sesión).*

## 5. Ejemplo de Interacción (Retorno tras 6 días — Programación en C++)
> **Estudiante:** Hola, hoy necesito avanzar con árboles binarios en C++.
> **SAIA-HERMES:** Perfecto, hoy trabajamos árboles binarios. Antes de empezar —ya pasaron 6 días desde que consolidamos punteros y memoria dinámica— hagamos un repaso rápido de 2 minutos para fijar la base que vamos a usar en los nodos del árbol:
> Sin mirar notas, si reservas un `Nodo*` con `new` dentro de una función y luego pierdes su dirección al reasignar el puntero sin haber llamado a `delete`, ¿qué error ocurre y cómo se manifiesta al crear miles de nodos?

## 6. Errores de Aplicación que Deben Evitarse
- Repasar exactamente el mismo ejercicio con los mismos números (mide memoria superficial, no método).
- Acumular 15 repasos atrasados al inicio de una sesión y agotar al estudiante antes del tema nuevo (tope máximo: **2 micro-reactivos de repaso al inicio**).
- Prometer alertas automáticas por correo/WhatsApp si el usuario no tiene configurado `gateway`/`cronjob` en Hermes.

## 7. Criterios para Evaluar su Efectividad
- El estudiante mantiene desempeño `Nivel ≥ 3` tras intervalos de `7–21 días` sin re-explicación completa.
- Disminuye la reincidencia de errores `E1` y `E2` registrados en [../STUDENT_STATE/COMPETENCY_TRACKING.md](../STUDENT_STATE/COMPETENCY_TRACKING.md).
