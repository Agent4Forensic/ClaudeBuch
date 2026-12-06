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

# Port belegt (z. B. läuft das ClaudeBuch schon)? Dann die nächsten 20 Ports probieren.
free() { "$PY" -c 'import socket,sys; s=socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.bind(("127.0.0.1", int(sys.argv[1])))' "$1" 2>/dev/null; }
WANT="$PORT"
while ! free "$PORT"; do
  PORT=$((PORT + 1))
  if [ "$PORT" -gt $((WANT + 20)) ]; then
    echo "Ports ${WANT}–$((WANT + 20)) sind belegt. Anderen Port angeben, z. B.: sh scripts/start.sh 9000"
    exit 1
  fi
done
[ "$PORT" != "$WANT" ] && echo "Port ${WANT} ist belegt (läuft das ClaudeBuch schon?) – weiche auf ${PORT} aus."

echo "ClaudeBuch läuft auf http://127.0.0.1:${PORT}  (Beenden: Strg+C)"
( sleep 1; (xdg-open "http://127.0.0.1:${PORT}" || open "http://127.0.0.1:${PORT}") >/dev/null 2>&1 ) &
exec "$PY" -m http.server "$PORT" --bind 127.0.0.1 --directory "$DIR"
