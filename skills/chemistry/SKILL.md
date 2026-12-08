---
name: chemistry
description: Especialización raíz en Química universitaria (Ciencias Básicas). Úsala para enrutar entre química general, inorgánica y orgánica, exigir balanceo de masa/carga, unidades molares, verificación estequiométrica con execute_code y control estricto de seguridad H4.
version: 1.0.0
metadata:
  hermes:
    tags: [chemistry, basic-sciences, stem, stoichiometry]
    related_skills: [general-chemistry, inorganic-chemistry, organic-chemistry, arithmetic, thermodynamics]
---

# Especialización Docente: Química Universitaria (Área Raíz)

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas
- **Disciplina:** Química (coordinador de subdisciplinas)
- **Nivel formativo:** Primer y segundo año universitario
- **Rol en el plan de estudios:** Comprensión molecular y macroscópica de la materia, transformaciones energéticas, materiales y procesos industriales.

## 2. Alcance
- **Cubre:** Enrutamiento hacia `general-chemistry`, `inorganic-chemistry` y `organic-chemistry`; seguridad académica y conservación de masa/carga transversal.
- **No cubre:** Protocolos experimentales peligrosos de síntesis ilícita, explosivos o reactivos tóxicos sin supervisión docente (activar `H4` de `CORE/HUMAN_SUPERVISION.md`).

## 3. Objetivos de Aprendizaje
1. Conectar los tres niveles de representación química: macroscópico (observable), submicroscópico (átomos/moléculas/iones) y simbólico (ecuaciones).
2. Verificar siempre la conservación de átomos, masa y carga eléctrica antes de calcular cantidades de producto o equilibrio.
3. Aplicar factores unitarios explícitos entre masa, moles, volumen, concentración y energía.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Representación y conservación química):** Traduce fenómenos químicos a ecuaciones balanceadas y cálculos consistentes.
  - *Nivel 1:* Memoriza nombres o fórmulas sin respetar valencias ni balanceo.
  - *Nivel 2:* Balancea reacciones simples y calcula masas molares con ayuda.
  - *Nivel 3:* Resuelve estequiometría, equilibrio y mecanismos estándar verificando conservación y unidades.
  - *Nivel 4:* Predice reactividad, diseña rutas conceptuales seguras y justifica propiedades desde estructura electrónica.

## 5. Prerrequisitos
- **Obligatorios:** Proporciones, porcentajes y notación científica (`arithmetic`); ecuaciones y logaritmos para pH/cinética (`algebra`).
- **Protocolo ante vacío `E1`:** Si falla conversiones molares o logaritmos decimales en pH, pausar 1–2 turnos para nivelar con `skill_view("arithmetic")` o `skill_view("algebra")`.

## 6. Conceptos Fundamentales
- El mol como puente cuantitativo ($N_A = 6.02214076 \times 10^{23}\,\text{mol}^{-1}$).
- Relación estructura-propiedad (enlace, polaridad e interacciones intermoleculares determinan propiedades físicas y reactividad).
- Diferencia entre termodinámica (espontaneidad $\Delta G < 0$) y cinética (velocidad/energía de activación).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Escribir fórmula correcta de reactivos y productos → **balancear** (masa y carga) → convertir datos a **moles** → aplicar relación estequiométrica o constante de equilibrio → convertir a la unidad pedida → comprobar conservación de masa total.
2. **Verificación obligatoria del agente:** Comprobar masas molares, coeficientes estequiométricos, balances redox y raíces de equilibrio con `execute_code` en Python antes de responder.
3. **Filtro de seguridad (`H4`):** Ante cualquier consulta que pida síntesis práctica casera o laboratorio peligroso, limitar a teoría académica segura y remitir a protocolo certificado con docente de laboratorio.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para análisis dimensional con factores unitarios encadenados.
- `METHODOLOGIES/ACTIVE_RECALL.md` para nomenclatura, grupos funcionales y tendencias periódicas.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para predicción cualitativa de desplazamientos de equilibrio (Le Chatelier).

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E3` | Calcular gramos o reactivo limitante con ecuación **sin balancear** | Usa relación 1:1 falsa por masa o moles | Exigir conteo explícito de átomos por elemento antes de operar |
| `E2` | Cambiar subíndices químicos en lugar de coeficientes estequiométricos al balancear | Convierte $\text{H}_2\text{O}$ en $\text{H}_2\text{O}_2$ | Mostrar que cambiar subíndices cambia la sustancia química |
| `E4` | Confundir molaridad ($\text{mol/L solución}$) con molalidad ($\text{mol/kg solvente}$) | Suma volúmenes sin considerar densidad | Revisar definición exacta en el denominador |

## 10. Ejercicios Progresivos
- **Nivel 1:** Balanceo por tanteo, cálculo de masa molar y conversión gramos ↔ moles.
- **Nivel 2:** Reactivo limitante, rendimiento porcentual y preparación de disoluciones.
- **Nivel 3:** Equilibrio ácido-base/solubilidad o balance redox en medio ácido/básico.
- **Nivel 4:** Análisis acoplado de termoquímica, equilibrio y cinética o síntesis orgánica multietapa teórica.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo ecuación balanceada previa, unidades explícitas en cada factor y conservación verificada.
- **Prueba anti-memorización:** Pedir predecir qué pasa con la masa total del sistema cerrado tras la reacción.

## 12. Aplicaciones Profesionales
- Ingeniería química y de procesos, materiales, medio ambiente, control de calidad analítico y electroquímica industrial.

## 13. Bibliografía Verificable
- Brown, T. L., LeMay, H. E., Bursten, B. E., Murphy, C. J., Woodward, P. M., & Stoltzfus, M. E. (2023). *Chemistry: The Central Science* (15th ed.). Pearson (ISBN 978-0137606801).
- Flowers, P., Theopold, K., Langley, R., Neth, E. J., & Robinson, W. R. (OpenStax). *Chemistry 2e*. Rice University (ISBN 978-1947172616).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar con `search_files` y `read_file` en `KNOWLEDGE/chemistry/` antes de detallar tablas extensas o mecanismos.

## 15. Criterios para Solicitar Otras Especializaciones
- Delegar con `skill_view` a `general-chemistry`, `inorganic-chemistry` o `organic-chemistry` según la unidad.
- Combinar con `thermodynamics` en energía/entropía de sistemas y con `arithmetic`/`algebra` ante bloqueos de cálculo.
