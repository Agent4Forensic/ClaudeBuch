<p align="center">
  <img src="site/favicon.svg" width="72" height="72" alt="">
</p>

<h1 align="center">ClaudeBuch</h1>

<p align="center">
  Ein unabhängiges Lernhandbuch für die Arbeit mit Claude – von Prompting und Kontext über Skills und MCP bis zu Orchestrierung, Qualitätssicherung und Sicherheit.<br>
  <strong>Deutsch · Deutsch (Schweiz) · English · Français</strong>
</p>

<p align="center">
  <a href="https://claudebuch.pages.dev/"><strong>Online lesen</strong></a> ·
  <a href="SOURCES.md">Quellen</a> ·
  <a href="CHANGELOG.md">Änderungen</a> ·
  <a href="https://github.com/Agent4Forensic/ClaudBuch/issues/new?template=korrektur.md">Fehler melden</a>
</p>

---

## Inhalt

Das ClaudeBuch besteht aus sechs Teilen mit 18 Kapiteln. Jedes Kapitel kombiniert Erklärungen, Diagramme und Vorlagen zum Kopieren.

| Teil | Kapitel |
|---|---|
| 1 · Grundlagen | 01 Das Modell verstehen · 02 Die Werkzeugkiste · 03 Kommunikation |
| 2 · Planen & Wissen | 04 Ziele & Lösungswege (inkl. Rollen- und Führungsmodelle) · 05 Kontext & Gedächtnis (inkl. Projektstart) · 06 Skills |
| 3 · Werkzeuge & Code | 07 Anbindung: MCP & Software · 08 Code, Agent oder eigenes Modell |
| 4 · Automatisieren & Qualität | 09 Orchestrierung & Workflows · 10 Qualität: Unslop, Review, Selbstverbesserung |
| 5 · Betrieb & Praxis | 11 Effizienz & Tokens · 12 Sicherheit & Isolation (inkl. Manipulationstechniken) · 13 Spickzettel (inkl. Best-Result-Playbook) · 14 Anleitung in einfachen Schritten |
| 6 · Cutting Edge | 15 Was die besten Projekte heute anders machen · 16 Die meistgenutzten Skills – seziert · 17 Der ClaudeBuch Skill-Builder · 18 Quellen |

## Qualitätsanspruch

- **Belegt:** Überprüfbare Aussagen sind mit Primärquellen verlinkt – vor allem Anthropics Dokumentation und Engineering-Blog. Die vollständige Liste steht in [SOURCES.md](SOURCES.md).
- **Gekennzeichnet:** Wörtliche Zitate stehen in Anführungszeichen, mit Original und Quelle.
- **Datiert:** Stand aller Angaben ist Dezember 2026. Installationszahlen von Skills sind Momentaufnahmen mit Quelle und Datum.
- **Getrennt:** Empfehlungen und Faustregeln des Handbuchs sind als solche formuliert und nicht als Herstellerangabe ausgegeben.

Produkte rund um Claude ändern sich schnell. Wenn dir eine veraltete oder falsche Angabe auffällt, [melde sie bitte](https://github.com/Agent4Forensic/ClaudBuch/issues/new?template=korrektur.md) – idealerweise mit Quelle.

## Skill-Builder: dein eigener Skill per Interview

Im Ordner [`skills/claudbuch-skill-builder/`](skills/claudbuch-skill-builder/) liegt ein installierbarer Agent Skill. Er wendet alles aus dem ClaudeBuch an und baut per Interview genau den einen Skill, den du brauchst – auf Deutsch, Schweizer Hochdeutsch, Englisch oder Französisch.

| Umgebung | Installation |
|---|---|
| claude.ai | [ZIP herunterladen](site/downloads/claudbuch-skill-builder.zip) → Customize › Skills → „+“ → Upload a skill (Code-Ausführung muss aktiviert sein) |
| Claude Code (persönlich) | Ordner nach `~/.claude/skills/claudbuch-skill-builder/` kopieren |
| Claude Code (Projekt) | Ordner nach `.claude/skills/claudbuch-skill-builder/` im Projekt kopieren |
| skills CLI | `npx skills add Agent4Forensic/ClaudBuch --skill claudbuch-skill-builder -a claude-code` |

Der Skill enthält zwei Python-Hilfsskripte (Validator, Packer) als lesbaren Quelltext, keine Binärdateien. Vor dem Ausführen lesen; jedes Release enthält zusätzlich eine SHA-256-Prüfsumme des ZIP.

Details und Quellen: [`references/install.md`](skills/claudbuch-skill-builder/references/install.md) sowie Kapitel 17 der Website. Start: „Hilf mir, einen Skill zu bauen“ bzw. „Help me build a skill“.

## Lokal ansehen

Die Website ist reines statisches HTML: kein Build, keine Installation von Paketen, keine Internetverbindung nötig. Schriften (Space Grotesk, Inter, JetBrains Mono, SIL Open Font License) liegen in `site/fonts/`; die Seite lädt nichts von außen.

**1. Dateien holen** – eine der beiden Varianten:

- Ohne Git: auf GitHub **Code → Download ZIP**, ZIP entpacken.
- Mit Git:
  ```sh
  git clone https://github.com/Agent4Forensic/ClaudBuch.git
  cd ClaudBuch
  ```

**2. Starten** – im entpackten bzw. geklonten Ordner:

| System | So geht's | Voraussetzung |
|---|---|---|
| Windows | Doppelklick auf `scripts\start.bat` (oder in der Eingabeaufforderung: `scripts\start.bat`) | keine – nutzt Python, falls installiert, sonst PowerShell (`scripts\serve.ps1`) |
| macOS / Linux | im Terminal: `sh scripts/start.sh` | Python 3 (unter macOS und den meisten Linux-Systemen vorhanden) |

Der Browser öffnet sich automatisch mit **http://127.0.0.1:8080**. Falls nicht, die Adresse von Hand aufrufen. Die Startseite leitet in die Sprache des Browsers weiter (Auswahl ohne Weiterleitung: `/?wahl`); oben rechts und im Footer jeder Seite lässt sich DE, DE-CH, EN oder FR wählen.

**3. Beenden** – im Fenster des Servers **Strg+C** (macOS: **Ctrl+C**) drücken oder das Fenster schließen.

**Anderer Port**, falls 8080 belegt ist: `scripts\start.bat 9000` bzw. `sh scripts/start.sh 9000`, dann http://127.0.0.1:9000 öffnen.

**Ganz ohne Server:** `site/index.html` (oder direkt `site/de/index.html`) per Doppelklick im Browser öffnen. Inhalte, Grafiken und Schriften funktionieren auch so.

Der lokale Server ist nur auf dem eigenen Rechner erreichbar (gebunden an `127.0.0.1`), nicht im Netzwerk.

## Projektstruktur

```
site/                   Veröffentlichte Website (Cloudflare Pages, Ausgabeverzeichnis)
├── index.html          Sprachwahl nach Browsersprache
├── de/ de-ch/ en/ fr/  je 6 Seiten (index.html, teil2.html … teil6.html) und dieselben als .md
├── fonts/              selbst gehostete Schriften mit OFL-Lizenztexten
├── llms.txt            Übersicht für KI-Assistenten (Vorschlag llmstxt.org), llms-full.txt (Volltext DE/EN)
├── sitemap.xml         alle Seiten mit hreflang-Verweisen; robots.txt
├── _headers            HTTP-Sicherheitsheader für Cloudflare Pages (erzeugt)
├── og.png              Vorschaubild für Links (1200 × 630)
├── 404.html, favicon.svg
└── downloads/          Skill-Builder als ZIP
functions/_middleware.js  Ländersperre (Cloudflare Pages Functions)
skills/                 Skill-Builder (Agent Skill) inkl. Validator und Packer
scripts/                Lokaler Webserver (start.sh, start.bat, serve.ps1),
                        check_site.py (Prüfung), site_meta.py (Metadaten, Markdown, Sitemap, Header),
                        test_middleware.mjs (Test der Ländersperre)
.github/workflows/      ci.yml: Prüfungen bei jedem Push und Pull Request
                        maintenance.yml: wöchentliche Wartungsprüfung (Seite + externe Links)
                        release.yml: Release mit Notizen und Skill-ZIP (Tag v* oder manuell)
                        pages.yml: optionales GitHub-Pages-Deployment, nur manuell
CITATION.cff          Zitierangaben
SOURCES.md            Alle Quellen
CHANGELOG.md          Änderungshistorie
CLAUDE.md             Arbeitsanweisungen für Claude Code
MAINTENANCE.md        Pflegeanleitung und Aktualitätsprüfung
DEPLOY.md             Deploy-Checkliste (Cloudflare Pages, Smoke-Tests, Rollback)
```

## Pflege & Aktualität

Das ClaudeBuch ist darauf ausgelegt, von Menschen und von Claude Code gemeinsam aktuell gehalten zu werden:

- [CLAUDE.md](CLAUDE.md) – verbindliche Regeln für Claude Code (Inhaltsregeln, Sprachfassungen, Quellen, Faktenprüfung).
- [MAINTENANCE.md](MAINTENANCE.md) – Pflegeanleitung mit monatlichem Prompt zur Aktualitätsprüfung, Checkliste zeitkritischer Angaben und Ablauf für Korrekturmeldungen.
- `python3 scripts/check_site.py` prüft vor jedem Commit Struktur, Links, Quellen und Footer aller Sprachfassungen.
- Ein [wöchentlicher Workflow](.github/workflows/maintenance.yml) prüft die Seite und alle externen Links und meldet Probleme im Issue „Wöchentlicher Wartungsbericht“.

## Veröffentlichung

Die Website läuft auf **Cloudflare Pages** (Free-Plan) und wird bei jedem Push auf `main` automatisch neu veröffentlicht (Git-Integration). Einmalige Einrichtung im Cloudflare-Dashboard:

1. **Workers & Pages → Create → Pages → Import an existing Git repository**, GitHub verbinden und nur das Repository `ClaudeBuch` freigeben.
2. Projektname `claudebuch`, Produktionszweig `main`, Framework preset **None**, Build command **leer**, Build output directory **`site`**, Root directory leer (Repository-Wurzel, damit `functions/` gefunden wird).
3. Optional unter **Settings → Build → Branch control** Vorschau-Deployments abschalten.

Zugriff ist nur aus der EU, der Schweiz, den USA und Kanada möglich (`functions/_middleware.js`, Landeserkennung durch Cloudflare). Weicht die zugewiesene Adresse von `claudebuch.pages.dev` ab, `BASE` in `scripts/site_meta.py` anpassen und das Skript ausführen.

Nach Inhaltsänderungen: `python3 scripts/site_meta.py` (Metadaten, Markdown, Sitemap, Header), dann `python3 scripts/check_site.py`.

## Autor

Idee, Konzept und inhaltliche Vorgaben: **Jan ([@Agent4Forensic](https://github.com/Agent4Forensic))**. Umsetzung mit Unterstützung von Claude (Anthropic). Zitierhinweis: [CITATION.cff](CITATION.cff).

## Lizenz

© 2026 Jan (Agent4Forensic). Das ClaudeBuch steht unter der Lizenz **[Creative Commons Namensnennung – Nicht kommerziell – Keine Bearbeitungen 4.0 International (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.de)**, Volltext in [LICENSE](LICENSE).

- **Erlaubt:** ansehen, lesen, zitieren sowie unveränderte Kopien nicht kommerziell weitergeben, jeweils mit Namensnennung („ClaudeBuch, Jan (Agent4Forensic)“ samt Link) und Hinweis auf die Lizenz. Den Skill-Builder herunterladen und für sich nutzen.
- **Nicht erlaubt ohne Zustimmung:** bearbeitete oder übersetzte Fassungen weitergeben, kommerzielle Nutzung.
- Skills, die du mit dem Skill-Builder für dich erstellst, sind deine eigenen Inhalte.
- Zitierte Fremdinhalte und verlinkte Quellen unterliegen den Rechten ihrer Inhaber.

## Rechtliches

Haftungshinweis, Datenschutz, KI-Einsatz, Lizenz und Marken: Seite **Rechtliches & Datenschutz** der Website ([`site/de/rechtliches.html`](site/de/rechtliches.html)).

## Hinweis

Das ClaudeBuch ist ein unabhängiges Lernprojekt. Es wurde nicht von Anthropic erstellt, geprüft oder freigegeben. Claude ist eine Marke von Anthropic. Alle Angaben ohne Gewähr; maßgeblich ist die jeweils aktuelle Herstellerdokumentation.

---

## English

**ClaudeBuch** is an independent handbook on working with Claude – prompting, context, skills, MCP, orchestration, quality assurance and security – available in German, Swiss German, English and French. Verifiable statements link to primary sources (see [SOURCES.md](SOURCES.md)); all information reflects the state of December 2026. The live site is https://claudebuch.pages.dev/ (Cloudflare Pages, access limited to the EU, Switzerland, the US and Canada). The site is plain static HTML: open `site/index.html` or run `scripts/start.sh` / `scripts\start.bat`. © 2026 Jan (Agent4Forensic), licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/): share unchanged copies non-commercially with attribution; no modified versions, no commercial use without permission. Full text: [LICENSE](LICENSE). ClaudeBuch is not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic.
