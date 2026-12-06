#!/usr/bin/env sh
# Startet das ClaudeBuch lokal: http://127.0.0.1:8080
# Nur lokal erreichbar (127.0.0.1). Anderer Port: ./scripts/start.sh 9000
PORT="${1:-8080}"
case "$PORT" in
  ''|*[!0-9]*) echo "Ungültiger Port: $PORT (erwartet eine Zahl, z. B. 9000)"; exit 2 ;;
esac
DIR="$(cd "$(dirname "$0")/.." && pwd)/site"

if command -v python3 >/dev/null 2>&1; then PY=python3
elif command -v python >/dev/null 2>&1 && python -c 'import sys; sys.exit(sys.version_info < (3, 7))' 2>/dev/null; then PY=python
else
  echo "Python 3 nicht gefunden. Bitte installieren oder site/index.html direkt im Browser öffnen."
  exit 1
fi

echo "ClaudeBuch läuft auf http://127.0.0.1:${PORT}  (Beenden: Strg+C)"
( sleep 1; (xdg-open "http://127.0.0.1:${PORT}" || open "http://127.0.0.1:${PORT}") >/dev/null 2>&1 ) &
exec "$PY" -m http.server "$PORT" --bind 127.0.0.1 --directory "$DIR"
