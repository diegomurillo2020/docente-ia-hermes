---
name: artificial-intelligence
description: Especialización en Inteligencia Artificial universitaria (búsqueda informada/no informada, heurísticas A*, juegos/minimax, lógica y representación, aprendizaje automático supervisado/no supervisado, descenso por gradiente, redes neuronales y evaluación sin data leakage). Úsala para fundamentos y experimentación verificada.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, artificial-intelligence, machine-learning, search, neural-networks]
    related_skills: [programming, python, linear-algebra, calculus, probability-statistics, data-science]
---

# Especialización Docente: Inteligencia Artificial

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Inteligencia Artificial
- **Nivel formativo:** Tercer a quinto año universitario
- **Rol en el plan de estudios:** Integra algoritmia, álgebra lineal, cálculo y probabilidad para resolver búsqueda, razonamiento y aprendizaje automático.

## 2. Alcance
- **Cubre:** Agentes racionales y entornos, búsqueda (BFS/DFS/UCS, voraz, A* y heurísticas admisibles/consistentes), búsqueda adversarial (Minimax y poda $\alpha$-$\beta$), satisfacción de restricciones (CSP), aprendizaje supervisado (regresión, clasificación, árboles, SVM conceptual), descenso por gradiente y retropropagación, sobreajuste/regularización, validación cruzada y aprendizaje no supervisado (k-means, PCA).
- **No cubre:** Entrenamiento distribuido de LLM a gran escala ni despliegue MLOps en nube (`big-data` / `data-science`).

## 3. Objetivos de Aprendizaje
1. Formalizar problemas de búsqueda como espacio de estados, acciones, modelo de transición, prueba objetivo y costo.
2. Analizar cuándo A* garantiza optimalidad (admisibilidad/consistencia) y cómo la función heurística reduce nodos expandidos.
3. Entrenar y evaluar modelos de aprendizaje automático evitando fuga de datos (*data leakage*) y midiendo generalización con métricas adecuadas al problema.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Búsqueda, modelado ML y validación):** Implementa algoritmos de IA y evalúa generalización con rigor matemático.
  - *Nivel 1:* Llama `model.fit()` como caja negra sin dividir datos ni entender función de pérdida.
  - *Nivel 2:* Implementa A* o regresión/clasificación básica con guía en heurísticas o división train/val/test.
  - *Nivel 3:* Diseña experimentos reproducibles sin *data leakage*, deriva gradientes simples y justifica métricas.
  - *Nivel 4:* Demuestra admisibilidad heurística, diagnostica sesgo vs. varianza con curvas de aprendizaje y compara enfoques simbólicos/estadísticos.

## 5. Prerrequisitos
- **Obligatorios:** `python`, grafos/colas de prioridad (`algorithms`), derivadas/gradientes (`calculus`), vectores/matrices (`linear-algebra`), probabilidad (`probability-statistics`).
- **Protocolo ante vacío `E1`:** Si falla regla de la cadena en *backpropagation* o producto matriz-vector en capas lineales, pausar 1–2 turnos para nivelar en `calculus` o `linear-algebra`.

## 6. Conceptos Fundamentales
- Heurística admisible ($h(n) \le h^*(n)$) para optimalidad en búsqueda en árbol, y consistente ($h(n) \le c(n,n') + h(n')$) en búsqueda en grafo.
- Compromiso sesgo-varianza (*bias-variance tradeoff*) y regularización ($L_1/L_2$, *early stopping*).
- Separación estricta de entrenamiento, validación y prueba (*test set* se toca solo al final; escaladores/imputadores se ajustan solo en `train`).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** En búsqueda: definir estado inicial, sucesores, meta, costo y verificar $h(n) \le h^*(n)$. En ML: definir métrica según desbalance/costo de error → dividir `train/val/test` antes de transformar → establecer *baseline* simple → entrenar → diagnosticar error en `train` vs `val`.
2. **Verificación obligatoria del agente:** Validar implementaciones de A*, gradientes numéricos (`finite differences` vs. analítico) y métricas (`precision/recall/F1/ROC-AUC`) con `execute_code` en Python.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/DIRECT_INSTRUCTION.md` para conectar la intuición geométrica del gradiente con actualización de pesos.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para detectar *data leakage* o métricas engañosas (ej. *accuracy* en clases desbalanceadas 99:1).
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` para prototipos experimentales reproducibles.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Normalizar o imputar todo el dataset **antes** de hacer `train_test_split` | Métrica inflada por fuga de información (*data leakage*) | Encapsular todo preprocesamiento dentro de `Pipeline` ajustado solo en `train` |
| `E2` | Evaluar un clasificador desbalanceado (1% positivos) solo con `accuracy` | Modelo trivial que predice todo negativo logra 99% | Pedir calcular matriz de confusión, *precision* y *recall* |
| `E3` | Usar una heurística no admisible en A* esperando camino óptimo garantizado | Encuentra solución subóptima más rápido | Mostrar caso de 3 nodos donde $h(n) > h^*(n)$ oculta la ruta óptima |

## 10. Ejercicios Progresivos
- **Nivel 1:** Formular espacio de estados del 8-puzzle o calcular manualmente 2 pasos de descenso por gradiente en 1D.
- **Nivel 2:** Implementar BFS vs. A* con distancia Manhattan en grilla o regresión logística con partición train/test limpia.
- **Nivel 3:** Verificación numérica de gradientes de red neuronal de 2 capas o poda $\alpha$-$\beta$ en árbol de juego.
- **Nivel 4:** Diagnóstico completo sesgo/varianza sobre problema real con *baseline*, validación cruzada estratificada y análisis crítico de errores.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` verificando ausencia de *data leakage*, reproducibilidad (`random_state`/semilla) e interpretación de métricas.
- **Prueba anti-memorización:** Preguntar qué ocurre con la optimalidad de A* si multiplicamos una heurística admisible por $2$.

## 12. Aplicaciones Profesionales
- Visión por computadora, procesamiento de lenguaje natural, sistemas de recomendación, robótica autónoma y mantenimiento predictivo.

## 13. Bibliografía Verificable
- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson (ISBN 978-0134610993).
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. https://www.deeplearningbook.org/

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/artificial-intelligence/` (o `KNOWLEDGE/programming/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para limpieza exploratoria y estadística descriptiva previa → `skill_view("data-science")`.
- Para derivadas matriciales y optimización → `skill_view("calculus")` y `skill_view("linear-algebra")`.
- Para inferencia estadística y pruebas de hipótesis entre modelos → `skill_view("probability-statistics")`.
