# Minimaler statischer Webserver ohne Abhängigkeiten (Windows PowerShell 5.1 / PowerShell 7)
# Nur lokal erreichbar. Aufruf: powershell -ExecutionPolicy Bypass -File serve.ps1 [-Port 8080]
# Ist der Port belegt, werden die nächsten 20 Ports probiert. -NoBrowser: Browser nicht öffnen (Tests).
param([int]$Port = 8080, [switch]$NoBrowser)

$root = (Resolve-Path (Join-Path $PSScriptRoot '..\site')).Path
$rootSep = $root.TrimEnd('\') + '\'   # mit Trennzeichen: schliesst Nachbarordner wie site-alt aus
$mime = @{
  '.html' = 'text/html; charset=utf-8'; '.css' = 'text/css; charset=utf-8'
  '.js' = 'text/javascript; charset=utf-8'; '.svg' = 'image/svg+xml'
  '.png' = 'image/png'; '.jpg' = 'image/jpeg'; '.woff2' = 'font/woff2'; '.json' = 'application/json'
  '.md' = 'text/markdown; charset=utf-8'; '.txt' = 'text/plain; charset=utf-8'; '.xml' = 'application/xml'
  '.zip' = 'application/zip'
}

$listener = $null
$want = $Port
for (; $Port -le $want + 20; $Port++) {
  $l = New-Object System.Net.HttpListener
  $l.Prefixes.Add("http://localhost:$Port/")   # localhost: keine Admin-Rechte nötig
  try { $l.Start(); $listener = $l; break } catch { $l.Close() }
}
if (-not $listener) {
  Write-Host "Ports $want-$($want + 20) sind belegt. Anderen Port angeben, z. B.: -Port 9000"
  exit 1
}
if ($Port -ne $want) { Write-Host "Port $want ist belegt (läuft das ClaudeBuch schon?) - weiche auf $Port aus." }
Write-Host "ClaudeBuch läuft auf http://localhost:$Port  (Beenden: Strg+C oder Fenster schließen)"
Write-Host "ClaudeBuch is running at http://localhost:$Port  (stop: Ctrl+C or close this window)"
if (-not $NoBrowser) {
  try { Start-Process "http://localhost:$Port/" } catch { Write-Host "Bitte im Browser öffnen / open in a browser: http://localhost:$Port/" }
}

try {
  while ($listener.IsListening) {
    # Asynchron mit kurzem Warten, damit Strg+C das Skript beenden kann
    $task = $listener.GetContextAsync()
    while (-not $task.AsyncWaitHandle.WaitOne(500)) { }
    $ctx = $task.GetAwaiter().GetResult()
    $rel = [Uri]::UnescapeDataString($ctx.Request.Url.AbsolutePath.TrimStart('/'))
    if ([string]::IsNullOrEmpty($rel) -or $rel.EndsWith('/')) { $rel = $rel + 'index.html' }
    $res = $ctx.Response
    try {
      $full = [IO.Path]::GetFullPath((Join-Path $root $rel))
      # Schutz vor Pfad-Traversal: nur Dateien innerhalb von site\
      if ($full.StartsWith($rootSep, [StringComparison]::OrdinalIgnoreCase) -and (Test-Path -LiteralPath $full -PathType Leaf)) {
        $ext = [IO.Path]::GetExtension($full).ToLower()
        $res.ContentType = $(if ($mime.ContainsKey($ext)) { $mime[$ext] } else { 'application/octet-stream' })
        $bytes = [IO.File]::ReadAllBytes($full)
      } else {
        $res.StatusCode = 404
        $res.ContentType = 'text/plain; charset=utf-8'
        $bytes = [Text.Encoding]::UTF8.GetBytes('404 - nicht gefunden')
      }
      $res.ContentLength64 = $bytes.Length
      $res.OutputStream.Write($bytes, 0, $bytes.Length)
    } catch {
      # ungültiger Pfad oder abgebrochene Verbindung: nächste Anfrage
    } finally {
      $res.Close()
    }
  }
} finally {
  $listener.Stop()
}
