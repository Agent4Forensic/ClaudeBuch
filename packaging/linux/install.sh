#!/bin/sh
# Installiert das ClaudeBuch für den aktuellen Benutzer (keine Root-Rechte nötig):
#   Programmordner:  ~/.local/share/claudebuch
#   Menüeintrag:     ~/.local/share/applications/claudebuch.desktop (und, falls vorhanden, auf dem Desktop)
# Entfernen: sh ~/.local/share/claudebuch/uninstall.sh
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
DEST="$DATA/claudebuch"
APPS="$DATA/applications"
VERSION="$(head -n 1 "$SRC/VERSION.txt" 2>/dev/null || echo 0.0.0)"

if [ "$SRC" = "$DEST" ]; then echo "Bereits installiert. / Already installed."; exit 0; fi

echo "Installiere ClaudeBuch $VERSION nach / Installing to: $DEST"
# Aktualisierung: laufende Server der bisherigen Fassung beenden
command -v pkill >/dev/null 2>&1 && pkill -f -- "--directory $DEST/site" 2>/dev/null || true
# Ordner merken, die erst diese Installation anlegt; die Deinstallation entfernt sie wieder
CREATED="$(cat "$DEST/.created-dirs" 2>/dev/null || true)"   # bei Aktualisierung übernehmen
[ -n "$CREATED" ] && CREATED="$CREATED
"
d="$APPS"
while [ ! -d "$d" ] && [ "$d" != / ] && [ "$d" != "$HOME" ]; do
  CREATED="$CREATED$d
"
  d="$(dirname "$d")"
done
rm -rf "$DEST"
mkdir -p "$DEST" "$APPS"
printf '%s' "$CREATED" > "$DEST/.created-dirs"
for item in site scripts start-claudebuch.sh uninstall.sh LIESMICH.txt README.txt VERSION.txt LICENSE.txt claudebuch.png; do
  [ -e "$SRC/$item" ] && cp -R "$SRC/$item" "$DEST/"
done
chmod +x "$DEST/start-claudebuch.sh" "$DEST/uninstall.sh" "$DEST/scripts/start.sh"

DESKTOP_FILE="$APPS/claudebuch.desktop"
cat > "$DESKTOP_FILE" <<DESK
[Desktop Entry]
Type=Application
Version=1.0
Name=ClaudeBuch
GenericName=Lernhandbuch zu Claude
Comment=ClaudeBuch offline lesen / read ClaudeBuch offline
Exec=sh "$DEST/start-claudebuch.sh"
Icon=$DEST/claudebuch.png
Terminal=true
Categories=Education;Documentation;
DESK
chmod +x "$DESKTOP_FILE"

# Verknüpfung auf dem Desktop, falls es einen Desktop-Ordner gibt
DESK_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
if [ -n "$DESK_DIR" ] && [ "$DESK_DIR" != "$HOME" ] && [ -d "$DESK_DIR" ]; then
  cp "$DESKTOP_FILE" "$DESK_DIR/claudebuch.desktop"
  chmod +x "$DESK_DIR/claudebuch.desktop"
  # GNOME: Starter als vertrauenswürdig markieren (sonst erst per Rechtsklick „Start erlauben“)
  gio set "$DESK_DIR/claudebuch.desktop" metadata::trusted true 2>/dev/null || true
fi
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$APPS" >/dev/null 2>&1 || true

echo
echo "Fertig. Das ClaudeBuch steht im Anwendungsmenü (und ggf. auf dem Desktop)."
echo "Done. ClaudeBuch is in the application menu (and on the desktop, if there is one)."
echo "Entfernen / Remove: sh \"$DEST/uninstall.sh\""
