#!/usr/bin/env bash
set -euo pipefail

# Crea el lanzador de escritorio (.desktop) y comandos directos en ~/.local/bin
# para abrir SAIA-HERMES Web con un solo clic.

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LAUNCH_SCRIPT="$REPO_DIR/scripts/launch_saia_web.sh"
STOP_SCRIPT="$REPO_DIR/scripts/stop_saia_web.sh"
ICON_PATH="$REPO_DIR/web/assets/saia-hermes.svg"

chmod +x "$LAUNCH_SCRIPT" "$STOP_SCRIPT"

mkdir -p "$HOME/.local/bin"
ln -sf "$LAUNCH_SCRIPT" "$HOME/.local/bin/saia-hermes-web"
ln -sf "$STOP_SCRIPT" "$HOME/.local/bin/saia-hermes-web-stop"

APPS_DIR="$HOME/.local/share/applications"
mkdir -p "$APPS_DIR"
DESKTOP_FILE="$APPS_DIR/saia-hermes.desktop"

cat > "$DESKTOP_FILE" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=SAIA-HERMES
GenericName=Segundo Docente Universitario IA
Comment=Abrir la aplicación web interactiva de SAIA-HERMES
Exec="$LAUNCH_SCRIPT"
Icon=$ICON_PATH
Terminal=false
Categories=Education;
Keywords=SAIA;Hermes;Docente;Tutor;Estudio;
StartupNotify=true
Actions=stop;

[Desktop Action stop]
Name=Detener servidor SAIA-HERMES
Exec="$STOP_SCRIPT"
EOF

chmod +x "$DESKTOP_FILE"

if command -v desktop-file-validate >/dev/null 2>&1; then
  desktop-file-validate "$DESKTOP_FILE"
fi
if command -v update-desktop-database >/dev/null 2>&1; then
  update-desktop-database "$APPS_DIR" >/dev/null 2>&1 || true
fi

# Copiar también al Escritorio si el usuario pasa --desktop
for arg in "$@"; do
  if [[ "$arg" == "--desktop" ]]; then
    for d in "$HOME/Desktop" "$HOME/Escritorio"; do
      if [[ -d "$d" ]]; then
        cp "$DESKTOP_FILE" "$d/saia-hermes.desktop"
        chmod +x "$d/saia-hermes.desktop"
        echo "Acceso directo creado en: $d/saia-hermes.desktop"
      fi
    done
  fi
done

echo "Lanzador instalado:"
echo "  - Menú de aplicaciones: $DESKTOP_FILE"
echo "  - Comando rápido:       saia-hermes-web"
echo "  - Detener servicios:    saia-hermes-web-stop"
