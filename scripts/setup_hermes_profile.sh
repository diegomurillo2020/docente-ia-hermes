#!/usr/bin/env bash
set -euo pipefail

# Script idempotente y portable para crear y vincular el perfil aislado
# `saia-hermes` en Hermes Agent (>= v0.19.0) sin alterar el perfil por defecto (~/.hermes).

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROFILE_NAME="${PROFILE_NAME:-saia-hermes}"
PROFILE_DIR="$HOME/.hermes/profiles/$PROFILE_NAME"

# Autodetección portable del binario `hermes`
if [[ -n "${HERMES_BIN:-}" && -x "$HERMES_BIN" ]]; then
  :
elif command -v hermes >/dev/null 2>&1; then
  HERMES_BIN="$(command -v hermes)"
elif [[ -x "$HOME/hermes-agent/venv/bin/hermes" ]]; then
  HERMES_BIN="$HOME/hermes-agent/venv/bin/hermes"
elif [[ -x "$HOME/.local/bin/hermes" ]]; then
  HERMES_BIN="$HOME/.local/bin/hermes"
else
  echo "Error: no se encontró 'hermes' en PATH ni en ~/hermes-agent/venv/bin/hermes." >&2
  echo "Instala primero Hermes Agent desde: https://github.com/NousResearch/hermes-agent" >&2
  exit 1
fi

# Asegurar acceso directo desde ~/.local/bin para que el wrapper `saia-hermes` funcione
mkdir -p "$HOME/.local/bin"
if ! command -v hermes >/dev/null 2>&1; then
  ln -sf "$HERMES_BIN" "$HOME/.local/bin/hermes"
fi

if [[ ! -d "$PROFILE_DIR" ]]; then
  echo "Creando perfil aislado '$PROFILE_NAME'..."
  "$HERMES_BIN" profile create "$PROFILE_NAME" --no-skills \
    --description "SAIA-HERMES: Segundo docente universitario adaptativo y por competencias"
else
  echo "El perfil '$PROFILE_NAME' ya existe en $PROFILE_DIR (se conservarán sesiones y memoria previas)."
fi

mkdir -p "$PROFILE_DIR/memories"

# Enlace simbólico de SOUL.md hacia la fuente maestra del repositorio
ln -sf "$REPO_DIR/SOUL.md" "$PROFILE_DIR/SOUL.md"

# Sembrar USER.md y MEMORY.md solo si no existen aún (para no borrar historial vivo)
if [[ ! -s "$PROFILE_DIR/memories/USER.md" ]]; then
  cp "$REPO_DIR/STUDENT_STATE/USER.md" "$PROFILE_DIR/memories/USER.md"
fi
if [[ ! -s "$PROFILE_DIR/memories/MEMORY.md" ]]; then
  cp "$REPO_DIR/STUDENT_STATE/MEMORY.md" "$PROFILE_DIR/memories/MEMORY.md"
fi

# Sembrar plantilla comentada de API keys en .env si no existe
if [[ ! -f "$PROFILE_DIR/.env" ]]; then
  cp "$REPO_DIR/scripts/saia-hermes.env.example" "$PROFILE_DIR/.env"
  chmod 600 "$PROFILE_DIR/.env"
elif ! grep -q "ANTHROPIC_API_KEY" "$PROFILE_DIR/.env" 2>/dev/null; then
  cat "$REPO_DIR/scripts/saia-hermes.env.example" >> "$PROFILE_DIR/.env"
  chmod 600 "$PROFILE_DIR/.env"
fi

# Detectar el Python del entorno de Hermes (que incluye PyYAML)
HERMES_REAL="$(readlink -f "$HERMES_BIN")"
HERMES_PY="$(head -n 1 "$HERMES_REAL" | sed 's/^#!//' | awk '{print $1}')"
if [[ ! -x "$HERMES_PY" ]]; then
  HERMES_PY="$(command -v python3)"
fi

# Asegurar variables locales del API server para la aplicación web SAIA-HERMES (idempotente)
"$HERMES_PY" - "$PROFILE_DIR/.env" <<'PY'
import re
import secrets
import sys
from pathlib import Path

env_path = Path(sys.argv[1])
content = env_path.read_text(encoding="utf-8") if env_path.exists() else ""
lines = content.splitlines()

def has_active_key(key: str) -> bool:
    pattern = re.compile(rf"^\s*{re.escape(key)}\s*=\s*(.+?)\s*$")
    for line in lines:
        if line.lstrip().startswith("#"):
            continue
        m = pattern.match(line)
        if m and m.group(1).strip("'\""):
            return True
    return False

additions = []
defaults = [
    ("API_SERVER_ENABLED", "true"),
    ("API_SERVER_HOST", "127.0.0.1"),
    ("API_SERVER_PORT", "8642"),
]
for k, v in defaults:
    if not has_active_key(k):
        additions.append(f"{k}={v}")

if not has_active_key("API_SERVER_KEY"):
    additions.append(f"API_SERVER_KEY={secrets.token_urlsafe(32)}")

if additions:
    block = "\n# --- Configuración automática API Server SAIA-HERMES Web ---\n" + "\n".join(additions) + "\n"
    new_content = (content.rstrip("\n") + "\n" + block) if content.strip() else block.lstrip("\n")
    env_path.write_text(new_content, encoding="utf-8")
    env_path.chmod(0o600)
    print(f"API Server configurado en {env_path} ({len(additions)} variable(s) añadida(s)).")
PY

"$HERMES_PY" - "$PROFILE_DIR/config.yaml" "$REPO_DIR" <<'PY'
import sys
from pathlib import Path
import yaml

cfg_path = Path(sys.argv[1])
repo_dir = sys.argv[2]
skills_dir = f"{repo_dir}/skills"
saia_toolsets = ["file", "skills", "memory", "session_search", "code_execution", "terminal"]

data = {}
if cfg_path.exists():
    loaded = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    if isinstance(loaded, dict):
        data = loaded

data.setdefault("agent", {})["max_turns"] = 150
data.setdefault("terminal", {})["backend"] = "local"
data["terminal"]["cwd"] = repo_dir

platform_toolsets = data.setdefault("platform_toolsets", {})
platform_toolsets.setdefault("cli", list(saia_toolsets))
platform_toolsets.setdefault("api_server", list(saia_toolsets))

skills_cfg = data.setdefault("skills", {})
ext_dirs = list(skills_cfg.get("external_dirs") or [])
if skills_dir not in ext_dirs:
    ext_dirs.append(skills_dir)
skills_cfg["external_dirs"] = ext_dirs

mem_cfg = data.setdefault("memory", {})
mem_cfg.setdefault("memory_char_limit", 2200)
mem_cfg.setdefault("user_char_limit", 1375)

cfg_path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
print(f"config.yaml actualizado en {cfg_path}")
PY

echo ""
echo "Perfil '$PROFILE_NAME' vinculado correctamente a: $REPO_DIR"
echo "Siguientes pasos:"
echo "  1) Configura tu modelo/proveedor: $PROFILE_NAME model  (o edita $PROFILE_DIR/.env)"
echo "  2) Verifica estado:               $PROFILE_NAME status"
echo "  3) Inicia sesión docente:         cd \"$REPO_DIR\" && $PROFILE_NAME chat"
