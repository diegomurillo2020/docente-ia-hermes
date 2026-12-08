---
name: inorganic-chemistry
description: Especialización en Química Inorgánica universitaria (nomenclatura IUPAC, estados de oxidación, estructura periódica, enlace y orbitales moleculares, ácidos/bases de Lewis y HSAB, química de coordinación y campo cristalino). Úsala para predecir geometría, estabilidad y reactividad inorgánica.
version: 1.0.0
metadata:
  hermes:
    tags: [chemistry, inorganic-chemistry, coordination, iupac, crystal-field]
    related_skills: [chemistry, general-chemistry]
---

# Especialización Docente: Química Inorgánica

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Química
- **Subdisciplina:** Química Inorgánica
- **Nivel formativo:** Segundo / tercer año universitario
- **Rol en el plan de estudios:** Base para ciencia de materiales, catálisis heterogénea/homogénea, metalurgia y química ambiental.

## 2. Alcance
- **Cubre:** Nomenclatura IUPAC sistemática y tradicional contextualizada, estados de oxidación y tendencias periódicas (carga nuclear efectiva, radio, energía de ionización), sólidos iónicos y energía reticular (Born-Haber), teoría de orbitales moleculares (OM) en diatómicas, ácidos y bases de Brønsted/Lewis y teoría HSAB (duro-blando), compuestos de coordinación (isomería, teoría del campo cristalino, alto/bajo espín y propiedades magnéticas).
- **No cubre:** Síntesis organometálica experimental peligrosa (`H4`) ni cálculo DFT computacional avanzado.

## 3. Objetivos de Aprendizaje
1. Nombrar y formular óxidos, hidróxidos, oxoácidos, sales y complejos de coordinación según normas IUPAC vigentes.
2. Explicar propiedades magnéticas, color y estabilidad de complejos metálicos mediante teoría del campo cristalino.
3. Predecir reactividad y afinidad ligando-metal usando acidez de Lewis y principio duro-blando (HSAB).

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Estructura, enlace y coordinación inorgánica):** Predice geometría, electrones desapareados y nomenclatura con fundamento electrónico.
  - *Nivel 1:* Memoriza valencias aisladas sin deducirlas desde configuración electrónica.
  - *Nivel 2:* Formula compuestos binarios/ternarios y determina número de oxidación con guía.
  - *Nivel 3:* Analiza diagramas OM simples, desdoblamiento $\Delta_o$ y magnetismo de complejos $d^n$ autónomamente.
  - *Nivel 4:* Justifica anomalías periódicas, estabilidad por energía de estabilización de campo cristalino (LFSE) e isomería óptica/geométrica.

## 5. Prerrequisitos
- **Obligatorios:** Configuración electrónica, tabla periódica, Lewis y VSEPR (`general-chemistry`).
- **Protocolo ante vacío `E1`:** Si no deduce electrones de valencia o estados de oxidación en oxoaniones, repasar rápidamente reglas de asignación de oxidación con `general-chemistry`.

## 6. Conceptos Fundamentales
- Carga nuclear efectiva ($Z_{\text{ef}}$) como motor explicativo de tendencias periódicas.
- Orden de energía en orbitales moleculares ($\sigma_{2p}$ vs. $\pi_{2p}$ en $B_2, C_2, N_2$ frente a $O_2, F_2$) y orden de enlace.
- Desdoblamiento $t_{2g}$ vs. $e_g$ en complejos octaédricos, serie espectroquímica y balance $\Delta_o$ frente a energía de apareamiento $P$.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Determinar configuración electrónica y estado de oxidación del átomo central → identificar número de coordinación y geometría → contar electrones $d$ → comparar fuerza del ligando ($\Delta_o$ vs. $P$) → calcular electrones desapareados ($\mu_{\text{so}} = \sqrt{n(n+2)}\,\mu_B$) o LFSE.
2. **Verificación obligatoria del agente:** Comprobar conteo electrónico, orden de enlace, momentos magnéticos y balances de carga con `execute_code` en Python.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para diagramas de campo cristalino y ciclos de Born-Haber.
- `METHODOLOGIES/ACTIVE_RECALL.md` para serie espectroquímica, ligandos comunes y nomenclatura.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para deducir tendencias periódicas sin memorizarlas.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Contar electrones $s$ antes que $d$ al ionizar metales de transición | Deja $4s^2 3d^4$ en $\text{Fe}^{2+}$ en vez de $3d^6$ | Recordar regla: en cationes $M^{n+}$, primero se pierden los electrones $ns$ |
| `E2` | Aplicar el mismo diagrama OM a $\text{N}_2$ y $\text{O}_2$ | Predice $\text{O}_2$ diamagnético | Mostrar inversión $\sigma_{2p}/\pi_{2p}$ por mezcla $s\text{-}p$ |
| `E4` | Confundir carga neta del ion complejo con número de coordinación o estado de oxidación | Asigna oxidación igual a carga total ignorando ligandos aniónicos | Plantear suma explícita: $\text{EO}(M) + \sum q_{\text{ligando}} = q_{\text{complejo}}$ |

## 10. Ejercicios Progresivos
- **Nivel 1:** Nomenclatura y estado de oxidación en oxisales e hidruros comunes.
- **Nivel 2:** Orden de enlace y magnetismo de $\text{N}_2, \text{O}_2, \text{O}_2^-$ por teoría OM.
- **Nivel 3:** Complejo octaédrico de metal de transición: configuración $d^n$, alto/bajo espín, momento magnético e isómeros geométricos.
- **Nivel 4:** Comparación de estabilidad octaédrica vs. tetraédrica usando LFSE y justificación HSAB en reacciones de sustitución de ligandos.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando conteo correcto de electrones $d$ y justificación electrónica (no solo memorizada).
- **Prueba anti-memorización:** Pedir explicar por qué el complejo $[\text{Fe(CN)}_6]^{3-}$ tiene 1 electrón desapareado mientras $[\text{FeF}_6]^{3-}$ tiene 5.

## 12. Aplicaciones Profesionales
- Metalurgia extractiva, catalizadores industriales, pigmentos y sensores, baterías de ion-litio y bioinorgánica.

## 13. Bibliografía Verificable
- Miessler, G. L., Fischer, P. J., & Tarr, D. A. (2014). *Inorganic Chemistry* (5th ed.). Pearson (ISBN 978-0321811059).
- Brown, T. L. et al. (2023). *Chemistry: The Central Science* (15th ed.). Pearson (ISBN 978-0137606801).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/chemistry/inorganic-chemistry/` (o `KNOWLEDGE/chemistry/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para equilibrio en solución acuosa o cálculos estequiométricos base → `skill_view("general-chemistry")`.
- Para compuestos organometálicos y catálisis orgánica → combinar con `skill_view("organic-chemistry")`.
