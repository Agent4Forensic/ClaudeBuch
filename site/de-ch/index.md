<!-- Quelle: https://claudbuch.pages.dev/de-ch/ · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

Blatt 00 · Übersicht · Rev. 12/2026

# Claude meistern. Bauplan für echte Arbeit.

Sechs Teile, achtzehn Kapitel: wie Claude denkt, wie du präzise kommunizierst, wie du Skills schreibst, die zuverlässig greifen, und wie du Aufgaben auf mehrere Agenten verteilst – mit Prinzipien, Diagrammen und Vorlagen zum Kopieren.

[Jetzt starten](https://claudbuch.pages.dev/de-ch/#s1)

GRUNDGESETZ

Claude weiss nur, was im Kontext steht. Jede gute Technik auf dieser Seite ist eine Variante davon: den richtigen Kontext, zur richtigen Zeit, in der richtigen Menge bereitstellen.

01 — Das Modell verstehen

## Was im Kopf von Claude passiert

Claude ist ein Sprachmodell mit einem begrenzten Arbeitsspeicher – dem Kontextfenster. Alles, was eine Antwort beeinflusst, muss dort hinein: Systemanweisungen, dein Prompt, Dateien, Werkzeug-Ergebnisse, bisheriger Verlauf.

Abb. 1.1 · Anatomie des Kontextfensters← begrenzt · alles konkurriert um Platz →

System

Memory · CLAUDE.md

Skill-Metadaten

Verlauf · deine Prompts

Dateien · Tool-Ergebnisse

frei für Denken + Antwort

FOLGE 1

Was nicht im Kontext steht, existiert nicht. Claude kennt dein Projekt, deine Konventionen und dein Ziel nur, wenn du sie mitgibst.

FOLGE 2

Mehr ist nicht besser. Irrelevantes verdünnt die Aufmerksamkeit – lange Sitzungen werden ungenauer.

FOLGE 3

Jede neue Sitzung startet leer. Wiederkehrendes Wissen gehört in Memory, CLAUDE.md, Projekte oder Skills.

FOLGE 4

Aktuelles Wissen endet am Trainingsstand. Für Gegenwart: Websuche, Connectors oder deine Dateien.

Stärken
- Lange Dokumente und Codebasen lesen und verdichten

- Strukturiert schreiben, umformen, übersetzen

- Code planen, schreiben, debuggen, refaktorieren

- Mehrstufige Aufgaben mit Werkzeugen selbstständig abarbeiten

Schwächen kennen
- Kann überzeugt klingen und trotzdem irren

- Exaktes Rechnen im Kopf – besser Code ausführen lassen

- Unklare Aufträge werden plausibel, aber falsch ergänzt

- Sehr lange Sitzungen: frühe Details verblassen

Daraus folgt
- Ziel und Erfolgskriterium immer explizit nennen

- Belege und Quellen einfordern

- Rechnen und Prüfen an Werkzeuge delegieren

- Pro Aufgabe frischer, sauberer Kontext

Quellen: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

02 — Die Werkzeugkiste

## Wo du mit Claude arbeitest – und wofür

Dasselbe Modell, drei Arbeitsplätze. Wähle nach Aufgabe, nicht nach Gewohnheit.

### Claude App

WEB · DESKTOP · MOBIL

Für Denken, Schreiben, Recherche und fertige Ergebnisse.

- Projekte – feste Dateien + Anweisungen pro Thema

- Memory – Präferenzen über Sitzungen hinweg

- Artifacts – Dokumente, Seiten, Designs zum Teilen

- Connectors – Mail, Kalender, Drive, Notion …

- Skills – wiederverwendbares Spezialwissen

### Claude Code

TERMINAL · IDE · WEB

Agentisches Arbeiten direkt in deinem Repository.

- CLAUDE.md – Projektgedächtnis, wird automatisch geladen

- Subagents – spezialisierte Helfer mit eigenem Kontext

- Plan-Modus – erst Plan, dann Änderungen

- Hooks – automatische Aktionen vor/nach Werkzeugaufrufen

- Sandbox & Checkpoints – sicher autonom arbeiten, Änderungen zurückdrehen

- Plugins – Skills, Agenten, Hooks, MCP gebündelt teilen

### API & Agent SDK

EIGENE ANWENDUNGEN

Claude in eigene Software und Pipelines einbauen.

- Tool Use – Claude ruft deine Funktionen auf

- Prompt Caching – lange feste Präfixe günstig

- Batch – viele Anfragen asynchron

- Structured Output – verlässliches JSON

- Agent SDK – die Claude-Code-Schleife als Baukasten

Faustregel einmalige Frage → App· wiederkehrendes Thema → Projekt· Code & Dateien → Claude Code· Produkt / Pipeline → API

03 — Kommunikation

## Wie du mit Claude sprichst, damit es präzise antwortet

Behandle Claude wie eine brillante neue Kollegin am ersten Tag: hochkompetent, aber ohne jedes Vorwissen über dich, dein Projekt und deine Massstäbe. Je klarer das Briefing, desto besser das Ergebnis.

Abb. 3.1 · Anatomie eines starken Prompts

01

### Rolle & Publikum

Wer schreibt für wen? „Für Ermittler ohne IT-Hintergrund“.

02

### Kontext & Warum

Hintergrund und Zweck. Das Warum lässt Claude gute Entscheidungen selbst treffen.

03

### Aufgabe

Ein klares Verb, ein klares Ergebnis. Bei mehreren Schritten: nummerieren.

04

### Grenzen

Was gilt, was nicht? Positiv formulieren: „Schreibe in Fliesstext“ statt „keine Listen“.

05

### Format

Länge, Struktur, Ausgabeform – am besten mit Muster.

06

### Beispiele & Kriterien

3–5 vielfältige Beispiele und woran „gut“ gemessen wird.

VORHERvage · Claude muss raten

```
Fasse den Bericht zusammen.
```

- Für wen? Wie lang? Welcher Fokus?

- Was zählt als gelungen?

- Ergebnis: generisch und mittellang

NACHHERpräzise · überprüfbar

```
<kontext>
Der angehängte Bericht geht an die Abteilungsleitung,
die morgen über Budget für Phase 2 entscheidet.
</kontext>

<aufgabe>
Fasse den Bericht in max. 200 Wörtern zusammen.
1. Ein Satz Kernaussage
2. Drei Befunde mit Seitenangabe
3. Offene Risiken, klar getrennt von Befunden
</aufgabe>

Wenn eine Angabe fehlt, schreibe [FEHLT]
statt zu schätzen.
```

### Zehn Techniken, die wirklich wirken

T-01 · KLARHEIT

### Sei explizit

Wer mehr will, muss mehr verlangen. „Baue ein vollständiges Dashboard mit allen sinnvollen Funktionen“ statt „ein Dashboard“.

T-02 · MOTIVATION

### Erkläre das Warum

„Keine Abkürzungen, weil der Text vorgelesen wird“ generalisiert besser als „keine Abkürzungen“.

T-03 · STRUKTUR

### XML-Tags

Trenne Anweisung, Daten und Beispiele mit Tags wie <dokument>, <beispiel>. Verhindert, dass Daten als Befehl gelesen werden.

T-04 · BEISPIELE

### Zeigen statt beschreiben

Die Doku empfiehlt 3–5 Beispiele, vielfältig genug, dass Claude keine ungewollten Muster übernimmt. Am besten in <example>-Tags.

T-05 · DENKEN

### Raum zum Nachdenken

Bei komplexen Aufgaben Extended Thinking nutzen oder „überlege zuerst, dann antworte“ verlangen.

T-06 · REIHENFOLGE

### Daten oben, Frage unten

Lange Dokumente zuerst, die eigentliche Aufgabe ans Ende. Laut Anthropic-Doku in Tests bis zu 30 % bessere Antworten, vor allem bei mehreren Dokumenten.

T-07 · ZITATE

### Erst belegen, dann folgern

„Extrahiere zuerst die relevanten Stellen wörtlich in <zitate>, dann analysiere.“ Senkt Halluzinationen.

T-08 · ERLAUBNIS

### „Weiss ich nicht“ erlauben

Ausdrücklich sagen: Unsicherheit benennen ist besser als raten. Claude nutzt das dann auch.

T-09 · STIL

### Stil färbt ab

Ein Prompt in Fliesstext erzeugt eher Fliesstext, Markdown-Prompts eher Markdown. Schreibe so, wie du die Antwort willst.

T-10 · ITERATION

### Korrigieren statt neu

Sag konkret, was nicht passt („Abschnitt 2 zu technisch, Zielgruppe Laien“). Bei Sackgassen: neue Sitzung mit besserem Briefing.

So kommuniziert Claude

### Was du erwarten – und einfordern – kannst

Claude ist darauf ausgelegt, direkt und ehrlich zu antworten, Unsicherheit zu benennen und bei echter Mehrdeutigkeit nachzufragen. Du steuerst Ton, Tiefe und Form – dauerhaft über Präferenzen oder Memory, situativ im Prompt.

- Rückfragen erlauben: „Stell mir zuerst bis zu 3 Fragen, falls etwas unklar ist.“

- Widerspruch erlauben: „Sag mir, wenn mein Ansatz Schwächen hat.“

- Befund vs. Vermutung: „Kennzeichne gesicherte Aussagen und Annahmen getrennt.“

- Länge steuern: „Antworte in 3 Sätzen“ ist eindeutiger als „sei kurz“.

- Dauerhaft festlegen: Stil-Wünsche in Präferenzen / Projekt-Anweisungen.

Quellen: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Long-context tips](https://platform.claude.com/docs/build-with-claude/prompt-engineering/long-context-tips)

[Weiter: Teil 2 · Planen & Wissen](https://claudbuch.pages.dev/de-ch/teil2)

Unabhängig · nichtkommerziell · mit Primärquellen ClaudBuch · Blatt 1 von 6 [Rechtliches & Datenschutz](https://claudbuch.pages.dev/de-ch/rechtliches) [Quellcode auf GitHub](https://github.com/Agent4Forensic/ClaudBuch) [↑ Zum Anfang dieses Teils](https://claudbuch.pages.dev/de-ch/#s1)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
