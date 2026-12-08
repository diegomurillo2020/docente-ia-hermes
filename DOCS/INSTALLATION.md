# INSTALLATION.md — Guía de Instalación, Dependencias y Actualización de SAIA-HERMES

Esta guía detalla cómo instalar, vincular, verificar y actualizar **SAIA-HERMES** sobre **Hermes Agent (`v0.19.0` o compatible)** en Linux mediante CLI local, manteniendo completamente aislada tu configuración personal previa de Hermes.

---

## 1. Requisitos y Dependencias

### Obligatorios
- **Hermes Agent CLI:** `v0.19.0` o superior (`hermes` disponible en `$PATH`, o en `~/hermes-agent/venv/bin/hermes`).
- **Python:** `3.10+` (verificado localmente `3.13.5` en el entorno virtual de Hermes).
- **Git:** Para control de versiones y actualizaciones del repositorio.
- **Proveedor LLM compatible en Hermes:** Proveedor cloud (ej. `kimi-coding`, `gemini`, `anthropic`, `openrouter`) **o** servidor local (`ollama`).

### Opcionales recomendados (verificación técnica en `execute_code` / `terminal`)
- **Compilador C++ (`g++`):** Para compilar y verificar prácticas en `skills/programming/cpp/SKILL.md` (verificado localmente `g++ 14.2.0`).
- **Librerías científicas Python (`numpy`, `sympy`, `scipy`):** La librería estándar (`math`, `cmath`, `fractions`, `decimal`, `statistics`, `sqlite3`, `ipaddress`) funciona sin paquetes extra; si deseas verificación simbólica y álgebra matricial avanzada en el entorno donde corre `execute_code`:
  ```bash
  # Opcional: instalar en el Python del sistema o del entorno que uses con terminal
  pip install numpy sympy scipy
  ```

---

## 2. Ubicación de Archivos (Mapa Repositorio ↔ Perfil Hermes)

| Componente | Ruta en este repositorio | Dónde lo busca Hermes (`v0.19.0`) |
|---|---|---|
| Identidad | `./SOUL.md` | `$HERMES_HOME/SOUL.md` (enlace simbólico recomendado) |
| Orquestador | `./AGENTS.md` | Directorio de trabajo actual (`cwd`) al lanzar `hermes` |
| Núcleo docente | `./CORE/*.md` | Lectura bajo demanda (`read_file`) desde `cwd` |
| Metodologías | `./METHODOLOGIES/*.md` | Lectura bajo demanda (`read_file`) desde `cwd` |
| Especializaciones | `./skills/**/SKILL.md` | `skills.external_dirs` en `$HERMES_HOME/config.yaml` |
| Conocimientos | `./KNOWLEDGE/**` | Búsqueda dirigida (`search_files` + `read_file`) |
| Estado longitudinal | `./STUDENT_STATE/*.md` | Lectura/edición (`read_file` / `patch`) en el repo |
| Memoria rápida | `./STUDENT_STATE/USER.md`, `MEMORY.md` | `$HERMES_HOME/memories/USER.md` y `MEMORY.md` |

> **Regla crítica de carga:** **No** crees un archivo `.hermes.md` ni `HERMES.md` en la raíz del repositorio; en `Hermes v0.19.0`, `.hermes.md` tiene prioridad absoluta sobre `AGENTS.md` e impediría que `AGENTS.md` se cargue.

---

## 3. Instalación Paso a Paso (Perfil Aislado `saia-hermes`)

### Opción rápida (script automatizado)
Desde la raíz del repositorio clonado (por ejemplo `~/saia-hermes`):
```bash
bash scripts/setup_hermes_profile.sh
```

### Opción manual paso a paso
1. **Crear el perfil aislado sin mezclar skills genéricas previas:**
   ```bash
   hermes profile create saia-hermes --no-skills \
     --description "SAIA-HERMES: Segundo docente universitario adaptativo y por competencias"
   ```
2. **Enlazar `SOUL.md` y sembrar memoria inicial compatible:**
   ```bash
   REPO_DIR="$(pwd)"
   ln -sf "$REPO_DIR/SOUL.md" "$HOME/.hermes/profiles/saia-hermes/SOUL.md"
   cp "$REPO_DIR/STUDENT_STATE/USER.md" "$HOME/.hermes/profiles/saia-hermes/memories/USER.md"
   cp "$REPO_DIR/STUDENT_STATE/MEMORY.md" "$HOME/.hermes/profiles/saia-hermes/memories/MEMORY.md"
   ```
3. **Configurar `config.yaml` y credenciales del proveedor** según [HERMES_CONFIGURATION.md](./HERMES_CONFIGURATION.md).
4. **Iniciar sesión docente siempre desde la raíz del repositorio:**
   ```bash
   cd "$REPO_DIR"
   saia-hermes chat
   ```

---

## 4. Verificación Posterior a la Instalación

Ejecuta dentro de la carpeta del repositorio:
```bash
saia-hermes status
saia-hermes doctor
```
Comprueba que:
- El modelo y proveedor estén autenticados (`✓`).
- `skills.external_dirs` apunte a `<ruta-del-repositorio>/skills` (`41` skills detectadas).
- `SOUL.md` sea un enlace válido al archivo del repositorio.

---

## 5. Procedimiento de Actualización

1. **Actualizar Hermes Agent:**
   ```bash
   hermes update
   ```
2. **Actualizar el repositorio SAIA-HERMES sin sobrescribir progreso del estudiante:**
   - Si modificaste archivos en `STUDENT_STATE/`, haz commit local o resguarda `STUDENT_STATE/` antes de `git pull`:
     ```bash
     git status
     git pull --rebase
     ```
   - Si cambiaste `SOUL.md` mediante enlace simbólico (`ln -sf`), la actualización se refleja automáticamente en el perfil `saia-hermes`.
   - Nunca sobrescribas `$HOME/.hermes/profiles/saia-hermes/memories/` con las plantillas iniciales si ya tienes sesiones activas registradas.
