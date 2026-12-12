# Installiert das ClaudeBuch für den aktuellen Benutzer (keine Administratorrechte nötig).
#   Programmordner:  %LOCALAPPDATA%\Programs\ClaudeBuch
#   Verknüpfungen:   Startmenü und Desktop
#   Entfernen:       Einstellungen > Apps (Eintrag "ClaudeBuch") oder Uninstall.cmd
$ErrorActionPreference = 'Stop'

$src  = Split-Path $PSScriptRoot -Parent
$dest = Join-Path $env:LOCALAPPDATA 'Programs\ClaudeBuch'
$version = (Get-Content -LiteralPath (Join-Path $src 'VERSION.txt') -ErrorAction SilentlyContinue | Select-Object -First 1)
if (-not $version) { $version = '0.0.0' }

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

if ([IO.Path]::GetFullPath($src).TrimEnd('\') -ieq [IO.Path]::GetFullPath($dest).TrimEnd('\')) {
  Write-Host 'Das ClaudeBuch ist bereits installiert. / ClaudeBuch is already installed.'
  exit 0
}

try {
  Write-Host "Installiere ClaudeBuch $version nach / Installing to: $dest"
  # Merken, ob erst diese Installation %LOCALAPPDATA%\Programs anlegt; die Deinstallation entfernt ihn dann wieder (falls leer)
  $created = (Test-Path -LiteralPath (Join-Path $dest '.created-programs-dir')) -or -not (Test-Path -LiteralPath (Split-Path $dest -Parent))
  if (Test-Path -LiteralPath $dest) {   # Aktualisierung
    Stop-ClaudeBuch $dest
    Remove-Item -LiteralPath $dest -Recurse -Force
  }
  New-Item -ItemType Directory -Path $dest -Force | Out-Null
  if ($created) { New-Item -ItemType File -Path (Join-Path $dest '.created-programs-dir') -Force | Out-Null }
  foreach ($item in 'site', 'scripts', 'Start ClaudeBuch.cmd', 'Uninstall.cmd', 'LIESMICH.txt', 'README.txt', 'VERSION.txt', 'LICENSE.txt', 'claudebuch.ico') {
    $p = Join-Path $src $item
    if (Test-Path -LiteralPath $p) { Copy-Item -LiteralPath $p -Destination $dest -Recurse -Force }
  }
  # Download-Markierung entfernen, damit Windows beim Start nicht nachfragt
  Get-ChildItem -LiteralPath $dest -Recurse -File | Unblock-File

  $start = Join-Path $dest 'Start ClaudeBuch.cmd'
  $icon  = Join-Path $dest 'claudebuch.ico'
  $shell = New-Object -ComObject WScript.Shell
  foreach ($dir in [Environment]::GetFolderPath('Programs'), [Environment]::GetFolderPath('Desktop')) {
    if (-not $dir) { continue }
    $lnk = $shell.CreateShortcut((Join-Path $dir 'ClaudeBuch.lnk'))
    $lnk.TargetPath = $start
    $lnk.WorkingDirectory = $dest
    $lnk.IconLocation = "$icon,0"
    $lnk.Description = 'ClaudeBuch - Lernhandbuch zu Claude (offline)'
    $lnk.WindowStyle = 7   # minimiert: nur der Browser erscheint
    $lnk.Save()
  }

  # Eintrag unter Einstellungen > Apps, damit sich das ClaudeBuch dort entfernen lässt
  $key = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\ClaudeBuch'
  New-Item -Path $key -Force | Out-Null
  $size = [int]((Get-ChildItem -LiteralPath $dest -Recurse -File | Measure-Object -Property Length -Sum).Sum / 1KB)
  $values = @{
    DisplayName = 'ClaudeBuch'; DisplayVersion = $version; Publisher = 'Agent4Forensic'
    InstallLocation = $dest; DisplayIcon = $icon
    UninstallString = '"' + (Join-Path $dest 'Uninstall.cmd') + '"'
    QuietUninstallString = 'powershell -NoProfile -ExecutionPolicy Bypass -File "' + (Join-Path $dest 'scripts\uninstall.ps1') + '"'
  }
  foreach ($k in $values.Keys) { New-ItemProperty -Path $key -Name $k -Value $values[$k] -PropertyType String -Force | Out-Null }
  foreach ($k in 'NoModify', 'NoRepair') { New-ItemProperty -Path $key -Name $k -Value 1 -PropertyType DWord -Force | Out-Null }
  New-ItemProperty -Path $key -Name 'EstimatedSize' -Value $size -PropertyType DWord -Force | Out-Null

  Write-Host ''
  Write-Host 'Fertig. Start über die Verknüpfung "ClaudeBuch" auf dem Desktop oder im Startmenü.'
  Write-Host 'Done. Start ClaudeBuch from the desktop or Start menu shortcut.'
  Write-Host 'Entfernen / Remove: Einstellungen > Apps > ClaudeBuch, oder / or Uninstall.cmd'
} catch {
  Write-Host "Installation fehlgeschlagen / Installation failed: $($_.Exception.Message)"
  exit 1
}
