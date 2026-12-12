<!-- Quelle: https://claudebuch.pages.dev/de-ch/teil6 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

TEIL 6

# Cutting Edge

Der aktuelle Stand der Technik, die meistgenutzten Skills im Detail, der Skill-Builder dieses Handbuchs – und die Primärquellen zum Weiterlesen.

[16 Cutting Edge](https://claudebuch.pages.dev/de-ch/teil6#s16)[17 Skills seziert](https://claudebuch.pages.dev/de-ch/teil6#s17)[18 Skill-Builder](https://claudebuch.pages.dev/de-ch/teil6#s18)[19 Quellen](https://claudebuch.pages.dev/de-ch/teil6#s19)

16 — Cutting Edge

## Was die besten Projekte heute anders machen

Abgeglichen mit Anthropics Dokumentation und Engineering-Blog (Stand Dezember 2026). Zentrale Entwicklungen, die den Unterschied zwischen „funktioniert“ und „funktioniert über Stunden zuverlässig und günstig“ ausmachen.

Radar 1 · Context Engineering statt nur Prompting

Anthropic beschreibt Kontext als endliches Aufmerksamkeitsbudget (Originalbegriff: „attention budget“): Mit wachsender Tokenzahl sinkt die Fähigkeit, Informationen präzise abzurufen (Context Rot). Ziel ist die kleinste Menge hochrelevanter Tokens – nicht das grösste Fenster.

- Just-in-time: Pfade und Abfragen im Kontext halten, Inhalte erst bei Bedarf per Werkzeug laden.

- Strukturierte Notizen: Fortschritt in Dateien (Todo-Liste, PROGRESS.md – Kapitel 05) ausserhalb des Fensters.

- Subagenten: Suche und Detailarbeit isoliert, zurück kommt nur die Verdichtung.

Quelle: [Anthropic Engineering – Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

API-BAUSTEINE

Server-seitige Compaction

Fasst lange Verläufe zusammen – laut Doku die primäre Strategie für lange Gespräche.

Context Editing

Entfernt alte Tool-Ergebnisse (ersetzt durch Platzhaltertext) und auf Wunsch alte Denkblöcke automatisch. Beta.

Memory Tool

Dateibasiertes Gedächtnis auf Ihrer Infrastruktur. Zusammen mit Context Editing in Anthropics interner Auswertung zu agentischer Suche 39 % bessere Leistung als die Baseline.

Quellen: [Anthropic – Managing context](https://claude.com/blog/context-management) · [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)

Radar 2 · Advanced Tool Use

Viele Werkzeuge ohne Kontextflut – drei Bausteine der Claude-API:

Tool Search

Werkzeuge mit defer_loading markieren; Claude sucht sie erst bei Bedarf. Lohnt ab vielen Tools bzw. grossen Definitionen.

Programmatic Tool Calling

Claude schreibt Code, der Tools in einem Container aufruft und Zwischenergebnisse dort verarbeitet – weniger Roundtrips und Tokens.

Tool Use Examples

Beispielaufrufe direkt an der Tool-Definition zeigen korrekte Parameter.

Quelle: [Anthropic Engineering – Introducing advanced tool use](https://www.anthropic.com/research/advanced-tool-use)

Radar 3 · Code Execution mit MCP

MCP-Server werden dem Agenten als Code-API präsentiert statt als direkte Tool-Aufrufe. Er lädt nur benötigte Definitionen und filtert Daten in der Ausführungsumgebung.

direkt: 150 000 Tokens

als Code: 2 000 Tokens

Beispiel aus Anthropics Artikel (−98,7 %). Zu beachten: Agenten-Code braucht eine sichere Sandbox mit Limits und Überwachung (Kapitel 12).

Quelle: [Anthropic Engineering – Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)

Radar 4 · Harnesses für Langläufer

Jede neue Sitzung startet ohne Erinnerung, und Compaction allein reicht nicht – im Original: „compaction isn’t sufficient“. Anthropics Antwort ist ein Gerüst aus Rollen und Artefakten:

INITIALISIERER

Nur in der ersten Sitzung: legt init.sh, die Fortschrittsdatei claude-progress.txt, eine Feature-Liste als JSON (alles zunächst „failing“) und einen ersten Git-Commit an.

ARBEITER

Liest Git-Log und Fortschritt, nimmt das wichtigste offene Feature – immer nur eines –, testet Ende-zu-Ende und schliesst mit Commit und Fortschrittsnotiz ab.

PRÜFER

Aus dem Folgeartikel: Ein getrennter, skeptisch eingestellter Evaluator mit konkreten Kriterien ist leichter zu kalibrieren als ein selbstkritischer Generator.

ÜBERGABE

Strukturierte Artefakte (JSON-Status, Git-Log, Notizen) tragen den Kontext in die nächste Sitzung.

Weiterentwicklung: Planer → Generator → Evaluator erzeugte bei Anthropic vollständige Full-Stack-Anwendungen in mehrstündigen autonomen Läufen. Grundsatz dazu: Ein Gerüst kodiert Annahmen darüber, was das Modell nicht allein kann – diese Annahmen mit jeder Modellgeneration neu testen.

Quellen: [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) · [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) · [Harnessing Claude’s intelligence](https://claude.com/resources/articles/harnessing-claudes-intelligence)

Radar 5 · Autonomie mit Sandbox

Claude Code bringt eine eingebaute Bash-Sandbox mit Datei- und Netzwerkisolation auf Betriebssystemebene: Seatbelt unter macOS, bubblewrap (+ socat) unter Linux und WSL2. Befehl: /sandbox.

- Schreiben standardmässig nur im Arbeitsverzeichnis, in einem eigenen Temp-Verzeichnis und in ausdrücklich hinzugefügten Verzeichnissen; neue Domains erst nach Freigabe.

- Laut Anthropic rund 84 % weniger Rückfragen im internen Einsatz.

- Datei- und Netzisolation gehören zusammen: ohne Netzisolation droht Datenabfluss, ohne Dateiisolation Ausbruch. Eine Sicherheitsgrenze ist die Bash-Sandbox laut Doku dennoch nicht; dafür Container oder VM.

- Ab v2.1.341 verbirgt die Sandbox gängige Credential-Orte (z. B. ~/.ssh, ~/.aws) vor Shell-Befehlen; ab v2.1.345 genehmigt sandbox.autoAllowBashIfSandboxed im Auto-Modus keine Befehle mehr.

- Rechte setzt Claude Code durch, nicht das Modell – Anweisungen in CLAUDE.md erweitern keine Rechte.

Quellen: [Doku Sandboxing](https://code.claude.com/docs/en/sandboxing) · [Doku Sandbox reference](https://code.claude.com/docs/en/sandbox-reference) · [Anthropic – Claude Code sandboxing](https://www.anthropic.com/research/claude-code-sandboxing) · [Doku Permissions](https://code.claude.com/docs/en/permissions)

Radar 6 · Teilen und Standardisieren
- Agent Skills als offener Standard (agentskills.io): dasselbe Format funktioniert über Werkzeuge hinweg. Am 22.10.2026 hat Anthropic den Standard an die Agentic AI Foundation (AAIF) der Linux Foundation übergeben; laut Anthropic haben ihn über 70 Agenten-Plattformen eingebunden.

- Plugins bündeln Skills, Subagenten, Hooks, MCP- und LSP-Server; Installation über Marktplätze mit /plugin. Vorher Quelltext lesen – Plugins bringen ausführbaren Code mit.

- Hooks sind nicht mehr nur Shell-Befehle: auch HTTP-Endpunkte, MCP-Tool-Aufrufe, LLM-Prompts oder Subagenten.

- Subagenten lassen sich mit eigenen Prompts, Tool-Beschränkungen, Rechtemodi, Hooks und Skills ausstatten.

- Modellspezifische Prompting-Guides: Jede Modellgeneration hat eigene Hinweise (z. B. Effort-Kalibrierung) – vor neuen Projekten lesen.

Quellen: [Agent Skills Specification](https://agentskills.io/specification) · [Anthropic – Donating Agent Skills to the AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) · [Doku Plugins](https://code.claude.com/docs/en/plugins/manifest-reference) · [Doku Hooks](https://code.claude.com/docs/en/hooks) · [Doku Subagents](https://code.claude.com/docs/en/sub-agents) · [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### Neu im zweiten Halbjahr 2026

Abgeglichen mit Claude-Code-Doku und -Changelog, Platform-Release-Notes und Engineering-Blog (Stand 12. Dezember 2026). Viele dieser Funktionen sind Research Preview, Beta oder experimentell – vor dem Einsatz die verlinkte Doku prüfen.

Radar 7 · Handoff – vier Bedeutungen, ein Ziel

„Handoff“ ist in Claude Code kein eingebauter Befehl – in der offiziellen Befehlsreferenz gibt es kein /handoff. Der Begriff taucht in vier belegten Bedeutungen auf. Gemeinsam ist allen: Arbeit wechselt den Ort, das Gedächtnis kommt nur so weit mit, wie Sie es mitgeben.

A · SITZUNG ÜBERGEBEN

Dieselbe Sitzung wechselt die Oberfläche. Der Changelog nennt das Verschieben in den Hintergrund ausdrücklich „hand-off“.

- Terminal → Hintergrund: ← auf leerem Prompt oder /background (/bg); /fork kopiert in eine neue Hintergrundsitzung. Überblick: claude agents.

- Cloud → Terminal: claude --teleport bzw. /teleport (/tp), aus einem Checkout desselben Repos.

- Terminal → Cloud: nur als neue Sitzung mit claude --cloud "Aufgabe". Laut Doku ist die Übergabe in der CLI „one-way“. In der Desktop-App: Sitzungsmenü „Continue in cloud“.

- Terminal → Desktop: /desktop (Alias /app).

- Lokal weiterlaufen, mobil steuern: /remote-control (/rc). Code und Dateien bleiben auf Ihrem Rechner.

B · ÜBERGABEDOKUMENT

Ein frischer Agent übernimmt per Datei. Anthropic beschreibt das für Langläufer als „structured handoff“: Zustand und nächste Schritte in einem Artefakt (siehe Radar 4).

Umgesetzt im Skill handoff von Matt Pocock (Repo mattpocock/skills). Laut SKILL.md:

- schreibt in den Temp-Ordner ($TMPDIR, /tmp, %TEMP%), nicht ins Projekt,

- beginnt mit Datum und Uhrzeit und warnt, dass Angaben veraltet sein können,

- schlägt Skills für die nächste Sitzung vor, verweist auf Specs, Issues und Commits statt sie zu kopieren,

- schwärzt Schlüssel, Passwörter und personenbezogene Daten.

Nur manuell aufrufbar (disable-model-invocation: true): /handoff Zweck der nächsten Sitzung. Ob der Befehl nach einer Plugin-Installation ein Plugin-Präfix trägt, haben wir nicht geprüft.

C · BEFUND ÜBERGEBEN

Cross-Session Messaging: Claude findet Ihre anderen Sitzungen (ListAgents) und schickt ihnen Text (SendMessage). Die Doku nennt als Anwendungsfall „Hand over a finding“.

- Übertragen wird nur Text, nie Verlauf oder Dateien.

- Eine eingehende Nachricht kann nichts genehmigen, Befehle darin laufen nicht.

- Prüfen mit /list-agents; ab v2.1.224 (macOS/Linux) bzw. v2.1.234 (Windows).

D · MODELL ÜBERGIBT (API)

Lehnt ein Modell eine Anfrage ab, kann ein Ersatzmodell übernehmen. Ein fallback-Block in der Antwort markiert laut Doku „the handoff“, das Feld model nennt das Modell, das geantwortet hat. Details in Radar 12.

WAS BEI DER ÜBERGABE VERLOREN GEHT

- Hintergrund: Shell-Befehle, Hintergrund-Subagenten und /loop-Aufgaben laufen mit. Dynamische Workflows muss Claude dort neu starten, Monitore enden.

- Teleport: Was in der Cloud schon kompaktiert wurde, kommt nur als Zusammenfassung an. Das Terminal arbeitet an einer eigenen Kopie.

- Continue in cloud: Das Gespräch kommt als Zusammenfassung mit. Der Dialog zeigt, ob auch die Dateien umziehen.

- Voraussetzungen: Teleport, Cloud und Remote Control brauchen einen claude.ai-Login. Remote Control geht nicht mit API-Keys.

EMPFEHLUNGEN DIESES HANDBUCHS

- Kontext fast voll, Aufgabe nicht fertig: Übergabedokument schreiben lassen, prüfen, dann /clear. So bestimmen Sie selbst, was erhalten bleibt. Bei /compact entscheidet die Zusammenfassung.

- Langer Lauf, Terminal soll frei werden: /background. Rechner bleibt an, Eingriff von unterwegs gewünscht: /remote-control.

- Gerichtsfeste Arbeit: Übergabedokument nicht nur im Temp-Ordner lassen, sondern mit Zeitstempel in der Fallakte versionieren und die Angaben vor dem Weiterarbeiten gegen den echten Stand prüfen.

- Bei sensiblen Daten Cloud-Sitzungen (--cloud, „Continue in cloud“) meiden: Sie laufen standardmässig auf von Anthropic verwalteter Infrastruktur, das Repo wird dorthin geklont oder hochgeladen. Teleport holt eine solche Sitzung nur zurück.

claude plugin install mattpocock-skills@claude-plugins-official # oder per Skills-CLI: npx skills@latest add mattpocock/skills

Quellen: [Commands](https://code.claude.com/docs/en/commands) · [Agent view](https://code.claude.com/docs/en/agent-view) · [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web) · [Desktop application](https://code.claude.com/docs/en/desktop) · [Remote Control](https://code.claude.com/docs/en/remote-control) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) · [Claude Code CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps) · [mattpocock/skills: handoff](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/handoff/SKILL.md) · [mattpocock/skills README](https://raw.githubusercontent.com/mattpocock/skills/main/README.md) · [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)

Radar 8 · Dynamic Workflows

Claude schreibt ein JavaScript-Skript, das viele Subagenten orchestriert. Die Laufzeit führt es im Hintergrund aus, Ihre Sitzung bleibt bedienbar. Der Unterschied zu Subagenten: Den Plan hält das Skript, nicht Claude Zug um Zug. Zwischenergebnisse liegen in Variablen statt im Kontextfenster.

- Wann: repoweite Audits, Migrationen über hunderte Dateien, Recherche mit gegengeprüften Quellen, Pläne aus mehreren Blickwinkeln.

- Starten: ultracode im Prompt oder „use a workflow“. /effort ultracode lässt Claude bei jeder grösseren Aufgabe selbst entscheiden.

- Mitgeliefert: /deep-research <Frage> – Quellen gegenprüfen, abstimmen, Bericht mit Belegen.

- Beobachten: /workflows (Pause p, Stopp x, Speichern s nach .claude/workflows/ im Projekt oder ~/.claude/workflows/ nur für Sie).

- Grenzen: standardmässig bis 16 Agenten gleichzeitig (weniger bei wenigen CPUs), 1 000 agent()-Aufrufe pro Lauf, keine Rückfragen mitten im Lauf. Die Warnung „Large workflow“ erscheint bei insgesamt mehr als 25 Agenten oder mehr als 1,5 Mio. geschätzten Tokens (nicht bei aktivem ultracode); sie bremst den Lauf nicht.

Empfehlung: erst an einem kleinen Ausschnitt testen (ein Ordner statt Repo). Gute Läufe speichern – dann ist die Orchestrierung lesbar, versionierbar und wiederholbar. Abschalten: "disableWorkflows": true.

Quellen: [Dynamic workflows](https://code.claude.com/docs/en/workflows) · [Commands](https://code.claude.com/docs/en/commands)

Radar 9 · Parallel arbeiten in Claude Code

Die Muster aus Kapitel 09 haben jetzt konkrete Werkzeuge. Die Doku nennt fünf Wege, mehrere Aufgaben gleichzeitig zu bearbeiten:

Subagenten

Nebenaufgabe im eigenen Kontext, zurück kommt die Zusammenfassung.

Agent View

claude agents, claude --bg "Aufgabe". Hintergrundsitzungen laufen weiter, auch wenn Sie das Terminal schliessen. Vor dem ersten Edit zieht die Sitzung in einen eigenen Worktree unter .claude/worktrees/. Research Preview.

Agent Teams

Ein Lead mit Teammates, gemeinsamer Aufgabenliste und Direktnachrichten. Experimentell, aktivieren mit CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1. Keine Worktree-Isolation – Dateien aufteilen.

Workflows

Ein Skript hält den Plan (Radar 8).

Projects

Ein fortlaufendes Gespräch auf claude.ai/code oder in der Desktop-App. Claude startet je Aufgabe einen Thread, der in der Cloud läuft oder auf Wunsch per Remote Control auf Ihrem Rechner. Public Beta (Pro, Max, Ultra, Team, Enterprise).

Laut Doku: Teams mit 3–5 Teammates beginnen, am besten zuerst für Recherche und Review statt für paralleles Implementieren. Jede parallele Sitzung verbraucht eigene Tokens.

Quellen: [Run agents in parallel](https://code.claude.com/docs/en/agents) · [Agent view](https://code.claude.com/docs/en/agent-view) · [Agent teams](https://code.claude.com/docs/en/agent-teams) · [Projects](https://code.claude.com/docs/en/claude-projects)

Radar 10 · Skills: neue Wege und Werkzeuge

- Skills über MCP (Beta seit 24.11.2026): MCP-Server liefern eigene Skills mit. Seit demselben Tag sind die MCP-Funktionen Tasks (länger laufende Arbeit) und Elicitation (Rückfragen des Servers an den Nutzer) in Claude allgemein verfügbar. In Claude und in Claude Code ab v2.1.331. Bei Pro, Max und Ultra standardmässig an, bei Team und Enterprise erst nach Freigabe durch einen Owner. Felder wie allowed-tools, hooks oder paths ignoriert Claude Code hier, !-Befehle laufen nicht.

- Aufräumen mit /skill-doctor: zeigt Kontextkosten und Nutzung jedes Skills. Jeder gelistete Skill kostet in jeder Runde Kontext, auch ungenutzt.

- Skills im Hintergrund: Mit context: fork läuft ein Skill als Subagent, standardmässig im Hintergrund. background: false wartet auf das Ergebnis. Seit v2.1.337 lässt sich ein laufender Skill in Desktop-, Cloud- und Remote-Control-Sitzungen nachträglich in den Hintergrund schieben.

- Stapeln: /skill-a /skill-b Text lädt bis zu sechs Skills auf einmal (nur am Terminal-Prompt).

- API: Agent Skills und Skills API (/v1/skills) sind seit 19.08.2026 ohne Beta-Header nutzbar.

Empfehlung: Skills aus fremden MCP-Servern wie Plugins behandeln – vor der ersten Freigabe lesen. Im Auto-Modus entscheidet ein Klassifikator, ohne den Skill zu lesen. Im manuellen und im acceptEdits-Modus fragt Claude Code; „Allow this version“ gilt, bis der Server die Dateien des Skills ändert. Wer jedes Mal gefragt werden will, setzt eine ask-Regel wie Skill(mcp__docs__*).

Quellen: [MCP servers now deliver skills](https://claude.com/changelog/mcp-servers-now-deliver-skills) · [Extend Claude with skills](https://code.claude.com/docs/en/skills) · [Claude Code: MCP](https://code.claude.com/docs/en/mcp) · [Commands](https://code.claude.com/docs/en/commands) · [Claude Code changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · [Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) · [Skills over MCP, Tasks and more](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)

Radar 11 · Gedächtnis in Schichten, Dreaming

Ein Anthropic-Artikel vom 6.11.2026 ordnet Agenten-Gedächtnis zwischen Sitzungen in eine Hierarchie aus vier Bausteinen:

Injizierter Kontext – klein, lädt in jede Sitzung

Repräsentationen – strukturiert, z. B. ein verlinktes Wiki

Notizen – was Claude während der Arbeit festhält

Transkripte – durchsuchbares Protokoll aller Schritte

- Dreaming: Claude reflektiert im Hintergrund über die Protokolle, prüft Notizen gegen die ursprünglichen Transkripte, korrigiert Fehler und kann Notizen neu ordnen oder in die injizierte Schicht befördern. In Claude Managed Agents seit Mai 2026 als Research Preview.

- Laut Artikel: Aktuellen Modellen sagen, wofür das Gedächtnis da ist, nicht wie. Mit der festen Regel „nur Fehlschläge notieren“ verloren Opus 5 und Opus 4.7 einen Grossteil des Vorteils, den ihnen das Gedächtnis brachte.

- Laut Artikel muss die injizierte Schicht klein bleiben: Sie kostet Tokens, und eine falsche Notiz wandert in jede Sitzung.

Übertragen auf Claude Code (Empfehlung): CLAUDE.md und MEMORY.md sind die injizierte Schicht. Regelmässig mit /memory gegen den echten Stand prüfen (siehe Kapitel 12).

Quellen: [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) · [New in Claude Managed Agents](https://claude.com/blog/new-in-claude-managed-agents)

Radar 12 · Claude API & Plattform: was sich für eigene Pipelines geändert hat

FALLBACK BEI ABLEHNUNG

Bricht ein Modell mit stop_reason: "refusal" ab (Kategorien u. a. cyber, bio), kann ein konfiguriertes Ersatzmodell antworten. Serverseitig (Beta): fallbacks="default" oder eine Liste mit bis zu drei Modellen, Header server-side-fallback-2026-07-01. Clientseitig per SDK-Middleware. Nicht in der Batch-API, kein serverseitiger Fallback für Haiku 5.5.

COMPACTION ON DEMAND

Seit 14.09.2026 lässt sich die serverseitige Zusammenfassung gezielt auslösen (compaction-Parameter, Beta-Header compact-2026-09-04). Ergänzt Radar 1.

AUS DER BETA

Am 19.08.2026: Files API, Agent Skills und Skills API, Computer-Use-Tool. Neu dazu kam ein Browser-Use-Tool (browser_toolset_20260801).

MODELLE & SDKS

Opus 5.5 (22.09.), Sonnet 5.5 (28.09.), Haiku 5.5 mit 1 Mio. Tokens Kontext (07.10.), Fable/Mythos 5.2 (09.11.). Am 21.10.2026 kamen API-Version 2026-10-21 und neue Major-Versionen der SDKs (z. B. Python 2.0.0, TypeScript 1.0.0).

Empfehlung für Forensik- und Security-Arbeit: Laut Doku kann die Kategorie cyber auch harmlose Security-Arbeit treffen („Benign cybersecurity work can also trigger this category.“, Quelle: Refusals and fallback). Statt Ablehnungen von Hand abzufangen, einen Fallback auf ein Modell konfigurieren, das die Aufgabe bearbeitet – und im Protokoll festhalten, welches Modell jede Antwort erzeugt hat (Feld model). Vor dem Wechsel auf die neuen SDK-Majors eigene Skripte testen. In Claude Code schalten Sie den Berater-Ansatz (Kapitel 04) mit /advisor fable|opus|sonnet ein, mit /advisor off wieder aus.

Quellen: [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) · [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) · [Claude Code commands](https://code.claude.com/docs/en/commands)

17 — Die meistgenutzten Skills – seziert

## Was die Bestseller anders machen

Untersucht wurden besonders häufig installierte Skills aus der offenen Registry skills.sh und ein vielgenutztes Skill-Plugin für Claude Code. Die Zahlen stammen aus verschiedenen Verzeichnissen und Zeitpunkten (jeweils angegeben). Sie zeigen Grössenordnungen, keine Rangfolge. In der Rangliste von Skillselion (Stand 11. Dez. 2026, abgerufen am 12. Dez. 2026) lag find-skills auf Platz 1, grill-me auf Platz 6 und frontend-design auf Platz 13. Skillselion ist eine Rangliste eines Drittanbieters, also eine Sekundärquelle. Alle Zahlen sind Momentaufnahmen mit Datum und ändern sich laufend.

SKILL

VON

ZWECK

INSTALLATIONEN

•

find-skills

Vercel Labs

Findet, prüft und installiert andere Skills

4 785 234 (skills.sh, 12. Dez. 2026)

•

grill-me

Matt Pocock

Befragt den Nutzer zu Plan oder Design, bis alles geklärt ist

1 705 808 (skills.sh, 12. Dez. 2026)

•

frontend-design

Anthropic

Eigenständiges UI-Design statt KI-Einheitslook

1 244 853 (skills.sh, 12. Dez. 2026)

•

vercel-react-best-practices

Vercel

Priorisiertes Regelwerk für React und Next.js

983 724 (skills.sh, 12. Dez. 2026)

•

skill-creator

Anthropic

Skills entwerfen, testen und verbessern

460 125 (skills.sh, 12. Dez. 2026)

•

Superpowers

Jesse Vincent (obra)

Plugin mit Methodik-Skills: TDD, Debugging, Brainstorming, Pläne

1 009 371 Plugin-Installationen (claude.com, Dez. 2026)

•

stop-slop

Hardik Pandya

Entfernt typische KI-Floskeln aus Texten

22 344 (skills.sh, 12. Dez. 2026)

Auffällig: In der Rangliste von Skillselion vom 11. Dez. 2026 stammten die zehn meistinstallierten Skills von nur drei Absendern – HeyGen (4), Matt Pocock (4) und Vercel Labs (2). Mögliche Erklärung (Einschätzung des Handbuchs): bekannte Absender und Sammel-Repositories. stop-slop gehört nicht zu den meistinstallierten Skills; es ist wegen seiner Technik aufgenommen. Beliebtheit ersetzt trotzdem keine Prüfung: SKILL.md und Skripte vor der Installation lesen.

### Seziert: welche Technik steckt dahinter?

### find-skills

Meta-Skill

Statt zu improvisieren, leitet der Skill jede „Wie mache ich X?“-Frage durch ein festes Verfahren: Bedarf klären → Rangliste prüfen → per CLI suchen → Qualität prüfen → Optionen zeigen → erst nach Zustimmung installieren.

- Explizite Schwellen: Installationszahl, offizielle Absender, GitHub-Sterne.

- Mensch entscheidet vor jeder Installation.

Übertragbar: Dem Agenten ein Entscheidungsverfahren mit messbaren Kriterien geben statt eines vagen „wähle das Beste“.

### grill-me

Haltung

Der Skill kehrt die Richtung um – nicht der Nutzer befragt die KI, sondern die KI den Nutzer, bis beide dasselbe Verständnis haben. Er arbeitet den Entscheidungsbaum Ast für Ast ab.

- Fragen in Runden: alle Fragen, deren Voraussetzungen geklärt sind, nummeriert und mit empfohlener Antwort (frühere Fassung: eine Frage auf einmal).

- Erst selbst nachsehen: Fakten aus der Umgebung klärt der Agent selbst, in der aktuellen Fassung über einen Subagenten; Entscheidungen bleiben beim Nutzer.

- Auslöser: grill-me wird nur von Hand aufgerufen und ruft den Skill „grilling“ auf.

Hinweis (Stand 6. Dez. 2026): grill-me besteht nur noch aus dem Aufruf von „grilling“ desselben Autors. Laut CHANGELOG des Repositories wurde „grilling“ von einer Frage pro Schritt auf Fragerunden umgestellt.

Übertragbar: Nach Einschätzung des Handbuchs darf ein Skill Verhalten ändern statt Wissen zu liefern – eine klare Haltung zählt mehr als Umfang.

### frontend-design

Anti-Defaults

Benennt konkret die Klischees, die generierte Oberflächen verraten, und verlangt bewusste, mutige Entscheidungen. Die in Claude mitgelieferte Fassung arbeitet in zwei Durchgängen: Plan erstellen → gegen den Auftrag und die Klischee-Liste prüfen → erst dann bauen.

- Negativkatalog typischer Standard-Looks.

- Selbstkritik vor und nach dem Bauen.

Übertragbar: Festhalten, welche Standardlösung Sie nicht wollen – nach Einschätzung des Handbuchs ergänzt das die positive Vorgabe wirksam, ersetzt sie aber nicht.

### vercel-react-best-practices

Regelkatalog

70 Regeln in acht Kategorien (laut SKILL.md, Stand Dezember 2026), nach Wirkung von CRITICAL bis LOW sortiert, mit Präfixen wie async- oder bundle-. Jede Regel liegt in einer eigenen Datei mit falschem und richtigem Codebeispiel.

- SKILL.md als Index, Details nur bei Bedarf.

- Priorität explizit: Wichtiges zuerst.

Übertragbar: Fachwissen als priorisierte Einzelregeln mit Vorher/Nachher-Beispiel – gut geeignet für Konventionen in Ihrem Team.

### skill-creator

Skills als Software

Führt durch Interview, Entwurf, Testanfragen und Bewertung. Misst, ob der Skill die Ergebnisse wirklich verbessert, und optimiert die Description gezielt darauf, dass er im richtigen Moment auslöst.

- Evals statt Bauchgefühl.

- Trigger-Optimierung als eigener Schritt.

Übertragbar: Skills wie Code behandeln – mit Testfällen, Messung und Versionen.

### Superpowers

Harte Gates

Eine ganze Arbeitsmethodik als verkettete Skills: Brainstorming → Plan schreiben → Plan ausführen, dazu TDD und systematisches Debugging. Die Skills setzen Regeln durch, die nicht verhandelbar sind.

- Gates: Test erst scheitern sehen; erst Ursache, dann Fix; nach drei Fehlversuchen die Architektur prüfen; menschliche Freigabe vor der Umsetzung.

- Anti-Ausrede-Regel, Zitat aus dem TDD-Skill: „Violating the letter of the rules is violating the spirit of the rules.“ (sinngemäss: Wer den Buchstaben der Regel verletzt, verletzt ihren Geist.)

- Skill-Pflicht: Ein Einstiegs-Skill verlangt, vor jeder Antwort passende Skills zu prüfen.

Übertragbar: Wo Disziplin zählt, Gates als unverhandelbare Reihenfolge formulieren – mit Begründung.

### stop-slop

Verbotsliste

Eine Verbotsliste typischer KI-Phrasen – laut README u. a. Floskel-Einstiege, Verstärker, Business-Jargon, vage Aussagen und Meta-Kommentare –, ausgelagert in references/phrases.md.

- Konkret statt abstrakt: echte Phrasen, keine Stilbeschreibung.

- Referenzdatei hält die SKILL.md schlank.

Übertragbar: Für Stilfragen funktionieren konkrete Beispiele besser als Adjektive wie „natürlich“ oder „prägnant“.

### Was keiner der Bestseller tut

Einschätzung des Handbuchs: Alle haben einen eng umrissenen Zweck und eine Description mit konkreten Auslösern. Allgemeinwissen, das Claude ohnehin hat, wiederholen sie kaum. Umfangreiches Detailwissen lagern die grösseren in eigene Dateien aus, statt es in SKILL.md zu packen.

Quellen der Analyse: [vercel-labs/skills](https://github.com/vercel-labs/skills) · [mattpocock/skills](https://github.com/mattpocock/skills) · [anthropics/skills](https://github.com/anthropics/skills) · [vercel-react-best-practices (skills.sh)](https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices) · [obra/superpowers](https://github.com/obra/superpowers) · [claude.com/plugins/superpowers](https://claude.com/plugins/superpowers) · [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) · [Skillselion-Rangliste](https://skillselion.com/leaderboard)

Abb. 17.1 · Acht Muster, die in den Bestsellern immer wiederkehren

M1 · FOKUS

Eine Aufgabe, ein unverwechselbarer Name.

M2 · AUSLÖSER

„Verwenden, wenn …“ mit Phrasen, die Nutzer wirklich sagen.

M3 · HALTUNG

Verhalten ändern statt Lexikon liefern.

M4 · GATES

Feste Reihenfolge, Stoppbedingungen, Freigaben.

M5 · NEGATIVKATALOG

Konkret benennen, was vermieden werden soll.

M6 · INDEX + DETAILS

Schlanke SKILL.md, Wissen in Regel- und Referenzdateien.

M7 · KOMPOSITION

Skills verketten sich oder finden andere Skills.

M8 · GETESTET

Trigger-Tests, Evals, Drucktests mit Subagenten.

VORLAGE · Bestseller-Bauplan für eigene Skillsalle acht Muster

```
---
name: [taetigkeit-in-zwei-worten]
description: [Was der Skill tut, ein Satz]. Verwenden, wenn
  [echte Nutzerphrasen, Dateitypen, Situationen]. Nicht für
  [Abgrenzung].
---

# [Name]

## Haltung
[2–3 Sätze: wie sich Claude hier verhält und warum.]

## Ablauf (Reihenfolge ist Pflicht)
1. [Schritt] – Gate: [Bedingung, ohne die es nicht weitergeht]
2. [Schritt] – bei Unklarheit: eine Frage, dann warten
3. [Prüfschritt, z. B. scripts/validate.py ausführen]
Stopp nach 3 Fehlversuchen: Ursache berichten, nicht weiter raten.

## Vermeiden
Siehe references/anti-patterns.md (konkrete Beispiele).

## Regeln nach Priorität
CRITICAL: references/rules/critical-*.md
HIGH:     references/rules/high-*.md

## Verwandte Skills
Danach üblicherweise: [anderer-skill]

## Tests
evals/: 5 Anfragen, die auslösen sollen, 5, die es nicht sollen.
```

18 — Der ClaudeBuch Skill-Builder

## Ein eigener Skill, im Interview erstellt: der Skill-Builder

Alles aus diesem Handbuch in einem installierbaren Skill: claudbuch-skill-builder führt Sie durch ein kurzes Interview und erstellt genau den Skill, den Sie benötigen – mit Auslösern, Ablauf, Gates, Skripten, Testfällen und Installationsanleitung. Oder er weist darauf hin, dass ein Skill nicht das richtige Werkzeug ist.

Abb. 18.1 · Die Phasen des Skill-Builders

0 · PASST EIN SKILL?

Oder besser Prompt, Präferenzen, CLAUDE.md, MCP-Server, Subagent, Hook, Skript?

1 · ERKUNDEN

Erst Dateien, Code, Verlauf und vorhandene Skills lesen, dann fragen.

2 · INTERVIEW

Max. 3 Fragen pro Runde, je 2–4 Antwortoptionen, meist 3–5 Runden.

3 · SKILL-BRIEF · GATE

Steckbrief zur Bestätigung. Ohne Ihre Zustimmung wird nichts erstellt.

4 · GENERIEREN

SKILL.md, references/, scripts/, evals/ nach dem Bestseller-Bauplan.

5 · PRÜFEN · GATE

Validierungsskript und Qualitäts-Checkliste müssen bestehen.

6 · AUSLIEFERN

Dateien, ZIP, Installationsanleitung für Ihre Umgebung.

Fragenblöcke A Problem & ZielB AuslöserC Ablauf & FreiheitsgradD Wissen & MaterialE Werkzeuge, Code, ModellF Qualität & StilG Sicherheit & GrenzenH Umgebung

Jeder Schritt im erzeugten Ablauf bekommt ein Etikett: FIXED (läuft exakt so, z. B. bei Beweiswert), FREE (nur Prinzipien, Claude wählt den Weg) oder APPROVAL (anhalten und auf Ihre Freigabe warten). Das setzt die Regel aus Kapitel 04 um: Weg vorgeben, wo es fragil ist; sonst Prinzipien.

Vier Sprachen

DE · DeutschDE-CH · Schweizer HochdeutschEN · EnglishFR · Français

Der Skill erkennt Ihre Sprache und führt Interview und erzeugten Skill darin. Für Schweizer Hochdeutsch schreibt er durchgehend „ss“ statt „ss“. Ist die Sprache unklar, fragt er einmal nach. Die Fragen liegen in references/questions.md auf Deutsch, Englisch und Französisch vor.

Herunterladen

[claudbuch-skill-builder.zip herunterladen](https://claudebuch.pages.dev/downloads/claudbuch-skill-builder.zip) [Quellordner auf GitHub ansehen →](https://github.com/Agent4Forensic/ClaudeBuch/tree/main/skills/claudbuch-skill-builder)

ZIP mit dem Ordner claudbuch-skill-builder/ als oberster Ebene – so, wie claude.ai es zum Hochladen erwartet. Lesen Sie SKILL.md und die beiden Python-Skripte vor der Installation; beide nutzen nur die Standardbibliothek und ändern den geprüften Ordner nicht.

### Installieren

Zwischen claude.ai und der API synchronisieren eigene Skills laut Anthropic nicht. Claude Code (ab v2.1.273, angemeldet mit demselben Claude-Konto) lädt die in claude.ai eingeschalteten Skills aber automatisch nach ~/.claude/skills/synced/ herunter – nur in diese Richtung, nicht bei API-Key-Anmeldung oder Cloud-Anbietern wie Amazon Bedrock. Wo diese Synchronisation nicht greift – etwa an der API –, installieren Sie den Skill dort, wo Sie ihn nutzen.

A · claude.ai / Desktop-AppZIP hochladen

- Voraussetzung: Codeausführung aktiv. Bei Einzelplänen unter Settings > Capabilities („Create and edit files“); bei Team standardmässig an, bei Enterprise muss ein Owner in den Organisationseinstellungen sowohl Codeausführung und Dateierstellung als auch Skills freischalten.

- Schritt 1: ZIP oben herunterladen (nicht entpacken).

- Schritt 2: Customize > Skills öffnen, auf + klicken, Create skill und dann Upload a skill wählen, ZIP auswählen.

- Schritt 3: Skill in der Liste einschalten und mit einem Startsatz von unten testen.

Pläne: Das Help Center nennt Free, Pro, Max, Ultra, Team und Enterprise; die Plattform-Doku nennt für eigene Skills Pro, Max, Ultra, Team und Enterprise. Bei Team und Enterprise können Owner eigene Skills abschalten. Für Uploads nennt das Help Center description max. 200 Zeichen, die neuere Anleitung auf claude.com/docs 1.024 Zeichen (wie die Agent-Skills-Spezifikation). Der Skill-Builder hält vorsichtshalber 200 ein.

B · Claude Code, persönlichalle Ihre Projekte

```
# Linux / macOS – im Ordner mit dem ZIP
mkdir -p ~/.claude/skills
unzip claudbuch-skill-builder.zip -d ~/.claude/skills/
# Ergebnis: ~/.claude/skills/claudbuch-skill-builder/SKILL.md

# Windows (PowerShell)
Expand-Archive claudbuch-skill-builder.zip `
  -DestinationPath "$HOME\.claude\skills"
```

Claude Code erkennt neue Skills in der laufenden Sitzung; erscheint er nicht, hilft /reload-skills. Starten mit /claudbuch-skill-builder oder einfach mit einem Satz wie „Ich will einen Skill bauen“. Persönliche Skills gelten nicht in Cowork- und Cloud-Sitzungen.

C · Claude Code, im Projektfürs ganze Team

```
# im Wurzelordner Ihres Repositorys
mkdir -p .claude/skills
unzip claudbuch-skill-builder.zip -d .claude/skills/
git add .claude/skills/claudbuch-skill-builder
git commit -m "Skill claudbuch-skill-builder hinzugefuegt"
```

Der Skill liegt dann unter .claude/skills/claudbuch-skill-builder/ und gilt für alle Sitzungen in diesem Repository – wer es klont, erhält ihn ebenfalls.

D · Skills-CLI direkt von GitHubnpx skills

```
# ins aktuelle Projekt (.claude/skills/)
npx skills add Agent4Forensic/ClaudeBuch \
  --skill claudbuch-skill-builder -a claude-code

# global (~/.claude/skills/): zusätzlich -g
# alternativ direkt den Unterordner angeben:
npx skills add https://github.com/Agent4Forensic/ClaudeBuch/tree/main/skills/claudbuch-skill-builder
```

Die CLI von Vercel Labs braucht Node.js, sucht Skills unter anderem in skills/<name>/SKILL.md und kennt Claude Code als Ziel. Sie ist Software eines Drittanbieters, nicht von Anthropic – wie jede Installationsquelle vorher prüfen.

Quellen: [Use skills in Claude (Help Center)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [How to create custom skills (Help Center)](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Create custom skills](https://claude.com/docs/skills/how-to) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills) · [skills CLI: Commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) · [skills CLI: Supported agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · [skills CLI: Creating skills](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md)

### Anwendung

Ein Satz zum Problem genügt. Am besten direkt nach einer Sitzung, in der Sie die Aufgabe mit Claude gelöst haben – dann destilliert der Skill-Builder den Skill aus dem echten Durchlauf (Tipp 04 aus Kapitel 06). Dateien, Vorlagen und Beispielergebnisse gleich mitgeben: Was er selbst nachlesen kann, fragt er nicht.

STARTSÄTZE · in vier Sprachen

```
DE     Ich will einen Skill bauen, der meine SQLite-Auswertungen
       aus App-Extraktionen immer im gleichen Berichtsformat
       dokumentiert. Vorlage und Beispielbericht hängen an.

DE-CH  Ich möchte einen Skill erstellen, der unsere Pendenzenliste
       jeden Montag zusammenfasst. Bitte in Schweizer Hochdeutsch,
       also mit ss statt scharfem s.

EN     Help me build a skill for our code review checklist.
       Here is the checklist and two reviews I liked.

FR     Aide-moi à créer un skill qui rédige nos rapports
       d'intervention selon notre modèle (ci-joint).

Claude Code, direkt:   /claudbuch-skill-builder
```

### Was der Skill-Builder liefert

Ergebnis des Interviews

- Ergebnisoffene Vorprüfung: Empfehlung für Prompt, Präferenzen, CLAUDE.md, MCP-Server, Subagent, Hook oder Skript, wenn das besser passt.

- Skill-Brief zum Bestätigen: Zweck, Nicht-Ziele, Auslöser, Schritte mit FIXED / FREE / APPROVAL, Abnahmekriterien, Grenzen, Annahmen.

- Fertiger Skill-Ordner: SKILL.md mit regelkonformem Frontmatter, references/, scripts/ für deterministische Schritte.

- evals/evals.json: 5 Anfragen, die auslösen sollen, 5 Beinahe-Treffer, die es nicht sollen, und mindestens 3 Testaufgaben mit Abnahmeprüfung.

- Prüfbericht aus Validierungsskript und Qualitäts-Checkliste (M1–M8, Sicherheit, Unslop).

- Installationsanleitung für Ihre Umgebung, bei claude.ai samt ZIP.

Im Skill-Ordner enthalten

```
claudbuch-skill-builder/
├── LICENSE.txt              ← Lizenz (CC BY-NC-ND 4.0)
├── SKILL.md                 ← Haltung, Ablauf, Gates
├── references/
│   ├── questions.md         ← Fragenbank A–H, DE/EN/FR
│   ├── quality-checklist.md ← Prüfliste vor Ausgabe
│   ├── skill-template.md    ← Bestseller-Bauplan
│   └── install.md           ← Installation je Umgebung
├── scripts/
│   ├── validate_skill.py    ← prüft Frontmatter & Regeln
│   └── package_skill.py     ← baut das Upload-ZIP
└── evals/
    └── evals.json           ← eigene Trigger-Tests
```

Empfehlung: Den erzeugten Skill in einer frischen Sitzung testen, die das Interview nicht kennt (Tipp 08 aus Kapitel 06), und ihn wie Code versionieren.

Regeln für name und description im Validierungsskript: [Agent Skills Specification](https://agentskills.io/specification) · [Agent Skills overview (reservierte Wörter, keine XML-Tags)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [How to create custom skills (Help Center: 200 Zeichen für Uploads)](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Create custom skills (claude.com/docs: 1.024 Zeichen)](https://claude.com/docs/skills/how-to). Interview-Ablauf, Fragenbank und Checkliste sind Empfehlungen dieses Handbuchs.

### Zweiter Skill: der ClaudeBuch-Arbeitsleitfaden

Der Skill-Builder baut neue Skills. Für die tägliche Arbeit gibt es einen zweiten, schlanken Skill: claudbuch-work-guide bündelt die Regeln dieses Handbuchs als knappe Anweisungen für Claude, jeweils mit Verweis auf das Kapitel. Er prüft und verbessert Prompts, schlägt den richtigen Ort für Kontext vor, hilft bei Modell-, Werkzeug- und API-Fragen, bei Workflows, Reviews und einem sicheren Aufbau. Er enthält keine Skripte, nur Markdown.

[claudbuch-work-guide.zip herunterladen](https://claudebuch.pages.dev/downloads/claudbuch-work-guide.zip)
- claude.ai: ZIP hochladen wie oben beim Skill-Builder beschrieben.

- Claude Code: Ordner nach ~/.claude/skills/claudbuch-work-guide/ (persönlich) oder .claude/skills/claudbuch-work-guide/ (Projekt) kopieren.

- Starten: „Prüf meinen Prompt nach dem ClaudeBuch“ oder „Wie richte ich diesen Workflow am besten ein?“

Alle Regeln im Skill sind Empfehlungen des Handbuchs, keine Angaben von Anthropic. Belege stehen in den jeweiligen Kapiteln.

```
claudbuch-work-guide/
├── LICENSE.txt                  ← Lizenz (CC BY-NC-ND 4.0)
├── SKILL.md                     ← Ablauf, 16 Kernregeln
├── references/
│   ├── prompting.md             ← Kapitel 01, 03, 04, 13, 14
│   ├── context-and-skills.md    ← Kapitel 05, 06, 17
│   ├── models-tools-api.md      ← Kapitel 02, 07, 08, 11
│   ├── orchestration-quality.md ← Kapitel 09, 10, 15
│   └── security.md              ← Kapitel 12
└── evals/
    └── evals.json               ← Trigger- und Testaufgaben
```

19 — Quellen & Weiterlesen

## Primärquellen zum Vertiefen

Produkte ändern sich schnell. Prüfen Sie Detailangaben vor dem Einsatz in der aktuellen Dokumentation.

### Prompting & Kontext

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

- [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

- [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)

### Skills & Werkzeuge

- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

- [Agent Skills Specification](https://agentskills.io/specification)

- [Advanced tool use](https://www.anthropic.com/research/advanced-tool-use)

- [Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)

### Agenten & Claude Code

- [Harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

- [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps)

- [Subagents](https://code.claude.com/docs/en/sub-agents) · [Hooks](https://code.claude.com/docs/en/hooks)

- [Sandboxing](https://code.claude.com/docs/en/sandboxing)

### Muster, Modelle & Tools

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (Orchestrierungsmuster)

- [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

- [Claude Fable 5.2 & Mythos 5.2](https://www.anthropic.com/news/claude-fable-and-mythos-5-2)

- [Doku MCP in Claude Code](https://code.claude.com/docs/en/mcp)

- [Doku Permissions](https://code.claude.com/docs/en/permissions)

- [Claude Code plugins](https://claude.com/blog/claude-code-plugins)

### Skill-Ökosystem

- [skills.sh – Registry & Rangliste](https://skills.sh)

- [anthropics/skills](https://github.com/anthropics/skills)

- [obra/superpowers](https://github.com/obra/superpowers)

- [mattpocock/skills](https://github.com/mattpocock/skills)

- [vercel-react-best-practices (skills.sh)](https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices)

[← Teil 5 · Betrieb & Praxis](https://claudebuch.pages.dev/de-ch/teil5)[Weiter: Teil 7 · Technikkatalog](https://claudebuch.pages.dev/de-ch/teil7)

MADE IN SWITZERLAND ClaudeBuch · Blatt 6 von 7 [↑ Zum Anfang dieses Teils](https://claudebuch.pages.dev/de-ch/teil6#s16)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
