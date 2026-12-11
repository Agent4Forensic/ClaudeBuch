<p align="center">
  <img src="site/favicon.svg" width="72" height="72" alt="">
</p>

<h1 align="center">ClaudeBuch</h1>

<p align="center">
  Ein unabhängiges Lernhandbuch für die Arbeit mit Claude – von Prompting und Kontext über Skills und MCP bis zu Orchestrierung, Qualitätssicherung und Sicherheit.
</p>

<p align="center">
  <strong>Deutsch</strong> · <a href="README.de-CH.md">Deutsch (Schweiz)</a> · <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
</p>

<p align="center">
  <a href="SOURCES.md">Quellen</a> ·
  <a href="CHANGELOG.md">Änderungen</a> ·
  <a href="SECURITY.md">Sicherheit</a> ·
  <a href="https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md">Fehler melden</a>
</p>

---

## Über das ClaudeBuch

Das ClaudeBuch besteht aus sieben Teilen mit 23 Kapiteln, jeweils in Deutsch, Deutsch (Schweiz), Englisch und Französisch. Jedes Kapitel verbindet Erklärungen, Diagramme und Vorlagen zum Kopieren.

### Inhalt

| Teil | Kapitel |
|---|---|
| 1 · Grundlagen | 01 Das Modell verstehen · 02 Die Werkzeugkiste · 03 Kommunikation |
| 2 · Planen & Wissen | 04 Ziele & Lösungswege (inkl. Rollen- und Führungsmodelle) · 05 Kontext & Gedächtnis (inkl. Projektstart) · 06 Skills |
| 3 · Werkzeuge & Code | 07 Anbindung: MCP & Software · 08 Code, Agent oder eigenes Modell (inkl. Claude API direkt nutzen) |
| 4 · Automatisieren & Qualität | 09 Orchestrierung & Workflows (inkl. Workflows als Skill, Optimierung) · 10 Qualität: Unslop, Review, Selbstverbesserung |
| 5 · Betrieb & Praxis | 11 Effizienz & Tokens · 12 Sicherheit & Isolation (inkl. Manipulationstechniken) · 13 Kurzreferenz (inkl. Best-Result-Playbook) · 14 Anleitung in einfachen Schritten (inkl. Form des Ergebnisses festlegen) · 15 Softwareprojekt mit Claude Code: vom Repo bis zum Release |
| 6 · Cutting Edge | 16 Cutting Edge · 17 Die meistgenutzten Skills – seziert · 18 Der ClaudeBuch Skill-Builder · 19 Quellen & Weiterlesen |
| 7 · Technikkatalog | 20 Prompt- und Kontexttechniken · 21 Bausteine der Claude-Plattform und der API · 22 Techniken von Claude Code · 23 Vom Problem zur Technik |
| Anhang · Skill-Katalog | 24 Die besten Skill-Sammlungen auf GitHub nach Einsatzgebiet, mit Sternzahl · 25 Bedarfsfinder (z. B. Kommandozeile, Software-Entwicklung, Datenanalyse) mit Anweisung für Claude Code und Terminal-Befehl · 26 Installieren, automatisch nutzen, entfernen |

### Qualitätsanspruch

- **Belegt:** Überprüfbare Aussagen sind mit Primärquellen verlinkt, vor allem mit Anthropics Dokumentation und Engineering-Blog. Die vollständige Liste steht in [SOURCES.md](SOURCES.md).
- **Gekennzeichnet:** Wörtliche Zitate stehen in Anführungszeichen, mit Original und Quelle.
- **Datiert:** Stand aller Angaben ist Dezember 2026. Installationszahlen von Skills sind Momentaufnahmen mit Quelle und Datum.
- **Getrennt:** Empfehlungen und Faustregeln des Handbuchs sind als solche formuliert und nicht als Herstellerangabe ausgegeben.

Produkte rund um Claude ändern sich schnell. Wenn dir eine veraltete oder falsche Angabe auffällt, [melde sie bitte](https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md), idealerweise mit Quelle.

## Lokal ansehen

Die Website ist reines statisches HTML: kein Build, keine Installation von Paketen, keine Internetverbindung nötig. Schriften (Space Grotesk, Inter, JetBrains Mono, SIL Open Font License) liegen in `site/fonts/`; die Seite lädt nichts von außen.

### Offline-Ausgabe: herunterladen, Doppelklick, lesen

Am einfachsten: im [neuesten Release](https://github.com/Agent4Forensic/ClaudeBuch/releases/latest) das Paket für dein System herunterladen, entpacken und den Starter doppelklicken. Vorher muss nichts installiert werden; die Seiten werden lokal angezeigt, aus dem Internet wird nichts geladen.

| System | Datei | Start (Doppelklick) | Installieren / entfernen |
|---|---|---|---|
| Windows 10/11 | `ClaudeBuch-<Version>-windows.zip` | `Start ClaudeBuch.cmd` | `Install.cmd` (Verknüpfung auf Desktop und im Startmenü) · entfernen über Einstellungen › Apps oder `Uninstall.cmd` |
| macOS | `ClaudeBuch-<Version>-macos.zip` | `Start ClaudeBuch.command` | `Install.command` (App unter `~/Applications`) · `Uninstall.command` |
| Linux | `ClaudeBuch-<Version>-linux.tar.gz` | `./start-claudebuch.sh` | `./install.sh` (Anwendungsmenü) · `~/.local/share/claudebuch/uninstall.sh` |

Installiert wird nur für den aktuellen Benutzer, ohne Administratorrechte; die Deinstallation entfernt Programmordner, Verknüpfungen und (unter Windows) den Eintrag unter Einstellungen › Apps vollständig. Die Skripte sind nicht signiert: Windows meldet unter Umständen „Der Computer wurde durch Windows geschützt“ (→ „Weitere Informationen“ › „Trotzdem ausführen“), macOS verweigert eventuell den ersten Start (macOS 14 und älter: Rechtsklick › Öffnen; ab macOS 15: Systemeinstellungen › Datenschutz & Sicherheit › Dennoch öffnen). Einzelheiten stehen in `LIESMICH.txt` im Paket, Prüfsummen in `SHA256SUMS.txt`.

### Aus dem Repository

**1. Dateien holen** – eine der beiden Varianten:

- Ohne Git: auf GitHub **Code → Download ZIP**, ZIP entpacken.
- Mit Git:
  ```sh
  git clone https://github.com/Agent4Forensic/ClaudeBuch.git
  cd ClaudeBuch
  ```

**2. Starten** – im entpackten bzw. geklonten Ordner:

| System | So geht's | Voraussetzung |
|---|---|---|
| Windows | Doppelklick auf `scripts\start.bat` (oder in der Eingabeaufforderung: `scripts\start.bat`) | keine – nutzt Python, falls installiert, sonst PowerShell (`scripts\serve.ps1`) |
| macOS / Linux | im Terminal: `sh scripts/start.sh` | Python 3 (unter macOS über die Xcode Command Line Tools, bei den meisten Linux-Systemen vorinstalliert); ohne Python öffnet das Skript die Seiten direkt als Datei |

Der Browser öffnet sich automatisch mit **http://127.0.0.1:8080**. Falls nicht, die Adresse von Hand aufrufen (mit `http://`, nicht `https://`). Die Startseite leitet in die Sprache des Browsers weiter (Auswahl ohne Weiterleitung: `/?wahl`); oben rechts und im Footer jeder Seite lässt sich DE, DE-CH, EN oder FR wählen.

**3. Beenden** – im Fenster des Servers **Strg+C** (macOS: **Ctrl+C**) drücken oder das Fenster schließen.

**Port belegt:** `start.sh` weicht automatisch auf den nächsten freien Port aus und nennt ihn. Fester Port: `scripts\start.bat 9000` bzw. `sh scripts/start.sh 9000`, dann http://127.0.0.1:9000 öffnen.

**Ganz ohne Server:** `site/index.html` (oder direkt `site/de/index.html`) per Doppelklick im Browser öffnen. Inhalte, Grafiken und Schriften funktionieren auch so.

Der lokale Server ist nur auf dem eigenen Rechner erreichbar (gebunden an `127.0.0.1`), nicht im Netzwerk.

## Skill-Builder: dein eigener Skill per Interview

Im Ordner [`skills/claudbuch-skill-builder/`](skills/claudbuch-skill-builder/) liegt ein installierbarer Agent Skill. Er wendet alles aus dem ClaudeBuch an und baut per Interview genau den einen Skill, den du brauchst – auf Deutsch, Schweizer Hochdeutsch, Englisch oder Französisch.

| Umgebung | Installation |
|---|---|
| claude.ai | [ZIP herunterladen](site/downloads/claudbuch-skill-builder.zip) → Customize › Skills → „+“ → Upload a skill (Code-Ausführung muss aktiviert sein) |
| Claude Code (persönlich) | Ordner nach `~/.claude/skills/claudbuch-skill-builder/` kopieren |
| Claude Code (Projekt) | Ordner nach `.claude/skills/claudbuch-skill-builder/` im Projekt kopieren |
| skills CLI | `npx skills add Agent4Forensic/ClaudeBuch --skill claudbuch-skill-builder -a claude-code` |

Der Skill enthält zwei Python-Hilfsskripte (Validator, Packer) als lesbaren Quelltext, keine Binärdateien. Vor dem Ausführen lesen; jedes Release enthält zusätzlich eine SHA-256-Prüfsumme des ZIP.

Details und Quellen: [`references/install.md`](skills/claudbuch-skill-builder/references/install.md) sowie Kapitel 18. Start: „Hilf mir, einen Skill zu bauen“.

### Arbeitsleitfaden: die Regeln des Handbuchs als Skill

[`skills/claudbuch-work-guide/`](skills/claudbuch-work-guide/) bündelt die Regeln des ClaudeBuchs als knappe Anweisungen für Claude, jeweils mit Kapitelverweis: Prompts prüfen, der richtige Ort für Kontext, Wahl von Modell, Werkzeug und API, Workflows, Reviews und ein sicherer Aufbau. Nur Markdown, keine Skripte. Installation wie beim Skill-Builder ([ZIP](site/downloads/claudbuch-work-guide.zip) oder Ordner nach `~/.claude/skills/claudbuch-work-guide/` kopieren). Start: „Prüf meinen Prompt nach dem ClaudeBuch“.

## Pflege & Aktualität

Das ClaudeBuch ist darauf ausgelegt, von Menschen und von Claude Code gemeinsam aktuell gehalten zu werden:

- [CLAUDE.md](CLAUDE.md) – verbindliche Regeln für Claude Code (Inhaltsregeln, Sprachfassungen, Quellen, Faktenprüfung).
- [MAINTENANCE.md](MAINTENANCE.md) – Pflegeanleitung mit monatlichem Prompt zur Aktualitätsprüfung, Checkliste zeitkritischer Angaben und Ablauf für Korrekturmeldungen.
- Nach Inhaltsänderungen: `python3 scripts/check_site.py --sync-de-ch`, `python3 scripts/site_meta.py`, dann `python3 scripts/check_site.py` (Struktur, Links, Quellen, Footer, Sicherheitsregeln).
- Ein [wöchentlicher Workflow](.github/workflows/maintenance.yml) prüft die Seite und alle externen Links und meldet Probleme im Issue „Wöchentlicher Wartungsbericht“.

## Projektstruktur

<details>
<summary>Dateibaum anzeigen</summary>

```
site/                     Website (statisches HTML, Ausgabeverzeichnis)
├── index.html            Sprachwahl nach Browsersprache
├── de/ de-ch/ en/ fr/    je 9 Seiten (index.html, teil2.html … teil7.html, skills.html, rechtliches.html) und dieselben als .md
├── fonts/                selbst gehostete Schriften mit OFL-Lizenztexten
├── downloads/            beide Skills als ZIP
├── llms.txt              Übersicht für KI-Assistenten (llmstxt.org), llms-full.txt (Volltext DE/EN/FR)
├── sitemap.xml, robots.txt
├── _headers              HTTP-Sicherheitsheader (erzeugt)
├── og.png                Vorschaubild für Links (1200 × 630)
└── 404.html, favicon.svg
functions/_middleware.js  Ländersperre (Test: scripts/test_middleware.mjs)
skills/                   Skill-Builder (inkl. Validator und Packer) und Arbeitsleitfaden (Agent Skills)
packaging/                build_release.py, windows/, macos/, linux/   Offline-Pakete mit Installation und Deinstallation
scripts/                  start.sh, start.bat, serve.ps1   lokaler Webserver
                          check_site.py                    Konsistenzprüfung (vor jedem Commit)
                          site_meta.py                     Metadaten, Markdown, Sitemap, Header
                          test_middleware.mjs              Test der Ländersperre
                          test_skill_scripts.py            Test der Skill-Builder-Skripte
.github/                  workflows/ci.yml           Prüfungen bei Push auf main und bei Pull Requests
                          workflows/maintenance.yml  wöchentliche Prüfung (Seite und externe Links)
                          workflows/packages.yml     baut und testet die Offline-Pakete unter Windows, macOS, Linux
                          workflows/release.yml      Release mit Notizen, Offline-Paketen, Skill-ZIP und Prüfsummen
                          workflows/pages.yml        optionales GitHub-Pages-Deployment, nur manuell
                          dependabot.yml             Aktualisierung der GitHub Actions
                          ISSUE_TEMPLATE/            Vorlage für Korrekturen
README.md                 English · README.de.md Deutsch · README.de-CH.md Deutsch (Schweiz) · README.fr.md Français
SECURITY.md               Sicherheitsrichtlinie, Meldung von Schwachstellen
SOURCES.md                alle Quellen (erzeugt aus site/de)
CHANGELOG.md              Änderungshistorie
CLAUDE.md                 Arbeitsanweisungen für Claude Code
MAINTENANCE.md            Pflegeanleitung und Aktualitätsprüfung
CITATION.cff, LICENSE     Zitierangaben, Lizenztext
```

</details>

## Autor, Lizenz & Rechtliches

### Autor

Idee, Konzept und inhaltliche Vorgaben: **Jan ([@Agent4Forensic](https://github.com/Agent4Forensic))**. Umsetzung mit Unterstützung von Claude (Anthropic). Zitierhinweis: [CITATION.cff](CITATION.cff).

### Lizenz

© 2026 Jan (Agent4Forensic). Das ClaudeBuch steht unter der Lizenz **[Creative Commons Namensnennung – Nicht kommerziell – Keine Bearbeitungen 4.0 International (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.de)**, Volltext in [LICENSE](LICENSE).

- **Erlaubt:** ansehen, lesen, zitieren sowie unveränderte Kopien nicht kommerziell weitergeben, jeweils mit Namensnennung („ClaudeBuch, Jan (Agent4Forensic)“ samt Link) und Hinweis auf die Lizenz. Den Skill-Builder herunterladen und für sich nutzen.
- **Nicht erlaubt ohne Zustimmung:** bearbeitete oder übersetzte Fassungen weitergeben, kommerzielle Nutzung.
- Skills, die du mit dem Skill-Builder für dich erstellst, sind deine eigenen Inhalte.
- Zitierte Fremdinhalte und verlinkte Quellen unterliegen den Rechten ihrer Inhaber.

### Rechtliches

Haftungshinweis, Datenschutz, KI-Einsatz, Lizenz und Marken: Seite **Rechtliches & Datenschutz** ([`site/de/rechtliches.html`](site/de/rechtliches.html)). Sicherheitslücken bitte vertraulich melden, siehe [SECURITY.md](SECURITY.md).

### Hinweis

Das ClaudeBuch ist ein unabhängiges Lernprojekt. Es wurde nicht von Anthropic erstellt, geprüft oder freigegeben. Claude ist eine Marke von Anthropic. Alle Angaben ohne Gewähr; maßgeblich ist die jeweils aktuelle Herstellerdokumentation.
