# Mecanismos Competitivos en Química Orgánica: $S_N1$, $S_N2$, $E1$ y $E2$

## 1. Nombre y Definición
- **Tema:** Sustitución nucleofílica ($S_N1, S_N2$) y eliminación ($\beta$-eliminación $E1, E2$) en haloalcanos y sustratos con grupo saliente.
- **Definiciones formales:**
  - **$S_N2$ (bimolecular concertada):** Ataque nucleofílico por la cara posterior simultáneo a la salida del grupo saliente ($v = k[\text{Sustrato}][\text{Nu}]$), con inversión de configuración.
  - **$S_N1$ (unimolecular por carbocatión):** Disociación lenta del grupo saliente seguida de ataque rápido al carbocatión plano ($v = k[\text{Sustrato}]$), con racemización parcial.
  - **$E2$ (eliminación concertada):** Abstracción de un protón $\beta$ anti-periplanar simultánea a formación de enlace $\pi$ y salida del grupo saliente ($v = k[\text{Sustrato}][\text{Base}]$).
  - **$E1$ (eliminación vía carbocatión):** Misma etapa lenta que $S_N1$, seguida de pérdida de $\text{H}^+$ para formar alqueno.

## 2. Objetivos de Aprendizaje
1. Predecir qué mecanismo domina evaluando conjuntamente sustrato ($1^\circ/2^\circ/3^\circ$), fuerza nucleofílica/básica, disolvente y temperatura.
2. Representar cada paso con flechas curvas electrónicamente válidas respetando la regla del octeto y cargas formales.
3. Determinar la regioselectividad (Zaitsev vs. Hofmann) y estereoselectividad ($E/Z$, inversión de Walden) del producto mayoritario.

## 3. Prerrequisitos
- Hibridación, cargas formales, resonancia y configuración $R/S$ (`skills/chemistry/organic-chemistry/SKILL.md`).
- Acidez-basicidad y estabilidad de intermediarios.

## 4. Desarrollo Conceptual
En lugar de memorizar decenas de reacciones aisladas, la competencia entre sustitución y eliminación se resuelve analizando cuatro variables físicas:
1. **Impedimento estérico del sustrato:** Un carbono $3^\circ$ bloquea completamente el ataque posterior $S_N2$, pero estabiliza carbocationes ($S_N1/E1$) por hiperconjugación; un sustrato primario sin ramificación $\beta$ favorece $S_N2$ (salvo con base muy voluminosa).
2. **Reactivo (Nucleófilo vs. Base):** Bases fuertes y poco impedidas ($\text{NaOEt}, \text{NaOH}$) atacan sustratos $2^\circ/3^\circ$ por $E2$; nucleófilos débiles neutros ($\text{H}_2\text{O}, \text{CH}_3\text{OH}$) esperan a que salga el grupo saliente ($S_N1/E1$ vía solvólisis). Nucleófilos fuertes poco básicos ($\text{I}^-, \text{RS}^-, \text{CN}^-, \text{N}_3^-$) prefieren sustitución $S_N2$ en sustratos $1^\circ/2^\circ$.
3. **Disolvente:** Polar **aprótico** (DMSO, acetona, DMF) deja libre al nucleófilo aniónico acelerando $S_N2$; polar **prótico** ($\text{H}_2\text{O}, \text{ROH}$) solvata aniones pero estabiliza iones de transición en $S_N1/E1$.

## 5. Fundamento Matemático o Científico
- **Ley cinética y molecularidad:**
  - Concertados ($S_N2, E2$): segundo orden global ($k[\text{RX}][\text{Reactivo}]$), sin intermediario carbocatión (sin transposiciones).
  - Paso a paso ($S_N1, E1$): primer orden ($k[\text{RX}]$), paso determinante es ruptura del enlace $\text{C}-\text{X}$; posibles transposiciones de hidruro ($1,2$-H) o metilo ($1,2$-$\text{CH}_3$) hacia carbocatión más estable.
- **Regla estereoquímica clave de $E2$:** El protón $\beta$ eliminado y el grupo saliente deben poder adoptar conformación **anti-periplanar** ($180^\circ$) para solapamiento $\pi$.
- **Regioselectividad:** Bases pequeñas ($\text{EtO}^-$) favorecen alqueno más sustituido (**Zaitsev**); bases estéricamente impedidas ($\text{KO}t\text{Bu}$) favorecen el menos sustituido (**Hofmann**).

## 6. Ejemplos Resueltos
### Ejemplo 1 — Competencia en sustrato secundario con nucleófilo fuerte vs. base fuerte
Predice el producto mayoritario al tratar $(R)$-2-bromobutano con: (a) $\text{NaCN}$ en DMSO; (b) $\text{NaOEt}$ en etanol con calentamiento.

1. **Caso (a): $\text{NaCN}$ en DMSO.**
   - Sustrato: secundario ($2^\circ$). Reactivo: $\text{CN}^-$ es **buen nucleófilo y base débil**. Disolvente: polar aprótico (DMSO).
   - Mecanismo dominante: **$S_N2$** con inversión de configuración en el centro quiral.
   - Producto: $(S)$-2-metilbutanonitrilo. *(No hay carbocatión ni transposición).*
2. **Caso (b): $\text{NaOEt}$ en $\text{EtOH}$, calor.**
   - Sustrato: $2^\circ$. Reactivo: $\text{EtO}^-$ es **base fuerte no impedida**. El calor favorece entropía de eliminación ($\Delta G = \Delta H - T\Delta S$).
   - Mecanismo dominante: **$E2$** siguiendo regla de Zaitsev.
   - Producto mayoritario: $(E)$-but-2-eno (más estable que $(Z)$-but-2-eno y but-1-eno).

### Ejemplo 2 — Solvólisis en sustrato secundario con transposición de hidruro
Al calentar 2-bromo-3-metilbutano en metanol ($\text{CH}_3\text{OH}$), explica por qué se obtiene principalmente el éter metílico sustituido en C3 en lugar de C2.

1. **Reactivo y medio:** $\text{CH}_3\text{OH}$ es nucleófilo/base débil y disolvente polar prótico $\implies$ mecanismo **$S_N1$** (junto con algo de $E1$).
2. **Paso 1:** Salida de $\text{Br}^-$ forma un **carbocatión secundario** en C2.
3. **Paso 2 (Transposición $1,2$-hidruro):** El hidrógeno unido al carbono terciario vecino C3 migra con su par de electrones hacia C2, generando un **carbocatión terciario** mucho más estable en C3.
4. **Paso 3:** Ataque del metanol sobre C3 y desprotonación posterior produce **2-metoxi-2-metilbutano** como producto mayoritario de sustitución.

## 7. Aplicaciones Reales
- **Síntesis farmacéutica y polímeros:** Control estereoquímico en preparación de intermediarios quirales e insaturaciones de monómeros.
- **Ingeniería química:** Selección de disolventes industriales para minimizar subproductos de eliminación no deseados.

## 8. Ejercicios de Dificultad Progresiva
- **Nivel 1 (Básico):** Ordena por velocidad creciente frente a $S_N2$: bromuro de *terc*-butilo, bromometano, 2-bromopropano, 1-bromopropano. *(Clave: *terc*-butilo $\ll$ 2-bromopropano $<$ 1-bromopropano $<$ bromometano).*
- **Nivel 2 (Intermedio):** Predice producto mayoritario al tratar 1-bromo-1-metilciclohexano con $\text{KO}t\text{Bu}$ vs. $\text{NaOEt}$. *(Clave: $\text{KO}t\text{Bu} \to$ metilenciclohexano [Hofmann]; $\text{NaOEt} \to$ 1-metilciclohexeno [Zaitsev]).*
- **Nivel 3 (Autónomo):** Determina qué producto $E2$ se forma exclusivamente a partir de *cis*-1-bromo-2-metilciclohexano al reaccionar con $\text{NaOEt}$ (considera silla y condición anti-periplanar axial). *(Criterio: Br axial deja único H $\beta$ axial en C6 $\implies$ 3-metilciclohexeno, NO 1-metilciclohexeno).*
- **Nivel 4 (Reto / Transferencia):** Propón condiciones ($S_N2$) para convertir $(S)$-2-cloropentano en $(S)$-pentan-2-tiol evitando racemización o eliminación excesiva. *(Criterio: requiere doble inversión vía dos $S_N2$ secuenciales o verificar estereoquímica).*

## 9. Errores y Confusiones Frecuentes
- **Error 1 (`E1` — Carbono pentavalente):** Dibujar el ataque del nucleófilo en $S_N2$ sin la flecha simultánea de salida del grupo saliente.
- **Error 2 (`E2` — Olvidar inversión o requisito anti-periplanar):** Asumir siempre producto Zaitsev en anillos ciclohexánicos sin comprobar si existe un hidrógeno $\beta$ *trans*-diaxial respecto al grupo saliente.

## 10. Bibliografía Verificable
- McMurry, J. (2023). *Organic Chemistry* (10th ed.). OpenStax / Rice University (ISBN 978-1711471853).
- Klein, D. R. (2024). *Organic Chemistry* (5th ed.). Wiley (ISBN 978-1394189373).
