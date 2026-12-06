@echo off
REM Startet das ClaudeBuch lokal: http://127.0.0.1:8080
REM Nutzt Python, falls vorhanden, sonst den PowerShell-Server (serve.ps1, ohne Installation).
setlocal
set PORT=%1
if "%PORT%"=="" set PORT=8080
set DIR=%~dp0..\site

REM Python-Launcher "py" bevorzugen; "python" nur, wenn es wirklich Python 3 ist
REM (nicht der Platzhalter aus dem Microsoft Store).
set PY=
py -3 -c "import sys" >nul 2>nul && set PY=py -3
if not defined PY python -c "import sys; sys.exit(sys.version_info < (3, 7))" >nul 2>nul && set PY=python
if defined PY (
  echo ClaudeBuch laeuft auf http://127.0.0.1:%PORT%  ^(Beenden: Strg+C^)
  start "" "http://127.0.0.1:%PORT%"
  %PY% -m http.server %PORT% --bind 127.0.0.1 --directory "%DIR%"
  goto :eof
)

echo Python nicht gefunden - starte PowerShell-Server.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0serve.ps1" -Port %PORT%
