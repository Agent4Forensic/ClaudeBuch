# Änderungen

Alle nennenswerten Änderungen am ClaudeBuch. Format angelehnt an [Keep a Changelog](https://keepachangelog.com/de/1.1.0/).

## [1.13.0] – 2026-12-14

### Geprüft
- Befehlsreferenz (code.claude.com/docs/en/commands, 129 Einträge) und Seite zum Advisor-Tool (code.claude.com/docs/en/advisor) am 2026-12-14 gegen Teil 7 abgeglichen, in beide Richtungen: Alle rund 50 im Handbuch genannten Slash-Befehle gibt es in der Referenz noch; `/ultraplan` und `/vim` sind dort als entfernt vermerkt und stehen nicht im Handbuch.

### Geändert
- Teil 7, C-21 (Modell, Effort, Tempo, Berater): Advisor ausführlich – `/advisor opus|off`, `claude --advisor`, Einstellung `advisorModel`, Rangregel (Berater mindestens so hoch eingestuft wie das Hauptmodell, Haiku 4.5 kann ihn aufrufen, aber nicht sein), Wahl des Zeitpunkts durch Claude und Anforderung im Prompt, Verbrauch (zählt in `/usage`, Prompt-Cache bleibt beim Umschalten erhalten), nicht verfügbar auf Amazon Bedrock, Google Cloud Agent Platform und Microsoft Foundry.
- Teil 7, weitere Befehle in den Karten und in der Kurzübersicht: `/fewer-permission-prompts` (C-05), `/security-review` und `/simplify` (C-20), `/rename`, `/export`, `/cd`, `/add-dir` (C-23), `/recap`, `/copy`, `/tasks` (C-24), `/cost`, `/stats`, `/insights` (C-26), `/powerup` (C-27). Alle Angaben aus der Befehlsreferenz; keine neuen Quellen nötig.

## [1.12.0] – 2026-12-12

### Geprüft (Recherche am 2026-12-12)
- Claude-Code-Changelog v2.1.339 bis v2.1.346 und rund 25 Seiten der Claude-Code-Doku, Release Notes der Claude Platform (09.11. bis 11.12.2026) und rund 30 Seiten der Platform-Doku, Anthropic News, Engineering und Artikel auf claude.com seit Mitte November, agentskills.io, anthropics/skills, claude-plugins-official, skills.sh, MCP-Spezifikation und -Doku, OWASP. Alle 104 platform.claude.com-Links liefern HTTP 200; jede neu verlinkte Quelle wurde abgerufen.

### Korrigiert
- Plan-Modus (Teil 2, Teil 5, Teil 7 C-05): Er sperrt Bearbeitungen über Claudes Dateiwerkzeuge bis zur Freigabe, Shell-Befehle beim Erkunden können laut Doku aber Dateien ändern (bisher: „ändert keinen Quellcode“).
- Bash-Sandbox (Teil 5 Stufe 2 und „Grenzen der Maßnahmen“, Teil 6 Radar 5, Teil 7 C-07): laut Doku keine Sicherheitsgrenze; für unbeaufsichtigte Läufe mit Container oder VM kombinieren (bisher als vom Betriebssystem durchgesetzte Grenze bzw. „keine vollständige Isolationsgrenze“ beschrieben).
- Sandbox und Zugangsdaten (Teil 5): Ab Claude Code v2.1.341 verbirgt die Sandbox gängige Credential-Orte wie `~/.ssh` und `~/.aws` vor Shell-Befehlen, nicht vor dem Read-Werkzeug; Zugangsdaten etwa für npm, GitHub CLI und Docker bleiben lesbar. Deny-Regeln bleiben nötig.

### Geändert
- Nur noch Offline-Verteilung: Das Handbuch war nie online erreichbar, weil kein Hosting eingerichtet war. Es wird jetzt ausdrücklich nur als Offline-Paket über die Releases auf GitHub verteilt. Seite „Rechtliches“ (alle Sprachen): Datenschutzhinweis neu („Bezug über GitHub“ statt Hosting-Absatz, Rechtsgrundlage für Korrekturmeldungen), Seitenbeschreibung angepasst. `site_meta.py`: Mit leerer `BASE` entfallen canonical, hreflang, Open Graph und JSON-LD; Markdown-Fassungen und `llms.txt` verlinken relativ; `DATE_MODIFIED` 2026-12-12. Hosting lässt sich später durch Setzen von `BASE` wieder einschalten (siehe MAINTENANCE.md, Abschnitt Veröffentlichung).
- Wöchentliche Wartung: Links ab Wurzel in `site/404.html` werden über `--root-dir` aufgelöst. Zusammen mit der nicht erreichbaren eigenen Domain hatte das im Wartungsbericht vom 07.12.2026 175 Fehler erzeugt, ohne dass ein externer Quellenlink defekt war.
- Teil 5: OWASP Top 10 for LLM Applications 2026 (veröffentlicht 27.10.2026) statt 2025: LLM01:2026 Prompt Injection, LLM03:2026 Excessive Agency, LLM07:2026 Misinformation; neues Zitat „no reliable prevention mechanism exists today“; „Rule of Two“ und Gedächtnis-Schreibvorgänge als privilegierte Aktion ergänzt.
- Teil 3: Modellwahl – laut Doku ist Effort oft der bessere Hebel als ein Modellwechsel, Fable 5.2 erst nach Evals mit `xhigh`/`max` auf Opus 5.5; API-Version `2026-10-21` lehnt `temperature`, `top_p` und `top_k` ab; Fehlercodes in `error.details.error_code`, 429 bei erreichter Ausgabengrenze ohne `retry-after`, Ramp Limits, Anfragen bis 128 MB. Teil 5, Grundregel 10: erst Effort anpassen.
- Teil 7: Async Tools (Messages API seit 09.12.2026); Managed Agents selbst betrieben (seit 12.11.2026) und als Beta auf Amazon Bedrock (seit 01.12.2026); Sonnet 4.5 abgeschaltet (30.11.2026), Opus 4.5 folgt am 22.01.2027, mindestens 60 Tage Vorlauf, danach Fehler 404; Denken abschalten bei Sonnet 5.5 über `between_tools`; bis 300.000 Ausgabe-Tokens in der Batch-API mit Beta-Header; Claude Tag allgemein verfügbar seit 08.12.2026 mit Einschränkungen (Zero Data Retention, kundenverwaltete Schlüssel, Data Residency).
- Teil 6: Agent Skills an die Agentic AI Foundation der Linux Foundation übergeben (22.10.2026); MCP Tasks und Elicitation allgemein verfügbar (24.11.2026); Sandbox-Neuerungen ab v2.1.341/v2.1.345 im Radar; Installationszahlen von skills.sh (12.12.2026) und Skillselion-Rangliste (11.12.2026) aktualisiert; Abgleichsdatum des Radars 12.12.2026.
- Teil 4: Herstellerbeleg zur Entscheidungshilfe – ein einzelner Agent mit Skills übertraf in Anthropics Unternehmensvergleichen oft Aufbauten mit Subagenten (Oktober 2026).
- Links: Modellübersicht unter `platform.claude.com/docs/en/models/overview`, MCP Security Best Practices unter `/docs/2026-07-28/tutorials/security/…` (Weiterleitungen aufgelöst); neue Quellen u. a. Sandbox reference, Agent SDK Secure deployment, Async tools, Migration zur API-Version 2026-10-21. `SOURCES.md` neu erzeugt.
- Release-Workflow: Das Versionsfeld darf leer bleiben (dann neueste Version aus `CHANGELOG.md`); eine Version, die dort nicht steht, wird sofort abgelehnt, bevor Pakete gebaut werden (ein Lauf mit 1.0.2 war erst nach dem Paketbau gescheitert).
- GitHub Actions auf Node 24: `actions/checkout` v7, `actions/upload-artifact` v7, `actions/download-artifact` v8, `actions/setup-node` v7 (ohne automatisches Caching, Node 24 für den Middleware-Test), `softprops/action-gh-release` v3. `peter-evans/create-issue-from-file` v6 lief bereits auf Node 24, `lycheeverse/lychee-action` v2 ist eine Composite Action. Beseitigt die Warnungen „Node.js 20 is deprecated“.
- Arbeitsleitfaden `claudbuch-work-guide` 1.3.0: Sandbox keine Sicherheitsgrenze, Rule of Two, Plan-Modus und Shell-Befehle; ZIP neu erstellt.

### Entfernt
- Ländersperre (`functions/_middleware.js`, `scripts/test_middleware.mjs`, CI-Schritt), `site/sitemap.xml`, `site/robots.txt` und `site/_headers`: Sie wirken nur bei einem Webserver im Internet. `url` in `CITATION.cff` entfernt.

### Offen (nicht aufgenommen)
- GitHub-Sternzahlen im Skill-Katalog konnten nicht neu abgerufen werden (Stand bleibt 11.12.2026).
- Nur im Changelog, nicht in der Doku belegt und deshalb nicht aufgenommen: `acceptEdits` und `mv` (Changelog und Doku widersprechen sich), gemerkte Freigaben in Auto Memory, Auto-Modus und Hook-Freigaben aus Skills.

## [1.11.1] – 2026-12-12

### Behoben
- Offline-Pakete, Deinstallation: Ein noch laufendes ClaudeBuch (Fenster bzw. lokaler Server aus dem Programmordner) wird jetzt zuerst beendet. Unter Windows sperrte ein offenes Fenster bisher den Programmordner, sodass er stehen bleiben konnte; unter Linux und macOS lief der Server weiter.
- Deinstallation entfernt auch die Ordner, die erst die Installation angelegt hat (`~/.local/share/applications` samt Elternordnern unter Linux, `~/Applications` unter macOS, `%LOCALAPPDATA%\Programs` unter Windows), sofern sie danach leer sind. Bereits vorhandene Ordner und fremde Einträge bleiben unberührt.
- Windows: Der Programmordner wird bei Deinstallation über Einstellungen › Apps von einem Hilfsskript in `%TEMP%` mit bis zu 15 Versuchen gelöscht, das sich danach selbst entfernt; Pfade mit Leerzeichen oder Klammern im Benutzernamen werden korrekt behandelt.
- Aktualisierung (erneute Installation über eine laufende Fassung) beendet die laufende Fassung vorher; unter Windows schlug sie sonst fehl.

### Geändert
- Workflow „Pakete“: testet zusätzlich Aktualisierung und Deinstallation bei laufendem ClaudeBuch, die Desktop-Verknüpfung unter Linux und vergleicht unter Linux und macOS den Benutzerordner vor der Installation und nach der Deinstallation (keine Reste). Unter Windows wird geprüft, dass keine ClaudeBuch-Prozesse und kein Hilfsskript zurückbleiben.
- Release-Workflow: Option „Pre-release“ beim manuellen Start (Vorgabe: an); Tag-Releases bleiben reguläre Releases.
- Kurzanleitungen in den Paketen (`LIESMICH.txt`/`README.txt`) und `MAINTENANCE.md` entsprechend ergänzt.

### Entfernt
- GitHub-Pages-Deployment (`.github/workflows/pages.yml`): Veröffentlicht wird nur noch automatisch bei Push auf `main`. Die 404-Seite braucht deshalb kein Skript mehr zur Erkennung des Basispfads `/ClaudeBuch/`; ihre Links beginnen an der Wurzel, die CSP lässt dort keine Skripte mehr zu. `site_meta.py`, `check_site.py`, `CLAUDE.md`, `SECURITY.md` und READMEs angepasst.

## [1.11.0] – 2026-12-11

### Hinzugefügt
- Neue Seite „Skill-Katalog“ (Anhang, `skills.html`, alle vier Sprachen, im Menü jeder Seite):
  - Kapitel 24: 39 empfehlenswerte Skill-Sammlungen auf GitHub in elf Gruppen (offiziell von Anthropic, Arbeitsmethodik, Web, Mobile, Cloud, Daten, Forschung, Sicherheit, Schreiben, Automatisierung, Verzeichnisse), je mit kurzer Einschätzung, enthaltenen Skills, Sternzahl und direktem Link. Inhalte aus den Repositories gelesen, Sterne von den GitHub-Seiten abgerufen am 2026-12-11.
  - Kapitel 25: Bedarfsfinder ohne JavaScript (per `:target`) mit zwölf Gebieten, u. a. Kommandozeile & Skripte, Software-Entwicklung und Datenanalyse. Je Gebiet die Auswahl als Liste, eine Anweisung für Claude Code (erst prüfen, dann nach Freigabe benutzerweit installieren) und der gleichwertige Terminal-Befehl mit dem Skills-CLI samt Befehl zum Entfernen. Alle 42 Installationsbefehle am 2026-12-11 in einem leeren Test-Home ausgeführt (94 Skills, ohne Fehler).
  - Kapitel 26: automatische Nutzung installierter Skills, benutzerweite Installation, Prüfung vor der Installation, Entfernen; Alternative über das Plugin-Verzeichnis `claude-plugins-official`.
- `scripts/skills_page.py` erzeugt die Seite aus Daten (Repositories, Sterne, Profile); Pflege in `MAINTENANCE.md`.
- Quellen: die Repositories, `marketplace.json` von claude-plugins-official und „Discover plugins“ der Claude-Code-Doku; `SOURCES.md` neu erzeugt.

### Geändert
- Startseite (Teil 1, alle Sprachen): Kennzeichnung „In Entwicklung“ über der Hauptüberschrift.
- `scripts/site_meta.py`: Seite `skills` in Metadaten, Markdown-Fassungen, `llms.txt`, `llms-full.txt` und Sitemap.
- READMEs (Inhaltsübersicht und Struktur), `CLAUDE.md`, `MAINTENANCE.md`.

## [1.10.0] – 2026-12-08

### Hinzugefügt
- Offline-Ausgabe für Windows, macOS und Linux als Release-Anhang: `ClaudeBuch-<Version>-windows.zip`, `-macos.zip` und `-linux.tar.gz`. Herunterladen, entpacken, Starter doppelklicken (`Start ClaudeBuch.cmd`, `Start ClaudeBuch.command`, `./start-claudebuch.sh`) – ohne vorherige Installation; die Seiten werden lokal angezeigt.
- Jedes Paket enthält ein Installationsskript (nur für den aktuellen Benutzer, ohne Administratorrechte) und ein Deinstallationsskript, das alles wieder entfernt: Windows mit Verknüpfungen auf Desktop und im Startmenü und Eintrag unter Einstellungen › Apps; macOS als App unter `~/Applications`; Linux mit Eintrag im Anwendungsmenü. Kurzanleitung `LIESMICH.txt`/`README.txt` im Paket, auch zu den Warnungen bei nicht signierten Skripten.
- `packaging/build_release.py` baut die Pakete reproduzierbar samt `SHA256SUMS.txt`; neuer Workflow `.github/workflows/packages.yml` testet sie auf Windows, macOS und Linux (Start ohne Installation, Installation, Start der installierten Fassung, Deinstallation ohne Rückstände). Der Release-Workflow hängt die Pakete nur an, wenn alle Tests bestehen.

### Geändert
- `scripts/start.sh`: Ohne Python 3 öffnet das Skript die Seiten direkt als Datei im Browser; unter macOS wird der Platzhalter `/usr/bin/python3` ohne Command Line Tools nicht aufgerufen (er würde eine Installation anbieten).
- `scripts/serve.ps1`: weicht wie `start.sh` auf den nächsten freien Port aus, lässt sich mit Strg+C beenden, liefert auch Verzeichnis-URLs (`/de/`) und Markdown-Fassungen aus; Schalter `-NoBrowser` für Tests.
- READMEs (alle Sprachen), `MAINTENANCE.md` (Release, Offline-Pakete) und `SECURITY.md` (Schutzmaßnahmen und Geltungsbereich) ergänzt.

## [1.9.1] – 2026-12-06

### Geprüft
- Alle sieben Teile unabhängig auf logische Korrektheit gelesen (Deutsch, jede Zeile) und die englische und französische Fassung Absatz für Absatz gegen die deutsche verglichen. Zahlen, Daten, Befehle und Links stimmen in allen Sprachen überein.

### Geändert
- Teil 2: Rollen-Briefing mit Hinweis, nur eine Stufe stehen zu lassen; Kickoff-Vorlage hält nach `SPEC.md` an (Bau in frischer Sitzung, wie im Text begründet); CLAUDE.md-Vorlage verweist auf die Architekturdatei, statt sie per `@` in jede Sitzung zu laden; Skill-Zeile der Wissenstabelle nennt Name und Beschreibung als immer geladen; Checklisten senken das Risiko übersprungener Schritte, schließen es aber nicht aus.
- Teil 3: lokales Modell – dürfen Daten die Umgebung nicht verlassen, gilt das auch für die Entwicklung; Token Counting und Entscheidungsbaum präzisiert.
- Teil 4: Beispiel-Subagent `code-reviewer` ermittelt die geänderten Dateien per `git diff` (Bash ergänzt); Prompts zur Selbstverbesserung wenden Änderungen erst nach Freigabe an und messen danach; Bewertungsschleife als schnelle Variante gekennzeichnet; FIXED/FREE/APPROVAL als Kennzeichnung des Handbuchs ausgewiesen.
- Teil 5: harte Grenzen als Deny-Regel, Hooks für Prüfungen (bisher „Hook oder Deny-Regel“); Sandbox schützt nur per Read-Deny gesperrte Pfade vor indirektem Lesen; `/loop`-Beispiel mit Abbruchbedingung und Branch-Grenze; `/goal` urteilt nur nach dem Gesprächsverlauf; Bildunterschrift zu Abb. 12.3.
- Teil 6: Aussagen zu Negativlisten und zur Konzentration auf wenige Absender als Einschätzung des Handbuchs gekennzeichnet; stop-slop mit Installationszahl von skills.sh statt eines nicht mehr belegbaren Rangs; Skill-Synchronisation und Fallback-Modell präzisiert.
- Teil 7: P-04 (XML-Tags senken das Risiko, sind keine Sicherheitsgrenze), P-28, Entscheidungstabelle (Batch senkt Kosten, verlängert aber die Wartezeit; Fast Mode umgekehrt), Titel des Prompts in Kapitel 20.
- Englisch und Französisch: 20 kleine Bedeutungsabweichungen an die deutsche Fassung angeglichen (u. a. „should“ statt „must“ bei der MCP-Anzeige von Tool-Eingaben, „Laut Doku“ nicht mehr als Faustregel).

### Nachgeprüft (Doku abgerufen am 2026-12-06)
- Bestätigt: `AGENTS.md` wird gelesen, wenn keine `CLAUDE.md` vorhanden ist (code.claude.com, Memory); `allow`-Regeln der Projektdatei gelten erst nach Workspace Trust, `deny` und `ask` sofort (Permissions); `Bash(npm run test *)` erfasst auch den Befehl ohne Argumente (Permissions); Task Budgets sind ein Richtwert, durchgesetzt wird `max_tokens` je Anfrage (Task budgets); 39 % Leistungsgewinn von Memory Tool plus Context Editing in Anthropics interner Auswertung zu agentischer Suche.
- Korrigiert: Der Branch eines mit `--worktree <name>` angelegten Worktrees heißt `worktree-<name>` und liegt unter `.claude/worktrees/<name>/`; die Aufräumbefehle in Kapitel 14 passen jetzt zum Startbefehl. Der Python-Import im MCP-Beispiel folgt der Schnellstart-Anleitung (`from mcp.server import MCPServer`). Skill-Pfade in Vorlagen lauten `.claude/skills/…`.
- Kleinere Präzisierungen aus der Logikprüfung: Abnahmekriterium beim lokalen Modell, `ultrathink` als Schlüsselwort erklärt, Begriffe „adaptives Denken“, „Effort“ und „Managed Settings“ bei der ersten Nennung erläutert, Zeile „Aufgabe zu groß“ der Entscheidungstabelle bereinigt.

- Quellenverweis auf das Regelwerk vercel-react-best-practices zeigt jetzt auf die abgerufene und geprüfte Seite bei skills.sh statt auf das von hier nicht abrufbare Repository; damit ist jede verlinkte Quelle des Handbuchs abgerufen.

- Abschlussprüfung (drei unabhängige Durchgänge über alle Teile, 238 geänderte Zeilen je Sprache verglichen): sechs Rest-Unstimmigkeiten behoben – Abb. 10.3 (Freigabe vor Eval), Kickoff-Vorlage schreibt Arbeitsweise und Abnahme mit nach `SPEC.md`, Rollentabelle zum lokalen Modell berücksichtigt vertrauliche Daten, Hook für geschützte Dateien als Ergänzung zur Deny-Regel beschrieben, grill-me ohne unbelegten Kausalschluss, Skill-Builder liefert mindestens 3 Testaufgaben (Skill-Version 1.0.4, ZIP neu erstellt).

- Bestätigung des Endstands: Deutsch (jede Zeile, zwei Durchgänge) sowie Englisch und Französisch vollständig gegen Deutsch gelesen (je 4 956 Zeilen), Zahlen und Code maschinell abgeglichen – ohne Befund. Danach nur noch sieben Formulierungen in Französisch und Englisch näher an die deutsche Fassung gebracht (u. a. einheitlich „Esc“, Tag `<materiau>`, Zwischentitel „Limits of the measures“).

### Behoben
- Markdown-Fassungen (`site/{lang}/*.md`): Einrückung in Codeblöcken bleibt erhalten; YAML, Python und JSON waren dort zuvor nicht gültig (`scripts/site_meta.py`).

## [1.9.0] – 2026-12-06

### Hinzugefügt
- Teil 7 nach einem Vollständigkeitsabgleich mit den beiden Doku-Indizes (`llms.txt` von platform.claude.com und code.claude.com, 375 bzw. 220 englische Einträge ohne API-Referenz) um 35 Karten erweitert (alle vier Sprachen), jetzt 102 Karten:
  - Kapitel 20, P-22 bis P-28: Handeln oder vorschlagen, Umkehrbarkeit, Überbau und Test-Tricks, Länge/Sprache/Wartezeit, drei Bewertungsverfahren für Evals, konkurrierende Hypothesen, modellspezifische Leitfäden.
  - Kapitel 21, A-26 bis A-39: Preserved Thinking, `tool_choice`, Effort je Nachricht, Fallback Credit, Fine-grained Tool Streaming, Koordinaten in Bildern, Werkzeug-Kombinationen, Modell-IDs und Abkündigungen, Datenstandort, Anmeldung ohne statische Schlüssel, Text-Wasserzeichen, Entwicklerwerkzeuge, Webhooks/Threads/Workflows der Managed Agents, Verweis auf die API-Grundlagen in Kapitel 08.
  - Kapitel 22, C-23 bis C-35: Sitzungen fortsetzen und verzweigen, interaktiver Modus (`/btw`, `!`, Warteschlange), Oberflächen (IDE, Desktop, Mobil), Verbrauch und Statuszeile, Bedienung anpassen und teilen, Claude Tag, Claude Ship, Claude Security, Cloud-Umgebungen, lokale geplante Aufgaben, dynamische Workflows, Agent SDK im Detail, CI/Evals/Gateways.
- 52 weitere Quellenverweise in Teil 7; jede URL am 2026-12-06 abgerufen (HTTP 200, Markdown). `SOURCES.md` neu erzeugt.
- `MAINTENANCE.md`: Verfahren „Vollständigkeitsabgleich“ für den Technikkatalog.

### Geändert
- A-20: MCP Tunnels als Research Preview gekennzeichnet.
- Die 35 neuen Karten unabhängig gegengelesen (Fakten, Logik, Übersetzungen): keine Fehler; neun Stellen präzisiert (C-23, C-24, A-29, A-35, A-37, P-23 sowie drei französische Begriffe).

### Geprüft
- Kapitel 01 bis 19 vollständig (nicht mehr nur stichprobenartig) gegen die am 2026-12-06 abgerufene Anthropic-Doku gelesen; Korrekturen siehe 1.8.1.
- Drittquellen am 2026-12-06 abgerufen und gegengeprüft: OWASP LLM01/LLM06/LLM09 und MCP Security Cheat Sheet, MCP-Spezifikation (Tools, Security Best Practices; aktuelle Version 2026-07-28), Greshake et al., ChatDev, MetaGPT, Zheng et al. (EMNLP 2024), Google Research (Kaskaden), Agent-Skills-Spezifikation, skills.sh, Skillselion sowie die Repositories vercel-labs/skills, mattpocock/skills, anthropics/skills, obra/superpowers und hardikpandya/stop-slop. Alle wörtlichen Zitate stimmen zeichengenau.
- Daraus geändert: Kapitel 17 mit aktuellen Installationszahlen von skills.sh und aktueller Skillselion-Rangliste (Stand 6. Dez. 2026), Beschreibung von grill-me an die aktuelle Fassung angepasst; Kapitel 04 ordnet die Rollen ChatDev und MetaGPT getrennt zu und kennzeichnet die Schlussfolgerung als Einschätzung des Handbuchs; Kapitel 12 verlinkt die MCP-Tools-Seite der aktuellen Spezifikation.
- Nachgeprüft am 2026-12-06 nach Freigabe der Hosts: AgentPoison (neurips.cc und arXiv 2407.12784: mittlere Erfolgsquote mindestens 80 % bei Vergiftungsrate unter 0,1 %), Sharma et al. (ICLR-2024-Tagungsband: fünf Assistenten, teilweise auf menschliche Präferenzurteile zurückgeführt) und die Tagungsangabe AISec 2023 zu Greshake et al. (CISPA-Publikationseintrag) stimmen. Der Rang von stop-slop auf claudemarketplaces.com ließ sich nicht mehr bestätigen; an seiner Stelle steht die Installationszahl von skills.sh (21,8 Tsd., 6. Dez. 2026).

## [1.8.1] – 2026-12-06

### Geändert
- Teil 7 nach unabhängiger Gegenprüfung gegen die Doku korrigiert (alle vier Sprachen):
  - Kapitel 21, Beispielanfrage und A-09: Der Cache-Haltepunkt steht jetzt ausdrücklich am stabilen System-Block; automatisches Caching setzt ihn auf den letzten Block und eignet sich für wachsende Gespräche, nicht für eine wechselnde letzte Nachricht.
  - A-03: Structured Outputs sind bei `stop_reason` `refusal` oder `max_tokens` nicht garantiert schema-gültig. A-06: durchgesetzte Grenze bleibt `max_tokens`. A-08: 128.000 Ausgabe-Tokens gelten für die 1-Mio.-Modelle. A-23: Sandbox bei Anthropic oder selbst gehostet. A-24: Höchstzahl der Durchläufe (Standard 3, höchstens 20).
  - Statusangaben ergänzt: MCP Connector, Tool Runner und serverseitiger Fallback (Beta), Fast Mode (bei einzelnen Modellen Research Preview), Agent View (Research Preview), Projects (öffentliche Beta), Computer Use in der CLI (Team/Enterprise: öffentliche Beta).
  - P-10: vier statt drei Hebel; P-19: Zitate müssen an Search-Result-Blöcken aktiviert sein; A-12: Prüfhinweis als Empfehlung des Handbuchs gekennzeichnet; C-09: MCP-Werkzeug als Handler ohne Modell; C-15: der Prüfer von `/goal` führt selbst nichts aus.
  - Kapitel 23: Zuordnungen berichtigt (Fast Mode nur bei Wartezeit, CLAUDE.md/Rules statt Output Styles, Rechte und Sandbox bei unbeaufsichtigter Arbeit).
  - Französische Fassung sprachlich geschärft (P-03, P-05, P-19, P-21, A-02, C-04, C-09).
- Teil 4 und 5: „Headless“ heißt wie in der aktuellen Doku „nicht-interaktiver Modus“ (frühere Bezeichnung in Klammern).
- Startseite: Die Turmgrafik zeigt sieben Teile; die oberste Ebene führt zum Technikkatalog.
- Teil 3, Kapitel 07 und 08 nach Gegenprüfung präzisiert: Importpfad `mcp.server.mcpserver` und ausdrücklicher Transport im Beispielserver wie im Migration Guide; Token Counting nimmt das Advisor Tool an; die SDKs folgen dem Header `x-should-retry`.
- Teil 1 und 2 nach Gegenprüfung präzisiert: Hooks hängen an Ereignissen im Ablauf (Kapitel 02); MCP-Werkzeugnamen stehen ab Sitzungsstart im Kontext, Projekte in claude.ai mit Hinweis auf die neue Beta-Version, Sandbox-Hinweis vervollständigt (Kapitel 05); Orchestrator-Muster ohne Modellgrößen als Quellenangabe (Kapitel 04).
- Teil 6, Kapitel 16 nach Gegenprüfung präzisiert: Schreibbereiche der Sandbox, Context Editing (Platzhalter nur für Tool-Ergebnisse, Beta), Schlüsselwort `ultracode` an beliebiger Stelle im Prompt, Gedächtnis als Hierarchie aus vier Bausteinen.
- Teil 4 und 5 nach Gegenprüfung korrigiert: Read-Deny-Regeln erfassen auch erkannte Dateibefehle in Bash wie `cat` (Kapitel 12); MCP-Tool-Definitionen werden in Claude Code standardmäßig erst bei Bedarf geladen (Kapitel 11); Logging über OpenTelemetry-Events; Aufgabenliste auf neueren Modellen nur nach Opt-in (Kapitel 09); Checkpoints und Bash präzisiert, Quellenzuordnung der „Häufigen Fehler“ berichtigt (Kapitel 13); Slash-Commands als Teil der Skills.

### Behoben
- Teil 7: Die letzte Schaltfläche der Fußzeile verwies auf die Seite selbst; sie führt jetzt zum Anfang.

## [1.8.0] – 2026-12-06

### Hinzugefügt
- Neuer Teil 7 „Technikkatalog“ (`teil7.html`, alle vier Sprachen) mit vier Kapiteln:
  - Kapitel 20: 21 Prompt- und Kontexttechniken (P-01 bis P-21) je mit Wirkprinzip und Grenze, darunter Few-Shot, XML-Tags, Zitat-zuerst, Prompt-Verkettung, Evals, Retrieval/Embeddings, Abwehr von Prompt Injection und der Hinweis, dass Prefill ab der Modellgeneration 4.6 nicht mehr unterstützt wird; Prompt-Vorlage.
  - Kapitel 21: 25 Bausteine der Claude-Plattform und der API (A-01 bis A-25): adaptives Denken, Effort, Structured Outputs, Strict Tool Use, Stop Reasons und Ablehnungen, Task Budgets, Fast Mode, Kontextfenster, Prompt Caching, Compaction, Context Editing, Memory Tool, System-Nachrichten im Gespräch und Message Threads, Batches, Files API, Client- und Server-Tools, Tool Search, Programmatic Tool Calling, Websuche/Web Fetch/Citations, Code-Ausführung, Computer und Browser Use, MCP Connector, Skills in der API, Advisor Tool, vier Wege zum Agenten, Managed Agents (Outcomes, Memory Stores, Dreams, Multiagent, Zeitpläne, Rechte); Beispielanfrage.
  - Kapitel 22: 22 Techniken von Claude Code (C-01 bis C-22): agentische Schleife, CLAUDE.md/AGENTS.md/Rules, Auto Memory, Kontextverwaltung, Permission-Modi, Auto-Modus, Sandbox und Checkpoints, Skills, Hooks, MCP, Plugins und Mods, Output Styles, Subagenten, fünf Wege zur Parallelarbeit, Prüfschleife und `/goal`, nicht-interaktiver Modus, Zeitpläne und Channels, Cloud-Sitzungen und Remote Control, Chrome und Computer Use, Code-Review, Modell/Effort/Fast Mode/Advisor/Code Mode, Artefakte und weitere; Kurzübersicht der Befehle.
  - Kapitel 23: Tabelle „Welche Technik bei welchem Problem?“ (zwölf Beobachtungen mit wahrscheinlicher Ursache, Techniken und Kapitelverweis), als Empfehlung des Handbuchs gekennzeichnet.
- 87 Quellenverweise in Teil 7 (platform.claude.com, code.claude.com, anthropic.com), alle Seiten am 2026-12-06 abgerufen; `SOURCES.md` neu erzeugt.
- Startseite: Schaltfläche „Technikkatalog“; Navigation aller Seiten um Teil 7 ergänzt, Blattzählung „von 7“.

### Geändert
- `scripts/site_meta.py` und `scripts/check_site.py` kennen `teil7`; Beschreibungen für Teil 7 in drei Sprachen.
- READMEs, `CLAUDE.md` (32 Seiten) und `MAINTENANCE.md` (neue Checkliste „Technikkatalog“) angepasst.
- Arbeitsleitfaden `claudbuch-work-guide` 1.2.0: Verweis auf den Technikkatalog (Kapitel 20–23); ZIP neu erstellt.

### Geprüft
- Aussagen in Teil 7 gegen die am 2026-12-06 abgerufenen Doku-Seiten geprüft (Funktionsübersicht, Thinking, Effort, Structured Outputs, Prompt Caching, Context Windows, Compaction, Context Editing, Batch, Tool Use, Managed Agents, Claude-Code-Glossar und Befehlsliste).

## [1.7.0] – 2026-12-06

### Hinzugefügt
- Teil 4, Kapitel 09: „Komplexe Workflows als Skill abbilden“ (Schritte und Checkliste, Freiheitsgrad je Schritt, Planen–Prüfen–Ausführen mit Plan-Datei, Rückkopplungsschleife, Verzweigungen, Subagenten über `context: fork` bzw. `skills`, Kriterien fürs Zerlegen) mit SKILL.md-Gerüst für einen mehrstufigen Ablauf.
- Teil 4, Kapitel 09: „Workflows messen und optimieren“ (Baseline mit und ohne Skill in frischen Sitzungen, Messung je Schritt, ein Hebel pro Runde, Nutzung beobachten, nur Verbesserungen übernehmen) mit Prompt für ein Workflow-Review; Zitat aus „Building effective agents“.
- Teil 5, Kapitel 14: „Die Form des Ergebnisses festlegen“ (Code, Modellaufruf im Code, Subagent-Vorgabe, Skill – je mit Mindestumfang) mit kopierfertiger Vorlage.
- Quellen: Skill authoring best practices (platform.claude.com), Doku Skills und Subagents (code.claude.com), abgerufen am 2026-12-06.

### Geändert
- Arbeitsleitfaden `claudbuch-work-guide` 1.1.0: Workflows im Skill, Workflow-Optimierung und Ergebnisform ergänzt; ZIP neu erstellt.
- READMEs: Kapitelübersicht ergänzt.

## [1.6.0] – 2026-12-06

### Hinzugefügt
- Teil 3, Kapitel 08: neuer Abschnitt „Die Claude API direkt nutzen: Streaming, Tokens, Fehler, Limits“ (Endpunkte und SDKs, Server-Sent Events und Fehler im Stream, Token Counting, Fehlercodes und Wiederholungen der SDKs, Rate Limits samt Cache-Regel, Citations, Cloud-Plattformen) mit Prompt-Vorlage; Quellen: API overview, Streaming, Token counting, Errors, Rate limits, Citations (platform.claude.com, abgerufen am 2026-12-06).
- Zweiter Skill `claudbuch-work-guide` (Version 1.0.0): bündelt die Regeln des Handbuchs als knappe Anweisungen für Claude mit Kapitelverweisen (Prompting, Kontext und Skills, Modelle/Werkzeuge/API, Orchestrierung und Qualität, Sicherheit), nur Markdown, mit Evals. Download `site/downloads/claudbuch-work-guide.zip`, vorgestellt in Teil 6, Kapitel 18.

### Geändert
- `site/llms-full.txt` enthält jetzt auch die französische Fassung (Deutsch, Englisch, Französisch).
- CI und Release validieren und vergleichen beide Skill-ZIPs; das Release hängt beide ZIPs mit SHA-256-Prüfsummen an.
- READMEs, `CLAUDE.md`, `MAINTENANCE.md` und `SECURITY.md` nennen den zweiten Skill und den API-Abschnitt.
- Neue Texte (API-Abschnitt, Arbeitsleitfaden, READMEs) folgen der Tonfall-Regel aus 1.5.1 (Sie/vous).

## [1.5.1] – 2026-12-06

### Behoben
- `scripts/start.sh` brach mit „OSError: [Errno 48] Address already in use“ ab, wenn Port 8080 schon belegt war (z. B. weil das ClaudeBuch bereits lief). Das Skript prüft den Port jetzt vorab und weicht auf den nächsten freien Port aus (bis zu 20 weiter), mit Hinweis; READMEs angepasst.

### Geändert
- Tonfall auf allen Seiten professioneller: Leseransprache „Sie“ (fr: „vous“), saloppe und reißerische Wendungen sachlich formuliert, Überschriften im Infinitiv- bzw. Nominalstil. Prompts und Vorlagen an Claude, Zitate und Quellen unverändert. Kapitel 13 heißt „Kurzreferenz“ (en: „Quick reference“), Kapitel 14 en „Step-by-step guide“, fr „Guide pas à pas“; Karten „Trick“ → „Tipp“/„Tip“. Neue Tonfall-Regel in `CLAUDE.md`.
- Startseite: Kasten „Grundgesetz“ kleiner und ruhiger (heller Hintergrund mit Akzentlinie statt schwarzer Karte, Fließtextgröße), alle Sprachen.

## [1.5.0] – 2026-12-06

Ergebnis einer Gesamtprüfung durch 20 parallele Prüf-Agenten (Text, Fakten, Darstellung, Diagramme, Barrierefreiheit, Übersetzungen, Rechtliches, Code, Sicherheit, Doku).

### Behoben
- Veraltete oder umgeleitete Quellen-URLs in allen Sprachen korrigiert (u. a. anthropic.com/engineering → /research, `subagents` → `sub-agents`, Plugin-Doku, Help-Center-Artikel, Advisor-Artikel, `docs_map` → Best practices); doppelte `rel="noopener"` entfernt.
- Teil 2: SKILL.md-Vorlage war ungültiges YAML (Doppelpunkt in der Description) und überschritt 200 Zeichen; jetzt `description: >-`, unter 200 Zeichen. Zeichenlimit der Description mit beiden Quellen (1024 laut Standard, 200 laut Hilfeartikel). `assets/beispiel.md` im Ordnerbaum ergänzt.
- Teil 3: MCP-Beispiel auf das aktuelle Python-SDK umgestellt (`from mcp.server import MCPServer`, Quelle Migration Guide). Fable-Schutzmechanismen präzisiert, Modellversionen mit Stand, Azure ergänzt, Abb. 8.1 mit „nein“-Zweig bei Frage 3, TOOL-01 (Name, Beschreibung, Parameterschema), Laufzeit ohne Netzwerk (`--network none`).
- Teil 5: `--dangerously-skip-permissions` korrekt beschrieben (Deny-Regeln greifen weiter, Nicht-root-Nutzer), Grenzen von Read-Deny-Regeln, Hinweis zu Umgebungsvariablen statt „Secrets über Umgebungsvariablen“; Abb. 13.1 „05 nicht bestanden → 06“; Opus-5-Hinweis eingegrenzt; „Course-correct early“ → „Steer the session“.
- Teil 4: Bewertungsskala eindeutig (5 = voll erfüllt), Prüfer erhält Auftrag, Kriterien, Stilvorgabe und Ergebnis, Hooks nur als Befehls-Hooks deterministisch, Todo-Liste je nach Version, 4×/15× mit Herkunft und Datum, Abb. 10.1 „Prüfablauf“, Grammatik.
- Teil 6: nicht belegbare Pauschalaussage über Bestseller-Skills ersetzt; nicht verifizierbare Installationszahlen gekennzeichnet; Skillselion als Sekundärquelle benannt; vercel-react-best-practices „70 Regeln“ mit Stand; Testaufgaben wie im Skill (2–3); Kontext-Editing-Doku verlinkt; `LICENSE.txt` im Ordnerbaum; Label „18 —“ wie die übrigen Kapitel.
- Teil 1: Kapitel 02 hatte keine Quellenzeile; T-03 (kein Schutz allein), T-05 (adaptives Denken/Effort), T-07, T-08 mit Beleg, Stichtag des Trainingswissens, Sandbox „Risiko begrenzen“, Schwächen als Einschätzung gekennzeichnet.
- Englisch/Französisch: fehlende Leerzeichen nach Inline-Elementen, Leerzeichen vor Satzzeichen, „modèle propre“ → „modèle maison“, einheitlich „Chapter NN“, weitere Formulierungen.
- Darstellung auf schmalen Bildschirmen (320–600 px): Raster mit `min(100%, …)`, Schlüssel-Wert-Raster einspaltig, Abb. 1.1, 4.2 und 7.2 umbrechend, Codebäume scrollbar, Burger-Menü im Fluss statt über dem Inhalt.

### Geändert
- Kontakt: Seite „Rechtliches“ nennt den Verantwortlichen und verweist für den Kontakt auf das GitHub-Profil; `SECURITY.md` nennt diese Adresse als zweiten Meldeweg.
- Barrierefreiheit: Textfarbe mit höherem Kontrast (#A8481F), scrollbare Bereiche per Tastatur erreichbar und benannt, reine Pfeile für Screenreader ausgeblendet, beschriftetes Burger-Menü und Sprachlinks, sanftes Scrollen nur ohne `prefers-reduced-motion`, größere Zeilenhöhe in Quellenzeilen.
- Rechtliches: konkrete Länderliste der Sperre (EU, CH, US, CA; ohne Land 403), „wertet keine Besucherdaten aus“, Rechtsgrundlage für EU und Schweiz getrennt, EDÖB und Art. 21 DSGVO genannt, Lizenzhinweis mit ©, Namensnennung und Skill-Builder, „ohne Gewähr“.
- Kennzeichnungen „Empfehlung/Einschätzung des Handbuchs“ und „Stand“ an mehreren Stellen ergänzt.
- Skill-Builder 1.0.3: Stopp nach drei erfolglosen Korrekturversuchen, Beispielablauf, du/Sie-Hinweis in der Fragenbank, Packer schließt SSH-Schlüssel und Zugangsdateien aus; ZIP neu erstellt.
- `check_site.py`: neue Prüfung (l) – externe Links mit `rel="noopener"`, keine Skripte, Inline-Event-Handler, iframes oder Formulare auf Inhaltsseiten.
- Workflows: `persist-credentials: false`, Vergleich des Skill-ZIP mit dem Quellordner (CI und Release), Prüfung des Versionsformats im Release.
- Ländersperre: 403-Antwort mit HSTS, `X-Robots-Tag: noindex` und `X-Frame-Options`.
- Startskripte: Portprüfung, kein versehentlicher Start mit Python 2 bzw. dem Microsoft-Store-Platzhalter.
- Doku: `CLAUDE.md` (Veröffentlichung, Prüfbefehle vor dem Commit, ZIP-Befehl, Ausnahmen der Hosting-Regel), `MAINTENANCE.md` (falscher Release-Abschnitt entfernt, Prüfungen h–l, Checkliste), READMEs (Kapitelnamen, CI-Auslöser), `SECURITY.md` (Schutzmaßnahmen auf Englisch, Name der CI-Prüfung), `CITATION.cff` 1.5.0; Hosting-Namen aus dem CHANGELOG entfernt.

## [1.4.0] – 2026-12-06

### Hinzugefügt
- Teil 5, Abb. 11.2 „Kaskade – grob vorsortieren, fein nacharbeiten“: Trichter von 10.000 Einträgen über 50 Kandidaten zum geprüften Ergebnis (veranschaulicht Muster 01, schematisch, nicht maßstäblich).
- Teil 5, Abb. 14.1 „Acht Schritte auf einen Blick“: alle acht Schritte als Übersicht; Schritte 1–3 als Pflicht für jede Aufgabe hervorgehoben, 4–8 als Zusatz je nach Größe, Kosten und Risiko, mit Verweis auf die zugehörigen Kapitel.
- Beide Diagramme in allen vier Sprachen, reines CSS, mit dezentem Hover-Effekt (abgeschaltet bei `prefers-reduced-motion`). Keine neuen Aussagen, nur Darstellung vorhandener Inhalte.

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

## [1.2.0] – 2026-12-06

### Hinzugefügt
- Logo und Schriftzug „ClaudeBuch“ oben links verlinken auf jeder Seite zur Startseite der jeweiligen Sprache (Teil 1), mit Hover- und Fokus-Hervorhebung.
- `SECURITY.md` (Deutsch/Englisch): Meldeweg für Schwachstellen, Geltungsbereich, umgesetzte Schutzmaßnahmen, empfohlene GitHub-Einstellungen.
- README in allen Sprachen: `README.md` (Deutsch), `README.de-CH.md` (erzeugt mit `--sync-de-ch`, geprüft in Prüfung f), `README.en.md`, `README.fr.md`, mit Sprachumschalter.
- `.github/dependabot.yml`: monatliche Aktualisierung der GitHub Actions.

### Geändert
- README ohne Hosting-Details und ohne Online-Link; Projektstruktur aktualisiert (7 Seiten je Sprache, neue Dateien).
- Repository-Name überall auf `Agent4Forensic/ClaudeBuch` aktualisiert (Links, `CITATION.cff`, `site_meta.py`, `npx skills add`, 404-Seite); die Ausnahme in `CLAUDE.md` gilt nur noch für den Skill-Namen.
- `.gitignore` ergänzt: `__pycache__`, `.env`, Schlüsseldateien, lokale Einstellungen.
- Hosting-Anbieter wird nur noch auf der Seite „Rechtliches & Datenschutz“ genannt (Datenschutzhinweis). `DEPLOY.md` entfernt; README, `CLAUDE.md`, `MAINTENANCE.md`, `SECURITY.md`, Workflows, Code-Kommentare, `_headers` und `robots.txt` ohne Hosting-Angaben. Neue Regel in `CLAUDE.md`.

### Behoben
- Eingecheckte Python-Cache-Datei (`scripts/__pycache__/…pyc`) entfernt; sie enthielt einen lokalen Dateipfad.
- `scripts/serve.ps1`: Pfadprüfung vergleicht jetzt mit Trennzeichen, Nachbarordner wie `site-alt` werden nicht mehr ausgeliefert.
- Veraltete Angaben in `CLAUDE.md` (nicht vorhandenes `build/export_site.py`) und `MAINTENANCE.md` (24 statt 28 Footer).

## [1.1.1] – 2026-12-06

### Behoben
- Links zwischen den Seiten schlugen lokal (`scripts/start.sh`, http://127.0.0.1:8080) fehl, vor allem in Safari: Der Meta-CSP der Inhaltsseiten enthielt `upgrade-insecure-requests` und schrieb jeden Seitenwechsel auf `https://` um, das der lokale Server nicht kann. Die Anweisung steht jetzt nur noch im HTTP-Header (`_headers`). Neue Prüfung (k) in `scripts/check_site.py`. Alle 436 internen Verweise der 28 Seiten über http im Browser geprüft.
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

## [1.1.0] – 2026-12-06

### Hinzugefügt
- Projektstart: was du Claude zu Beginn sagst, was du anlegst und wie du strukturierst (Kapitel 05).
- Manipulationstechniken und Verteidigung in Schichten (Kapitel 12).
- Best-Result-Playbook für Claude, Claude Code und Skills (Kapitel 13).
- Kapitel 17 „Der ClaudeBuch Skill-Builder“ mit installierbarem Skill unter `skills/claudbuch-skill-builder/` und ZIP-Download; Quellen jetzt Kapitel 18.
- Pflege: `CLAUDE.md`, `MAINTENANCE.md`, `scripts/check_site.py` und wöchentlicher Wartungs-Workflow.
- Kapitel 15: „Neu seit Herbst 2026“ mit Handoff (Sitzungsübergabe, Übergabedokument, Cross-Session-Messaging, Refusal Fallback), Workflows, Parallelarbeit, Skills über MCP, Agenten-Gedächtnis und API-Neuerungen.
- Release-Workflow (Tag `v*` oder manuell über Actions) und `CITATION.cff`.
- Automatisches Deployment bei Push auf `main`; Ländersperre (EU, Schweiz, USA, Kanada) über `functions/_middleware.js` mit Test.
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
