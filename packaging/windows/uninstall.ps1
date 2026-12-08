# Entfernt das ClaudeBuch vollständig: Programmordner, Verknüpfungen und Eintrag unter Einstellungen > Apps.
# Es bleiben keine Dateien oder Registry-Einträge zurück.
$ErrorActionPreference = 'Continue'

$dest = Join-Path $env:LOCALAPPDATA 'Programs\ClaudeBuch'
$key  = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\ClaudeBuch'

foreach ($dir in [Environment]::GetFolderPath('Programs'), [Environment]::GetFolderPath('Desktop')) {
  if (-not $dir) { continue }
  $lnk = Join-Path $dir 'ClaudeBuch.lnk'
  if (Test-Path -LiteralPath $lnk) { Remove-Item -LiteralPath $lnk -Force }
}
if (Test-Path -LiteralPath $key) { Remove-Item -LiteralPath $key -Recurse -Force }

if (Test-Path -LiteralPath $dest) {
  $here = [IO.Path]::GetFullPath($PSScriptRoot).TrimEnd('\')
  $inside = $here.StartsWith([IO.Path]::GetFullPath($dest).TrimEnd('\'), [StringComparison]::OrdinalIgnoreCase)
  if ($inside) {
    # Läuft aus dem Programmordner selbst: nach kurzer Pause in einem eigenen Prozess löschen
    Start-Process -FilePath $env:ComSpec -ArgumentList ('/c timeout /t 3 /nobreak >nul & rd /s /q "' + $dest + '"') -WindowStyle Hidden -WorkingDirectory $env:TEMP
  } else {
    Remove-Item -LiteralPath $dest -Recurse -Force
  }
}

Write-Host 'Das ClaudeBuch wurde entfernt. / ClaudeBuch has been removed.'
Write-Host '(Ein noch offenes ClaudeBuch-Fenster bitte schließen. / Please close any open ClaudeBuch window.)'
