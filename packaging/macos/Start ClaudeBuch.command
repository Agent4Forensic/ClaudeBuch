#!/bin/sh
# ClaudeBuch starten / start ClaudeBuch (Doppelklick öffnet ein Terminal-Fenster)
# Lokaler Webserver nur auf diesem Rechner; ohne Python öffnet sich die Seite direkt als Datei.
# Beenden / stop: Terminal-Fenster schließen oder Ctrl+C.
cd "$(dirname "$0")" || exit 1
exec sh ./scripts/start.sh "$@"
