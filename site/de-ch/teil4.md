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

- Einschätzung des Handbuchs: Ein guter Einzelprompt leistet mehr als viele unzureichend instruierte Agenten. Anthropic berichtet aus mehreren Unternehmenseinsätzen, dass ein einzelner Agent mit Skills Aufbauten mit Subagenten bei der Qualität oft übertraf, häufig mit geringeren Kosten und Latenz (Oktober 2026).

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

Eine Todo-Liste hält lange Läufe auf Kurs und zeigt Ihnen den Fortschritt. Auf neueren Modellen führt Claude Code die Liste nur nach Opt-in (CLAUDE_CODE_ENABLE_TODO_TOOLS=1); standardmässig aktiv ist sie nur bis Opus 4.7, Sonnet 4.6 und Haiku 4.5.

HEBEL 03

### Hooks als Leitplanken

Formatter nach jeder Änderung, Blockade gefährlicher Befehle – bei Befehls-Hooks deterministisch statt per Prompt (Hook-Typen: Kapitel 16).

HEBEL 04

### Nicht-interaktiv & geplant

claude -p "…" (nicht-interaktiver Modus, früher „Headless“) in Skripten/CI oder geplante Aufgaben für wiederkehrende Läufe.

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
tools: Read, Grep, Glob, Bash
model: sonnet
---
Du bist ein erfahrener Reviewer.
Ermittle die geänderten Dateien mit git diff
und prüfe nur diese.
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

Wo ein Workflow lebt SkillSlash-Command (heute ein Skill)SubagentHookgeplante Aufgabeclaude -p im Skript / CI

### Komplexe Workflows als Skill abbilden

Ein Skill kann einen ganzen Ablauf tragen, nicht nur Regeln. Für komplexe Aufgaben empfiehlt die Doku, den Ablauf in klare, aufeinanderfolgende Schritte zu gliedern und bei besonders komplexen Abläufen eine Checkliste mitzugeben, die Claude kopiert und abhakt. Die folgenden Bausteine stammen aus der Skill- und Subagent-Doku; die Etiketten FIXED / FREE / APPROVAL sind eine Konvention dieses Handbuchs (Kapitel 18).

WF-01

### Schritte und Checkliste

Nummerierte Schritte in fester Reihenfolge; als abhakbare Liste überspringt Claude seltener Schritte.

WF-02

### Freiheitsgrad je Schritt

Laut Doku richtet sich die Genauigkeit der Anweisung danach, wie fehleranfällig und variabel ein Schritt ist. Dieses Handbuch kennzeichnet das so: fragile Schritte exakt vorgeben (FIXED), offene nur mit Prinzipien (FREE), Freigaben ausdrücklich (APPROVAL).

WF-03

### Planen, prüfen, ausführen

Bei Massenänderungen, zerstörenden oder folgenreichen Schritten: erst eine Plan-Datei (z. B. changes.json) erzeugen, sie per Skript prüfen, dann ausführen und das Ergebnis verifizieren.

WF-04

### Rückkopplungsschleife

Validator ausführen → Fehler beheben → erneut ausführen. Skripte mit konkreten Fehlermeldungen helfen Claude, den Fehler selbst zu korrigieren.

WF-05

### Verzweigungen

Entscheidungspunkte ausdrücklich nennen („Neu erstellen? → Ablauf A. Bearbeiten? → Ablauf B“). Lange Teilabläufe in eigene Referenzdateien, nur eine Ebene tief verweisen.

WF-06

### Subagenten einbinden

In Claude Code lässt context: fork (mit agent) einen Skill in einem Subagenten laufen – ohne Gesprächsverlauf, die Anweisungen müssen also für sich stehen. Umgekehrt lädt das Feld skills eines Subagenten Skills als Fachwissen vor.

Zerlegen oder nicht? Die Doku empfiehlt Subagenten für Schritte mit viel Ausgabe, mit eigenen Werkzeugrechten oder für in sich abgeschlossene Arbeit, die eine Zusammenfassung zurückgibt; das Hauptgespräch dagegen für viel Hin und Her und Phasen, die viel Kontext teilen. Empfehlung des Handbuchs: einen Skill pro Zweck, Zwischenstände in Dateien festhalten (Kapitel 05) und nur dann in mehrere Skills aufteilen, wenn die Teile auch einzeln ausgelöst werden sollen.

SKILL.md · Gerüst für einen mehrstufigen AblaufBeispiel

```
---
name: quartalsbericht
description: Erstellt den Quartalsbericht aus Export-CSV und
  Ticketdaten. Verwenden bei Quartalsbericht oder Q-Bericht.
---
# Quartalsbericht

## Ablauf (Checkliste kopieren und abhaken)
- [ ] 1. FIXED: python scripts/load.py data/ (schreibt out/daten.json)
- [ ] 2. FIXED: python scripts/check.py out/daten.json
        Fehler? Beheben, erneut prüfen.
- [ ] 3. FREE: Auffälligkeiten deuten, Belege aus daten.json nennen
- [ ] 4. Plan in out/plan.md: Abschnitte, Kennzahlen, Quellen
- [ ] 5. APPROVAL: Plan zeigen, auf Freigabe warten
- [ ] 6. Bericht nach assets/vorlage.md schreiben
- [ ] 7. FIXED: python scripts/verify.py out/bericht.md
        (alle Zahlen gegen daten.json)

## Verzweigungen
- Ticketdaten fehlen: nur Teil A erstellen, Lücke im Bericht nennen.
- Mehr als 5 Teams: je Team ein Subagent,
  Rückgabe: Kennzahlen | Belege | offene Punkte.

## Zustand
Fortschritt in out/status.md; bei Neustart dort weitermachen.
```

### Workflows messen und optimieren

Anthropic empfiehlt, mit der einfachsten Lösung zu beginnen und Komplexität nur hinzuzufügen, wenn sie das Ergebnis nachweisbar verbessert („you should consider adding complexity only when it demonstrably improves outcomes“). Optimieren heisst deshalb: messen, eine Stelle ändern, erneut messen.

OPT-01

### Baseline und Eval-Set

Einige realistische Aufgaben je in einer frischen Sitzung mit und ohne Skill bzw. Workflow laufen lassen und vergleichen. Laut Doku Evaluierungen zuerst anlegen, dann die Anleitung schreiben.

OPT-02

### Je Schritt messen

Empfehlung des Handbuchs: pro Schritt festhalten, ob das Ergebnis die Kriterien erfüllt, welche Korrekturen nötig waren und – soweit protokolliert – Tokens und Dauer (Kapitel 11).

OPT-03

### Einen Hebel ändern

Am teuersten oder fehleranfälligsten Schritt ansetzen: Modellschritt durch Skript ersetzen, kleineres Modell, überflüssige Schritte streichen, Schritte mit viel Ausgabe in einen Subagenten auslagern.

OPT-04

### Nutzung beobachten

Die Doku rät, zu beobachten, wie Claude den Skill tatsächlich nutzt: unerwartete Lesereihenfolge, übersehene Verweise, nie gelesene Dateien – und danach umzubauen, nicht nach Vermutungen.

OPT-05

### Nur Verbesserungen übernehmen

Erneut gegen die Baseline messen; übernehmen, wenn es besser ist und nichts Bestehendes bricht. Änderungen versionieren, Selbstverbesserung nur mit Rundenlimit und Freigabe (Kapitel 10).

PROMPT · Workflow-Review nach einem Lauffür Claude Code

```
Analysiere den letzten Lauf von [Workflow/Skill] anhand von
out/ und logs/. Erstelle eine Tabelle je Schritt:
Schritt | Kriterien erfüllt? | Korrekturen | Tokens/Dauer
(falls protokolliert) | vermutete Ursache

Schlage danach höchstens drei Änderungen vor, jeweils mit
erwarteter Wirkung, Messweg und Risiko für die Qualität.
Bevorzugt: Modellschritt durch Skript ersetzen, kleineres
Modell, Schritte streichen. Mehr Agenten nur mit Begründung.
Wende eine Änderung erst nach meiner Freigabe an, führe
danach evals/ aus und vergleiche mit der Baseline.
```

Faustregel des Handbuchs: Ein Workflow wird selten durch mehr Agenten besser, häufiger durch weniger Modellschritte, schärfere Kriterien und eine Prüfung an der richtigen Stelle.

Quellen: [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) · [Doku Subagents](https://code.claude.com/docs/en/sub-agents) · [Doku Hooks](https://code.claude.com/docs/en/hooks) · [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) · [Doku Skills (context: fork, Evaluierung)](https://code.claude.com/docs/en/skills) · [When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)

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
(Schnelle Variante; <kriterien> mitgeben. Wichtiges prüft
zusätzlich ein Prüfer ohne Vorwissen, siehe oben.)
```

Abb. 10.3 · Workflow verbessert sich selbst

1 · Lauf

Workflow/Skill normal ausführen

2 · Protokoll

Korrekturen, Rückfragen, Fehler notieren

3 · Vorschlag

Claude schlägt Änderung an SKILL.md / CLAUDE.md als Diff vor

4 · Freigabe & Eval

Nach Ihrer Freigabe anwenden, Testfälle ausführen: besser und ohne Regressionen?

5 · Übernahme

Besser: Version in Git. Sonst verwerfen.

```
Am Ende der Aufgabe: Was musste ich korrigieren
oder nachfragen? Schlage dafür minimale Änderungen
an .claude/skills/x/SKILL.md als Diff vor. Wende ihn erst nach
meiner Freigabe an und lass danach evals/ laufen.
```

LEITPLANKEN

Selbstverbesserung braucht ein festes Eval-Set, eine Rundenbegrenzung und menschliche Freigabe. Ohne diese drei Elemente optimiert das System auf das falsche Ziel, wird immer umfangreicher, oder es schleichen sich Fehler ein.

Quellen: [Harness design for long-running apps (getrennter Evaluator)](https://www.anthropic.com/research/harness-design-long-running-apps) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

[← Teil 3 · Werkzeuge & Code](https://claudebuch.pages.dev/de-ch/teil3)[Weiter: Teil 5 · Betrieb & Praxis](https://claudebuch.pages.dev/de-ch/teil5)

MADE IN SWITZERLAND ClaudeBuch · Blatt 4 von 7 [↑ Zum Anfang dieses Teils](https://claudebuch.pages.dev/de-ch/teil4#s9)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
