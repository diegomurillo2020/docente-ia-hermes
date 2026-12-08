---
name: linear-algebra
description: Especialización en Álgebra Lineal universitaria (sistemas lineales, eliminación gaussiana, matrices, determinantes, espacios vectoriales, independencia lineal, transformaciones lineales, autovalores/autovectores y ortogonalidad). Úsala para teoría vectorial y cálculo matricial verificado.
version: 1.0.0
metadata:
  hermes:
    tags: [mathematics, linear-algebra, matrices, vectors, eigenvalues]
    related_skills: [mathematics, algebra, calculus, artificial-intelligence, algorithms]
---

# Especialización Docente: Álgebra Lineal

## 1. Identificación de la Disciplina
- **Área académica:** Ciencias Básicas — Matemáticas
- **Subdisciplina:** Álgebra Lineal
- **Nivel formativo:** Primer / segundo año universitario
- **Rol en el plan de estudios:** Base estructural de sistemas de ecuaciones en ingeniería, análisis numérico, gráficos por computadora, robótica e inteligencia artificial.

## 2. Alcance
- **Cubre:** Sistemas de ecuaciones lineales (Gauss-Jordan), álgebra matricial e invertibilidad, determinantes, espacios y subespacios vectoriales ($\mathbb{R}^n$ y abstractos), base y dimensión, rango y nulidad, transformaciones lineales y matriz asociada, producto interno/Gram-Schmidt, mínimos cuadrados y diagonalización (autovalores/autovectores).
- **No cubre:** Análisis funcional en dimensión infinita ni álgebra abstracta de grupos/anillos.

## 3. Objetivos de Aprendizaje
1. Resolver e interpretar geométricamente sistemas lineales determinando existencia y unicidad de soluciones.
2. Analizar espacios vectoriales y transformaciones lineales mediante rango, núcleo, imagen y cambio de base.
3. Calcular e interpretar autovalores, autovectores y proyecciones ortogonales en problemas de ingeniería y datos.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Estructura lineal y operadores):** Conecta cálculo matricial con geometría de subespacios e invertibilidad.
  - *Nivel 1:* Multiplica matrices o reduce sistemas $2\times 2$ sin interpretar solución paramétrica ni rango.
  - *Nivel 2:* Ejecuta Gauss-Jordan, determinantes y autovalores $2\times 2$ con acompañamiento en interpretación.
  - *Nivel 3:* Resuelve sistemas con parámetros, verifica independencia/bases y diagonaliza de forma autónoma.
  - *Nivel 4:* Demuestra propiedades de subespacios, aplica Teorema Rango-Nulidad y modela sistemas dinámicos o mínimos cuadrados.

## 5. Prerrequisitos
- **Obligatorios:** Álgebra elemental y manipulación de ecuaciones (`algebra`).
- **Protocolo ante vacío `E1`:** Si confunde aritmética de fracciones en eliminación gaussiana o despeje de raíces polinomiales, reforzar puntualmente con `arithmetic`/`algebra`.

## 6. Conceptos Fundamentales
- Las cuatro subespacios fundamentales de una matriz $A$ (columna, fila, nulo, nulo izquierdo) y el Teorema Rango-Nulidad ($\text{rango}(A)+\text{nul}(A)=n$).
- Equivalencia de invertibilidad (determinante no nulo, rango completo, núcleo trivial).
- Significado geométrico de transformación lineal, proyección ortogonal $A^TA\hat{x}=A^Tb$ y diagonalización $A=PDP^{-1}$.

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Verificar compatibilidad de dimensiones → reducir a forma escalonada (RREF) antes de concluir sobre rango/independencia → comprobar $Ax = b$ o $Av = \lambda v$ por sustitución directa.
2. **Verificación obligatoria del agente:** Validar operaciones matriciales, determinantes, RREF, rangos y autovalores con `execute_code` usando `sympy` o `numpy.linalg`.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` combinando vista de filas (intersección) y vista de columnas (combinación lineal).
- `METHODOLOGIES/SOCRATIC_METHOD.md` para conectar propiedades equivalentes sin memorizarlas aisladas.
- `METHODOLOGIES/ADAPTIVE_LEARNING.md` usando ejemplos de gráficos, redes, circuitos o ML según carrera.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Asumir conmutatividad matricial ($AB = BA$) | Aplica $(A+B)^2 = A^2+2AB+B^2$ | Probar con dos matrices $2\times 2$ simples |
| `E2` | Confundir $A$ invertible con $A$ diagonalizable | Cree que todo determinante no nulo diagonaliza | Mostrar matriz de cizalla $\begin{pmatrix}1 & 1\\ 0 & 1\end{pmatrix}$ |
| `E3` | Tomar filas no nulas de $A$ original como base en vez de las filas o columnas pivote | Pierde correspondencia entre columnas originales y RREF | Recordar que operaciones de fila cambian espacio columna pero preservan relaciones de dependencia |

## 10. Ejercicios Progresivos
- **Nivel 1:** Producto matricial, inversa $2\times 2$ y reducción de sistema compatible determinado.
- **Nivel 2:** Sistema $3\times 3$ con parámetro $k$ (clasificar solución única / infinita / incompatible).
- **Nivel 3:** Subespacio generado, base de núcleo/imagen, Gram-Schmidt o diagonalización $3\times 3$.
- **Nivel 4:** Mínimos cuadrados sobre datos reales, demostración de ortogonalidad o estabilidad de sistema $x_{k+1}=Ax_k$.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` priorizando interpretación geométrica/estructural además de cuentas correctas.
- **Prueba anti-memorización:** Preguntar qué cambia en $\ker(A)$ y $\operatorname{Im}(A)$ cuando una columna de $A$ es combinación lineal de las anteriores.

## 12. Aplicaciones Profesionales
- Análisis nodal de circuitos (`electronics`), FEM y análisis estructural (`civil-engineering`, `mechanical-engineering`), PCA, embeddings y redes neuronales (`artificial-intelligence`, `data-science`).

## 13. Bibliografía Verificable
- Strang, G. (2023). *Introduction to Linear Algebra* (6th ed.). Wellesley-Cambridge Press (ISBN 978-1733146678).
- Lay, D. C., Lay, S. R., & McDonald, J. J. (2016). *Linear Algebra and Its Applications* (5th ed.). Pearson.

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/mathematics/linear-algebra/` (o `KNOWLEDGE/mathematics/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para optimización con gradientes/hessianos → combinar con `skill_view("calculus")`.
- Para implementación eficiente de matrices o ML → combinar con `skill_view("python")` o `skill_view("artificial-intelligence")`.
