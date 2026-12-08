@echo off
REM ClaudeBuch entfernen / uninstall ClaudeBuch
setlocal
title ClaudeBuch - Deinstallation
REM Arbeitsverzeichnis ausserhalb des Programmordners, damit er geloescht werden kann
cd /d "%TEMP%"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\uninstall.ps1"
echo.
pause
exit /b
