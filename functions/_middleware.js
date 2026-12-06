// ClaudeBuch – Zugriff nur aus freigegebenen Ländern (Root-Middleware).
// Läuft vor jeder Anfrage, auch für statische Dateien. Land: request.cf.country (zwei Buchstaben).
// Hinweis: Geo-Sperren lassen sich per VPN umgehen; sie sind eine Zugangshürde, kein Schutz vertraulicher Daten.

// Freigegeben: EU-27, Schweiz, USA, Kanada. Änderungen nur hier vornehmen.
const ALLOWED = new Set([
  // EU-27
  "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE",
  "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE",
  // weitere
  "CH", "US", "CA",
]);

const BLOCKED_PAGE = `<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>403 · ClaudeBuch</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#F3F1EA;color:#1B1B19;
font-family:Consolas,'Courier New',monospace;padding:24px;box-sizing:border-box}main{max-width:640px}
h1{margin:0 0 16px;font-size:32px}p{margin:0 0 10px;line-height:1.6}</style></head>
<body><main><h1>403</h1>
<p lang="de">Diese Seite ist in deiner Region nicht verfügbar.</p>
<p lang="en">This site is not available in your region.</p>
<p lang="fr">Ce site n'est pas disponible dans ta région.</p>
</main></body></html>`;

export async function onRequest(context) {
  const country = context.request.cf && context.request.cf.country;
  if (country && ALLOWED.has(country)) {
    return context.next();
  }
  return new Response(BLOCKED_PAGE, {
    status: 403,
    headers: {
      "Content-Type": "text/html; charset=utf-8",
      "Cache-Control": "no-store",
      "Content-Security-Policy": "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'",
      "X-Content-Type-Options": "nosniff",
      "Referrer-Policy": "no-referrer",
      "Strict-Transport-Security": "max-age=31536000",
      "X-Robots-Tag": "noindex",
      "X-Frame-Options": "DENY",
    },
  });
}
