#!/bin/sh
# Entfernt das ClaudeBuch vollständig (~/Applications/ClaudeBuch.app). Es bleiben keine Dateien zurück.
APP="$HOME/Applications/ClaudeBuch.app"
if [ -d "$APP" ]; then
  rm -rf "$APP"
  echo "Das ClaudeBuch wurde entfernt. / ClaudeBuch has been removed."
else
  echo "Das ClaudeBuch ist nicht installiert. / ClaudeBuch is not installed."
fi
echo "(Ein noch offenes ClaudeBuch-Terminalfenster bitte schließen. / Please close any open ClaudeBuch Terminal window.)"
