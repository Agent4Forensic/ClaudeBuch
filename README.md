<p align="center">
  <img src="site/favicon.svg" width="72" height="72" alt="">
</p>

<h1 align="center">ClaudBuch</h1>

<p align="center">
  Ein unabhängiges Lernhandbuch für die Arbeit mit Claude – von Prompting und Kontext über Skills und MCP bis zu Orchestrierung, Qualitätssicherung und Sicherheit.<br>
  <strong>Deutsch · Deutsch (Schweiz) · English · Français</strong>
</p>

<p align="center">
  <a href="https://agent4forensic.github.io/ClaudBuch/"><strong>Online lesen</strong></a> ·
  <a href="SOURCES.md">Quellen</a> ·
  <a href="CHANGELOG.md">Änderungen</a> ·
  <a href="https://github.com/Agent4Forensic/ClaudBuch/issues/new?template=korrektur.md">Fehler melden</a>
</p>

---

## Inhalt

Das ClaudBuch besteht aus sechs Teilen mit 17 Kapiteln. Jedes Kapitel kombiniert Erklärungen, Diagramme und Vorlagen zum Kopieren.

| Teil | Kapitel |
|---|---|
| 1 · Grundlagen | 01 Das Modell verstehen · 02 Die Werkzeugkiste · 03 Kommunikation |
| 2 · Planen & Wissen | 04 Ziele & Lösungswege (inkl. Rollen- und Führungsmodelle) · 05 Kontext & Gedächtnis · 06 Skills |
| 3 · Werkzeuge & Code | 07 Anbindung: MCP & Software · 08 Code, Agent oder eigenes Modell |
| 4 · Automatisieren & Qualität | 09 Orchestrierung & Workflows · 10 Qualität: Unslop, Review, Selbstverbesserung |
| 5 · Betrieb & Praxis | 11 Effizienz & Tokens · 12 Sicherheit & Isolation · 13 Spickzettel · 14 Anleitung in einfachen Schritten |
| 6 · Cutting Edge | 15 Was die besten Projekte heute anders machen · 16 Die meistgenutzten Skills – seziert · 17 Quellen |

## Qualitätsanspruch

- **Belegt:** Überprüfbare Aussagen sind mit Primärquellen verlinkt – vor allem Anthropics Dokumentation und Engineering-Blog. Die vollständige Liste steht in [SOURCES.md](SOURCES.md).
- **Gekennzeichnet:** Wörtliche Zitate stehen in Anführungszeichen, mit Original und Quelle.
- **Datiert:** Stand aller Angaben ist Dezember 2026. Installationszahlen von Skills sind Momentaufnahmen mit Quelle und Datum.
- **Getrennt:** Empfehlungen und Faustregeln des Handbuchs sind als solche formuliert und nicht als Herstellerangabe ausgegeben.

Produkte rund um Claude ändern sich schnell. Wenn dir eine veraltete oder falsche Angabe auffällt, [melde sie bitte](https://github.com/Agent4Forensic/ClaudBuch/issues/new?template=korrektur.md) – idealerweise mit Quelle.

## Lokal ansehen

Die Seite besteht aus statischem HTML ohne Build-Schritt und ohne Abhängigkeiten. Ohne Internet greifen Systemschriften statt Google Fonts; Inhalt und Layout bleiben vollständig.

| System | Befehl | Voraussetzung |
|---|---|---|
| Windows | `scripts\start.bat` | Python – oder nur PowerShell (Fallback `scripts\serve.ps1`) |
| Linux / macOS | `sh scripts/start.sh` | Python 3 |
| Ohne Server | `site/index.html` im Browser öffnen | – |

Der lokale Server ist nur auf dem eigenen Rechner erreichbar (`127.0.0.1` bzw. `localhost`), Standardport `8080`.

## Projektstruktur

```
site/                 Veröffentlichte Website (GitHub Pages)
├── index.html        Sprachwahl nach Browsersprache
├── de/ de-ch/ en/ fr/  je 6 Seiten: index.html, teil2.html … teil6.html
├── 404.html
└── favicon.svg
scripts/              Lokaler Webserver (start.sh, start.bat, serve.ps1)
.github/workflows/    Deployment auf GitHub Pages inkl. Prüfung interner Links
SOURCES.md            Alle Quellen
CHANGELOG.md          Änderungshistorie
```

## Veröffentlichung

Jeder Push auf `main`, der `site/` betrifft, wird automatisch über GitHub Actions auf GitHub Pages veröffentlicht. Vorher prüft der Workflow, dass alle internen Links auflösen.

Einmalige Einrichtung im Repository: **Settings → Pages → Build and deployment → Source: „GitHub Actions“**.

## Hinweis

Das ClaudBuch ist ein unabhängiges Lernprojekt. Es wurde nicht von Anthropic erstellt, geprüft oder freigegeben. Claude ist eine Marke von Anthropic. Alle Angaben ohne Gewähr; maßgeblich ist die jeweils aktuelle Herstellerdokumentation.

---

## English

**ClaudBuch** is an independent handbook on working with Claude – prompting, context, skills, MCP, orchestration, quality assurance and security – available in German, Swiss German, English and French. Verifiable statements link to primary sources (see [SOURCES.md](SOURCES.md)); all information reflects the state of December 2026. The site is plain static HTML: open `site/index.html` or run `scripts/start.sh` / `scripts\start.bat`. ClaudBuch is not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic.
