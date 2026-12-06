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

Das ClaudBuch besteht aus sechs Teilen mit 18 Kapiteln. Jedes Kapitel kombiniert Erklärungen, Diagramme und Vorlagen zum Kopieren.

| Teil | Kapitel |
|---|---|
| 1 · Grundlagen | 01 Das Modell verstehen · 02 Die Werkzeugkiste · 03 Kommunikation |
| 2 · Planen & Wissen | 04 Ziele & Lösungswege (inkl. Rollen- und Führungsmodelle) · 05 Kontext & Gedächtnis (inkl. Projektstart) · 06 Skills |
| 3 · Werkzeuge & Code | 07 Anbindung: MCP & Software · 08 Code, Agent oder eigenes Modell |
| 4 · Automatisieren & Qualität | 09 Orchestrierung & Workflows · 10 Qualität: Unslop, Review, Selbstverbesserung |
| 5 · Betrieb & Praxis | 11 Effizienz & Tokens · 12 Sicherheit & Isolation (inkl. Manipulationstechniken) · 13 Spickzettel (inkl. Best-Result-Playbook) · 14 Anleitung in einfachen Schritten |
| 6 · Cutting Edge | 15 Was die besten Projekte heute anders machen · 16 Die meistgenutzten Skills – seziert · 17 Der ClaudBuch Skill-Builder · 18 Quellen |

## Qualitätsanspruch

- **Belegt:** Überprüfbare Aussagen sind mit Primärquellen verlinkt – vor allem Anthropics Dokumentation und Engineering-Blog. Die vollständige Liste steht in [SOURCES.md](SOURCES.md).
- **Gekennzeichnet:** Wörtliche Zitate stehen in Anführungszeichen, mit Original und Quelle.
- **Datiert:** Stand aller Angaben ist Dezember 2026. Installationszahlen von Skills sind Momentaufnahmen mit Quelle und Datum.
- **Getrennt:** Empfehlungen und Faustregeln des Handbuchs sind als solche formuliert und nicht als Herstellerangabe ausgegeben.

Produkte rund um Claude ändern sich schnell. Wenn dir eine veraltete oder falsche Angabe auffällt, [melde sie bitte](https://github.com/Agent4Forensic/ClaudBuch/issues/new?template=korrektur.md) – idealerweise mit Quelle.

## Skill-Builder: dein eigener Skill per Interview

Im Ordner [`skills/claudbuch-skill-builder/`](skills/claudbuch-skill-builder/) liegt ein installierbarer Agent Skill. Er wendet alles aus dem ClaudBuch an und baut per Interview genau den einen Skill, den du brauchst – auf Deutsch, Schweizer Hochdeutsch, Englisch oder Französisch.

| Umgebung | Installation |
|---|---|
| claude.ai | [ZIP herunterladen](site/downloads/claudbuch-skill-builder.zip) → Customize › Skills → „+“ → Upload a skill (Code-Ausführung muss aktiviert sein) |
| Claude Code (persönlich) | Ordner nach `~/.claude/skills/claudbuch-skill-builder/` kopieren |
| Claude Code (Projekt) | Ordner nach `.claude/skills/claudbuch-skill-builder/` im Projekt kopieren |
| skills CLI | `npx skills add Agent4Forensic/ClaudBuch --skill claudbuch-skill-builder -a claude-code` |

Details und Quellen: [`references/install.md`](skills/claudbuch-skill-builder/references/install.md) sowie Kapitel 17 der Website. Start: „Hilf mir, einen Skill zu bauen“ bzw. „Help me build a skill“.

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
skills/               Skill-Builder (Agent Skill) inkl. Validator und Packer
scripts/              Lokaler Webserver (start.sh, start.bat, serve.ps1), check_site.py
.github/workflows/    pages.yml: Deployment auf GitHub Pages inkl. Prüfung interner Links
                      maintenance.yml: wöchentliche Wartungsprüfung (Seite + externe Links)
                      release.yml: Release mit Notizen und Skill-ZIP bei Tag v*
CITATION.cff          Zitierangaben
SOURCES.md            Alle Quellen
CHANGELOG.md          Änderungshistorie
CLAUDE.md             Arbeitsanweisungen für Claude Code
MAINTENANCE.md        Pflegeanleitung und Aktualitätsprüfung
```

## Pflege & Aktualität

Das ClaudBuch ist darauf ausgelegt, von Menschen und von Claude Code gemeinsam aktuell gehalten zu werden:

- [CLAUDE.md](CLAUDE.md) – verbindliche Regeln für Claude Code (Inhaltsregeln, Sprachfassungen, Quellen, Faktenprüfung).
- [MAINTENANCE.md](MAINTENANCE.md) – Pflegeanleitung mit monatlichem Prompt zur Aktualitätsprüfung, Checkliste zeitkritischer Angaben und Ablauf für Korrekturmeldungen.
- `python3 scripts/check_site.py` prüft vor jedem Commit Struktur, Links, Quellen und Footer aller Sprachfassungen.
- Ein [wöchentlicher Workflow](.github/workflows/maintenance.yml) prüft die Seite und alle externen Links und meldet Probleme im Issue „Wöchentlicher Wartungsbericht“.

## Veröffentlichung

Jeder Push auf `main`, der `site/` betrifft, wird automatisch über GitHub Actions auf GitHub Pages veröffentlicht. Vorher prüft der Workflow, dass alle internen Links auflösen.

Einmalige Einrichtung im Repository: **Settings → Pages → Build and deployment → Source: „GitHub Actions“**.

## Autor

Idee, Konzept und inhaltliche Vorgaben: **Jan ([@Agent4Forensic](https://github.com/Agent4Forensic))**. Umsetzung mit Unterstützung von Claude (Anthropic). Zitierhinweis: [CITATION.cff](CITATION.cff).

## Lizenz

© 2026 Jan (Agent4Forensic). Das ClaudBuch steht unter der Lizenz **[Creative Commons Namensnennung – Nicht kommerziell – Keine Bearbeitungen 4.0 International (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.de)**, Volltext in [LICENSE](LICENSE).

- **Erlaubt:** ansehen, lesen, zitieren sowie unveränderte Kopien nicht kommerziell weitergeben, jeweils mit Namensnennung („ClaudBuch, Jan (Agent4Forensic)“ samt Link) und Hinweis auf die Lizenz. Den Skill-Builder herunterladen und für sich nutzen.
- **Nicht erlaubt ohne Zustimmung:** bearbeitete oder übersetzte Fassungen weitergeben, kommerzielle Nutzung.
- Skills, die du mit dem Skill-Builder für dich erstellst, sind deine eigenen Inhalte.
- Zitierte Fremdinhalte und verlinkte Quellen unterliegen den Rechten ihrer Inhaber.

## Hinweis

Das ClaudBuch ist ein unabhängiges Lernprojekt. Es wurde nicht von Anthropic erstellt, geprüft oder freigegeben. Claude ist eine Marke von Anthropic. Alle Angaben ohne Gewähr; maßgeblich ist die jeweils aktuelle Herstellerdokumentation.

---

## English

**ClaudBuch** is an independent handbook on working with Claude – prompting, context, skills, MCP, orchestration, quality assurance and security – available in German, Swiss German, English and French. Verifiable statements link to primary sources (see [SOURCES.md](SOURCES.md)); all information reflects the state of December 2026. The site is plain static HTML: open `site/index.html` or run `scripts/start.sh` / `scripts\start.bat`. © 2026 Jan (Agent4Forensic), licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/): share unchanged copies non-commercially with attribution; no modified versions, no commercial use without permission. Full text: [LICENSE](LICENSE). ClaudBuch is not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic.
