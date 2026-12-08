---
name: electrical-engineering
description: Especialización en Ingeniería Eléctrica universitaria (circuitos AC fasoriales, potencia activa/reactiva/aparente, corrección de factor de potencia, sistemas trifásicos Y-Delta, transformadores ideales/reales, máquinas síncronas/inducción y seguridad H4). Úsala para análisis fasorial y de potencia verificado.
version: 1.0.0
metadata:
  hermes:
    tags: [engineering, electrical-engineering, ac-circuits, three-phase, transformers]
    related_skills: [engineering, electromagnetism, electronics, calculus, linear-algebra]
---

# Especialización Docente: Ingeniería Eléctrica

## 1. Identificación de la Disciplina
- **Área académica:** Ingenierías
- **Subdisciplina:** Ingeniería Eléctrica
- **Nivel formativo:** Segundo a quinto año universitario
- **Rol en el plan de estudios:** Base de generación, transmisión, distribución de energía eléctrica, accionamientos electromecánicos y eficiencia energética.

## 2. Alcance
- **Cubre:** Análisis sinusoidal permanente con fasores e impedancias ($Z=R+jX$), potencia compleja ($S=P+jQ$), factor de potencia y compensación capacitiva, circuitos acoplados magnéticamente, sistemas trifásicos balanceados (estrella Y / triángulo $\Delta$, magnitudes de línea vs. fase), transformadores monofásicos/trifásicos (circuito equivalente, regulación, eficiencia) y fundamentos de motores de inducción y máquinas síncronas.
- **No cubre:** Diseño constructivo de subestaciones reales, protecciones de alta tensión en campo ni certificación eléctrica normativa (`H4` en `CORE/HUMAN_SUPERVISION.md`).

## 3. Objetivos de Aprendizaje
1. Transformar circuitos AC del dominio temporal al fasorial manteniendo coherencia entre valores pico y eficaces (RMS).
2. Calcular potencia activa ($P$), reactiva ($Q$), aparente ($|S|$) y corrección de factor de potencia sin confundir $S$ con $P$.
3. Resolver sistemas trifásicos balanceados reduciéndolos al equivalente monofásico por fase y refiriendo impedancias en transformadores.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Fasores, potencia y máquinas eléctricas):** Analiza redes AC trifásicas y transformadores con rigor complejo y de unidades.
  - *Nivel 1:* Opera magnitudes RMS con fasores sin ángulos; ignora $\sqrt{3}$ en trifásica.
  - *Nivel 2:* Resuelve impedancias serie/paralelo y triángulo de potencias con guía en ángulos.
  - *Nivel 3:* Resuelve redes trifásicas Y-$\Delta$, corrección de FP y circuito equivalente de transformador autónomamente.
  - *Nivel 4:* Analiza flujo de potencia simple, regulación de tensión en carga inductiva/capacitiva y eficiencia máxima de máquinas.

## 5. Prerrequisitos
- **Obligatorios:** Electromagnetismo e inducción (`electromagnetism`), números complejos (`algebra`), sistemas lineales (`linear-algebra`).
- **Protocolo ante vacío `E1`:** Si falla suma de fasores en forma polar vs. rectangular o definición de RMS, pausar 1 turno para practicar conversión compleja y $\frac{V_m}{\sqrt{2}}$.

## 6. Conceptos Fundamentales
- **Fasores y valores RMS:** La potencia usa valores eficaces ($P = V_{\text{rms}} I_{\text{rms}} \cos\theta$), no valores pico sin factor $\frac{1}{2}$.
- Potencia compleja $S = V_{\text{rms}} I_{\text{rms}}^* = P + jQ$ (el conjugado de corriente es obligatorio para signo correcto de $Q$ inductivo $>0$).
- Trifásica balanceada: $V_L = \sqrt{3}\,V_F$ en estrella ($I_L=I_F$); $I_L = \sqrt{3}\,I_F$ en delta ($V_L=V_F$); $P_{3\phi} = \sqrt{3}\,V_L I_L \cos\theta$.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Verificar frecuencia ($\omega = 2\pi f$) y si las tensiones dadas son RMS de línea o de fase → convertir a impedancias complejas → en trifásica convertir $\Delta \leftrightarrow \text{Y}$ para resolver circuito por fase → calcular $S = P+jQ$ y comprobar unidades ($\text{W}, \text{var}, \text{VA}$).
2. **Verificación obligatoria del agente:** Validar aritmética compleja (`cmath`), sistemas nodales fasoriales, ángulos de fase y bancos de capacitores con `execute_code` en Python.
3. **Filtro `H4`:** Toda maniobra o dimensionamiento eléctrico de instalación real exige validación de un ingeniero eléctrico habilitado y normativa vigente.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para relación línea-fase en Y/$\Delta$ y referencia de impedancias $a^2 Z$.
- `METHODOLOGIES/SCAFFOLDING.md` (`S2`) para reducción al circuito equivalente monofásico.
- `METHODOLOGIES/ACTIVE_RECALL.md` para distinguir signos de $Q$ inductivo vs. capacitivo.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Usar $S = V I$ (sin conjugar $I$) y obtener $Q$ negativo para carga inductiva | Ángulo de potencia invertido | Verificar $S = V I^*$ con $\vec{V}=100\angle 0^\circ$ y $\vec{I}=10\angle -30^\circ$ |
| `E2` | Multiplicar por $\sqrt{3}$ una tensión de línea que ya era de línea | Factor $\sqrt{3}$ aplicado dos veces | Etiquetar explícitamente cada dato como $V_L$ o $V_F$ desde el paso 1 |
| `E4` | Olvidar multiplicar por $a^2$ (o $1/a^2$) al referir impedancia del secundario al primario | Impedancia equivalente errónea por factor $a$ | Comprobar conservación de potencia aparente $I_2^2 Z_2 = I_1^2 Z_2'$ |

## 10. Ejercicios Progresivos
- **Nivel 1:** Impedancia equivalente, fasor de corriente y triángulo de potencias monofásico.
- **Nivel 2:** Corrección de factor de potencia de carga inductiva con capacitor paralelo (calculando $\mu\text{F}$ a $50/60\,\text{Hz}$).
- **Nivel 3:** Sistema trifásico balanceado con línea de transmisión impedante y cargas mixtas Y/$\Delta$.
- **Nivel 4:** Ensayos de vacío y cortocircuito en transformador para obtener circuito equivalente, regulación de tensión y eficiencia a carga parcial.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo trazabilidad RMS/pico, distinción línea/fase y unidades $\text{W}, \text{var}, \text{VA}$.
- **Prueba anti-memorización:** Preguntar por qué al corregir el factor de potencia de $0.75$ a $0.95$ en atraso disminuye la corriente de línea sin cambiar la potencia activa $P$ que consume el motor.

## 12. Aplicaciones Profesionales
- Sistemas eléctricos de potencia, subestaciones, accionamientos industriales, energías renovables e instalaciones eléctricas comerciales.

## 13. Bibliografía Verificable
- Alexander, C. K., & Sadiku, M. N. O. (2021). *Fundamentals of Electric Circuits* (7th ed.). McGraw-Hill (ISBN 978-1260226409).
- Chapman, S. J. (2012). *Electric Machinery Fundamentals* (5th ed.). McGraw-Hill (ISBN 978-0073529547).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/engineering/electrical-engineering/` (o `KNOWLEDGE/engineering/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para semiconductores, amplificadores y control electrónico → `skill_view("electronics")`.
- Para campo magnético y ley de Faraday desde física fundamental → `skill_view("electromagnetism")`.
