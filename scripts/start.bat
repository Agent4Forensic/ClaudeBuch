@echo off
REM Startet das ClaudeBuch lokal: http://127.0.0.1:8080
REM Nutzt Python, falls vorhanden, sonst den PowerShell-Server (serve.ps1, ohne Installation).
setlocal
set PORT=%1
if "%PORT%"=="" set PORT=8080
set DIR=%~dp0..\site

where python >nul 2>nul
if %ERRORLEVEL%==0 (
  echo ClaudeBuch laeuft auf http://127.0.0.1:%PORT%  ^(Beenden: Strg+C^)
  start "" "http://127.0.0.1:%PORT%"
  python -m http.server %PORT% --bind 127.0.0.1 --directory "%DIR%"
  goto :eof
)

echo Python nicht gefunden - starte PowerShell-Server.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0serve.ps1" -Port %PORT%
