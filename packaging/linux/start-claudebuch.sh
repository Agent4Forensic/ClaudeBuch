#!/bin/sh
# ClaudeBuch starten / start ClaudeBuch
# Lokaler Webserver nur auf diesem Rechner; ohne Python öffnet sich die Seite direkt als Datei.
cd "$(dirname "$0")" || exit 1
exec sh ./scripts/start.sh "$@"
