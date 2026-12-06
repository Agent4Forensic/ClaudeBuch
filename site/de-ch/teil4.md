<!-- Quelle: https://claudebuch.pages.dev/de-ch/teil4 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

TEIL 4

# Automatisieren & Qualität

Aufgaben auf mehrere Agenten verteilen, wiederholbare Workflows bauen und die Qualität mit Rastern und Selbstverbesserung sichern.

[09 Orchestrierung](https://claudebuch.pages.dev/de-ch/teil4#s9)[10 Qualität](https://claudebuch.pages.dev/de-ch/teil4#s10)

09 — Orchestrierung & Workflows

## Aufgaben gezielt verteilen: Muster für Multi-Agenten-Arbeit

Orchestrierung heisst: Claude zerlegt eine grosse Aufgabe und verteilt Teile auf spezialisierte Durchläufe oder Subagenten mit jeweils eigenem, sauberem Kontext. Beginnen Sie stets mit dem einfachsten Muster, das funktioniert.

### A · Verkettung

PROMPT CHAINING

Gliederung→Prüfung→Entwurf→Lektorat

Feste Abfolge, jeder Schritt nutzt das Ergebnis des vorigen. Zwischen den Schritten prüfbare Tore. Wann: klar zerlegbare Aufgaben.

### B · Routing

ROUTING

Eingang⇉

Spezialist CodeSpezialist TextSpezialist Daten

Eine Klassifikation entscheidet, welcher spezialisierte Ablauf übernimmt. Wann: sehr unterschiedliche Anfragetypen.

### C · Parallelisierung

FAN-OUT / FAN-IN

Aufgabe⇉

Teil 1Teil 2Teil 3

⇉Zusammenführen

Unabhängige Teile gleichzeitig. Alternativ dieselbe Aufgabe mehrfach bearbeiten und abstimmen lassen. Wann: Breite, Tempo, Zweitmeinung.

### D · Orchestrator–Worker

DYNAMISCH

Orchestrator⇄

Worker · RechercheWorker · CodeWorker · Test

Ein leitender Agent plant zur Laufzeit, vergibt Teilaufträge, sammelt und bewertet Ergebnisse. Wann: Teilaufgaben sind vorher nicht bekannt.

### E · Erzeuger–Prüfer

EVALUATOR-OPTIMIZER

Erzeuger→ Entwurf →Prüfer↺ Feedback

Ein Agent erstellt, ein anderer bewertet gegen klare Kriterien, bis das Ergebnis sie erfüllt. Wann: messbare Qualitätskriterien existieren.

### Entscheidungshilfe

KOSTEN / NUTZEN

- Jeder Agent kostet eigene Tokens: Laut Anthropic verbrauchen Agenten etwa 4-mal, Multi-Agenten-Systeme etwa 15-mal so viele Tokens wie ein Chat (Messung in Anthropics eigenem Research-System, Juni 2025).

- Lohnt sich bei breiten, parallelisierbaren Aufgaben, kaum bei eng verzahnten.

- Ein guter Einzelprompt leistet mehr als viele unzureichend instruierte Agenten.

Abb. 9.1 · Ein guter Teilauftrag – was jeder Worker mitbekommen muss

Subagenten starten ohne Ihren Gesprächsverlauf. Sie wissen nur, was im Auftrag steht. Darum braucht jeder Teilauftrag die gleiche Sorgfalt wie Ihr eigener Prompt.

ZIEL

Was genau soll herauskommen?

KONTEXT

Pfade, Quellen, Vorwissen, Zweck.

GRENZEN

Was bleibt unberührt? Wo endet die Aufgabe?

WERKZEUGE

Nur die nötigen Rechte.

RÜCKGABE

Festes Format: Befund, Belege, offene Punkte.

HEBEL 01

### Plan zuerst

Plan-Modus oder „erst planen, dann auf Freigabe warten“. Fehler im Plan kosten wenig, Fehler im Code viel.

HEBEL 02

### Aufgabenliste sichtbar

Eine Todo-Liste hält lange Läufe auf Kurs und zeigt Ihnen den Fortschritt. Je nach Version und Modell zeigt Claude Code sie erst auf Anfrage.

HEBEL 03

### Hooks als Leitplanken

Formatter nach jeder Änderung, Blockade gefährlicher Befehle – bei Befehls-Hooks deterministisch statt per Prompt (Hook-Typen: Kapitel 16).

HEBEL 04

### Headless & geplant

claude -p "…" in Skripten/CI oder geplante Aufgaben für wiederkehrende Läufe.

PROMPT · Orchestrierung anstossen

```
Ziel: Die Codebasis auf Sicherheitsrisiken prüfen.

Vorgehen:
1. Erstelle zuerst einen Plan und eine Aufgabenliste.
2. Starte parallel drei Subagenten:
   - A: Eingabevalidierung in src/api/
   - B: Umgang mit Secrets und Konfiguration
   - C: Abhängigkeiten und bekannte Schwachstellen
Jeder bekommt Ziel, Pfade, Grenzen (nur lesen)
und liefert: Befund | Beleg (Datei:Zeile) | Risiko.
3. Führe die Ergebnisse zusammen, entferne Dubletten,
markiere Widersprüche.
4. Lass einen unabhängigen Prüf-Agenten die drei
wichtigsten Befunde gegen den Code verifizieren.
5. Ändere nichts am Code, bis ich den Bericht freigebe.
```

.claude/agents/code-reviewer.mdClaude Code

```
---
name: code-reviewer
description: Prüft Code-Änderungen auf Korrektheit,
Sicherheit und Lesbarkeit. Proaktiv nach jeder
grösseren Änderung verwenden.
tools: Read, Grep, Glob
model: sonnet
---
Du bist ein erfahrener Reviewer.
Prüfe nur die geänderten Dateien.
Gib für jeden Befund an:
- Datei und Zeile
- Schwere (hoch / mittel / gering)
- konkreten Verbesserungsvorschlag
Erfinde keine Probleme; wenn alles passt, sag es.
```

### Vom Einzellauf zum wiederholbaren Workflow

Ein Workflow ist ein festgehaltener Ablauf, der ohne neues Briefing gleich gut läuft. Leiten Sie ihn aus einer erfolgreichen Sitzung ab und legen Sie fest, welche Schritte Code übernimmt, welche das Modell und wo Menschen entscheiden.

Abb. 9.2 · Bauplan eines Workflows

AUSLÖSER

Befehl, Zeitplan, Datei-Eingang, Hook

EINGABE

Genau definiert und validiert

CODE-SCHRITTE

Parsen, Filtern, Rechnen – deterministisch

MODELL-SCHRITTE

Verstehen, Bewerten, Formulieren

TORE

Prüfungen und menschliche Freigaben

AUSGABE + LOG

Ergebnis, Protokoll, Kennzahlen

Wo ein Workflow lebt SkillSlash-CommandSubagentHookgeplante Aufgabeclaude -p im Skript / CI

Quellen: [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) · [Doku Subagents](https://code.claude.com/docs/en/sub-agents) · [Doku Hooks](https://code.claude.com/docs/en/hooks)

10 — Qualität: Unslop, Review, Selbstverbesserung

## Gute Ergebnisse sichern – und besser werden lassen

Qualität entsteht aus drei Bausteinen: klare Stilvorgaben gegen generischen KI-Text, prüfbare Bewertungsraster und Schleifen, in denen Antworten und Workflows sich anhand dieser Raster verbessern. Das Urteil bleibt bei Ihnen.

### Unslop: generischen KI-Text vermeiden

Typische Slop-Muster

✕ „Grossartige Frage!“, „Gerne!“

✕ „In der heutigen schnelllebigen Welt …“

✕ leere Superlative: „bahnbrechend“, „nahtlos“

✕ Dreierlisten aus Reflex

✕ Zusammenfassung, die alles wiederholt

✕ „Es ist wichtig zu beachten, dass …“

✕ Absicherungs-Kaskaden: „könnte möglicherweise“

✕ Emojis, Fettdruck-Inflation

✕ „deutlich“, „erheblich“ ohne Zahl

✕ Fragen-Angebote am Ende jeder Antwort

VORLAGE · Stilvorgabein Präferenzen oder Skill

```
<stil>
Schreibe wie ein erfahrener Fachautor für Kollegen.
- Erster Satz = Kernaussage. Keine Einleitungsfloskel.
- Konkret: Zahlen, Namen, Beispiele statt Adjektive.
- Aktiv, kurze Sätze, ein Gedanke pro Absatz.
- Unsicherheit einmal klar benennen, nicht streuen.
- Listen nur für echte Aufzählungen.
- Kein Schluss-Resümee, keine Emojis.
Vor der Ausgabe: Streiche jeden Satz, der ohne
Informationsverlust entfallen kann.
</stil>
```

### Prüfen und Reviews nach Raster

Abb. 10.1 · Der Prüfablauf

1 · ERZEUGEN

Ergebnis mit Belegen

→

2 · AUSFÜHREN

Tests, Code und Berechnungen ausführen

→

3 · GEGENPRÜFEN

frische Instanz nach Raster

→

4 · ENTSCHEIDEN

Mensch gibt frei

VORLAGE · Review-Rasterfür Prüf-Agent

```
Du prüfst ein Ergebnis. Den Entstehungsweg
kennst du nicht – bewerte nur, was vorliegt.

<kriterien>
K1 Korrektheit   – stimmen Fakten/Code? (Beleg!)
K2 Vollständig   – alle Abnahmekriterien erfüllt?
K3 Belege        – jede Aussage nachprüfbar?
K4 Trennung      – Befund vs. Annahme markiert?
K5 Stil          – Stilvorgabe eingehalten?
</kriterien>

Ausgabe als JSON pro Kriterium:
"note": 1–5 (5 = voll erfüllt), "beleg": "Datei:Zeile / Zitat",
"mangel": "...", "fix": "konkreter Vorschlag"
Erfinde keine Mängel. Note 5 nur mit Beleg.
```

### Quellen einfordern

Zu jeder Aussage Datei, Seite oder URL. Was sich nicht belegen lässt, fällt auf.

### Befund ≠ Interpretation

Getrennte Abschnitte für Gesichertes, Annahmen und offene Fragen.

### Prüfer ohne Vorwissen

Neue Instanz mit Auftrag, Kriterien, Stilvorgabe und Ergebnis – ohne den bisherigen Verlauf. Sonst bewertet sich die Arbeit selbst.

### Rechnen statt schätzen

Zahlen per Code prüfen – reproduzierbar und nachvollziehbar.

### Selbstverbesserung: Antworten und Workflows

Abb. 10.2 · Antwort verbessert sich selbst

① ENTWURF

nach Ziel und Stil

② KRITIK

gegen das Raster, mit Belegen

④ STOPP

alle Noten ≥ 4 oder max. 3 Runden

③ ÜBERARBEITEN

nur die Mängel, Rest bleibt

```
Erstelle einen Entwurf. Bewerte ihn danach streng
nach <kriterien>. Überarbeite nur die Mängel.
Wiederhole, bis alle Noten ≥ 4, höchstens 3-mal.
Gib die finale Fassung und die letzte Bewertung aus.
```

Abb. 10.3 · Workflow verbessert sich selbst

1 · Lauf

Workflow/Skill normal ausführen

2 · Protokoll

Korrekturen, Rückfragen, Fehler notieren

3 · Vorschlag

Claude schlägt Änderung an SKILL.md / CLAUDE.md als Diff vor

4 · Eval

Testfälle ausführen: besser und ohne Regressionen?

5 · Freigabe

Sie übernehmen, Version in Git

```
Am Ende der Aufgabe: Was musste ich korrigieren
oder nachfragen? Schlage dafür minimale Änderungen
an skills/x/SKILL.md als Diff vor. Ändere nichts
ohne meine Freigabe. Lass danach evals/ laufen.
```

LEITPLANKEN

Selbstverbesserung braucht ein festes Eval-Set, eine Rundenbegrenzung und menschliche Freigabe. Ohne diese drei Elemente optimiert das System auf das falsche Ziel, wird immer umfangreicher, oder es schleichen sich Fehler ein.

Quellen: [Harness design for long-running apps (getrennter Evaluator)](https://www.anthropic.com/research/harness-design-long-running-apps) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

[← Teil 3 · Werkzeuge & Code](https://claudebuch.pages.dev/de-ch/teil3)[Weiter: Teil 5 · Betrieb & Praxis](https://claudebuch.pages.dev/de-ch/teil5)

MADE IN SWITZERLAND ClaudeBuch · Blatt 4 von 6 [↑ Zum Anfang dieses Teils](https://claudebuch.pages.dev/de-ch/teil4#s9)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
