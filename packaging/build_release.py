#!/usr/bin/env python3
"""Baut die Offline-Pakete des ClaudeBuchs für Windows, macOS und Linux.

Jedes Paket enthält das vollständige Handbuch (site/), einen Starter für Doppelklick,
ein Installations- und ein Deinstallationsskript sowie eine Kurzanleitung (Deutsch/Englisch).
Es wird nichts heruntergeladen und nichts außerhalb des Benutzerprofils installiert.

Aufruf:
  python3 packaging/build_release.py --version 1.10.0 [--out dist]

Ergebnis (in --out):
  ClaudeBuch-<version>-windows.zip
  ClaudeBuch-<version>-macos.zip
  ClaudeBuch-<version>-linux.tar.gz
  SHA256SUMS.txt

Die Archive sind reproduzierbar (feste Zeitstempel, sortierte Einträge).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import os
import re
import struct
import sys
import tarfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "packaging")
SITE = os.path.join(ROOT, "site")
TOP = "ClaudeBuch"
EPOCH = (2026, 1, 1, 0, 0, 0)          # fester Zeitstempel für ZIP-Einträge
MTIME = 1767225600                     # 2026-01-01T00:00:00Z für tar-Einträge
SKIP = {".DS_Store", "Thumbs.db", "__pycache__"}

GUIDE = {
    "windows": {
        "de": """\
SO GEHT'S
1. Diesen Ordner aus dem ZIP entpacken (Rechtsklick auf das ZIP > „Alle extrahieren…“).
   Nicht direkt im ZIP starten.
2. Ohne Installation lesen: Doppelklick auf „Start ClaudeBuch.cmd“.
   Ein Fenster öffnet sich, danach der Browser. Zum Beenden das Fenster schließen.
3. Dauerhaft installieren (empfohlen): Doppelklick auf „Install.cmd“.
   Danach gibt es „ClaudeBuch“ auf dem Desktop und im Startmenü.
   Installiert wird nur für den aktuellen Benutzer nach
   %LOCALAPPDATA%\\Programs\\ClaudeBuch – keine Administratorrechte nötig.
4. Entfernen: Einstellungen > Apps > „ClaudeBuch“ > Deinstallieren
   (oder Doppelklick auf „Uninstall.cmd“). Ein offenes ClaudeBuch wird dabei beendet;
   Programmordner, Verknüpfungen und der Eintrag unter „Apps“ werden vollständig gelöscht.

HINWEIS ZU WINDOWS-WARNUNGEN
Die Skripte sind nicht signiert. Erscheint „Der Computer wurde durch Windows geschützt“,
auf „Weitere Informationen“ > „Trotzdem ausführen“ klicken. Die Skripte sind lesbarer
Text und können vorher mit dem Editor geprüft werden.

VORAUSSETZUNGEN
Windows 10 oder 11 (PowerShell ist enthalten). Keine weitere Software, kein Internet.""",
        "en": """\
HOW TO
1. Extract this folder from the ZIP (right-click the ZIP > "Extract All…").
   Do not start it from inside the ZIP.
2. Read without installing: double-click "Start ClaudeBuch.cmd".
   A window opens, then the browser. Close the window to stop.
3. Install permanently (recommended): double-click "Install.cmd".
   You then get "ClaudeBuch" on the desktop and in the Start menu.
   It is installed for the current user only, to
   %LOCALAPPDATA%\\Programs\\ClaudeBuch – no administrator rights needed.
4. Remove: Settings > Apps > "ClaudeBuch" > Uninstall
   (or double-click "Uninstall.cmd"). A running ClaudeBuch is stopped; the program
   folder, the shortcuts and the entry under "Apps" are removed completely.

ABOUT WINDOWS WARNINGS
The scripts are not signed. If "Windows protected your PC" appears, click
"More info" > "Run anyway". The scripts are plain text and can be checked in an editor first.

REQUIREMENTS
Windows 10 or 11 (PowerShell is included). No other software, no internet.""",
    },
    "macos": {
        "de": """\
SO GEHT'S
1. Das ZIP per Doppelklick entpacken (macOS erledigt das automatisch).
2. Ohne Installation lesen: Doppelklick auf „Start ClaudeBuch.command“.
   Ein Terminal-Fenster öffnet sich, danach der Browser. Zum Beenden das Fenster schließen.
3. Dauerhaft installieren (empfohlen): Doppelklick auf „Install.command“.
   Danach liegt „ClaudeBuch“ als App unter ~/Applications und ist über Spotlight
   (Cmd+Leertaste, „ClaudeBuch“) startbar. Keine Administratorrechte nötig.
4. Entfernen: Doppelklick auf „Uninstall.command“ (oder die App
   ~/Applications/ClaudeBuch.app in den Papierkorb legen). Ein laufendes ClaudeBuch
   wird dabei beendet. Es bleibt nichts zurück.

HINWEIS ZU GATEKEEPER (erster Start)
Die Skripte sind nicht von Apple beglaubigt. Meldet macOS, die Datei könne nicht
geöffnet werden:
  - macOS 14 und älter: Rechtsklick auf die Datei > „Öffnen“ > „Öffnen“.
  - macOS 15 und neuer: Systemeinstellungen > Datenschutz & Sicherheit >
    unten bei der Meldung „Dennoch öffnen“ wählen.
Das ist je Datei nur einmal nötig. Die Skripte sind lesbarer Text und können vorher
geprüft werden.

VORAUSSETZUNGEN
macOS 10.13 oder neuer. Ist Python 3 vorhanden (z. B. über die Xcode Command Line Tools),
läuft ein lokaler Server nur auf diesem Rechner; sonst öffnet sich das ClaudeBuch direkt
als Datei im Browser. Keine weitere Software, kein Internet.""",
        "en": """\
HOW TO
1. Double-click the ZIP to extract it (macOS does this automatically).
2. Read without installing: double-click "Start ClaudeBuch.command".
   A Terminal window opens, then the browser. Close the window to stop.
3. Install permanently (recommended): double-click "Install.command".
   "ClaudeBuch" is then an app in ~/Applications and can be started via Spotlight
   (Cmd+Space, "ClaudeBuch"). No administrator rights needed.
4. Remove: double-click "Uninstall.command" (or move ~/Applications/ClaudeBuch.app
   to the Trash). A running ClaudeBuch is stopped. Nothing is left behind.

ABOUT GATEKEEPER (first start)
The scripts are not notarised by Apple. If macOS says the file cannot be opened:
  - macOS 14 and older: right-click the file > "Open" > "Open".
  - macOS 15 and newer: System Settings > Privacy & Security > choose
    "Open Anyway" next to the message at the bottom.
This is needed only once per file. The scripts are plain text and can be checked first.

REQUIREMENTS
macOS 10.13 or newer. If Python 3 is available (e.g. via the Xcode Command Line Tools),
a local server runs on this computer only; otherwise ClaudeBuch opens directly as a
file in the browser. No other software, no internet.""",
    },
    "linux": {
        "de": """\
SO GEHT'S
1. Archiv entpacken (Doppelklick im Dateimanager oder: tar -xzf ClaudeBuch-*-linux.tar.gz).
2. Ohne Installation lesen: im entpackten Ordner im Terminal ./start-claudebuch.sh
   Der Browser öffnet sich. Zum Beenden Strg+C drücken oder das Terminal schließen.
3. Dauerhaft installieren (empfohlen): im Terminal ./install.sh
   Danach steht „ClaudeBuch“ im Anwendungsmenü (und, falls vorhanden, auf dem Desktop)
   und startet per Klick. Installiert wird nur für den aktuellen Benutzer nach
   ~/.local/share/claudebuch – keine Root-Rechte nötig.
4. Entfernen: sh ~/.local/share/claudebuch/uninstall.sh
   (oder ./uninstall.sh in diesem Ordner). Ein laufendes ClaudeBuch wird dabei beendet;
   Programmordner, Menüeintrag und Desktop-Verknüpfung werden vollständig gelöscht.

VORAUSSETZUNGEN
Python 3 (bei fast allen Distributionen vorinstalliert) für den lokalen Server nur auf
diesem Rechner; ohne Python öffnet sich das ClaudeBuch direkt als Datei im Browser.
Keine weitere Software, kein Internet.""",
        "en": """\
HOW TO
1. Extract the archive (double-click in the file manager, or: tar -xzf ClaudeBuch-*-linux.tar.gz).
2. Read without installing: in the extracted folder run ./start-claudebuch.sh in a terminal.
   The browser opens. Press Ctrl+C or close the terminal to stop.
3. Install permanently (recommended): run ./install.sh in a terminal.
   "ClaudeBuch" then appears in the application menu (and on the desktop, if there is one)
   and starts with a click. It is installed for the current user only, to
   ~/.local/share/claudebuch – no root rights needed.
4. Remove: sh ~/.local/share/claudebuch/uninstall.sh
   (or ./uninstall.sh in this folder). A running ClaudeBuch is stopped; the program
   folder, the menu entry and the desktop shortcut are removed completely.

REQUIREMENTS
Python 3 (preinstalled on almost all distributions) for a local server on this computer
only; without Python, ClaudeBuch opens directly as a file in the browser.
No other software, no internet.""",
    },
}

HEAD = {
    "de": "ClaudeBuch {v} – Offline-Ausgabe für {os}\n"
          "Unabhängiges Lernhandbuch zur Arbeit mit Claude. Nicht von Anthropic erstellt oder geprüft.\n"
          "Die Seiten werden lokal angezeigt; es wird nichts aus dem Internet geladen.\n",
    "en": "ClaudeBuch {v} – offline edition for {os}\n"
          "Independent handbook on working with Claude. Not created or reviewed by Anthropic.\n"
          "The pages are shown locally; nothing is loaded from the internet.\n",
}
FOOT = {
    "de": "\nLizenz: CC BY-NC-ND 4.0, siehe LICENSE.txt. Quelltext und Meldungen: "
          "https://github.com/Agent4Forensic/ClaudeBuch\n",
    "en": "\nLicence: CC BY-NC-ND 4.0, see LICENSE.txt. Source and issues: "
          "https://github.com/Agent4Forensic/ClaudeBuch\n",
}
OSNAME = {"windows": "Windows", "macos": "macOS", "linux": "Linux"}


def guide(osname: str, lang: str, version: str) -> str:
    text = HEAD[lang].format(v=version, os=OSNAME[osname]) + "\n" + GUIDE[osname][lang] + "\n" + FOOT[lang]
    return text.replace("\n", "\r\n") if osname == "windows" else text


def ico(png: bytes) -> bytes:
    """ICO mit eingebettetem PNG (ab Windows Vista)."""
    w, h = struct.unpack(">II", png[16:24])
    return struct.pack("<HHH", 0, 1, 1) + struct.pack(
        "<BBBBHHII", w % 256, h % 256, 0, 0, 1, 32, len(png), 6 + 16) + png


def icns(entries: list[tuple[bytes, bytes]]) -> bytes:
    """ICNS mit PNG-Einträgen (ic08 = 256 px, ic09 = 512 px)."""
    body = b"".join(t + struct.pack(">I", len(d) + 8) + d for t, d in entries)
    return b"icns" + struct.pack(">I", len(body) + 8) + body


def read(path: str) -> bytes:
    with open(path, "rb") as f:
        return f.read()


def site_files() -> list[tuple[str, bytes]]:
    out = []
    for dirpath, dirs, files in os.walk(SITE):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for name in sorted(files):
            if name in SKIP:
                continue
            full = os.path.join(dirpath, name)
            out.append(("site/" + os.path.relpath(full, SITE).replace(os.sep, "/"), read(full)))
    return out


def crlf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")


def lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def members(osname: str, version: str) -> list[tuple[str, bytes, bool]]:
    """(Pfad im Paket, Inhalt, ausführbar)"""
    m: list[tuple[str, bytes, bool]] = [(p, d, False) for p, d in site_files()]
    m.append(("VERSION.txt", (version + ("\r\n" if osname == "windows" else "\n")).encode(), False))
    lic = read(os.path.join(ROOT, "LICENSE"))
    m.append(("LICENSE.txt", crlf(lic) if osname == "windows" else lf(lic), False))
    m.append(("LIESMICH.txt", guide(osname, "de", version).encode("utf-8"), False))
    m.append(("README.txt", guide(osname, "en", version).encode("utf-8"), False))
    png256 = read(os.path.join(PKG, "assets", "claudebuch-256.png"))
    png512 = read(os.path.join(PKG, "assets", "claudebuch-512.png"))
    if osname == "windows":
        for name in ("Start ClaudeBuch.cmd", "Install.cmd", "Uninstall.cmd"):
            m.append((name, crlf(read(os.path.join(PKG, "windows", name))), False))
        for name in ("install.ps1", "uninstall.ps1"):
            m.append(("scripts/" + name, crlf(read(os.path.join(PKG, "windows", name))), False))
        m.append(("scripts/serve.ps1", crlf(read(os.path.join(ROOT, "scripts", "serve.ps1"))), False))
        m.append(("claudebuch.ico", ico(png256), False))
    else:
        m.append(("scripts/start.sh", lf(read(os.path.join(ROOT, "scripts", "start.sh"))), True))
        if osname == "macos":
            for name in ("Start ClaudeBuch.command", "Install.command", "Uninstall.command"):
                m.append((name, lf(read(os.path.join(PKG, "macos", name))), True))
            m.append(("claudebuch.icns", icns([(b"ic08", png256), (b"ic09", png512)]), False))
        else:
            for name in ("start-claudebuch.sh", "install.sh", "uninstall.sh"):
                m.append((name, lf(read(os.path.join(PKG, "linux", name))), True))
            m.append(("claudebuch.png", png256, False))
    return sorted(m, key=lambda x: x[0])


def write_zip(path: str, items: list[tuple[str, bytes, bool]]) -> None:
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        dirs: set[str] = set()
        for name, data, exe in items:
            parts = (TOP + "/" + name).split("/")[:-1]
            for i in range(1, len(parts) + 1):
                d = "/".join(parts[:i]) + "/"
                if d not in dirs:
                    dirs.add(d)
                    zi = zipfile.ZipInfo(d, EPOCH)
                    zi.create_system = 3
                    zi.external_attr = (0o40755 << 16) | 0x10
                    z.writestr(zi, b"")
            zi = zipfile.ZipInfo(TOP + "/" + name, EPOCH)
            zi.create_system = 3                      # Unix: Dateirechte bleiben erhalten (macOS)
            zi.external_attr = (0o100755 if exe else 0o100644) << 16
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, data)


def write_targz(path: str, items: list[tuple[str, bytes, bool]]) -> None:
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.PAX_FORMAT) as t:
        dirs: set[str] = set()
        for name, data, exe in items:
            parts = (TOP + "/" + name).split("/")[:-1]
            for i in range(1, len(parts) + 1):
                d = "/".join(parts[:i])
                if d not in dirs:
                    dirs.add(d)
                    ti = tarfile.TarInfo(d)
                    ti.type, ti.mode, ti.mtime = tarfile.DIRTYPE, 0o755, MTIME
                    t.addfile(ti)
            ti = tarfile.TarInfo(TOP + "/" + name)
            ti.size, ti.mode, ti.mtime = len(data), 0o755 if exe else 0o644, MTIME
            t.addfile(ti, io.BytesIO(data))
    with open(path, "wb") as f, gzip.GzipFile(fileobj=f, mode="wb", mtime=0, filename="") as g:
        g.write(raw.getvalue())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", required=True, help="Version ohne v, z. B. 1.10.0")
    ap.add_argument("--out", default=os.path.join(ROOT, "dist"))
    a = ap.parse_args()
    if not re.fullmatch(r"\d+\.\d+\.\d+", a.version):
        sys.exit(f"Ungültige Version: {a.version} (erwartet X.Y.Z)")
    os.makedirs(a.out, exist_ok=True)
    built = []
    for osname in ("windows", "macos", "linux"):
        items = members(osname, a.version)
        ext = "tar.gz" if osname == "linux" else "zip"
        path = os.path.join(a.out, f"ClaudeBuch-{a.version}-{osname}.{ext}")
        (write_targz if ext == "tar.gz" else write_zip)(path, items)
        built.append(path)
        print(f"{os.path.relpath(path)}  ({len(items)} Dateien, {os.path.getsize(path) // 1024} KiB)")
    sums = "".join(f"{hashlib.sha256(read(p)).hexdigest()}  {os.path.basename(p)}\n" for p in built)
    with open(os.path.join(a.out, "SHA256SUMS.txt"), "w", encoding="utf-8") as f:
        f.write(sums)
    print(sums, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
