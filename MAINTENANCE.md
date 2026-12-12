# Pflege und Aktualität des ClaudeBuchs

Diese Anleitung richtet sich an Menschen, die das ClaudeBuch pflegen – allein oder zusammen mit Claude Code. Die verbindlichen Regeln für Claude stehen in [CLAUDE.md](CLAUDE.md); hier geht es um Abläufe, Rhythmus und Checklisten.

## Überblick

| Was | Wann | Wie |
|---|---|---|
| Konsistenzprüfung der Seite | vor jedem Commit | `python3 scripts/check_site.py` |
| Konsistenz + externe Links | automatisch wöchentlich (montags) | Workflow `.github/workflows/maintenance.yml`, bei Fehlern Issue „Wöchentlicher Wartungsbericht“ |
| Aktualitätsprüfung der Inhalte | monatlich | Prompt unten in Claude Code ausführen |
| Korrekturmeldungen | laufend | Issues mit Label `korrektur` (Vorlage „Korrektur / Correction“) |

## Werkzeuge

```
python3 scripts/check_site.py                 # alle Prüfungen, Exit-Code 1 bei Fehlern
python3 scripts/check_site.py --sync-de-ch    # site/de-ch aus site/de erzeugen (ß -> ss)
python3 scripts/check_site.py --fix-sources   # SOURCES.md aus site/de neu erzeugen
python3 scripts/site_meta.py                  # Metadaten, Markdown, llms.txt, Sitemap, _headers
python3 skills/claudbuch-skill-builder/scripts/validate_skill.py skills/claudbuch-skill-builder
python3 skills/claudbuch-skill-builder/scripts/validate_skill.py skills/claudbuch-work-guide
node scripts/test_middleware.mjs              # Test der Ländersperre
sh scripts/start.sh                           # lokal ansehen: http://127.0.0.1:8080
```

Geprüft werden: kein Paragraphenzeichen, gleiche Dateien und gleiche Struktur (`a`, `pre`, `section`, `h2`, `h3`) in allen vier Sprachen, interne Links, Footer-Hinweis und Quellenzeilen, „ß“-freies de-ch, Vollständigkeit von SOURCES.md, keine externen Ressourcen (h), aktuelle Metadaten (i), Markenname ClaudeBuch (j) und lokale Seitenwechsel über http (k).

## Monatliche Aktualitätsprüfung mit Claude Code

Im Repository-Ordner `claude` starten und folgenden Prompt einfügen:

```text
Aktualitätsprüfung ClaudeBuch (monatlich).

Lies zuerst CLAUDE.md, MAINTENANCE.md (Checkliste zeitkritischer Angaben) und SOURCES.md.

1. Gehe die Checkliste „Zeitkritische Angaben“ in MAINTENANCE.md Punkt für Punkt durch.
   Suche jede betroffene Stelle in site/de/*.html.
2. Prüfe jede Angabe gegen die verlinkte Primärquelle (abrufen, nicht aus dem Gedächtnis).
   Bevorzuge offizielle Dokumentation von Anthropic. Rate keine URLs. Wenn eine Quelle
   umgezogen ist, die neue Adresse nur übernehmen, wenn du sie abgerufen hast und sie den
   Inhalt belegt.
3. Lege eine Tabelle an: Seite/Kapitel | bisherige Angabe | Befund (bestätigt / geändert /
   nicht verifizierbar) | Quelle (URL) | vorgeschlagene Änderung.
4. Zeige mir die Tabelle und warte auf meine Freigabe, bevor du Dateien änderst.
5. Nach Freigabe: Änderungen zuerst in site/de, dann
   `python3 scripts/check_site.py --sync-de-ch`, dann en und fr mit identischer Struktur.
   Nicht verifizierbare Angaben kennzeichnen („nicht verifiziert, Stand <Monat Jahr>“) oder
   streichen. Wörtliche Zitate nur unverändert und mit Quelle.
6. „Stand der Angaben“ in allen Footern, SOURCES.md-Kopf (und SOURCES_HEADER in
   scripts/check_site.py) sowie die READMEs (README.md, README.de.md, README.fr.md) aktualisieren, falls Inhalte geändert wurden.
7. `python3 scripts/check_site.py --fix-sources` und danach `python3 scripts/check_site.py`
   ausführen; Exit-Code muss 0 sein.
8. CHANGELOG.md: neuen Abschnitt mit Datum anlegen (Geändert / Geprüft).
9. Nicht committen. Zum Schluss: kurzer Bericht mit bestätigten, geänderten und offenen Punkten.
```

## Checkliste zeitkritischer Angaben

Diese Angaben veralten am schnellsten. Bei jeder Aktualitätsprüfung abhaken.

**Modelle (vor allem Teil 3, Kapitel 08; Teil 5; Teil 6)**
- [ ] Modellnamen und -familien (aktuell genannt: Opus, Sonnet, Haiku, Fable, Mythos) und Versionsnummern
- [ ] Modellempfehlung „womit starten, wann auf- oder absteigen“ (Quelle: Anthropic-News zum jeweils aktuellen Modell)
- [ ] Hinweise zu Schutzmechanismen bzw. Einschränkungen einzelner Modelle
- [ ] Rollenzuordnung groß/klein-Modelle (Teil 2, Kapitel 04) noch stimmig mit der aktuellen Modellpalette

**Claude Code (Teil 2–5, Kurzreferenz in Teil 5)**
- [ ] Kapitel 15 (Softwareprojekt): `/install-github-app`, `claude --worktree`, `/code-review`, `/goal`, `/verify`, `/loop`, `/schedule`, Stop-Hook-Limit, `claude --from-pr`, Workflow-Beispiel der GitHub Action (Versionen von `actions/checkout` und `claude-code-action`)
- [ ] Slash-Befehle (z. B. `/sandbox`) existieren noch und heißen gleich
- [ ] Syntax von `.claude/settings.json` (Permissions `allow`/`deny`, Hooks), Pfade wie `.claude/agents/`
- [ ] Subagents-, Hooks-, Plugins- und MCP-Dokumentation: Felder und Befehle unverändert
- [ ] Sandboxing und Permission-Modi

**Skills (Teil 2, Kapitel 06; Teil 6, Kapitel 17)**
- [ ] Limits laut Agent-Skills-Spezifikation: `name` max. 64 Zeichen, `description` max. 1024 Zeichen
- [ ] Limit für in claude.ai hochgeladene Skills: `description` max. 200 Zeichen
- [ ] Richtwert Umfang der SKILL.md (unter 500 Zeilen bzw. 5000 Tokens) und Regeln zu `references/`, `scripts/`, `assets/`
- [ ] Installationspfade für Skills (persönlich, Projekt, Plugin) und Upload-Weg in claude.ai
- [ ] Beide Skills (`skills/claudbuch-skill-builder/`, `skills/claudbuch-work-guide/`) halten die obigen Limits ein; ZIPs unter `site/downloads/` aktuell
- [ ] Arbeitsleitfaden (`skills/claudbuch-work-guide/`) stimmt mit den Regeln und Kapitelnummern des Handbuchs überein (u. a. 16 Regeln in Kapitel 13, API-Abschnitt in Kapitel 08)

**Technikkatalog (Teil 7, Kapitel 20–23)**
- [ ] Kapitel 21 gegen die Funktionsübersicht (platform.claude.com/docs/en/build-with-claude/overview) abgleichen: neue, umbenannte oder entfallene Funktionen; Status Beta/Research Preview; Parameter (`thinking`, `output_config.effort`, `output_config.format`, `cache_control`), Effort-Stufen und -Standardwerte, Größe der Kontextfenster, Batch-Grenzen, Liste der `stop_reason`-Werte
- [ ] Kapitel 22 gegen das Claude-Code-Glossar (code.claude.com/docs/en/glossary) und die Befehlsliste abgleichen: Permission-Modi, Befehle der Kurzübersicht, als experimentell oder Research Preview gekennzeichnete Funktionen
- [ ] Kapitel 20: Aussagen zum Prefill, zur Zahl der Beispiele und zu Embeddings gegen den Prompting-Leitfaden prüfen
- [ ] Kennungen (P-xx, A-xx, C-xx) in der Tabelle von Kapitel 23 passen zu den Karten
- [ ] Vollständigkeitsabgleich: die Indizes `platform.claude.com/llms.txt` und `code.claude.com/docs/llms.txt` abrufen und jeden englischen Eintrag (ohne API-Referenz je SDK, Release Notes, Abrechnung und Verwaltung) einer Karte oder einem Kapitel zuordnen; für nicht zugeordnete Funktionen eine Karte ergänzen oder den Ausschluss begründen. Zuletzt durchgeführt am 2026-12-06 (375 und 220 Einträge)
- [ ] Statusangaben (Beta, öffentliche Beta, Research Preview) und Versionsnummern auf den Karten A-26 bis A-39 und C-23 bis C-35 gegen die Einzelseiten prüfen; Seiten, die auf eine andere Domain weiterleiten (z. B. Claude Tag), mit der Ziel-URL zitieren

**Zahlen und Ranglisten (Teil 6)**
- [ ] Installationszahlen von Skills/Plugins (skills.sh, Skillselion, claude.com/plugins) neu abrufen, mit neuem Datum versehen
- [ ] Reihenfolge der „meistgenutzten Skills“ und Herkunftsverteilung (Anbieter) noch zutreffend
- [ ] Alle Zahlen tragen Monat und Jahr des Abrufs

**Allgemein**
- [ ] Keine Preise im Text (bewusst preisfrei; nur auf offizielle Preisseiten verweisen)
- [ ] Umgezogene oder gelöschte Quellen (Wartungsbericht des Workflows beachten)
- [ ] „Stand der Angaben“ in allen 32 Footern, den READMEs, SOURCES.md (auch `SOURCES_HEADER` in `scripts/check_site.py`) und `CITATION.cff` (Version, Datum) konsistent

## Wöchentlicher Wartungsbericht

Der Workflow `maintenance.yml` läuft montags und kann unter **Actions → Wöchentliche Wartung → Run workflow** manuell gestartet werden. Schlägt etwas fehl, legt er das Issue „Wöchentlicher Wartungsbericht“ (Label `wartung`) an oder aktualisiert das bestehende.

So vorgehen:
1. **check_site.py-Fehler:** Seite korrigieren (nicht das Skript lockern), lokal erneut prüfen.
2. **Defekter externer Link:** Primärquelle aufrufen und neue Adresse suchen (Hersteller-Sitemap, Doku-Navigation). Gefunden: Link in allen vier Sprachen ersetzen, `--fix-sources` ausführen. Nicht gefunden: Aussage mit anderer Primärquelle belegen oder als nicht mehr verifizierbar kennzeichnen bzw. streichen.
3. **Timeouts oder 403/429:** häufig Bot-Schutz; im Browser gegenprüfen, nur echte Fehler beheben.
   Die eigene Domain ist von der Linkprüfung ausgenommen (interne Links prüft `check_site.py`); ob die veröffentlichte Seite erreichbar ist, nach dem Deployment im Browser prüfen.
4. Issue schließen, wenn der nächste Lauf grün ist.

## Korrekturmeldung bearbeiten

1. **Prüfen:** Angegebene Quelle abrufen. Ist es eine Primärquelle und belegt sie die Korrektur? Ohne Beleg nachfragen, nicht übernehmen.
2. **Einordnen:** Tippfehler/Übersetzung (nur betroffene Sprache) oder Faktenfehler (alle vier Sprachen).
3. **Korrigieren:** Zuerst `site/de`, dann `--sync-de-ch`, dann `en` und `fr`; bei neuer Quelle `--fix-sources`.
4. **Prüfen:** `python3 scripts/check_site.py` muss bestehen.
5. **Dokumentieren:** CHANGELOG.md (Patch-Version, Abschnitt „Behoben“), im Issue auf den Commit verweisen und den Meldenden danken.
6. **Schließen:** Issue nach dem Deployment schließen.

Mit Claude Code genügt: „Bearbeite Issue #<Nummer> nach MAINTENANCE.md, Abschnitt Korrekturmeldung. Erst Befund zeigen, dann ändern.“

## Skill-Katalog pflegen (Anhang, `skills.html`)

Die Seite wird aus `scripts/skills_page.py` erzeugt (nicht von Hand bearbeiten). Dort stehen die Repositories, ihre Sternzahlen (`REPOS`, Abrufdatum `STARS_DATE`) und die Bedarfsprofile (`PROFILES`) in allen drei Sprachen.

1. Sternzahlen und Inhalte gegen die GitHub-Seiten prüfen; nur abgerufene Werte eintragen, Datum in `STARS_DATE` und in den Texten (`s24_src`, `stars_note`) anpassen.
2. Neue Skill-Namen nur übernehmen, wenn der Installationsbefehl getestet ist, z. B. in einem leeren Test-Home:
   `HOME=$(mktemp -d) npx -y skills add <owner/repo> --skill <name> -g -a claude-code -y`
3. `python3 scripts/skills_page.py`, dann `python3 scripts/check_site.py --sync-de-ch`, `python3 scripts/site_meta.py`, `python3 scripts/check_site.py --fix-sources` und `python3 scripts/check_site.py`.

Empfohlener Rhythmus: monatlich mit der Aktualitätsprüfung.

## Release erstellen

1. Alles auf `main`, `python3 scripts/check_site.py` grün, Abschnitt `## [x.y.z]` in `CHANGELOG.md` vorhanden.
2. Entweder Tag pushen (`git tag -a vX.Y.Z -m "ClaudeBuch X.Y.Z" && git push origin vX.Y.Z`)
   oder auf GitHub unter **Actions → Release → Run workflow** starten. Das Versionsfeld leer lassen: Dann gilt die neueste Version aus `CHANGELOG.md`. Eine eingetragene Version (mit oder ohne `v`) muss dort als Abschnitt stehen, sonst bricht der Workflow sofort ab, bevor Pakete gebaut werden. „Pre-release“ ist vorab angehakt.
3. Vorher `version` und `date-released` in `CITATION.cff` anpassen.
4. Der Workflow prüft Seite und Skill, legt Tag und Release an und hängt `claudbuch-skill-builder.zip` und `claudbuch-work-guide.zip` samt SHA-256-Prüfsummen an.
5. Außerdem baut er über `.github/workflows/packages.yml` die Offline-Pakete `ClaudeBuch-<Version>-windows.zip`, `-macos.zip` und `-linux.tar.gz` (`packaging/build_release.py`), testet sie auf Windows, macOS und Linux (Start ohne Installation, Installation, Aktualisierung über eine laufende Fassung, Start der installierten Fassung, Deinstallation bei laufendem ClaudeBuch; unter Linux und macOS wird der Benutzerordner vor der Installation und nach der Deinstallation verglichen, es darf nichts zurückbleiben) und hängt sie mit `SHA256SUMS.txt` an. Schlägt ein Test fehl, entsteht kein Release.

### Offline-Pakete lokal bauen und prüfen

```
python3 packaging/build_release.py --version X.Y.Z --out dist   # Pakete und SHA256SUMS.txt in dist/
```

Die Pakete enthalten `site/` unverändert, den Starter (`Start ClaudeBuch.cmd` bzw. `.command` bzw. `start-claudebuch.sh`), `Install`/`Uninstall` und `LIESMICH.txt`/`README.txt`. Installiert wird nur im Benutzerprofil (Windows: `%LOCALAPPDATA%\Programs\ClaudeBuch` plus Verknüpfungen und Eintrag unter Einstellungen › Apps; macOS: `~/Applications/ClaudeBuch.app`; Linux: `~/.local/share/claudebuch` plus Menüeintrag). Die Deinstallation beendet zuerst laufende ClaudeBuch-Server aus dem Programmordner und entfernt danach alles, was die Installation angelegt hat, auch zuvor nicht vorhandene Elternordner wie `~/Applications`, `~/.local/share/applications` oder `%LOCALAPPDATA%\Programs`, sofern sie leer sind (Merkdatei `.created-…` im Programmordner). Änderungen an `packaging/`, `scripts/start.sh` oder `scripts/serve.ps1` lösen den Workflow „Pakete“ auch ohne Release aus.

## Veröffentlichung

- Jeder Push auf `main` wird automatisch veröffentlicht; Ausgabeverzeichnis `site`, `functions/` an der Repository-Wurzel.
- Vor dem Push: `python3 scripts/site_meta.py`, `python3 scripts/check_site.py`, `node scripts/test_middleware.mjs`.
- Nach der Veröffentlichung stichprobenartig prüfen: Startseite, eine Teil-Seite je Sprache, `llms.txt`, `sitemap.xml`, Sicherheitsheader (Browser-Entwicklertools → Netzwerk), 404-Seite.
- Ländersperre ändern: nur die Liste `ALLOWED` in `functions/_middleware.js` und den Test anpassen.
