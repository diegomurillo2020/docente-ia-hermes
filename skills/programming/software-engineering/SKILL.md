---
name: software-engineering
description: Especialización en Ingeniería de Software universitaria (ciclo de vida, requisitos, arquitectura modular, principios SOLID y patrones de diseño, control de versiones Git, pruebas automatizadas, CI/CD y calidad/mantenibilidad). Úsala para diseño de sistemas y proyectos académicos.
version: 1.0.0
metadata:
  hermes:
    tags: [programming, software-engineering, architecture, testing, git]
    related_skills: [programming, databases, systems-engineering, informatics-engineering]
---

# Especialización Docente: Ingeniería de Software

## 1. Identificación de la Disciplina
- **Área académica:** Computación y Tecnología
- **Subdisciplina:** Ingeniería de Software
- **Nivel formativo:** Tercer a quinto año universitario
- **Rol en el plan de estudios:** Integra programación, bases de datos, requisitos y gestión de proyectos para construir software confiable, mantenible y verificable en equipo.

## 2. Alcance
- **Cubre:** Procesos de desarrollo (iterativo, ágil, cascada contextualizada), ingeniería de requisitos (funcionales/no funcionales, casos de uso/historias con criterios de aceptación), modelado UML útil (clases, secuencia, componentes), modularidad (acoplamiento/cohesión), principios SOLID y patrones de diseño clave, pirámide de pruebas (unitarias, integración, E2E), refactorización, control de versiones Git y revisión de código.
- **No cubre:** Gestión empresarial ERP completa (`systems-engineering`) ni sintaxis elemental de bucles (`programming-fundamentals`).

## 3. Objetivos de Aprendizaje
1. Redactar requisitos verificables y trazar cada componente arquitectónico hacia esos requisitos.
2. Evaluar diseños orientados a objetos o modulares mediante métricas cualitativas de cohesión, acoplamiento y testabilidad.
3. Aplicar flujos reproducibles de pruebas automatizadas y Git sin romper contratos ni introducir deuda técnica innecesaria.

## 4. Competencias (Escala SAIA-HERMES 0–4)
- **C1 (Diseño arquitectónico y calidad):** Estructura sistemas modulares probados, trazables y mantenibles.
  - *Nivel 1:* Codifica sin requisitos claros; mezcla UI, lógica de negocio y SQL en un solo archivo.
  - *Nivel 2:* Separa capas básicas y escribe pruebas simples con guía en casos negativos.
  - *Nivel 3:* Diseña módulos con bajo acoplamiento, requisitos trazables y pruebas automatizadas autónomamente.
  - *Nivel 4:* Justifica *trade-offs* arquitectónicos (monolito modular vs. servicios), aplica patrones sin sobreingeniería y lidera refactorización segura.

## 5. Prerrequisitos
- **Obligatorios:** Programación modular/POO (`python` o `cpp`), modelado de datos (`databases`).
- **Protocolo ante vacío `E1`:** Si confunde herencia con composición o no domina clases/interfaces, reforzar un turno con ejemplo concreto en `python` o `cpp`.

## 6. Conceptos Fundamentales
- **Alta cohesión y bajo acoplamiento** como principio rector por encima de cualquier patrón de moda.
- Separación de responsabilidades (*SoC*) e inversión de dependencias para habilitar pruebas unitarias con *mocks/fakes*.
- Requisitos no funcionales medibles (latencia, disponibilidad, seguridad, mantenibilidad) vs. deseos vagos (*"que sea rápido"*).

## 7. Procedimientos de Resolución y Verificación
1. **Secuencia estándar:** Clarificar requisitos y restricciones no funcionales → definir límites de módulos e interfaces (contratos) → evaluar riesgos y acoplamientos → escribir casos de prueba desde criterios de aceptación → implementar y refactorizar verificando que las pruebas sigan pasando.
2. **Verificación obligatoria del agente:** Cuando se diseñen o revisen componentes y pruebas en Python/Node/C++, validar ejecución real de tests (`pytest`, `unittest`, `npm test` vía `execute_code`/`terminal`) y evitar proponer patrones injustificados.

## 8. Metodologías de Enseñanza Prioritarias
- `METHODOLOGIES/PROJECT_BASED_LEARNING.md` por hitos verificables en proyectos de cátedra o tesis.
- `METHODOLOGIES/SOCRATIC_METHOD.md` para cuestionar sobreingeniería o violaciones de acoplamiento.
- `METHODOLOGIES/RUBRICS.md` para revisar entregables de arquitectura y código.

## 9. Errores Frecuentes (`E1`–`E5`)
| Código | Error frecuente | Cómo detectarlo | Intervención correctiva |
|---|---|---|---|
| `E2` | Sobreingeniería prematura (aplicar 6 patrones y microservicios a un CRUD simple) | Complejidad accidental sin requisito que la justifique | Preguntar qué requisito concreto falla con un diseño modular simple |
| `E3` | Redactar requisitos ambiguos e intestables (*"el sistema será intuitivo y seguro"*) | No se puede escribir una prueba pasa/falla | Exigir métrica verificable o criterio de aceptación observable |
| `E2` | Probar solo el camino feliz (*happy path*) en tests unitarios | Cobertura superficial que oculta fallos de borde y concurrencia | Exigir al menos 1 caso límite y 1 caso de error esperado por función |

## 10. Ejercicios Progresivos
- **Nivel 1:** Convertir requerimientos vagos en historias/requisitos verificables con criterios de aceptación.
- **Nivel 2:** Refactorizar un módulo acoplado separando dominio de persistencia/UI e incluyendo pruebas unitarias.
- **Nivel 3:** Diseñar arquitectura de capas/hexagonal básica + diagramas UML de clases/secuencia coherentes para un sistema universitario.
- **Nivel 4:** Análisis comparativo de *trade-offs* arquitectónicos (consistencia, escalabilidad, mantenibilidad) y estrategia completa de pruebas y CI.

## 11. Evaluación
- Rúbrica de `METHODOLOGIES/RUBRICS.md` evaluando trazabilidad requisito → diseño → prueba y ausencia de complejidad injustificada.
- **Prueba anti-memorización:** Pedir explicar por qué favorecer composición sobre herencia en un ejemplo concreto de cambio de comportamiento en tiempo de ejecución.

## 12. Aplicaciones Profesionales
- Arquitectura de sistemas empresariales, liderazgo técnico, aseguramiento de calidad (QA), DevOps y desarrollo de tesis de ingeniería de software/sistemas.

## 13. Bibliografía Verificable
- Sommerville, I. (2015). *Software Engineering* (10th ed.). Pearson (ISBN 978-0133943030).
- Martin, R. C. (2017). *Clean Architecture: A Craftsman's Guide to Software Structure and Design*. Prentice Hall (ISBN 978-0134494166).

## 14. Referencias a Documentos de Conocimiento (`KNOWLEDGE/`)
- Consultar `KNOWLEDGE/programming/software-engineering/` (o `KNOWLEDGE/programming/`) mediante `search_files` y `read_file`.

## 15. Criterios para Solicitar Otras Especializaciones
- Para esquema relacional e integridad transaccional → `skill_view("databases")`.
- Para visión sistémica organizacional o gestión TI → `skill_view("systems-engineering")` o `skill_view("informatics-engineering")`.
