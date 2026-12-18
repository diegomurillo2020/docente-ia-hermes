#!/usr/bin/env bash
set -euo pipefail

# Detiene limpiamente el servidor web BFF y el gateway de SAIA-HERMES iniciados por launch_saia_web.sh.

PROFILE_NAME="${SAIA_HERMES_PROFILE:-saia-hermes}"
PROFILE_DIR="${SAIA_PROFILE_DIR:-$HOME/.hermes/profiles/$PROFILE_NAME}"
RUN_DIR="$PROFILE_DIR/run"

stop_pid_file() {
  local name="$1"
  local pid_file="$2"
  if [[ ! -f "$pid_file" ]]; then
    echo "$name: no hay PID registrado."
    return 0
  fi

  local pid
  pid="$(tr -d '[:space:]' < "$pid_file")"
  if [[ -z "$pid" ]] || ! kill -0 "$pid" 2>/dev/null; then
    echo "$name: proceso ya detenido."
    rm -f "$pid_file"
    return 0
  fi

  echo "Deteniendo $name (PID $pid)..."
  kill -TERM "$pid" 2>/dev/null || true
  for _ in $(seq 1 20); do
    if ! kill -0 "$pid" 2>/dev/null; then
      rm -f "$pid_file"
      echo "$name detenido."
      return 0
    fi
    sleep 0.25
  done

  kill -KILL "$pid" 2>/dev/null || true
  rm -f "$pid_file"
  echo "$name finalizado."
}

stop_pid_file "Servidor web SAIA-HERMES" "$RUN_DIR/web_bff.pid"
stop_pid_file "Motor Hermes ($PROFILE_NAME)" "$RUN_DIR/gateway.pid"
