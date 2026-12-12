#!/bin/sh
# Entfernt das ClaudeBuch vollständig: laufende Server, ~/Applications/ClaudeBuch.app und
# ~/Applications selbst, falls erst die Installation den Ordner angelegt hat und er leer ist.
APP="$HOME/Applications/ClaudeBuch.app"
# Laufende ClaudeBuch-Server beenden (sie würden sonst den gelöschten Ordner weiter ausliefern)
pkill -f -- "--directory $APP/Contents/Resources/site" 2>/dev/null || true
if [ -d "$APP" ]; then
  CREATED=
  [ -f "$APP/Contents/Resources/.created-applications-dir" ] && CREATED=1
  rm -rf "$APP"
  if [ -n "$CREATED" ]; then
    rm -f "$HOME/Applications/.DS_Store" "$HOME/Applications/.localized"
    rmdir "$HOME/Applications" 2>/dev/null || true
  fi
  echo "Das ClaudeBuch wurde entfernt. / ClaudeBuch has been removed."
else
  echo "Das ClaudeBuch ist nicht installiert. / ClaudeBuch is not installed."
fi
echo "(Ein noch offenes ClaudeBuch-Terminalfenster bitte schließen. / Please close any open ClaudeBuch Terminal window.)"
