# Änderungen

Alle nennenswerten Änderungen am ClaudeBuch. Format angelehnt an [Keep a Changelog](https://keepachangelog.com/de/1.1.0/).

## [1.3.0] – 2026-12-06

### Hinzugefügt
- Neues Kapitel 15 „Softwareprojekt mit Claude Code: vom Repo bis zum Release“ in Teil 5, alle vier Sprachen: Feature-Zyklus (Abb. 15.1), Einstieg in bestehende Codebasen, testgetriebenes Arbeiten, Fehlersuche, Umbau und Migration (`claude -p`-Schleife), Stop-Hook und Formatter, Review (`/code-review`, Code Review), Worktrees, Commits und Pull Requests, GitHub Actions, Läufe ohne Aufsicht (fünf Fragen, `/loop`, `/schedule`), Entscheidungen festhalten (ADR, Empfehlung), Aufräumen von Worktrees und Branches, Release-Checkliste.

### Geändert
- Kapitel 15–18 heißen jetzt 16–19 (Anker `#s16`–`#s19` in Teil 6, Abbildungsnummern, Verweise in Teil 4 und 5, READMEs, Skill-Builder-Referenzen). Startseite: neunzehn Kapitel.
- Skill-Builder 1.0.2: Kapitelverweise angepasst, ZIP neu erstellt.

### Geprüft
- Neue Quellen abgerufen am 2026-12-06: code.claude.com/docs (best-practices, common-workflows, large-codebases, worktrees, hooks-guide, code-review-local, code-review, github-actions, headless, goal), claude.com/blog/ai-code-migration, git-scm.com (git-worktree, git-branch, git-fetch).

## [1.2.2] – 2026-12-06

### Behoben
- Skill-Builder: `validate_skill.py` durchsucht jetzt alle Dateien ohne Binärinhalt nach Zugangsdaten, unabhängig von der Endung. Bisher fiel z. B. ein API-Schlüssel in einer Datei `config` nicht auf und landete über `package_skill.py` im ZIP.

### Geändert
- Skill-Builder 1.0.1: `description` grenzt ab („Not for editing existing skills“), damit er nicht mit Anthropics `skill-creator` konkurriert; Hinweis unter „Related“. ZIP in `site/downloads/` neu erstellt.

### Hinzugefügt
- `scripts/test_skill_scripts.py` (Test für Validator und Packer), läuft in der CI.

## [1.2.1] – 2026-12-06

### Geändert
- `README.md` ist jetzt die englische Fassung (Startseite des Repositorys auf GitHub); die deutsche Fassung heißt `README.de.md`, `README.de-CH.md` wird daraus erzeugt. `check_site.py`, `CLAUDE.md`, `MAINTENANCE.md` und der Wartungs-Workflow angepasst.
- READMEs in allen Sprachen neu gegliedert: Über das ClaudeBuch (Inhalt, Qualitätsanspruch), Lokal ansehen, Skill-Builder, Pflege, Projektstruktur (aufklappbar), Autor, Lizenz & Rechtliches.

## [1.1.1] – 2026-12-06

### Behoben
- Links zwischen den Seiten schlugen lokal (`scripts/start.sh`, http://127.0.0.1:8080) fehl, vor allem in Safari: Der Meta-CSP der Inhaltsseiten enthielt `upgrade-insecure-requests` und schrieb jeden Seitenwechsel auf `https://` um, das der lokale Server nicht kann. Die Anweisung steht jetzt nur noch im HTTP-Header (`_headers`, Cloudflare). Neue Prüfung (k) in `scripts/check_site.py`. Alle 436 internen Verweise der 28 Seiten über http im Browser geprüft.
- Sprachwahl auf der Startseite: Es werden alle bevorzugten Browsersprachen der Reihe nach geprüft (bisher nur die erste; z. B. „it, fr“ landete auf Englisch, „gsw“ bzw. „rm, de-CH“ nicht auf DE-CH).
- Startseite leitet nicht mehr weiter, wenn sie von einer Seite des ClaudeBuchs aus oder mit `?wahl` bzw. `#wahl` aufgerufen wird; die Sprache lässt sich dort dann von Hand wählen.
- Sprachumschalter zusätzlich im Footer jeder Seite (alle vier Sprachen), damit der Wechsel auch am Ende langer Seiten möglich ist; erzeugt von `scripts/site_meta.py` aus dem Umschalter im Kopf.
- `scripts/check_site.py --sync-de-ch` setzt den aktiven Eintrag auch im Footer-Umschalter auf DE-CH.

### Geändert
- Navigation „Teil 1 bis 6“ als Burger-Menü in der Kopfzeile (`<details>`/`<summary>`, ohne Skript, CSP-konform); die Schaltfläche zeigt den aktuellen Teil.
- Kennzeile über der Hauptüberschrift („Blatt 00 · Übersicht · Rev. 12/2026“, „Blatt 2 von 6“ usw., „Anhang“) auf allen Seiten entfernt.

### Hinzugefügt
- Startseite: interaktiver Turm in der Titelgrafik (nur CSS, ohne Skript). Beim Überfahren fächern sich die sechs Platten auf. Die Platte unter der Maus bleibt stehen, die übrigen weichen aus (Lücke per `:has()`). Platte, Führungslinie und Beschriftung werden hervorgehoben, die anderen Beschriftungen treten zurück. Jede Platte verlinkt auf ihren Teil und ist per Tastatur erreichbar; `prefers-reduced-motion` schaltet die Bewegung ab.
- Schaltflächen (`.tab`) mit kurzem Druck-Effekt beim Klicken.

### Geändert (Startseite)
- Titelbereich neu aufgeteilt: zwei gleich breite Spalten (Text | Turm), auf schmalen Bildschirmen untereinander.
- Überschrift ruhiger und kleiner, neu formuliert („Mit Claude arbeiten – vom ersten Prompt bis zum Agenten-Team.“), Einleitung gestrafft; Grundgesetz-Zitat etwas kleiner. In allen Sprachen.
- „Jetzt starten“ springt direkt zum folgenden Abschnitt „Grundgesetz“ (Anker `#grundgesetz`).
- „Zehn Techniken“: Hover-Effekt auf den Karten (Karte hebt sich mit größerem Schatten, Akzentleiste oben, Titel in Akzentfarbe, übrige Karten treten zurück); auf breiten Bildschirmen 2 × 5 statt 4 + 4 + 2 Karten.
- Footer ohne die Links „Rechtliches & Datenschutz“ und „Quellcode auf GitHub“. „Rechtliches & Datenschutz“ steht jetzt als letzter Eintrag im Burger-Menü, damit die Seite mit einem Klick erreichbar bleibt. Der Repository-Link bleibt in README, `llms.txt` und den strukturierten Daten.

## [1.2.0] – 2026-12-06

### Hinzugefügt
- Logo und Schriftzug „ClaudeBuch“ oben links verlinken auf jeder Seite zur Startseite der jeweiligen Sprache (Teil 1), mit Hover- und Fokus-Hervorhebung.
- `SECURITY.md` (Deutsch/Englisch): Meldeweg für Schwachstellen, Geltungsbereich, umgesetzte Schutzmaßnahmen, empfohlene GitHub-Einstellungen.
- README in allen Sprachen: `README.md` (Deutsch), `README.de-CH.md` (erzeugt mit `--sync-de-ch`, geprüft in Prüfung f), `README.en.md`, `README.fr.md`, mit Sprachumschalter.
- `.github/dependabot.yml`: monatliche Aktualisierung der GitHub Actions.

### Geändert
- README ohne Hosting-Details (Cloudflare) und ohne Online-Link; Projektstruktur aktualisiert (7 Seiten je Sprache, neue Dateien).
- Repository-Name überall auf `Agent4Forensic/ClaudeBuch` aktualisiert (Links, `CITATION.cff`, `site_meta.py`, `npx skills add`, 404-Seite); die Ausnahme in `CLAUDE.md` gilt nur noch für den Skill-Namen.
- `.gitignore` ergänzt: `__pycache__`, `.env`, Schlüsseldateien, lokale Einstellungen.
- Hosting-Anbieter wird nur noch auf der Seite „Rechtliches & Datenschutz“ genannt (Datenschutzhinweis). `DEPLOY.md` entfernt; README, `CLAUDE.md`, `MAINTENANCE.md`, `SECURITY.md`, Workflows, Code-Kommentare, `_headers` und `robots.txt` ohne Hosting-Angaben. Neue Regel in `CLAUDE.md`.

### Behoben
- Eingecheckte Python-Cache-Datei (`scripts/__pycache__/…pyc`) entfernt; sie enthielt einen lokalen Dateipfad.
- `scripts/serve.ps1`: Pfadprüfung vergleicht jetzt mit Trennzeichen, Nachbarordner wie `site-alt` werden nicht mehr ausgeliefert.
- Veraltete Angaben in `CLAUDE.md` (nicht vorhandenes `build/export_site.py`) und `MAINTENANCE.md` (24 statt 28 Footer).

## [1.1.0] – 2026-12-06

### Hinzugefügt
- Projektstart: was du Claude zu Beginn sagst, was du anlegst und wie du strukturierst (Kapitel 05).
- Manipulationstechniken und Verteidigung in Schichten (Kapitel 12).
- Best-Result-Playbook für Claude, Claude Code und Skills (Kapitel 13).
- Kapitel 17 „Der ClaudeBuch Skill-Builder“ mit installierbarem Skill unter `skills/claudbuch-skill-builder/` und ZIP-Download; Quellen jetzt Kapitel 18.
- Pflege: `CLAUDE.md`, `MAINTENANCE.md`, `scripts/check_site.py` und wöchentlicher Wartungs-Workflow.
- Kapitel 15: „Neu seit Herbst 2026“ mit Handoff (Sitzungsübergabe, Übergabedokument, Cross-Session-Messaging, Refusal Fallback), Workflows, Parallelarbeit, Skills über MCP, Agenten-Gedächtnis und API-Neuerungen.
- Release-Workflow (Tag `v*` oder manuell über Actions) und `CITATION.cff`.
- Hosting auf Cloudflare Pages mit automatischem Deployment bei Push auf `main`; Ländersperre (EU, Schweiz, USA, Kanada) über `functions/_middleware.js` mit Test.
- Für Suchmaschinen und KI-Assistenten: Seitenbeschreibungen, canonical, hreflang, Open Graph mit Vorschaubild, JSON-LD (schema.org), Markdown-Fassung jeder Seite, `llms.txt`, `llms-full.txt`, `sitemap.xml`, `robots.txt` – erzeugt von `scripts/site_meta.py`.
- Sicherheit: Content-Security-Policy (Meta-Tag und HTTP-Header), weitere Sicherheitsheader über `site/_headers`, selbst gehostete Schriften statt Google Fonts (keine externen Ressourcen mehr), Prüfungen (h) und (i) in `check_site.py`, CI-Workflow.
- Barrierefreiheit: Sprunglink „Zum Inhalt“, `<main>`-Landmarke, Wortabstände in Überschriften mit Zeilenumbruch.
- Footer: Links auf das Repository und auf die neue Seite „Rechtliches & Datenschutz“ (Haftungshinweis, Datenschutz, KI-Einsatz, Lizenz, Marken) in allen vier Sprachen; KI-Hinweis im Footer.
- Releases enthalten eine SHA-256-Prüfsumme des Skill-ZIP.
- Lizenz: Creative Commons BY-NC-ND 4.0 (`LICENSE`, offizieller Volltext; auch im Skill-ZIP, in `CITATION.cff` und im Skill-Frontmatter).

### Geändert
- Name korrigiert: **ClaudeBuch** (statt ClaudBuch) auf allen Seiten, in Metadaten, Vorschaubild, Dokumentation und Skill-Texten; neue Prüfung (j) in `check_site.py`. Repository-URL und Skill-Name `claudbuch-skill-builder` bleiben unverändert.
- README: Schritt-für-Schritt-Anleitung zum lokalen Ansehen (Herunterladen, Starten, Beenden, anderer Port, ohne Server).
- Schweizer Flagge im Kopf und Badge „Made in Switzerland“ im Footer auf allen Seiten, einschließlich der Seite „Rechtliches“ (Entscheidung des Autors).
- Ergebnisse einer unabhängigen Faktenprüfung (207 Aussagen) und einer Dubletten-Prüfung umgesetzt: Widersprüche aufgelöst, Wiederholungen durch Verweise ersetzt, veraltete Angaben (u. a. Skill-Synchronisierung, Auto-Modus) korrigiert.
- Tabellenzeilen nicht mehr farbig hervorgehoben, Kapitelverweise in Grau.
- Pages-Workflow überspringt das Deployment mit Hinweis, solange GitHub Pages nicht aktiviert ist.

## [1.0.0] – 2026-12-06

### Hinzugefügt
- Sechs Teile mit 17 Kapiteln: Grundlagen, Planen & Wissen, Werkzeuge & Code, Automatisieren & Qualität, Betrieb & Praxis, Cutting Edge.
- Rollen- und Führungsmodelle (Junior bis CEO-Modus, groß/klein-Modelle) mit Entscheidungstabelle.
- Kapitel „Die meistgenutzten Skills – seziert“ mit Analyse der Techniken häufig installierter Skills.
- Sprachfassungen Deutsch, Deutsch (Schweiz), Englisch und Französisch mit Sprachumschalter auf jeder Seite.
- Quellenangaben je Kapitel sowie [SOURCES.md](SOURCES.md).
- Lokaler Webserver für Windows (Python oder PowerShell) und Linux/macOS.
- Automatisches Deployment auf GitHub Pages mit Prüfung interner Links.

### Geprüft
- Alle überprüfbaren Aussagen gegen Primärquellen abgeglichen (Stand Dezember 2026); wörtliche Zitate gekennzeichnet.
