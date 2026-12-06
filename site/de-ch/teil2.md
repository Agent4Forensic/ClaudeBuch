<!-- Quelle: https://claudebuch.pages.dev/de-ch/teil2 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

TEIL 2

# Planen & Wissen

Bevor Claude loslegt: ein klares Ziel, der richtige Kontext und Skills, die wiederkehrendes Wissen bündeln.

[04 Ziele](https://claudebuch.pages.dev/de-ch/teil2#s4)[05 Kontext](https://claudebuch.pages.dev/de-ch/teil2#s5)[06 Skills](https://claudebuch.pages.dev/de-ch/teil2#s6)

04 — Ziele & Lösungswege

## Das Was und das Wie getrennt vorgeben

Die meisten schwachen Ergebnisse entstehen nicht durch schlechte Formulierung, sondern durch ein unscharfes Ziel. Beschreibe zuerst, woran man ein fertiges Ergebnis erkennt – und entscheide dann bewusst, wie viel vom Lösungsweg du vorgibst.

Abb. 4.1 · Ziel × Weg – vier Arbeitsmodi

WEG VORGEGEBEN

WEG FREI

ZIEL KLAR

### Ausführen

Checkliste, Skript, Skill. Claude folgt exakt.

### Delegieren

Agent wählt den Weg, Abnahmekriterien sichern das Ergebnis.

ZIEL UNKLAR

### Methodisch erkunden

Feste Erkundungsschritte, z. B. Interview, Datensichtung.

### Erst klären

Rückfragen, Prototyp, Optionen – noch nicht bauen.

Ein gutes Ziel ist …

S

Sichtbar: ein konkretes Artefakt – Datei, Bericht, Funktion, Tabelle.

P

Prüfbar: Kriterien, die man mit Ja/Nein oder einem Test beantworten kann.

A

Abgegrenzt: Nicht-Ziele benennen – was ausdrücklich nicht dazugehört.

B

Begründet: wofür das Ergebnis gebraucht wird – das steuert alle Detailentscheidungen.

S

Stoppbar: wann aufhören, wann nachfragen, was nie ohne Freigabe passiert.

VORLAGE · Ziel & Abnahmedas Was

```
<ziel>
Ergebnis: [konkretes Artefakt, Ablageort, Format]
Zweck: [wer nutzt es wofür]
</ziel>

<abnahmekriterien>
- [ ] [prüfbares Kriterium, z. B. „alle Tests grün“]
- [ ] [„jede Aussage mit Quelle Datei:Zeile“]
- [ ] [„max. 2 Seiten, Zielgruppe Laien“]
</abnahmekriterien>

<nicht_ziele>
- [was ausdrücklich nicht gemacht wird]
</nicht_ziele>

<stopp>
Frag nach, wenn [Bedingung]. Ohne Freigabe nie:
[löschen / pushen / versenden / Original ändern].
</stopp>
```

VORLAGE · Lösungswegdas Wie

```
<vorgehen modus="vorgegeben">
1. [Schritt mit Werkzeug, z. B. „Hash berechnen“]
2. [Methode, z. B. „DuckDB statt pandas“]
3. [Prüfschritt, z. B. „Validierungsskript“]
Abweichungen nur nach Rückfrage.
</vorgehen>

<!-- oder -->

<vorgehen modus="frei">
Wähle den Weg selbst. Prinzipien:
- einfachste Lösung, die alle Kriterien erfüllt
- Code für Datenverarbeitung, nicht Handarbeit
- bestehende Bibliotheken im Repo bevorzugen
Begründe deinen Ansatz in 3 Sätzen, bevor du startest.
</vorgehen>
```

Faustregel fragil · reguliert · gerichtsfest → Weg vorgeben· kreativ · explorativ → Prinzipien vorgeben· Kriterien immer vorgeben

### Rollen- und Führungsmodelle: Wie du delegierst

Zwei Fragen bestimmen, wie gut Delegation an Claude funktioniert: Welche Rolle gibst du Claude – und welche Rolle nimmst du selbst ein? Je mehr Verantwortung Claude übernimmt, desto weniger Schrittvorgaben brauchst du, aber desto wichtiger werden Ziel, Abnahmekriterien und Kontrollpunkte.

Abb. 4.2 · Die Delegationstreppe – vom Werkzeug bis zum CEO-Modus (Modell dieses Handbuchs)

STUFE 1

### Werkzeug

Du gibst exakte Anweisung, Claude führt aus.

STUFE 2

### Junior

Enge Aufgabe, vorgegebene Schritte, häufige Kontrolle.

STUFE 3

### Senior / Fachexperte

Ziel und Kriterien, Weg frei, Widerspruch erwünscht.

STUFE 4

### Teamleiter

Claude zerlegt, verteilt an Subagenten, prüft und führt zusammen.

STUFE 5

### CEO-Modus

Du setzt Vision, Budget, Leitplanken und Abnahme. Claude plant und steuert ein Agententeam über längere Zeit.

← mehr Schrittvorgaben von dirmehr Autonomie, mehr Abnahmekriterien, mehr Isolation →

### Claude eine Rolle geben – was es bringt und was nicht

- Anthropic: Eine Rolle im System-Prompt richtet Verhalten und Ton auf deinen Anwendungsfall aus; schon ein einziger Satz macht einen Unterschied.

- Forschung: Eine Studie mit 162 Rollen und 2 410 Faktenfragen (EMNLP 2024) fand, dass Personas im System-Prompt die Genauigkeit bei objektiven Fragen im Mittel nicht verbessern; der Effekt einzelner Rollen war weitgehend zufällig.

- Daraus folgt: Rollen für Perspektive, Fachsprache, Massstäbe und Ton nutzen – Genauigkeit kommt aus Kontext, Material, Beispielen und Prüfung, nicht aus dem Titel „Experte“.

Quellen: [Prompting best practices (Give Claude a role)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Zheng et al., Findings of EMNLP 2024](https://aclanthology.org/2024.findings-emnlp.888/)

VORLAGE · Rollen-BriefingStufe wählen, Rest bleibt gleich

```
<rolle>
Du arbeitest als [Senior-Forensiker / Junior-Analyst /
Teamleiter eines Agententeams] für [Publikum].
</rolle>

<mandat>
Stufe 2 · Junior:  Folge exakt diesen Schritten: [...]
Nach jedem Schritt kurz berichten.
Stufe 3 · Senior:  Ziel und Kriterien unten. Wähle den Weg,
widersprich, wenn mein Ansatz schwach ist.
Stufe 4 · Leitung: Zerlege, verteile an Subagenten, prüfe
jedes Teilergebnis gegen die Kriterien.
</mandat>

<grenzen>
Budget: [Zeit / Tokens]. Ohne Freigabe nie: [...].
Bei Unsicherheit: eine Frage stellen, dann warten.
</grenzen>
```

### Grosses und kleines Modell kombinieren

Häufig als „Big Fish, Small Fish“ bezeichnet. Eine Google-Methode unter diesem Namen liess sich in keiner Primärquelle finden. Belegt sind drei Muster mit unterschiedlicher Führungsrolle:

Abb. 4.3 · Wer führt? Drei Muster für gross und klein

ORCHESTRATOR · GROSS FÜHRT

grosses Modell↓ ↓ ↓

kleinkleinklein

Das grosse Modell zerlegt und verteilt, weitere (oft kleinere) Modelle arbeiten zu. Am besten: breite Aufgaben mit vorab unklaren Teilschritten.

ADVISOR · KLEIN FÜHRT

kleines Modell⇅ bei schweren Entscheidungengrosses Modell berät

Das kleine Modell erledigt die Aufgabe selbst und holt nur bei schwierigen Entscheidungen Rat. Laut Anthropic nahe an der Intelligenz des grossen Modells bei Kosten nahe dem kleinen (Stand April 2026). Am besten: lange Agentenläufe mit wenigen harten Stellen.

KASKADE · KLEIN ZUERST

kleines Modell↓ nur schwere Fällegrosses Modell

Das kleine Modell beantwortet leichte Fälle, eine Regel leitet schwere an das grosse weiter – erforscht u. a. von Google Research. Am besten: hohe Stückzahl, meist einfache Fälle.

Quellen: [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [The advisor strategy](https://claude.com/resources/articles/the-advisor-strategy) · [Google Research: Speculative cascades](https://research.google/blog/speculative-cascades-a-hybrid-approach-for-smarter-faster-llm-inference/)

WELCHER ANSATZ WANN – FAUSTREGELN DIESES HANDBUCHS

ANSATZ

PASST, WENN …

VORSICHT, WENN …

Werkzeug / Junior

der Weg feststeht, Vorschriften gelten oder Beweiswert zählt

du den besten Weg selbst nicht kennst

Senior / Fachexperte

das Ziel klar, der Weg offen ist und du Gegenargumente willst

keine prüfbaren Kriterien existieren

Sparring / Interview

das Ziel selbst noch unklar ist

schnell ein Ergebnis gebraucht wird

Teamleiter

die Aufgabe breit und parallelisierbar ist

Teile eng verzahnt sind – Tokenkosten steigen stark

CEO-Modus

ein grosses Vorhaben über Stunden läuft, mit Eval, Sandbox und klarer Abnahme

Abnahmekriterien oder Isolation fehlen

Gross + klein

Kosten zählen und die Schwierigkeit stark schwankt

jede Entscheidung schwer ist – dann gleich das grosse Modell

Rollenbasierte „Firmen“ aus Agenten mit CEO, CTO, Programmierer und Tester wurden in der Forschung untersucht (ChatDev, MetaGPT). MetaGPT verbesserte die Kohärenz vor allem durch festgelegte Arbeitsabläufe (SOPs) zwischen den Rollen – die Titel allein sind nicht der Hebel, sondern klare Übergaben und Prüfungen.

Quellen: [ChatDev (Qian et al.)](https://arxiv.org/abs/2307.07924) · [MetaGPT (Hong et al., ICLR 2024)](https://arxiv.org/abs/2308.00352) · [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps)

05 — Kontext & Gedächtnis

## Wissen an der richtigen Stelle ablegen

Context Engineering ist die Fortsetzung des Promptings: Welche Information liegt wo, wann wird sie geladen – und was bleibt draussen?

ORT

INHALT

GELADEN

BEISPIEL

Präferenzen / Memory

Wer du bist, wie du Antworten willst

jede Sitzung

„Antworte auf Deutsch, technisch, mit Codebeispielen“

Projekt

Dateien + Anweisungen zu einem Thema

in Chats des Projekts

Studienunterlagen, Styleguide

CLAUDE.md

Befehle, Architektur, Konventionen eines Repos

bei Start in Claude Code

„Tests mit cargo test, kein unwrap()“

Skill → Kapitel 06

Wiederverwendbarer Arbeitsablauf

nur bei passender Aufgabe

Berichtsvorlage, Analyse-Workflow

MCP / Connector → Kapitel 07

Zugriff auf externe Systeme

bei Werkzeugaufruf

Notion, Drive, Datenbank, Ticketsystem

Prompt

Alles Einmalige zur aktuellen Aufgabe

jetzt

Ziel, Daten, Format dieser Anfrage

### CLAUDE.md schlank halten

Nur, was in fast jeder Sitzung gebraucht wird. Details in eigene Dateien auslagern und verlinken.

### Sitzungen sauber schneiden

Neue Aufgabe → neuer Chat bzw. /clear. Lange Läufe mit /compact verdichten.

### Zustand in Dateien

Bei langen Projekten Fortschritt in einer Notizdatei festhalten lassen – die nächste Sitzung liest dort weiter.

Quellen: [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

### Projektstart: Was du Claude zu Beginn sagst, was du anlegst und wie du strukturierst

Die erste Stunde eines Projekts entscheidet, wie oft du später dasselbe erklären musst. Ziel des Starts: Claude kennt Ziel und Abnahmekriterien, hat einen festen Ort für dauerhaftes Wissen (Projektanweisungen bzw. CLAUDE.md), klare Grenzen durch Rechte und einen Check, an dem es seine Arbeit messen kann. Das gilt für Projekte in der Claude-App genauso wie für Repos mit Claude Code.

Abb. · Projektstart in sechs Schritten (Empfehlung)

01

### Ziel & Abnahme klären

Claude interviewen lassen, Ergebnis als SPEC.md festhalten.

02

### Projekt anlegen

Claude-App: Projekt. Claude Code: Git-Repo mit erstem Commit.

03

### Kontext anlegen

Projektanweisungen + Wissen bzw. /init → CLAUDE.md kürzen.

04

### Rechte & Sicherheit

deny-Regeln für Geheimnisse, ask für riskante Befehle.

05

### Erste Aufgabe im Plan-Modus

Frische Sitzung, SPEC.md als Grundlage, Plan freigeben, dann bauen.

06

### Gelerntes festhalten

Zweimal korrigiert → CLAUDE.md. Abläufe → Skills.

→ Schritt 06 ist kein Abschluss, sondern eine Schleife: Das Setup wächst mit jeder Korrektur, nicht auf Vorrat.

Quellen: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Permission modes](https://code.claude.com/docs/en/permission-modes)

### Was du zu Beginn sagst

VORLAGE · Kickoff-Prompterste Nachricht

```
<projekt>
Name: [Projektname]
Ziel: [was am Ende existiert: Artefakt, Ablageort, Format]
Zweck & Zielgruppe: [wer nutzt es wofür]
</projekt>

<abnahmekriterien>
- [ ] [prüfbar, z. B. „alle Tests in tests/ grün“]
- [ ] [„läuft offline unter Windows 11“]
- [ ] [„jede Aussage mit Quelle Datei:Zeile“]
</abnahmekriterien>

<rahmen>
Technik: [Sprache, Frameworks, Versionen]
Grenzen: [z. B. keine Cloud-Dienste, keine neuen
Abhängigkeiten ohne Rückfrage]
Nicht-Ziele: [was ausdrücklich nicht dazugehört]
</rahmen>

<arbeitsweise>
1. Bau noch nichts. Stell mir Rückfragen
(gern als Auswahlfragen), bis du eine
Spezifikation schreiben könntest.
Schreib sie nach SPEC.md.
2. Dann: Plan mit Schritten, betroffenen
Dateien und Risiken. Warte auf Freigabe.
3. Kleine Schritte. Nach jedem Schritt
Tests/Checks laufen lassen und Befehl
plus Ausgabe als Beleg zeigen.
4. Stand in PROGRESS.md pflegen:
erledigt / offen / Entscheidungen.
5. Ohne Freigabe nie: [löschen, pushen, …]
</arbeitsweise>

<fertig_wenn>
Alle Abnahmekriterien erfüllt und belegt,
PROGRESS.md aktuell, offene Punkte gelistet.
</fertig_wenn>
```

Warum diese Bausteine

1

Erst interviewen lassen. Anthropic empfiehlt, Claude bei unklarem Ziel um ein Interview zu bitten, bis eine Spezifikation steht, und diese in SPEC.md zu schreiben. Danach in einer frischen Sitzung bauen, damit der Kontext sauber ist und eine schriftliche Definition von „fertig“ existiert.

2

Plan vor Code. Im Plan-Modus liest Claude Dateien, erkundet und schreibt einen Plan, ändert aber keinen Quellcode. Einstieg: Shift+Tab, ein einzelner Prompt mit /plan oder claude --permission-mode plan.

3

Einen Check mitgeben. Ohne etwas, das Claude ausführen kann, stoppt es, wenn die Arbeit „fertig aussieht“. Laut Doku bist du dann selbst die Testsuite. Verlange Belege: ausgeführter Befehl und Ausgabe.

4

Stand in Dateien, nicht im Verlauf. Anthropics Harness für lange Agentenläufe nutzt eine Fortschrittsdatei („a log of what agents have done“, Quelle: Anthropic Engineering) plus Git-Log, die jede neue Sitzung zuerst liest. PROGRESS.md ist die schlanke Variante davon (Empfehlung).

5

„Ohne Freigabe nie“ ist nur ein Wunsch. Ein Satz im Gespräch kann bei der Verdichtung verloren gehen. Was wirklich nie passieren darf, gehört in deny-Regeln oder Hooks (siehe unten).

Quellen: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [Permission modes](https://code.claude.com/docs/en/permission-modes) · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

### Was du anlegst

CLAUDE-APP · PROJEKTE

### Projekt mit Anweisungen und Wissen

Projekte sind laut Anthropic eigenständige Arbeitsbereiche mit eigenen Chatverläufen und Wissensbasen.

- Anlegen: „Projects“ → „+ New Project“. Name und Beschreibung sieht Claude nicht, sie sind nur für dich.

- „Set project instructions“: dauerhafte Regeln für jeden Chat im Projekt, z. B. Rolle, Ton, Ausgabeformat, Belegpflicht.

- Projektwissen: über „+“ in der Wissensbasis Dokumente, Texte oder Code hochladen.

- Grosses Wissen: Auf bezahlten Plänen schaltet Claude bei nahendem Kontextlimit auf RAG um, laut Support bis zu 10-fache Kapazität.

- Free-Plan: maximal fünf Projekte.

Faustregel: In die Anweisungen gehört, was für jede Frage gilt (kurz). In das Wissen gehört Nachschlagematerial (Spezifikation, Glossar, Styleguide). Die konkrete Aufgabe gehört in den Chat.

Quellen: [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) · [How can I create and manage projects?](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

CLAUDE CODE · Repo-Gerüstnur was du brauchst

```
mein-projekt/
├── CLAUDE.md            # Team-Anweisungen, jede Sitzung
├── CLAUDE.local.md      # persönlich, in .gitignore
├── .mcp.json            # MCP-Server fürs ganze Team
├── SPEC.md              # Ziel & Abnahme (Empfehlung)
├── PROGRESS.md          # Arbeitsstand (Empfehlung)
├── docs/
│   └── architektur.md   # Detailwissen, bei Bedarf
├── tests/               # der Check für Claude
└── .claude/
├── settings.json    # Rechte, Hooks: committen
├── settings.local.json  # persönlich: nicht committen
├── rules/           # Regeln je Thema/Pfad
├── skills/
│   └── release/SKILL.md # wiederkehrender Ablauf
└── agents/
└── reviewer.md  # Subagent, eigener Kontext
```

- /init analysiert die Codebasis und erzeugt eine Start-CLAUDE.md mit Build-, Test-Befehlen und Konventionen. Gibt es schon eine, schlägt es Verbesserungen vor statt zu überschreiben. Danach ist die Arbeit laut Doku „mostly removing lines“ (überwiegend Streichen).

- Laut Doku bearbeiten die meisten nur CLAUDE.md und settings.json. Skills, Rules und Subagenten sind optional und kommen bei Bedarf dazu.

- settings.local.json schreibt Claude Code selbst, wenn du „Yes, and don't ask again“ wählst, und hält sie aus Git heraus.

Quellen: [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Best practices](https://code.claude.com/docs/en/best-practices) · [Settings files and precedence](https://code.claude.com/docs/en/settings)

.claude/settings.json · Startrechtecommitten

```
{
"permissions": {
"allow": ["Bash(npm run test *)"],
"ask":   ["Bash(git push *)"],
"deny":  ["Read(./.env)",
"Read(./.env.*)",
"Read(./secrets/**)"]
}
}
```

Berechtigungen & Sicherheit am Start

- CLAUDE.md ist Kontext, keine Durchsetzung. Was immer oder nie passieren muss, gehört in deny-Regeln, Hooks oder Managed Settings.

- deny gilt in jedem Modus, auch im Auto-Modus und in bypassPermissions. Neue interaktive Terminal- und VS-Code-Sitzungen starten laut Doku im Auto-Modus (ab Claude Code v2.1.283; ist der Auto-Modus nicht verfügbar, etwa per Einstellung abgeschaltet oder vom Modell nicht unterstützt, startet die Sitzung im manuellen Modus).

- Grenzen kennen: Eine Read-Regel greift nicht, wenn ein Skript die Datei öffnet. Für eine Grenze auf Betriebssystemebene zusätzlich die Sandbox (/sandbox) einschalten.

- Team vs. du: deny und ask aus der committeten Datei wirken sofort, allow-Regeln erst, wenn die Person dem Ordner vertraut.

- Klein halten: Anthropic rät, die durchgesetzten Regeln knapp zu halten. Vierzig Regeln sind meist Vorlieben, die Claude selbst abwägen könnte.

Quellen: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [Settings files and precedence](https://code.claude.com/docs/en/settings) · [How Claude remembers your project](https://code.claude.com/docs/en/memory)

### Wie du strukturierst

VORLAGE · CLAUDE.mdZiel: unter 200 Zeilen

```
# Projektüberblick
Offline-Tool zur Analyse von App-Datenbanken.
Details: @docs/architektur.md

# Befehle
- Installieren: uv sync
- Alle Tests: uv run pytest
- Ein Test: uv run pytest tests/test_x.py
- Lint: uv run ruff check .

# Architektur (nur Nicht-Offensichtliches)
- src/legacy/ ist noch aktiv, Muster
aber nicht in neuen Code übernehmen

# Konventionen
- Fehler über src/lib/errors.py,
nie nackte Exceptions werfen

# Stolperfallen
- Integrationstests brauchen DB_PATH,
siehe .env.example

# Verbote (Erinnerung, Durchsetzung
# per deny-Regel/Hook)
- Keine Netzwerkzugriffe im Kern
```

Regeln für den Inhalt

- Test vor jeder Zeile: Könnte Claude das durch Lesen des Codes finden, und würde es nachsehen? Wenn beides ja: weglassen.

- Rein gehört: exakte Test-, Typecheck- und Lint-Befehle, irreführende Stellen im Code, Entscheidungen, die nicht im Repo stehen, und alles, was du schon zweimal korrigiert hast.

- Konkret statt vage: „Run npm test before committing“ statt „Test your changes“ (Beispiele aus der Doku).

- Struktur: Markdown-Überschriften und Stichpunkte, keine dichten Absätze. Widersprüche entfernen, sonst wählt Claude womöglich beliebig.

- Imports: @pfad/zur/datei lädt eine Datei mit. Relative Pfade gelten ab der importierenden Datei, maximal vier Ebenen tief. Imports ordnen, sparen aber keinen Kontext. Pfad in Backticks wird nicht importiert.

- Prüfen: /context all zeigt, ob die Datei geladen ist. /doctor prompt-audit (ab Version 2.1.283) findet veraltete oder widersprüchliche Anweisungen.

Quellen: [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

Abb. · Dauerhaftes Wissen vs. Aufgabenkontext – wohin gehört was?

Managed (Organisation)

Von IT verteilte CLAUDE.md, z. B. /etc/claude-code/CLAUDE.md (Linux). Firmenweite Standards.

Benutzer (alle Projekte)

~/.claude/CLAUDE.md: deine Vorlieben überall, z. B. Antwortstil, Commit-Format.

Projekt (Team, Git)

./CLAUDE.md oder ./.claude/CLAUDE.md, dazu .claude/rules/ (optional mit paths:, lädt dann nur bei passenden Dateien).

Lokal (nur du, hier)

./CLAUDE.local.md, in .gitignore: Sandbox-URLs, eigene Testdaten.

Auto-Memory (Claude schreibt)

~/.claude/projects/<projekt>/memory/. Lädt die ersten 200 Zeilen bzw. 25 KB von MEMORY.md. Lokal standardmässig an.

Aufgabe (vergänglich)

SPEC.md, PROGRESS.md, Prompt im Chat. Nach Abschluss archivieren, nicht in CLAUDE.md kippen (Empfehlung).

Die Dateien überschreiben sich nicht, sie werden aneinandergehängt, vom Dateisystem-Root bis zum Arbeitsverzeichnis. Was näher am Startordner liegt, liest Claude zuletzt. Mehrstufige Abläufe oder Wissen für nur einen Teil des Codes gehören laut Doku in einen Skill oder eine pfadbezogene Regel statt in CLAUDE.md. Gibt es im Repo nur eine AGENTS.md und keine CLAUDE.md, liest Claude Code diese stattdessen.

Quellen: [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory)

Projektstart-Checkliste

[ ] Ziel, Zweck und prüfbare Abnahmekriterien stehen schriftlich (SPEC.md oder Projektwissen).

[ ] Nicht-Ziele und „ohne Freigabe nie“ sind benannt.

[ ] Claude-App: Projekt angelegt, Projektanweisungen kurz, Nachschlagematerial als Wissen hochgeladen.

[ ] Claude Code: Git-Repo mit erstem Commit, /init ausgeführt, CLAUDE.md auf das Nötige gekürzt.

[ ] Exakte Befehle für Tests, Lint und Typecheck stehen in CLAUDE.md.

[ ] Es gibt mindestens einen ausführbaren Check (Test, Skript), an dem Claude „fertig“ messen kann.

[ ] .claude/settings.json mit deny für Geheimnisse und ask für riskante Befehle, committet.

[ ] CLAUDE.local.md und andere persönliche Dateien in .gitignore.

[ ] Erste Aufgabe in frischer Sitzung im Plan-Modus, Plan erst nach Prüfung freigegeben.

[ ] Regel für später: zweimal dieselbe Korrektur → CLAUDE.md, wiederkehrender Ablauf → Skill.

Checkliste: eigene Zusammenstellung auf Basis von [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [How can I create and manage projects?](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

06 — Skills

## Skills: Fachwissen, das Claude bei Bedarf selbst nachlädt

Ein Skill ist ein Ordner mit einer SKILL.md – Anweisungen, optional ergänzt um Skripte, Referenzen und Vorlagen. Statt jedes Mal dasselbe zu erklären, schreibst du es einmal. Claude erkennt selbst, wann der Skill passt.

Abb. 6.1 · Progressive Disclosure – drei Ladeebenen

EBENE 1

name + description

Immer geladen. Laut Doku etwa 100 Tokens pro Skill. Daraus entscheidet Claude, ob der Skill passt.

EBENE 2

Inhalt der SKILL.md

Bei Auslösung. Der Arbeitsablauf. Richtwert: unter 500 Zeilen bzw. 5000 Tokens.

EBENE 3

references/ · scripts/ · assets/

Nur wenn benötigt. Detailwissen wird gelesen, wenn die SKILL.md darauf verweist; Skripte werden ausgeführt, ohne dass ihr Code den Kontext füllt.

Abb. 6.2 · Aufbau eines Skill-Ordners

```
sqlite-artefakt-analyse/
├── SKILL.md          ← Pflicht: Frontmatter + Ablauf
├── references/
│   ├── schema-muster.md   ← Detailwissen
│   └── zeitstempel.md
├── scripts/
│   └── extract_tables.py  ← deterministische Schritte
└── assets/
├── bericht-vorlage.md ← Vorlagen für die Ausgabe
└── beispiel.md        ← Beispielausgabe
```

- Verweise nur eine Ebene tief – keine Kettenverweise zwischen Referenzdateien.

- Dateinamen sprechend wählen: Claude navigiert danach.

- Lange Referenzen mit Inhaltsverzeichnis am Anfang.

SKILL.md · Beispielkopierbare Vorlage

```
---
name: sqlite-artefakt-analyse
description: >-
Analysiert SQLite-Datenbanken aus App-Extraktionen forensisch
(Tabellen, Zeitstempel, Artefakte). Verwenden, wenn der Nutzer
eine .db/.sqlite-Datei, WAL-Dateien oder „App-Datenbank“ erwähnt.
---

# SQLite-Artefaktanalyse

## Ablauf
Kopiere diese Checkliste und hake sie ab:
- [ ] 1. Hash der Originaldatei berechnen (nur Kopie bearbeiten)
- [ ] 2. `python scripts/extract_tables.py <datei>` ausführen
- [ ] 3. Zeitstempel nach references/zeitstempel.md umrechnen
- [ ] 4. Bericht nach assets/bericht-vorlage.md erstellen

## Regeln
- Original niemals verändern – Beweiswert.
- Befunde und Interpretationen getrennt ausweisen.
- Unbekanntes Zeitformat: melden, nicht raten.

## Beispiel
Eingabe: msgstore.db → Ausgabe: siehe assets/beispiel.md
```

① NAME

Max. 64 Zeichen: Kleinbuchstaben, Ziffern, Bindestriche; ohne „claude“/„anthropic“. Muss dem Ordnernamen entsprechen.

② DESCRIPTION = AUSLÖSER

Das wichtigste Feld. Was der Skill tut und wann er greifen soll – mit den Wörtern, die Nutzer tatsächlich verwenden. In der dritten Person. Max. 1024 Zeichen laut Standard; der Hilfeartikel zu claude.ai nennt für hochgeladene Skills 200. Mit höchstens 200 Zeichen bist du überall auf der sicheren Seite.

③ CHECKLISTE

Mehrstufige Abläufe als abhakbare Liste – Claude überspringt dann keine Schritte.

④ SKRIPTE

Alles, was immer gleich laufen muss, gehört in Code – nicht in Prosa.

⑤ REGELN MIT GRUND

Kurz begründen – dann wendet Claude die Regel auch in Grenzfällen sinnvoll an.

### Tipps & Tricks beim Skill-Schreiben

TRICK 01

### Description etwas „drängend“ schreiben

Skills werden eher zu selten als zu oft ausgelöst. Konkrete Trigger nennen: Dateitypen, Begriffe, Situationen.

TRICK 02

### Nur schreiben, was Claude nicht weiss

Kein Lehrbuch zu SQLite. Nur deine Konventionen, Fallstricke, internen Formate und Qualitätsmassstäbe.

TRICK 03

### Freiheitsgrad bewusst wählen

Fragile Abläufe: exakte Befehle. Kreative Aufgaben: Prinzipien (Faustregel aus Kapitel 04). Schmale Brücke – Geländer; offenes Feld – Richtung.

TRICK 04

### Aus echter Arbeit destillieren

Erst eine Aufgabe mit Claude lösen, dann: „Mach daraus einen Skill.“ Was du wiederholt erklären musstest, gehört hinein.

TRICK 05

### Feedback-Schleifen einbauen

„Validierungsskript ausführen → Fehler beheben → erneut prüfen.“ Selbstprüfung macht Ergebnisse stabil.

TRICK 06

### Ein Skill, ein Zweck

Lieber mehrere fokussierte Skills als einen Alleskönner – Claude kann mehrere kombinieren.

TRICK 07

### Testfälle für das Auslösen

Je 5 Anfragen, die greifen sollen, und 5, die nicht greifen sollen. Description schärfen, bis beides stimmt.

TRICK 08

### Mit frischer Instanz testen

Eine Sitzung schreibt den Skill, eine neue nutzt ihn. Nur so siehst du, was ohne dein Vorwissen fehlt.

TRICK 09

### Konsistente Begriffe

Ein Wort pro Konzept. Wechselst du zwischen „Extraktion“, „Image“ und „Sicherung“, rätselt Claude mit.

ANTI-PATTERNS

✕ Vage Description wie „Hilft bei Dokumenten“

✕ ALLES IN GROSSBUCHSTABEN und MUSS – wirkt übersteuert

✕ Zeitabhängiges („ab nächstem Monat…“) im Skill

✕ Zehn Optionen statt einer klaren Empfehlung

Quellen: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) · [Agent Skills Specification](https://agentskills.io/specification) · [Claude.ai: Skills erstellen](https://claude.com/docs/skills/how-to.md) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)

[← Teil 1 · Grundlagen](https://claudebuch.pages.dev/de-ch/)[Weiter: Teil 3 · Werkzeuge & Code](https://claudebuch.pages.dev/de-ch/teil3)

MADE IN SWITZERLAND ClaudeBuch · Blatt 2 von 6 [↑ Zum Anfang dieses Teils](https://claudebuch.pages.dev/de-ch/teil2#s4)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
