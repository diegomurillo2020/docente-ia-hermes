#!/usr/bin/env bash
set -euo pipefail

# Lanzador de 1 clic para la aplicación web SAIA-HERMES.
# Levanta en segundo plano el gateway de Hermes (api_server) y el servidor web BFF,
# espera a que respondan y abre la aplicación en una ventana dedicada.

NO_OPEN=0
for arg in "$@"; do
  case "$arg" in
    --no-open) NO_OPEN=1 ;;
    -h|--help)
      echo "Uso: $(basename "$0") [--no-open]"
      exit 0
      ;;
  esac
done

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROFILE_NAME="${SAIA_HERMES_PROFILE:-saia-hermes}"
PROFILE_DIR="${SAIA_PROFILE_DIR:-$HOME/.hermes/profiles/$PROFILE_NAME}"

# Detectar binario `hermes`
if [[ -n "${HERMES_BIN:-}" && -x "$HERMES_BIN" ]]; then
  :
elif command -v hermes >/dev/null 2>&1; then
  HERMES_BIN="$(command -v hermes)"
elif [[ -x "$HOME/hermes-agent/venv/bin/hermes" ]]; then
  HERMES_BIN="$HOME/hermes-agent/venv/bin/hermes"
elif [[ -x "$HOME/.local/bin/hermes" ]]; then
  HERMES_BIN="$HOME/.local/bin/hermes"
else
  echo "Error: no se encontró 'hermes'." >&2
  exit 1
fi

HERMES_REAL="$(readlink -f "$HERMES_BIN")"
HERMES_PY="$(head -n 1 "$HERMES_REAL" | sed 's/^#!//' | awk '{print $1}')"
if [[ ! -x "$HERMES_PY" ]]; then
  HERMES_PY="$(command -v python3)"
fi

# Inicializar perfil si aún no existe o falta API_SERVER_KEY
if [[ ! -d "$PROFILE_DIR" || ! -f "$PROFILE_DIR/.env" ]] || ! grep -qE '^\s*API_SERVER_KEY=.+' "$PROFILE_DIR/.env" 2>/dev/null; then
  echo "Preparando perfil '$PROFILE_NAME'..."
  HERMES_BIN="$HERMES_BIN" PROFILE_NAME="$PROFILE_NAME" bash "$REPO_DIR/scripts/setup_hermes_profile.sh"
fi

# Compilar frontend si falta dist/index.html
if [[ ! -f "$REPO_DIR/web/frontend/dist/index.html" ]]; then
  if command -v npm >/dev/null 2>&1; then
    echo "Compilando interfaz web en web/frontend..."
    (cd "$REPO_DIR/web/frontend" && [[ -d node_modules ]] || npm install)
    (cd "$REPO_DIR/web/frontend" && npm run build)
  else
    echo "Aviso: falta web/frontend/dist y no se encontró npm en PATH." >&2
  fi
fi

# Leer host/puerto efectivos sin imprimir secretos
read -r API_HOST API_PORT WEB_HOST WEB_PORT < <("$HERMES_PY" - "$REPO_DIR" "$PROFILE_DIR" <<'PY'
import sys
from pathlib import Path

repo_root = Path(sys.argv[1])
profile_dir = Path(sys.argv[2])
sys.path.insert(0, str(repo_root))

from web.backend.config import load_settings
s = load_settings(repo_root=repo_root, profile_dir=profile_dir)
api_hp = s.api_base_url.replace("http://", "", 1)
api_host, api_port = api_hp.rsplit(":", 1)
print(api_host, api_port, s.web_host, s.web_port)
PY
)

RUN_DIR="$PROFILE_DIR/run"
LOG_DIR="$PROFILE_DIR/logs"
mkdir -p "$RUN_DIR" "$LOG_DIR"

check_url() {
  local url="$1"
  "$HERMES_PY" - "$url" <<'PY' >/dev/null 2>&1
import sys, urllib.request
with urllib.request.urlopen(sys.argv[1], timeout=1.5) as r:
    sys.exit(0 if r.status == 200 else 1)
PY
}

# 1. Iniciar Hermes Gateway si aún no responde
if ! check_url "http://${API_HOST}:${API_PORT}/health"; then
  echo "Iniciando motor Hermes ($PROFILE_NAME) en ${API_HOST}:${API_PORT}..."
  (
    cd "$REPO_DIR"
    nohup "$HERMES_BIN" -p "$PROFILE_NAME" gateway run >"$LOG_DIR/web_gateway.log" 2>&1 < /dev/null &
    echo $! > "$RUN_DIR/gateway.pid"
  )
  for _ in $(seq 1 50); do
    if check_url "http://${API_HOST}:${API_PORT}/health"; then
      break
    fi
    sleep 0.4
  done
  if ! check_url "http://${API_HOST}:${API_PORT}/health"; then
    echo "Error: el gateway de Hermes no respondió a tiempo. Revisa $LOG_DIR/web_gateway.log" >&2
    exit 1
  fi
fi

# 2. Iniciar BFF Web si aún no responde
if ! check_url "http://${WEB_HOST}:${WEB_PORT}/api/saia/status"; then
  echo "Iniciando servidor web SAIA-HERMES en http://${WEB_HOST}:${WEB_PORT}..."
  (
    cd "$REPO_DIR"
    SAIA_REPO_ROOT="$REPO_DIR" SAIA_HERMES_PROFILE="$PROFILE_NAME" SAIA_PROFILE_DIR="$PROFILE_DIR" \
      nohup "$HERMES_PY" -m web.backend.app >"$LOG_DIR/web_bff.log" 2>&1 < /dev/null &
    echo $! > "$RUN_DIR/web_bff.pid"
  )
  for _ in $(seq 1 30); do
    if check_url "http://${WEB_HOST}:${WEB_PORT}/api/saia/status"; then
      break
    fi
    sleep 0.3
  done
  if ! check_url "http://${WEB_HOST}:${WEB_PORT}/api/saia/status"; then
    echo "Error: la interfaz web no respondió a tiempo. Revisa $LOG_DIR/web_bff.log" >&2
    exit 1
  fi
fi

APP_URL="http://${WEB_HOST}:${WEB_PORT}"
echo "SAIA-HERMES Web listo en: $APP_URL"

if [[ "$NO_OPEN" -eq 1 ]]; then
  exit 0
fi

# 3. Abrir en modo aplicación (sin barras) o navegador por defecto
for browser in google-chrome chromium chromium-browser brave-browser microsoft-edge; do
  if command -v "$browser" >/dev/null 2>&1; then
    nohup "$browser" --app="$APP_URL" >/dev/null 2>&1 < /dev/null &
    exit 0
  fi
done

if command -v xdg-open >/dev/null 2>&1; then
  nohup xdg-open "$APP_URL" >/dev/null 2>&1 < /dev/null &
elif command -v firefox >/dev/null 2>&1; then
  nohup firefox "$APP_URL" >/dev/null 2>&1 < /dev/null &
else
  echo "Abre manualmente en tu navegador: $APP_URL"
fi
