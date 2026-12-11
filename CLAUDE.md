# CLAUDE.md – Arbeitsanweisungen für das ClaudeBuch

## Zweck

Das **ClaudeBuch** ist ein unabhängiges Lernhandbuch zur Arbeit mit Claude (Prompting, Kontext, Skills, MCP, Orchestrierung, Qualität, Sicherheit). Statisches HTML ohne Build-Schritt; Ausgabeverzeichnis ist `site/` (Veröffentlichung automatisch bei Push auf `main`, GitHub Pages nur optional und manuell über `pages.yml`). Oberstes Ziel: **korrekt, belegt, datiert**. Lieber eine Aussage streichen als eine unbelegte stehen lassen.

## Struktur

```
site/index.html           Sprachwahl (Browsersprache)
site/{de,de-ch,en,fr}/    je index.html (Teil 1), teil2.html … teil7.html, skills.html (Anhang Skill-Katalog) und rechtliches.html (Anhang)
                          skills.html ERZEUGT von scripts/skills_page.py (Daten, Sterne, Bedarfsprofile dort pflegen)
site/404.html             erkennt den Basispfad (/ oder /ClaudeBuch/) per Inline-Skript
site/{lang}/*.md, site/llms.txt, site/llms-full.txt, site/sitemap.xml, site/robots.txt, site/_headers
                          ERZEUGT von scripts/site_meta.py – nicht von Hand bearbeiten
functions/_middleware.js  Ländersperre (EU, CH, US, CA), Test: scripts/test_middleware.mjs
site/downloads/           Downloads: claudbuch-skill-builder.zip, claudbuch-work-guide.zip
skills/claudbuch-skill-builder/   Quellordner des Skill-Builders (Interview, baut neue Skills)
skills/claudbuch-work-guide/      Quellordner des Arbeitsleitfadens (Handbuchregeln als Anweisungen, nur Markdown)
scripts/check_site.py     Konsistenzprüfung (vor jedem Commit)
scripts/site_meta.py      Metadaten im <head> (zwischen <!-- claudbuch:meta -->-Markern), Sprunglink, <main>,
                          Link „Rechtliches“ im Burger-Menü, Sprachumschalter im Footer, Markdown-Fassungen, llms.txt, Sitemap, robots.txt, _headers
SOURCES.md                alle externen Quellen, aus site/de erzeugt
README.md                 Englisch (Hauptfassung, die GitHub zeigt); README.de.md Deutsch, README.de-CH.md wird mit --sync-de-ch
                          aus README.de.md erzeugt; README.md und README.fr.md werden von Hand gleich gehalten (ohne Angaben zum Hosting, ohne Online-Link)
SECURITY.md               Sicherheitsrichtlinie (Meldeweg, Geltungsbereich, Schutzmaßnahmen)
CHANGELOG.md              Änderungshistorie (Keep a Changelog)
MAINTENANCE.md            Pflegeanleitung, Aktualitätsprüfung, Checkliste
.github/workflows/        ci.yml (Prüfungen), maintenance.yml (wöchentlich), release.yml, pages.yml (nur manuell)
```

Alle vier Sprachfassungen haben **identische Struktur**: gleiche Dateien, gleiche Abschnitte (`<section>`), gleiche Überschriften (`h2`/`h3`), gleiche Anzahl Links (`<a>`) und Codeblöcke (`<pre>`). Nur der Text unterscheidet sich.

## Inhaltsregeln (verbindlich)

- Kein Paragraphenzeichen (U+00A7) irgendwo – weder in `site/` noch in Markdown-Dateien. Stattdessen „Abschnitt“ bzw. „Kapitel“ schreiben.
- Markenname immer **ClaudeBuch** (nicht „ClaudBuch“, „Claude-Buch“, „Claudebuch“). Ausnahme: die Skill-Namen `claudbuch-skill-builder` und `claudbuch-work-guide` (Skill-Namen dürfen „claude“ nicht enthalten). `check_site.py` prüft das (Prüfung j).
- Jede überprüfbare Aussage hat einen Primärquellen-Link in einer Zeile `Quellen:` (en: `Sources:`, fr: `Sources :`) am Ende des Kapitels.
- Wörtliche Zitate in „…“ mit Quelle; nie Zitate erfinden oder umformulieren und als Zitat ausgeben.
- Zahlen (Installationen, Limits, Versionen) immer mit Datum bzw. Stand und Quelle.
- Empfehlungen des Handbuchs als solche formulieren, nicht als Herstellerangabe.
- Jede Seite hat den Footer-Hinweis „nicht von Anthropic erstellt oder geprüft“ samt „Stand der Angaben: <Monat Jahr>“.
- `de-ch` = `de` mit „ß“ → „ss“, sonst identisch (außer `lang` und aktivem Sprachumschalter). Gilt auch für `README.de-CH.md`.
- Tonfall: sachlich und professionell wie ein Fachbuch. Leseransprache „Sie“ (fr: „vous“, en: neutrales „you“); keine saloppen, reißerischen oder umgangssprachlichen Wendungen. Prompts und Vorlagen, die sich an Claude richten, dürfen Claude duzen.
- Keine Preise nennen (ändern sich zu oft); auf die offizielle Preisseite verweisen.
- Hosting-Anbieter nur auf der Seite „Rechtliches & Datenschutz“ nennen (Datenschutzhinweis), nicht in README, Doku oder Code-Kommentaren. Ausnahmen, weil technisch nötig: die Domain in canonical/hreflang/og:url/Sitemap (`site_meta.py`), `url` in `CITATION.cff` und die Selbst-Domain in `check_site.py`.

## Inhalte ändern

1. Zuerst `site/de/…` bearbeiten.
2. Dann spiegeln:
   - `site/de-ch/…`: `python3 scripts/check_site.py --sync-de-ch` erzeugt alle de-ch-Seiten aus de (ß → ss, `lang="de-CH"`, Sprachumschalter auf DE-CH aktiv). Nicht von Hand kopieren.
   - `site/en/…` und `site/fr/…`: inhaltlich gleich übersetzen, **gleiche Elemente** (gleiche Anzahl `a`, `pre`, `section`, `h2`, `h3`), gleiche IDs/Anker, gleiche Links.
3. Interne Links relativ halten (`teil4.html`, `../favicon.svg`). Ausnahme: canonical, hreflang, og:url und Sitemap sind absolut – sie erzeugt `site_meta.py`.
4. `python3 scripts/site_meta.py` ausführen (nach `--sync-de-ch`), danach `python3 scripts/check_site.py`, bis alles OK ist. Neue Seitenbeschreibungen in `site_meta.py` → `TXT` pflegen.
5. `CHANGELOG.md` ergänzen.

## Quelle hinzufügen

1. Link in der `Quellen:`-Zeile des Kapitels in **allen vier** Sprachen ergänzen (gleiche URL, `rel="noopener"`).
2. `python3 scripts/check_site.py --fix-sources` erzeugt `SOURCES.md` neu (gruppiert nach Teil, Linktext = erste Nennung in `site/de`).
3. Nur URLs verwenden, die tatsächlich abgerufen und geprüft wurden.

## Version und Datum

- `CHANGELOG.md`: neuer Abschnitt `## [x.y.z] – JJJJ-MM-TT`. Patch = Korrektur/Linkfix, Minor = neue Inhalte/Kapitelteile, Major = Umbau der Struktur.
- Bei inhaltlicher Aktualisierung „Stand der Angaben“ in **allen** Footern (32 Seiten) anpassen, ebenso das Datum in `SOURCES.md` (Kopfzeile, auch in `scripts/check_site.py` → `SOURCES_HEADER`) und in allen READMEs („Datiert“ bzw. „Dated“); dazu `version` und `date-released` in `CITATION.cff`.
- Momentaufnahmen (z. B. Skill-Installationszahlen) mit eigenem Datum im Text.

## Vor jedem Commit

```
python3 scripts/check_site.py
python3 skills/claudbuch-skill-builder/scripts/validate_skill.py skills/claudbuch-skill-builder
python3 skills/claudbuch-skill-builder/scripts/validate_skill.py skills/claudbuch-work-guide
node scripts/test_middleware.mjs
```

Exit-Code muss jeweils 0 sein. Fehler nicht durch Anpassen des Skripts verstecken, sondern die Seite korrigieren. Warnungen (z. B. abweichende Zahl der Quellenzeilen) prüfen und begründen oder beheben.

## Aktualisierung (Faktenprüfung)

1. Jede zeitkritische Aussage gegen die **Primärquelle** prüfen (Checkliste in `MAINTENANCE.md`).
2. Offizielle Dokumentation bevorzugen: platform.claude.com/docs, code.claude.com/docs, anthropic.com/engineering und /news, claude.com, agentskills.io. Sekundärquellen nur, wenn es keine Primärquelle gibt, und als solche kennzeichnen.
3. **Nie URLs raten** oder aus dem Gedächtnis konstruieren. Nur Links eintragen, die abgerufen wurden und den Inhalt tatsächlich belegen.
4. Nicht verifizierbare Angaben kennzeichnen („nicht verifiziert, Stand …“) oder entfernen – nicht stillschweigend stehen lassen.
5. Geänderte Fakten in allen vier Sprachen nachziehen, Datum aktualisieren, CHANGELOG-Eintrag unter „Geprüft“/„Geändert“.
6. Am Ende kurzer Bericht: was geprüft, was geändert, was offen ist.

## Skills (skills/claudbuch-skill-builder/, skills/claudbuch-work-guide/)

- Frontmatter von `SKILL.md`: `name` max. 64 Zeichen (Kleinbuchstaben, Ziffern, Bindestriche), `description` max. 200 Zeichen (Limit für Uploads in claude.ai).
- Nach Änderungen das ZIP `site/downloads/claudbuch-skill-builder.zip` neu erstellen (Ordner `claudbuch-skill-builder/` als oberste Ebene im ZIP: `python3 skills/claudbuch-skill-builder/scripts/package_skill.py skills/claudbuch-skill-builder site/downloads/claudbuch-skill-builder.zip`) und Links auf den Download in allen Sprachen prüfen. Für den Arbeitsleitfaden ebenso: `python3 skills/claudbuch-skill-builder/scripts/package_skill.py skills/claudbuch-work-guide site/downloads/claudbuch-work-guide.zip`. CI vergleicht beide ZIPs mit ihren Quellordnern.
- Der Arbeitsleitfaden gibt die Regeln des Handbuchs wieder und verweist auf Kapitel. Ändern sich Regeln oder Kapitelnummern im Handbuch, `skills/claudbuch-work-guide/` (SKILL.md, references/) nachziehen und `metadata.version` erhöhen.

## Sicherheit

- Niemals Secrets, Tokens, `.env`, persönliche Zugangsdaten, private E-Mail-Adressen, lokale Pfade, Cache-Dateien (`__pycache__`) oder `.claude/settings.local.json` committen. Neue Sicherheitsmaßnahmen auch in `SECURITY.md` nachtragen.
- Keine Tracking- oder externen Skripte und keine extern geladenen Ressourcen (auch keine Google Fonts: Datenschutz). Schriften liegen selbst gehostet in `site/fonts/` (OFL-Lizenztexte daneben); die Seite muss offline funktionieren. `check_site.py` (Prüfung h) lässt keine Links auf fonts.googleapis.com/fonts.gstatic.com zu.
- Externe Links mit `rel="noopener"`.
- Nur Inline-Skripte (Sprachwahl in `site/index.html`, `site/404.html`); keine Skripte von Drittanbietern einbinden. Ihre SHA-256-Hashes stehen in der CSP (Meta-Tag und `_headers`) und werden von `site_meta.py` neu berechnet.
- Inhaltsseiten haben keine Skripte; die CSP verbietet sie (`default-src 'none'`). Keine Inline-Event-Handler, keine iframes, keine Formulare.
