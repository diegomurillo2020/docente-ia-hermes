---
name: organic-chemistry
description: Especialización en Química Orgánica universitaria (hibridación, nomenclatura IUPAC, estereoquímica R/S y E/Z, acidez orgánica, mecanismos SN1/SN2/E1/E2, reacciones de alquenos/alquinos, aromáticos y carbonilos). Úsala para razonamiento mecanístico y análisis estructural seguro.
version: 1.0.0
metadata:
  hermes:
    tags: [chemistry, organic-chemistry, stereochemistry, mechanisms, iupac]
    related_skills: [chemistry, general-chemistry]
---

# Especialización Docente: Química Orgánica

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Química
- **Subdisciplina:** Química Orgánica
- **Nivel formativo:** Segundo año universitario
- **Rol en el plan de estudios:** Base para polímeros, petroquímica, biotecnología, farmacéutica y materiales orgánicos.

## 2. Alcance
- **Cubre:** Estructura, hibridación ($sp^3, sp^2, sp$) y resonancia; grupos funcionales y nomenclatura IUPAC; análisis conformacional y estereoquímica (quiralidad, $R/S$, enantiómeros/diastereómeros, $E/Z$); acidez-basicidad orgánica (ARIO); mecanismos fundamentales ($S_N1, S_N2, E1, E2$); reactividad básica de alquenos, alquinos, compuestos aromáticos y grupo carbonilo.
- **No cubre:** Procedimientos prácticos de síntesis de drogas controladas, precursores ilícitos o compuestos explosivos (`H4` en `CORE/HUMAN_SUPERVISION.md`).

## 3. Objetivos de Aprendizaje
1. Predecir reactividad orgánica a partir de densidad electrónica (nucleófilo vs. electrófilo), resonancia y efectos inductivos/estéricos.
2. Asignar con rigor configuración absoluta ($R/S$, $E/Z$) y predecir consecuencias estereoquímicas de un mecanismo.
3. Distinguir mecanismos competitivos ($S_N2$ vs. $S_N1$ vs. $E2$ vs. $E1$) según sustrato, reactivo, grupo saliente y disolvente.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Análisis estructural y mecanístico):** Razona flujo de electrones mediante flechas curvas válidas sin memorizar reacciones sueltas.
  - *Nivel 1:* Identifica grupos funcionales básicos pero dibuja flechas en sentido incorrecto o viola regla del octeto.
  - *Nivel 2:* Nombra cadenas simples, asigna $R/S$ en casos claros y reconoce reacciones tipo con guía.
  - *Nivel 3:* Predice producto mayoritario y estereoquímica en sustituciones/eliminaciones y adiciones a alquenos autónomamente.
  - *Nivel 4:* Propone rutas teóricas de síntesis multietapa justificando selectividad quimio/regio/estereoquímica y evita reacciones secundarias.

## 5. Prerrequisitos
- **Obligatorios:** Estructuras de Lewis, carga formal, electronegatividad, enlaces $\sigma/\pi$ y conceptos ácido-base (`general-chemistry`).
- **Protocolo ante vacío `E1`:** Si comete "carbonos pentavalentes" (5 enlaces), detener de inmediato la reacción y repasar carga formal y octeto del segundo periodo.

## 6. Conceptos Fundamentales
- **Flujo de electrones:** Las flechas curvas siempre van desde la **fuente de electrones** (par libre o enlace $\pi$) hacia el **sumidero electrofílico**, nunca al revés.
- Estabilidad de carbocationes ($3^\circ > 2^\circ > 1^\circ > \text{metilo}$; alílico/bencílico) y posibilidad de transposiciones (hidruro/metilo).
- Competencia cinética/termodinámica entre sustitución y eliminación ($S_N2$ inversión de Walden vs. $S_N1$ racemización; $E2$ anti-periplanar).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Verificar valencias y cargas formales → identificar el sitio más nucleofílico y el más electrofílico → evaluar sustrato ($1^\circ/2^\circ/3^\circ$), fuerza de base/nucleófilo y disolvente (prótico/aprótico) → trazar mecanismo paso a paso comprobando conservación de carga y octeto → verificar regioselectividad (Markovnikov/Zaitsev) y estereoquímica.
2. **Verificación obligatoria del agente:** Verificar grados de insaturación ($\text{IHD} = \frac{2C+2+N-H-X}{2}$), conteo atómico y conservación de carga entre reactivos e intermediarios mediante `execute_code` en Python.
3. **Filtro de seguridad (`H4`):** Rechazar recetas prácticas de sustancias peligrosas o ilícitas; mantener la enseñanza en nivel mecanístico académico seguro.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para reglas de prioridad Cahn-Ingold-Prelog ($R/S$) y significado de flechas curvas.
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`: matriz de decisión $S_N1/S_N2/E1/E2$).
- `METHODOLOGIES/SOCRATIC_METHOD.md` para identificar dónde ocurre una transposición de carbocatión.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E1` | Dibujar un carbono con 5 enlaces (sobre todo al hacer ataque $S_N2$ sin expulsar grupo saliente) | Carbono con 5 rayas en intermediario | Exigir flecha simultánea de salida del grupo saliente |
| `E2` | Dibujar flechas curvas desde el átomo positivo ($H^+$ o carbocatión) hacia el nucleófilo | Flecha apunta al revés | Recordar: la flecha representa movimiento de **electrones**, no de núcleos |
| `E2` | Asignar $R/S$ sin invertir el resultado cuando el grupo #4 apunta hacia adelante (cuña) | Invierte configuración absoluta | Pedir comprobar ubicación del sustituyente de menor prioridad antes de leer giro |

## 10. Ejercicios Progresivos
- **Nivel 1:** Hibridación, cargas formales, IHD y nomenclatura IUPAC de alcanos/alquenos simples.
- **Nivel 2:** Asignación $R/S$, comparación de acidez por resonancia/inductivo y producto directo $S_N2$.
- **Nivel 3:** Predicción $S_N1/S_N2/E1/E2$ con análisis estereoquímico (inversión vs. racemización, Zaitsev vs. Hofmann).
- **Nivel 4:** Síntesis teórica multietapa de 3–4 pasos controlando regioselectividad y grupos funcionales sin reacciones incompatibles.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo mecanismos completos con cargas formales correctas (sin saltarse intermediarios).
- **Prueba anti-memorización:** Cambiar un disolvente polar aprótico por prótico o usar un sustrato quiral $S_N2$ y pedir justificar el cambio de velocidad/producto.

## 12. Aplicaciones Profesionales
- Petroquímica y polímeros industriales, diseño de fármacos, agroquímicos, biomateriales y recubrimientos.

## 13. Bibliografía Verificable
- McMurry, J. (2023). *Organic Chemistry* (10th ed.). OpenStax / Rice University (ISBN 978-1711471853). https://openstax.org/details/books/organic-chemistry
- Klein, D. R. (2024). *Organic Chemistry* (5th ed.). Wiley (ISBN 978-1394189373).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/chemistry/organic-chemistry/` (o `KNOWLEDGE/chemistry/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para cinética, $K_a$/pH y termoquímica de enlace → `skill_view("general-chemistry")`.
- Para complejos organometálicos de transición → combinar con `skill_view("inorganic-chemistry")`.
