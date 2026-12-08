#!/usr/bin/env sh
# Startet das ClaudeBuch lokal: http://127.0.0.1:8080
# Nur lokal erreichbar (127.0.0.1). Anderer Port: ./scripts/start.sh 9000
# Ohne Python 3 öffnet das Skript die Seiten direkt als Datei im Browser.
# NO_BROWSER=1: Browser nicht öffnen (Tests).
PORT="${1:-8080}"
case "$PORT" in
  ''|*[!0-9]*) echo "Ungültiger Port: $PORT (erwartet eine Zahl, z. B. 9000)"; exit 2 ;;
esac
DIR="$(cd "$(dirname "$0")/.." && pwd)/site"

open_url() {
  [ -n "$NO_BROWSER" ] && return 0
  if [ "$(uname -s)" = Darwin ]; then open "$1"
  elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$1"
  else return 1
  fi
}

# Python 3.7+ suchen. Unter macOS ist /usr/bin/python3 ohne Command Line Tools nur ein
# Platzhalter, der beim Aufruf eine Installation anbietet – dann nicht verwenden.
usable() {
  p="$(command -v "$1" 2>/dev/null)" || return 1
  if [ "$(uname -s)" = Darwin ] && [ "$p" = /usr/bin/python3 ] && ! xcode-select -p >/dev/null 2>&1; then
    return 1
  fi
  "$1" -c 'import sys; sys.exit(sys.version_info < (3, 7))' >/dev/null 2>&1
}
PY=
for c in python3 python; do
  if usable "$c"; then PY="$c"; break; fi
done

if [ -z "$PY" ]; then
  echo "Python 3 nicht gefunden – öffne das ClaudeBuch direkt als Datei im Browser."
  echo "Python 3 not found – opening ClaudeBuch as a local file in the browser."
  open_url "$DIR/index.html" >/dev/null 2>&1 || echo "Bitte von Hand öffnen / Please open manually: $DIR/index.html"
  exit 0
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

echo "ClaudeBuch läuft auf http://127.0.0.1:${PORT}  (Beenden: Strg+C oder Fenster schließen)"
echo "ClaudeBuch is running at http://127.0.0.1:${PORT}  (stop: Ctrl+C or close this window)"
( sleep 1; open_url "http://127.0.0.1:${PORT}" >/dev/null 2>&1 ) &
exec "$PY" -m http.server "$PORT" --bind 127.0.0.1 --directory "$DIR"
