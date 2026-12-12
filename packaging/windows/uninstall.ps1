# Entfernt das ClaudeBuch vollständig: laufende ClaudeBuch-Fenster, Programmordner, Verknüpfungen,
# Eintrag unter Einstellungen > Apps und %LOCALAPPDATA%\Programs, falls erst die Installation ihn angelegt hat
# und er leer ist. Es bleiben keine Dateien oder Registry-Einträge zurück.
$ErrorActionPreference = 'Continue'

$dest = Join-Path $env:LOCALAPPDATA 'Programs\ClaudeBuch'
$parent = Split-Path $dest -Parent
$key  = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\ClaudeBuch'

# Laufende ClaudeBuch-Fenster und -Server aus diesem Programmordner beenden (sie sperren sonst den Ordner)
function Stop-ClaudeBuch([string]$dir) {
  $procs = Get-CimInstance Win32_Process -Filter "Name='cmd.exe' OR Name='powershell.exe' OR Name='pwsh.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.ProcessId -ne $PID -and $_.CommandLine -and
      $_.CommandLine.IndexOf($dir, [StringComparison]::OrdinalIgnoreCase) -ge 0 -and
      ($_.CommandLine -match 'Start ClaudeBuch\.cmd|serve\.ps1') }
  # zuerst das Fenster (cmd), damit es nach dem Ende des Servers nichts mehr öffnet
  foreach ($p in @($procs | Sort-Object { if ($_.Name -eq 'cmd.exe') { 0 } else { 1 } })) {
    Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
  }
  if ($procs) { Start-Sleep -Milliseconds 800 }
}

Stop-ClaudeBuch $dest

foreach ($dir in [Environment]::GetFolderPath('Programs'), [Environment]::GetFolderPath('Desktop')) {
  if (-not $dir) { continue }
  $lnk = Join-Path $dir 'ClaudeBuch.lnk'
  if (Test-Path -LiteralPath $lnk) { Remove-Item -LiteralPath $lnk -Force }
}
if (Test-Path -LiteralPath $key) { Remove-Item -LiteralPath $key -Recurse -Force }

if (Test-Path -LiteralPath $dest) {
  $created = Test-Path -LiteralPath (Join-Path $dest '.created-programs-dir')
  $here = [IO.Path]::GetFullPath($PSScriptRoot).TrimEnd('\')
  $inside = $here.StartsWith([IO.Path]::GetFullPath($dest).TrimEnd('\'), [StringComparison]::OrdinalIgnoreCase)
  if ($inside) {
    # Läuft aus dem Programmordner selbst: ein kleines Hilfsskript in %TEMP% löscht den Ordner in einem
    # eigenen, unsichtbaren Prozess (bis zu 15 Versuche im Sekundenabstand) und danach sich selbst.
    $helper = Join-Path $env:TEMP ('claudebuch-uninstall-' + [Guid]::NewGuid().ToString('N') + '.ps1')
    $body = @'
param([string]$d, [string]$p, [string]$created)
Start-Sleep -Seconds 2
for ($i = 0; $i -lt 15 -and (Test-Path -LiteralPath $d); $i++) {
  Remove-Item -LiteralPath $d -Recurse -Force -ErrorAction SilentlyContinue
  if (Test-Path -LiteralPath $d) { Start-Sleep -Seconds 1 }
}
if ($created -eq '1' -and -not (Test-Path -LiteralPath $d) -and -not (Get-ChildItem -LiteralPath $p -Force -ErrorAction SilentlyContinue)) {
  Remove-Item -LiteralPath $p -Force -ErrorAction SilentlyContinue
}
Remove-Item -LiteralPath $PSCommandPath -Force -ErrorAction SilentlyContinue
'@
    Set-Content -LiteralPath $helper -Value $body -Encoding UTF8
    $flag = if ($created) { '1' } else { '0' }
    Start-Process -FilePath 'powershell.exe' -WindowStyle Hidden -WorkingDirectory $env:TEMP -ArgumentList @(
      '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', ('"' + $helper + '"'), ('"' + $dest + '"'), ('"' + $parent + '"'), $flag)
  } else {
    for ($i = 0; $i -lt 10 -and (Test-Path -LiteralPath $dest); $i++) {
      Remove-Item -LiteralPath $dest -Recurse -Force -ErrorAction SilentlyContinue
      if (Test-Path -LiteralPath $dest) { Start-Sleep -Seconds 1 }
    }
    if (Test-Path -LiteralPath $dest) {
      Write-Host "Der Ordner konnte nicht vollständig gelöscht werden / Folder could not be removed completely: $dest"
    } elseif ($created -and -not (Get-ChildItem -LiteralPath $parent -Force -ErrorAction SilentlyContinue)) {
      Remove-Item -LiteralPath $parent -Force -ErrorAction SilentlyContinue
    }
  }
}

Write-Host 'Das ClaudeBuch wurde entfernt. / ClaudeBuch has been removed.'
