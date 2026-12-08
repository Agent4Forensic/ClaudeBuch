@echo off
REM ClaudeBuch starten / start ClaudeBuch
REM Startet einen lokalen Webserver (nur auf diesem Rechner erreichbar) und oeffnet den Browser.
REM Benoetigt nur die in Windows enthaltene PowerShell. Beenden: Fenster schliessen.
setlocal
title ClaudeBuch
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\serve.ps1" %*
if errorlevel 1 (
  echo.
  echo Der lokale Server konnte nicht starten. Das ClaudeBuch wird direkt als Datei geoeffnet.
  echo The local server could not start. Opening ClaudeBuch as a local file.
  start "" "%~dp0site\index.html"
  pause
)
