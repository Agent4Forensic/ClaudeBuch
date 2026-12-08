@echo off
REM ClaudeBuch installieren / install ClaudeBuch (nur fuer den aktuellen Benutzer, keine Administratorrechte)
setlocal
title ClaudeBuch - Installation
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\install.ps1"
echo.
pause
