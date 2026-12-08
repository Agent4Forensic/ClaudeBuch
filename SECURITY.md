# Sicherheitsrichtlinie · Security Policy

[Deutsch](#deutsch) · [English](#english)

## Deutsch

### Unterstützte Versionen

Das ClaudeBuch ist eine statische Website. Sicherheitskorrekturen fließen ausschließlich in den aktuellen Stand des Zweigs `main` und in das jeweils neueste Release ein. Ältere Releases werden nicht nachgepflegt.

| Version | Unterstützt |
|---|---|
| `main` / neuestes Release | ja |
| ältere Releases | nein |

### Schwachstelle melden

Bitte **keine öffentlichen Issues** für Sicherheitslücken anlegen.

1. Bevorzugt: **[Private Meldung über GitHub](https://github.com/Agent4Forensic/ClaudeBuch/security/advisories/new)** (Reiter *Security* → *Report a vulnerability*).
2. Falls dieser Weg nicht verfügbar ist: an die Kontaktadresse im [GitHub-Profil von @Agent4Forensic](https://github.com/Agent4Forensic) schreiben, oder ein Issue mit dem Titel „Sicherheitskontakt erbeten“ anlegen, **ohne Details**.

Hilfreich sind: betroffene Datei oder URL, Schritte zum Nachvollziehen, erwartetes und tatsächliches Verhalten, mögliche Auswirkung. Bitte keine personenbezogenen Daten Dritter mitschicken.

**Ablauf:** Das ClaudeBuch ist ein unentgeltliches Einzelprojekt. Ziel ist eine Eingangsbestätigung innerhalb von 7 Tagen und eine Behebung bestätigter Lücken so schnell wie möglich. Nach der Behebung wird die Lücke im [CHANGELOG](CHANGELOG.md) genannt. Wer möchte, wird dort namentlich erwähnt. Eine Prämie (Bug Bounty) gibt es nicht.

Bitte halte dich bei Tests an die Regeln für verantwortungsvolles Vorgehen: keine Lasttests oder Denial-of-Service-Angriffe, kein Zugriff auf fremde Daten, keine Veröffentlichung vor der Behebung.

### Was in den Geltungsbereich fällt

- Umgehung der Content Security Policy, eingeschleuste Skripte (XSS) oder sonstige ausführbare Inhalte auf den Seiten
- Fehler in den Sicherheitsheadern (`site/_headers`) oder in `functions/_middleware.js`
- Schwachstellen in den Skripten unter `scripts/` (z. B. Pfad-Traversal im lokalen Webserver), in den Offline-Paketen und ihren Installations-Skripten (`packaging/`) und in `skills/claudbuch-skill-builder/scripts/` (der Skill `claudbuch-work-guide` enthält keine Skripte)
- Unsichere GitHub-Workflows (`.github/workflows/`), etwa zu weit gefasste Rechte oder Einschleusung von Befehlen
- Versehentlich veröffentlichte Geheimnisse (Tokens, Schlüssel) oder personenbezogene Daten im Repository oder in seiner Historie
- Manipulierte oder vom Quellordner abweichende Downloads (`site/downloads/`)

### Nicht im Geltungsbereich

- **Umgehung der Ländersperre per VPN oder Proxy.** Die Sperre ist eine Zugangshürde, kein Schutz vertraulicher Daten. Das ist dokumentiert und gewollt.
- Inhaltliche Fehler oder veraltete Angaben: bitte über die [Korrekturvorlage](https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md) melden.
- Schwachstellen bei Drittanbietern (z. B. GitHub, Browser), die nicht durch dieses Repository verursacht werden
- Fehlende Header oder Einstellungen ohne nachweisbare Auswirkung, Ergebnisse automatischer Scanner ohne Nachweis

### Umgesetzte Schutzmaßnahmen

- **Keine Skripte auf Inhaltsseiten.** Die CSP (`default-src 'none'`) verbietet Skripte. Nur die Sprachwahl (`site/index.html`) und die 404-Seite haben je ein Inline-Skript; ihre SHA-256-Hashes stehen in der CSP und werden von `scripts/site_meta.py` neu berechnet.
- **Keine externen Ressourcen.** Schriften und Bilder liegen im Repository; keine Tracker, keine Cookies, keine Formulare, keine iframes. `scripts/check_site.py` prüft das bei jedem Commit (Prüfung h).
- **HTTP-Sicherheitsheader** (`site/_headers`): CSP mit `frame-ancestors 'none'` und `upgrade-insecure-requests`, HSTS, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, `Cross-Origin-Opener-Policy`.
- **Externe Links** tragen `rel="noopener"`.
- **GitHub-Workflows** mit minimalen Rechten (`contents: read`, Schreibrechte nur wo nötig). Werte aus Ereignissen werden über Umgebungsvariablen übergeben, nicht direkt in Shell-Befehle eingesetzt. Dependabot hält die Actions aktuell (`.github/dependabot.yml`).
- **Lokale Webserver** (`scripts/start.sh`, `start.bat`, `serve.ps1`) sind nur an `127.0.0.1` bzw. `localhost` gebunden. `serve.ps1` liefert nur Dateien innerhalb von `site/` aus.
- **Offline-Pakete** (`packaging/`, Release-Anhänge): nur lesbare Skripte, keine ausführbaren Binärdateien. Installation und Deinstallation arbeiten ausschließlich im Benutzerprofil, ohne Administrator- oder Root-Rechte, und laden nichts nach. Die Pakete werden reproduzierbar gebaut, vor jedem Release auf Windows, macOS und Linux getestet (auch: keine Auslieferung von Dateien außerhalb von `site/`) und mit SHA-256-Prüfsummen (`SHA256SUMS.txt`) veröffentlicht. Sie sind nicht signiert; Hinweise zu den Warnungen von Windows und macOS stehen in der Anleitung im Paket.
- **Skill-Downloads:** Beide Skills enthalten nur lesbaren Quelltext, keine Binärdateien; `claudbuch-work-guide` besteht nur aus Markdown und JSON. Die CI vergleicht jedes ZIP mit seinem Quellordner, jedes Release enthält SHA-256-Prüfsummen.
- **Keine Geheimnisse im Repository.** Die `.gitignore` schließt `.env`, Schlüsseldateien und lokale Einstellungen aus. Die Website benötigt keine Zugangsdaten.

### Empfohlene Einstellungen für den Betreiber

Diese Punkte lassen sich nur in den Einstellungen auf GitHub setzen, nicht im Repository:

- *Settings → Code security*: **Private vulnerability reporting**, **Dependabot alerts**, **Secret scanning** und **Push protection** aktivieren.
- *Settings → Branches*: Schutzregel für `main` (Pull Request und erfolgreiche Prüfung `CI / check` vor dem Zusammenführen, kein Force-Push).
- *Settings → Actions → General*: „Workflow permissions“ auf **Read repository contents** belassen.
- Im eigenen GitHub-Profil unter *Settings → Emails*: **Keep my email addresses private** und **Block command line pushes that expose my email** aktivieren, damit Commits keine private E-Mail-Adresse enthalten.

## English

### Supported versions

ClaudeBuch is a static website. Security fixes go only into the current `main` branch and the latest release. Older releases are not maintained.

### Reporting a vulnerability

Please **do not open public issues** for security vulnerabilities.

1. Preferred: **[private report via GitHub](https://github.com/Agent4Forensic/ClaudeBuch/security/advisories/new)** (*Security* tab → *Report a vulnerability*).
2. If that is not available: write to the contact address on the [GitHub profile of @Agent4Forensic](https://github.com/Agent4Forensic), or open an issue titled "Security contact requested" **without any details**.

Please include the affected file or URL, steps to reproduce, expected and actual behaviour, and the possible impact. ClaudeBuch is a free single-maintainer project. The aim is to acknowledge reports within 7 days and to fix confirmed issues as quickly as possible. There is no bug bounty. Please do not run load or denial-of-service tests, do not access other people's data and do not disclose the issue before it is fixed.

**In scope:** CSP bypass or injected scripts (XSS), flaws in `site/_headers` or `functions/_middleware.js`, vulnerabilities in `scripts/`, `packaging/` (offline packages, installers) and `skills/claudbuch-skill-builder/scripts/`, insecure GitHub workflows, leaked secrets or personal data in the repository or its history, tampered downloads.

**Out of scope:** bypassing the geo-restriction with a VPN or proxy (it is an access hurdle, not a protection of confidential data), content errors (please use the [correction template](https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md)), vulnerabilities in third-party services, and scanner findings without demonstrated impact.

**Measures in place:** no scripts on content pages (CSP `default-src 'none'`; the two inline scripts are allowed by SHA-256 hash), no external resources, trackers, cookies, forms or iframes, HTTP security headers incl. HSTS, `rel="noopener"` on external links, least-privilege GitHub workflows, local web servers bound to `127.0.0.1`, offline packages with readable scripts only that install and uninstall within the user profile without admin rights (tested on Windows, macOS and Linux before every release), readable skill source without binaries (the work guide skill is Markdown and JSON only) plus SHA-256 checksums in every release. Details in the German section above.
