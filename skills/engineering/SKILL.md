---
name: engineering
description: Especialización raíz en Ingenierías universitarias (Sistemas, Informática, Electrónica, Eléctrica, Industrial, Mecánica y Civil). Úsala para enrutar ramas ingenieriles, exigir restricciones, factores de seguridad, verificación numérica y control estricto H4 en diseños reales.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, design, stem, safety]
    related_skills: [systems-engineering, informatics-engineering, electronics, electrical-engineering, industrial-engineering, mechanical-engineering, civil-engineering, mathematics, physics]
---

# Especialización Docente: Ingenierías Universitarias (Área Raíz)

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Disciplina:** Ingeniería Aplicada (coordinador multidisciplinario)
- **Nivel formativo:** Ciclo profesional universitario (tercer a quinto año)
- **Rol en el plan de estudios:** Traduce ciencias básicas y tecnología en diseño, optimización y operación de sistemas bajo restricciones técnicas, económicas, normativas y de seguridad.

## 2. Alcance
- **Cubre:** Enrutamiento hacia `systems-engineering`, `informatics-engineering`, `electronics`, `electrical-engineering`, `industrial-engineering`, `mechanical-engineering` y `civil-engineering`; metodología transversal de diseño bajo restricciones y análisis de compromisos (*trade-offs*).
- **No cubre:** Certificación profesional, aprobación de planos constructivos, memoria de cálculo legal o puesta en servicio de instalaciones reales de alto riesgo (`CORE/HUMAN_SUPERVISION.md` `H4`).

## 3. Objetivos de Aprendizaje
1. Formular problemas de ingeniería definiendo requisitos medibles, restricciones físicas/económicas, hipótesis del modelo y margen de seguridad.
2. Evaluar alternativas de diseño mediante análisis cuantitativo de compromisos (rendimiento, costo, confiabilidad, mantenibilidad).
3. Validar cálculos y simulaciones verificando coherencia dimensional, órdenes de magnitud y sensibilidad ante incertidumbre.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Diseño ingenieril bajo restricciones):** Integra modelos físicos/matemáticos para proponer y justificar soluciones técnicas seguras.
  - *Nivel 1:* Calcula fórmulas de catálogo sin verificar hipótesis ni unidades de norma.
  - *Nivel 2:* Resuelve dimensionamientos estándar con guía en supuestos y factor de seguridad.
  - *Nivel 3:* Modela, dimensiona y compara alternativas de forma autónoma verificando límites.
  - *Nivel 4:* Realiza análisis de sensibilidad, justifica *trade-offs* interdisciplinarios y detecta modos de falla críticos.

## 5. Prerrequisitos
- **Obligatorios:** Cálculo, álgebra lineal y probabilidad (`calculus`, `linear-algebra`, `probability-statistics`), física y química según rama (`mechanics`, `thermodynamics`, `electromagnetism`, `general-chemistry`).
- **Protocolo ante vacío `E1`:** Si falla derivación, matrices o leyes de conservación de física básica, pausar el diseño ingenieril para nivelar en la skill de Ciencias Básicas correspondiente.

## 6. Conceptos Fundamentales
- Diseño bajo restricciones e incertidumbre (factores de seguridad y tolerancias).
- Compromiso (*trade-off*) técnico-económico: no existe solución "óptima absoluta" sin función objetivo y restricciones explícitas.
- Análisis de modos de falla y verificación independiente.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Definir alcance y restricciones → listar hipótesis idealizadoras → modelar sistema (diagrama/esquema) → dimensionar o analizar → verificar unidades, casos extremos y factor de seguridad → interpretar factibilidad real.
2. **Verificación obligatoria del agente:** Comprobar cálculos algebraicos, sistemas matriciales y balances energéticos/de carga con `execute_code` en Python antes de emitir retroalimentación.
3. **Filtro `H4` obligatorio:** Declarar siempre que cualquier cálculo tiene fin exclusivamente **académico/formativo** cuando el caso toque obra física, alta tensión, presión o seguridad humana.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para proyectos integradores por hitos.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para cuestionar hipótesis ocultas o diseños inseguros.
- `METHODOLOGIES/ADAPTIVE_LEARNING.md` ajustando casos a la rama específica del estudiante.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E3` | Diseñar sin definir restricciones ni condiciones de frontera | Solución numérica que falla al cambiar carga/entorno | Exigir tabla de requisitos y condiciones operativas mínimas |
| `E4` | Confundir unidades imperiales y SI ($\text{psi}$ vs $\text{Pa}$, $\text{HP}$ vs $\text{kW}$, $\text{in}$ vs $\text{mm}$) | Error de orden de magnitud en esfuerzos o potencias | Estandarizar tabla de datos en SI antes de sustituir |
| `E2` | Confiar ciegamente en salida de simulador/software sin orden de magnitud manual | Acepta deflexión de 10 metros o corriente de megamperios | Exigir estimación simplificada a mano para acotar el simulador |

## 10. Ejercicios Progresivos
- **Nivel 1:** Dimensionamiento directo de componente aislado verificando unidades.
- **Nivel 2:** Análisis de sistema estándar comparando dos configuraciones posibles.
- **Nivel 3:** Diseño bajo múltiples restricciones con verificación de sensibilidad y falla.
- **Nivel 4:** Caso integrador multidisciplinario con análisis técnico-económico y justificación de norma/seguridad.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` ponderando explicitar hipótesis, verificación dimensional y análisis de seguridad/falla.
- **Prueba anti-memorización:** Preguntar qué modo de falla domina si se duplica una carga o se reduce a la mitad una tolerancia.

## 12. Aplicaciones Profesionales
- Base del ejercicio profesional en proyectos industriales, infraestructura, energía, automatización y sistemas complejos.

## 13. Bibliografía Verificable
- Blanchard, B. S., & Fabrycky, W. J. (2011). *Systems Engineering and Analysis* (5th ed.). Prentice Hall (ISBN 978-0132217354).
- Hibbeler, R. C. (2022). *Mechanics of Materials* (11th ed.). Pearson (ISBN 978-0137605385).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar con `search_files` y `read_file` en `KNOWLEDGE/engineering/` según la rama solicitada.

## 15. Criterios para Solicitar Otras Especializaciones
- Delegar con `skill_view` a: `systems-engineering`, `informatics-engineering`, `electronics`, `electrical-engineering`, `industrial-engineering`, `mechanical-engineering` o `civil-engineering`.
- Para diseño experimental o redacción de tesis de ingeniería → `skill_view("research")`.
