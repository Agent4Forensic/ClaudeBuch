#!/bin/sh
# Entfernt das ClaudeBuch vollständig: laufende Server, Programmordner, Menüeintrag,
# Desktop-Verknüpfung und die Ordner, die erst die Installation angelegt hat.
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
DEST="$DATA/claudebuch"
APPS="$DATA/applications"
FOUND=
# Laufende ClaudeBuch-Server beenden (sie würden sonst den gelöschten Ordner weiter ausliefern)
command -v pkill >/dev/null 2>&1 && pkill -f -- "--directory $DEST/site" 2>/dev/null || true
CREATED="$(cat "$DEST/.created-dirs" 2>/dev/null || true)"
for f in "$APPS/claudebuch.desktop" "$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")/claudebuch.desktop"; do
  if [ -f "$f" ]; then rm -f "$f"; FOUND=1; fi
done
if [ -d "$DEST" ]; then rm -rf "$DEST"; FOUND=1; fi
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$APPS" >/dev/null 2>&1 || true
# Von der Installation angelegte Ordner entfernen, sofern sie leer sind
# (ein nur von update-desktop-database erzeugter Cache zählt als leer)
printf '%s\n' "$CREATED" | sort -r | while IFS= read -r d; do
  [ -n "$d" ] && [ -d "$d" ] || continue
  if [ "$d" = "$APPS" ] && [ "$(ls -A "$d")" = mimeinfo.cache ]; then rm -f "$d/mimeinfo.cache"; fi
  rmdir "$d" 2>/dev/null || true
done
if [ -n "$FOUND" ]; then
  echo "Das ClaudeBuch wurde entfernt. / ClaudeBuch has been removed."
else
  echo "Das ClaudeBuch ist nicht installiert. / ClaudeBuch is not installed."
fi
