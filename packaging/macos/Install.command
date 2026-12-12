#!/bin/sh
# Installiert das ClaudeBuch als App für den aktuellen Benutzer: ~/Applications/ClaudeBuch.app
# Keine Administratorrechte nötig. Entfernen: Uninstall.command oder App in den Papierkorb legen.
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
APP="$HOME/Applications/ClaudeBuch.app"
VERSION="$(head -n 1 "$SRC/VERSION.txt" 2>/dev/null || echo 0.0.0)"

echo "Installiere ClaudeBuch $VERSION nach / Installing to: $APP"
# Aktualisierung: laufende Server der bisherigen Fassung beenden
pkill -f -- "--directory $APP/Contents/Resources/site" 2>/dev/null || true
# Merken, ob erst diese Installation ~/Applications anlegt; die Deinstallation entfernt den Ordner dann wieder (falls leer)
CREATED=
if [ -f "$APP/Contents/Resources/.created-applications-dir" ] || [ ! -d "$HOME/Applications" ]; then CREATED=1; fi
mkdir -p "$HOME/Applications"
rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
[ -n "$CREATED" ] && touch "$APP/Contents/Resources/.created-applications-dir"
for item in site scripts "Start ClaudeBuch.command" Uninstall.command LIESMICH.txt README.txt VERSION.txt LICENSE.txt; do
  [ -e "$SRC/$item" ] && cp -R "$SRC/$item" "$APP/Contents/Resources/"
done
cp "$SRC/claudebuch.icns" "$APP/Contents/Resources/claudebuch.icns" 2>/dev/null || true

cat > "$APP/Contents/MacOS/ClaudeBuch" <<'SH'
#!/bin/sh
# Öffnet den Starter in einem Terminal-Fenster (dort läuft der lokale Server; Fenster schließen = beenden)
RES="$(cd "$(dirname "$0")/../Resources" && pwd)"
exec open -a Terminal "$RES/Start ClaudeBuch.command"
SH
chmod +x "$APP/Contents/MacOS/ClaudeBuch" "$APP/Contents/Resources/Start ClaudeBuch.command" \
  "$APP/Contents/Resources/Uninstall.command" "$APP/Contents/Resources/scripts/start.sh"

cat > "$APP/Contents/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key><string>ClaudeBuch</string>
  <key>CFBundleDisplayName</key><string>ClaudeBuch</string>
  <key>CFBundleIdentifier</key><string>io.github.agent4forensic.claudebuch</string>
  <key>CFBundleVersion</key><string>$VERSION</string>
  <key>CFBundleShortVersionString</key><string>$VERSION</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>CFBundleExecutable</key><string>ClaudeBuch</string>
  <key>CFBundleIconFile</key><string>claudebuch</string>
  <key>LSMinimumSystemVersion</key><string>10.13</string>
</dict>
</plist>
PLIST

# Von hier erzeugte Dateien tragen keine Download-Markierung; vorsorglich entfernen
xattr -dr com.apple.quarantine "$APP" 2>/dev/null || true
touch "$APP"

echo
echo "Fertig. Das ClaudeBuch liegt unter ~/Applications (Finder: Gehe zu > Benutzerordner > Programme)"
echo "und ist über Spotlight (Cmd+Leertaste, „ClaudeBuch“) startbar."
echo "Done. ClaudeBuch is in ~/Applications and can be started via Spotlight."
echo "Entfernen / Remove: Uninstall.command"
