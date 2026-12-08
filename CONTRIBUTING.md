# Contribuir a SAIA-HERMES / Contributing Guide

¡Gracias por tu interés en mejorar **SAIA-HERMES**! Toda contribución orientada a ampliar disciplinas universitarias, verificar ejercicios, mejorar estrategias pedagógicas o traducir documentación es bienvenida.

---

## Formas de contribuir

1. **Agregar una nueva materia (`SKILL.md`):**
   - Usa [skills/_TEMPLATE_SKILL.md](./skills/_TEMPLATE_SKILL.md) como base.
   - Ubícala en `skills/<area>/<materia>/SKILL.md` (por ejemplo, `skills/economics/macroeconomics/SKILL.md`).
   - El campo YAML `name` debe ser único, en minúsculas con guiones y `≤ 64` caracteres; `description` debe tener `≤ 1024` caracteres.
2. **Agregar un documento pilar en `KNOWLEDGE/`:**
   - Usa [KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md](./KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md).
   - Verifica matemáticamente o por código todos los ejemplos resueltos.
   - Enlázalo en [KNOWLEDGE/INDEX.md](./KNOWLEDGE/INDEX.md).
3. **Mejorar documentación o traducciones:**
   - Mejora [README.md](./README.md), [README.en.md](./README.en.md) o las guías en [DOCS/INSTALLATION.md](./DOCS/INSTALLATION.md).
4. **Reportar errores o proponer casos de prueba:**
   - Agrega o reporta casos reproducibles alineados con [TESTS/TEST_CASES.md](./TESTS/TEST_CASES.md).

---

## Reglas de calidad antes de enviar un Pull Request

1. **Cero secretos o rutas personales:** No incluyas archivos `.env`, claves API ni rutas absolutas de tu máquina (como `/home/usuario/...`).
2. **No crees `.hermes.md` ni `HERMES.md` en la raíz:** En `Hermes v0.19.0` tienen precedencia sobre [AGENTS.md](./AGENTS.md) y romperían la orquestación.
3. **Preserva la política docente:** Ninguna contribución debe debilitar los principios de integridad académica ni los disparadores de supervisión humana (`H1–H6`) definidos en [CORE/DOCENT_POLICY.md](./CORE/DOCENT_POLICY.md) y [CORE/HUMAN_SUPERVISION.md](./CORE/HUMAN_SUPERVISION.md).
4. **Verifica antes de hacer commit:**
   - Todos los enlaces relativos Markdown funcionan (sin enlaces rotos).
   - Ningún archivo `.md` está vacío.
   - Si modificaste `skills/`, verifica unicidad y límites del frontmatter (`name` y `description`).
   - Si modificaste scripts `.sh`, ejecuta `bash -n <script>.sh`.

---

## Flujo recomendado de Git

```bash
git checkout -b feat/nombre-de-tu-aporte
# Realiza tus cambios y verifica enlaces/sintaxis
git add .
git commit -m "feat: add <materia> skill"
git push -u origin feat/nombre-de-tu-aporte
```

Luego abre un **Pull Request** describiendo qué problema resuelve o qué materia nueva añade.
