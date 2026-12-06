# CLAUDE.md – Arbeitsanweisungen für das ClaudBuch

## Zweck

Das **ClaudBuch** ist ein unabhängiges Lernhandbuch zur Arbeit mit Claude (Prompting, Kontext, Skills, MCP, Orchestrierung, Qualität, Sicherheit). Statisches HTML ohne Build-Schritt, veröffentlicht über GitHub Pages aus `site/`. Oberstes Ziel: **korrekt, belegt, datiert**. Lieber eine Aussage streichen als eine unbelegte stehen lassen.

## Struktur

```
site/index.html           Sprachwahl (Browsersprache)
site/{de,de-ch,en,fr}/    je index.html (Teil 1) und teil2.html … teil6.html
site/404.html             nutzt absolute Pfade /ClaudBuch/…
site/downloads/           Downloads, z. B. claudbuch-skill-builder.zip (falls vorhanden)
skills/claudbuch-skill-builder/   Quellordner des Skills (falls vorhanden)
scripts/check_site.py     Konsistenzprüfung (vor jedem Commit)
SOURCES.md                alle externen Quellen, aus site/de erzeugt
CHANGELOG.md              Änderungshistorie (Keep a Changelog)
MAINTENANCE.md            Pflegeanleitung, Aktualitätsprüfung, Checkliste
.github/workflows/        pages.yml (Deploy), maintenance.yml (wöchentliche Prüfung)
```

Alle vier Sprachfassungen haben **identische Struktur**: gleiche Dateien, gleiche Abschnitte (`<section>`), gleiche Überschriften (`h2`/`h3`), gleiche Anzahl Links (`<a>`) und Codeblöcke (`<pre>`). Nur der Text unterscheidet sich.

## Inhaltsregeln (verbindlich)

- Kein Paragraphenzeichen (U+00A7) irgendwo – weder in `site/` noch in Markdown-Dateien. Stattdessen „Abschnitt“ bzw. „Kapitel“ schreiben.
- Markenname immer **ClaudBuch** (nicht „Claude-Buch“, „Claudbuch“).
- Jede überprüfbare Aussage hat einen Primärquellen-Link in einer Zeile `Quellen:` (en: `Sources:`, fr: `Sources :`) am Ende des Kapitels.
- Wörtliche Zitate in „…“ mit Quelle; nie Zitate erfinden oder umformulieren und als Zitat ausgeben.
- Zahlen (Installationen, Limits, Versionen) immer mit Datum bzw. Stand und Quelle.
- Empfehlungen des Handbuchs als solche formulieren, nicht als Herstellerangabe.
- Jede Seite hat den Footer-Hinweis „nicht von Anthropic erstellt oder geprüft“ samt „Stand der Angaben: <Monat Jahr>“.
- `de-ch` = `de` mit „ß“ → „ss“, sonst identisch (außer `lang` und aktivem Sprachumschalter).
- Keine Preise nennen (ändern sich zu oft); auf die offizielle Preisseite verweisen.

## Inhalte ändern

1. Zuerst `site/de/…` bearbeiten.
2. Dann spiegeln:
   - `site/de-ch/…`: `python3 scripts/check_site.py --sync-de-ch` erzeugt alle de-ch-Seiten aus de (ß → ss, `lang="de-CH"`, Sprachumschalter auf DE-CH aktiv). Nicht von Hand kopieren.
   - `site/en/…` und `site/fr/…`: inhaltlich gleich übersetzen, **gleiche Elemente** (gleiche Anzahl `a`, `pre`, `section`, `h2`, `h3`), gleiche IDs/Anker, gleiche Links.
3. Interne Links relativ halten (`teil4.html`, `../favicon.svg`).
4. `python3 scripts/check_site.py` ausführen, bis alles OK ist.
5. `CHANGELOG.md` ergänzen.

## Quelle hinzufügen

1. Link in der `Quellen:`-Zeile des Kapitels in **allen vier** Sprachen ergänzen (gleiche URL, `rel="noopener"`).
2. `python3 scripts/check_site.py --fix-sources` erzeugt `SOURCES.md` neu (gruppiert nach Teil, Linktext = erste Nennung in `site/de`).
3. Nur URLs verwenden, die tatsächlich abgerufen und geprüft wurden.

## Version und Datum

- `CHANGELOG.md`: neuer Abschnitt `## [x.y.z] – JJJJ-MM-TT`. Patch = Korrektur/Linkfix, Minor = neue Inhalte/Kapitelteile, Major = Umbau der Struktur.
- Bei inhaltlicher Aktualisierung „Stand der Angaben“ in **allen** Footern (24 Seiten) anpassen, ebenso das Datum in `SOURCES.md` (Kopfzeile, auch in `scripts/check_site.py` → `SOURCES_HEADER`) und in `README.md` („Datiert“, englischer Absatz).
- Momentaufnahmen (z. B. Skill-Installationszahlen) mit eigenem Datum im Text.

## Vor jedem Commit

```
python3 scripts/check_site.py
```

Exit-Code muss 0 sein. Fehler nicht durch Anpassen des Skripts verstecken, sondern die Seite korrigieren. Warnungen (z. B. abweichende Zahl der Quellenzeilen) prüfen und begründen oder beheben.

## Aktualisierung (Faktenprüfung)

1. Jede zeitkritische Aussage gegen die **Primärquelle** prüfen (Checkliste in `MAINTENANCE.md`).
2. Offizielle Dokumentation bevorzugen: platform.claude.com/docs, code.claude.com/docs, anthropic.com/engineering und /news, claude.com, agentskills.io. Sekundärquellen nur, wenn es keine Primärquelle gibt, und als solche kennzeichnen.
3. **Nie URLs raten** oder aus dem Gedächtnis konstruieren. Nur Links eintragen, die abgerufen wurden und den Inhalt tatsächlich belegen.
4. Nicht verifizierbare Angaben kennzeichnen („nicht verifiziert, Stand …“) oder entfernen – nicht stillschweigend stehen lassen.
5. Geänderte Fakten in allen vier Sprachen nachziehen, Datum aktualisieren, CHANGELOG-Eintrag unter „Geprüft“/„Geändert“.
6. Am Ende kurzer Bericht: was geprüft, was geändert, was offen ist.

## Skill (skills/claudbuch-skill-builder/)

- Frontmatter von `SKILL.md`: `name` max. 64 Zeichen (Kleinbuchstaben, Ziffern, Bindestriche), `description` max. 200 Zeichen (Limit für Uploads in claude.ai).
- Nach Änderungen das ZIP `site/downloads/claudbuch-skill-builder.zip` neu erstellen (Ordner `claudbuch-skill-builder/` als oberste Ebene im ZIP) und Links auf den Download in allen Sprachen prüfen.

## Sicherheit

- Niemals Secrets, Tokens, `.env`, persönliche Zugangsdaten oder `.claude/settings.local.json` committen.
- Keine Tracking- oder externen Skripte; einzige externe Ressource ist Google Fonts (mit Systemschrift-Fallback), die Seite muss offline funktionieren.
- Externe Links mit `rel="noopener"`.
- Nur Inline-Skripte (Sprachwahl in `site/index.html`, `site/404.html`); keine Skripte von Drittanbietern einbinden.
