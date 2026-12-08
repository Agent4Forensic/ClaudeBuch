#!/bin/sh
# Entfernt das ClaudeBuch vollständig: Programmordner, Menüeintrag und Desktop-Verknüpfung.
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
DEST="$DATA/claudebuch"
FOUND=
for f in "$DATA/applications/claudebuch.desktop" "$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")/claudebuch.desktop"; do
  if [ -f "$f" ]; then rm -f "$f"; FOUND=1; fi
done
if [ -d "$DEST" ]; then rm -rf "$DEST"; FOUND=1; fi
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$DATA/applications" >/dev/null 2>&1 || true
if [ -n "$FOUND" ]; then
  echo "Das ClaudeBuch wurde entfernt. / ClaudeBuch has been removed."
else
  echo "Das ClaudeBuch ist nicht installiert. / ClaudeBuch is not installed."
fi
