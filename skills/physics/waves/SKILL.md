---
name: waves
description: Especialización en Oscilaciones, Ondas Mecánicas, Acústica y Óptica (MAS, péndulo, resonancia, ecuación de onda, ondas estacionarias, efecto Doppler, interferencia, difracción y óptica geométrica). Úsala para análisis armónico, fasores y fenómenos ondulatorios.
version: 1.0.0
metadata:
  hermes:
    tags: [physics, waves, oscillations, acoustics, optics]
    related_skills: [physics, mechanics, electromagnetism, calculus, algebra]
---

# Especialización Docente: Oscilaciones, Ondas y Óptica

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Física
- **Subdisciplina:** Oscilaciones, Ondas y Óptica
- **Nivel formativo:** Primer / segundo año universitario
- **Rol en el plan de estudios:** Puente conceptual entre mecánica/electromagnetismo y comunicaciones, procesamiento de señales, acústica e instrumentación óptica.

## 2. Alcance
- **Cubre:** Movimiento armónico simple (MAS), oscilaciones amortiguadas y forzadas (resonancia), ondas viajeras transversales/longitudinales, ecuación de onda, potencia e intensidad (decibelios), superposición, ondas estacionarias en cuerdas y tubos, efecto Doppler, óptica geométrica (reflexión, refracción, Snell, lentes/espejos) y óptica física básica (interferencia de doble rendija y difracción).
- **No cubre:** Análisis de Fourier avanzado de señales digitales ni óptica cuántica/láser avanzada.

## 3. Objetivos de Aprendizaje
1. Relacionar la ecuación diferencial del MAS ($\ddot{x} + \omega^2 x = 0$) con frecuencia, periodo, fase inicial y conservación de energía.
2. Distinguir velocidad de propagación de la onda (fijada por el medio) de velocidad transversal de las partículas del medio.
3. Analizar interferencia constructiva/destructiva y modos normales a partir de condiciones de contorno y diferencia de camino óptico/fase.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Análisis ondulatorio y óptico):** Modela osciladores, ondas estacionarias y sistemas ópticos con rigor de fase y unidades.
  - *Nivel 1:* Aplica $v = \lambda f$ mecánicamente confundiendo frecuencia con velocidad de partícula.
  - *Nivel 2:* Determina parámetros de onda $y(x,t)$ o imagen en lente única con guía en signos.
  - *Nivel 3:* Resuelve ondas estacionarias, Doppler e interferencia de rendijas verificando condiciones de contorno.
  - *Nivel 4:* Modela resonancia, pulsaciones o sistemas multi-lente/óptica ondulatoria justificando aproximaciones paraxiales y de campo lejano.

## 5. Prerrequisitos
- **Obligatorios:** Funciones trigonométricas y ángulos en radianes (`algebra`), derivadas de seno/coseno (`calculus`), leyes de Newton y energía (`mechanics`).
- **Protocolo ante vacío `E1`:** Si evalúa $\sin(\omega t)$ en grados en lugar de radianes o confunde $\omega$ ($\text{rad/s}$) con $f$ ($\text{Hz}$), corregir de inmediato el análisis dimensional antes de operar.

## 6. Conceptos Fundamentales
- Función de onda viajera $y(x,t) = A\cos(kx \mp \omega t + \phi)$ (signo $-$ hacia $+x$, signo $+$ hacia $-x$).
- Velocidad de onda dependiente del medio (ej. $v=\sqrt{T/\mu}$ en cuerda) vs. frecuencia fijada por la fuente.
- Condición de diferencia de fase $\Delta \phi = \frac{2\pi}{\lambda}\Delta r$ y cambio de fase $\pi$ por reflexión en medio más denso / extremo fijo.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Identificar si es oscilador puntual o campo ondulatorio $y(x,t)$ → verificar ángulos en radianes → comprobar condiciones de contorno (extremo fijo/libre, tubo abierto/cerrado) o convención de signos en lentes/espejos → evaluar → comprobar límites físicos ($k=\frac{2\pi}{\lambda}$, $\omega=2\pi f$, velocidad máxima $v_{\max}=\omega A$).
2. **Verificación obligatoria del agente:** Validar cálculos trigonométricos, frecuencias armónicas, posiciones de imagen y patrones de interferencia mediante `execute_code` en Python (`math`, `numpy`).

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para separar movimiento del medio vs. propagación del pulso.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para deducir modos estacionarios desde nodos/antinodos en extremos.
- `METHODOLOGIES/ACTIVE_RECALL.md` para convenciones de signos en lentes/espejos y cambio de fase al reflejarse.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Creer que al aumentar la frecuencia de una fuente aumenta la velocidad de la onda en el mismo medio | Cambia $v$ al duplicar $f$ en cuerda de tensión fija | Recordar que $v$ depende del **medio** ($T, \mu$); al subir $f$, disminuye $\lambda$ |
| `E2` | Confundir $y(x,t) = A\sin(kx+\omega t)$ como onda hacia $+x$ | Invierte sentido de propagación | Pedir seguir una cresta fija ($kx+\omega t = \text{cte} \implies dx/dt = -\omega/k < 0$) |
| `E4` | Usar grados en $\omega t$ o en derivada $\frac{d}{dt}\sin(\omega t)$ | Omite factor $\omega$ o mezcla $^\circ$ con rad | Comprobar que argumento de $\sin/\cos$ sea adimensional en radianes |

## 10. Ejercicios Progresivos
- **Nivel 1:** Extraer $A, \lambda, f, v$ desde una ecuación de onda dada $y(x,t)$ o hallar distancia focal con fórmula de lentes delgadas.
- **Nivel 2:** Frecuencias fundamentales y armónicos en cuerda tensa o tubo sonoro semiabierto; cálculo de nivel en decibelios ($\text{dB}$).
- **Nivel 3:** Efecto Doppler con fuente y observador móviles (verificando dirección de acercamiento/alejamiento) o interferencia de Young con cambio de medio.
- **Nivel 4:** Análisis de pulsaciones, interferencia en película delgada con inversión de fase $\pi$ y combinación con energía de oscilador acoplado.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` exigiendo coherencia de fase, radianes y trazado cualitativo de rayos o nodos.
- **Prueba anti-memorización:** Preguntar qué cambia en los armónicos permitidos de un tubo de órgano cuando se tapa uno de sus extremos.

## 12. Aplicaciones Profesionales
- Acústica arquitectónica, telecomunicaciones y guías de onda (`electronics`), interferometría láser, espectroscopía y ensayos no destructivos por ultrasonido.

## 13. Bibliografía Verificable
- Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson (ISBN 978-0135216736).
- Ling, S. J., Sanny, J., & Moebs, W. (OpenStax). *University Physics Volume 1 & Volume 3*. Rice University (ISBN 978-1947172203 / 978-1947172227).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/physics/waves/` (o `KNOWLEDGE/physics/`) con `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Si el fenómeno involucra espectro electromagnético o leyes de Maxwell → combinar con `skill_view("electromagnetism")`.
- Si el problema trata resortes acoplados con fuerzas y colisiones previas → combinar con `skill_view("mechanics")`.
