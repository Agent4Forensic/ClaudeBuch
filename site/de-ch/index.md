<!-- Quelle: https://claudebuch.pages.dev/de-ch/ · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

In Entwicklung

# Mit Claude arbeiten – vom ersten Prompt bis zum Agenten-Team.

Ein Lernhandbuch in sieben Teilen und dreiundzwanzig Kapiteln: wie Claude mit Kontext umgeht, wie Sie klar formulieren, Skills bauen und Aufgaben auf mehrere Agenten verteilen. Mit Diagrammen, Kopiervorlagen, einem Technikkatalog zum Nachschlagen und Primärquellen.

[Zum Einstieg](https://claudebuch.pages.dev/de-ch/#grundgesetz) [Technikkatalog](https://claudebuch.pages.dev/de-ch/teil7)

GRUNDGESETZ

Claude weiss nur, was im Kontext steht. Jede gute Technik auf dieser Seite ist eine Variante davon: den richtigen Kontext, zur richtigen Zeit, in der richtigen Menge bereitstellen.

01 — Das Modell verstehen

## Wie Claude Informationen verarbeitet

Claude ist ein Sprachmodell mit einem begrenzten Arbeitsspeicher – dem Kontextfenster. Alles, was eine Antwort beeinflusst, muss dort hinein: Systemanweisungen, Ihr Prompt, Dateien, Werkzeug-Ergebnisse, bisheriger Verlauf.

Abb. 1.1 · Anatomie des Kontextfensters← begrenzt · alles konkurriert um Platz →

System

Memory · CLAUDE.md

Skill-Metadaten

Verlauf · Ihre Prompts

Dateien · Tool-Ergebnisse

frei für Denken + Antwort

FOLGE 1

Was nicht im Kontext steht, existiert nicht. Claude kennt Ihr Projekt, Ihre Konventionen und Ihr Ziel nur, wenn Sie sie mitgeben.

FOLGE 2

Mehr ist nicht besser. Irrelevantes verdünnt die Aufmerksamkeit – lange Sitzungen werden ungenauer.

FOLGE 3

Jede neue Sitzung startet leer. Wiederkehrendes Wissen gehört in Memory, CLAUDE.md, Projekte oder Skills.

FOLGE 4

Das eingebaute Wissen endet am Stichtag der Trainingsdaten. Für Gegenwart: Websuche, Connectors oder eigene Dateien.

Stärken
- Lange Dokumente und Codebasen lesen und verdichten

- Strukturiert schreiben, umformen, übersetzen

- Code planen, schreiben, debuggen, refaktorieren

- Mehrstufige Aufgaben mit Werkzeugen selbstständig abarbeiten

Schwächen kennen (Einschätzung des Handbuchs)
- Kann überzeugt klingen und trotzdem irren

- Exaktes Rechnen im Kopf – besser Code ausführen lassen

- Unklare Aufträge werden plausibel, aber falsch ergänzt

- Sehr lange Sitzungen: frühe Details verblassen

Daraus folgt
- Ziel und Erfolgskriterium immer explizit nennen

- Belege und Quellen einfordern

- Rechnen und Prüfen an Werkzeuge delegieren

- Pro Aufgabe frischer, sauberer Kontext

Quellen: [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) · [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)

02 — Die Werkzeugkiste

## Arbeitsumgebungen und ihr Einsatzzweck

Dasselbe Modell, drei Arbeitsumgebungen. Massgeblich für die Wahl ist die Aufgabe, nicht die Gewohnheit.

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

Agentisches Arbeiten direkt im eigenen Repository.

- CLAUDE.md – Projektgedächtnis, wird automatisch geladen

- Subagents – spezialisierte Helfer mit eigenem Kontext

- Plan-Modus – erst Plan, dann Änderungen

- Hooks – automatische Aktionen bei Ereignissen im Ablauf, z. B. vor/nach Werkzeugaufrufen oder beim Sitzungsstart

- Sandbox & Checkpoints – Risiko beim autonomen Arbeiten begrenzen, Änderungen zurückdrehen

- Plugins – Skills, Agenten, Hooks, MCP gebündelt teilen

### API & Agent SDK

EIGENE ANWENDUNGEN

Claude in eigene Software und Pipelines einbauen.

- Tool Use – Claude ruft Ihre Funktionen auf

- Prompt Caching – lange feste Präfixe günstig

- Batch – viele Anfragen asynchron

- Structured Output – verlässliches JSON

- Agent SDK – die Claude-Code-Schleife als Baukasten

Faustregel einmalige Frage → App· wiederkehrendes Thema → Projekt· Code & Dateien → Claude Code· Produkt / Pipeline → API

Quellen: [Extend Claude Code](https://code.claude.com/docs/en/features-overview) · [Checkpointing](https://code.claude.com/docs/en/checkpointing) · [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) · [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)

03 — Kommunikation

## Wie Sie Claude präzise anleiten

Claude verfügt über breites Fachwissen, aber über kein Vorwissen zu Ihnen, Ihrem Projekt und Ihren Massstäben – vergleichbar mit einer kompetenten Fachkraft, die neu im Team ist. Je klarer das Briefing, desto besser das Ergebnis.

Abb. 3.1 · Aufbau eines wirksamen Prompts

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

Was gilt, was nicht? Bevorzugt positiv formulieren: „Schreibe in Fliesstext“ statt „keine Listen“.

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
die morgen über das Budget für Phase 2 entscheidet.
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

### Zehn bewährte Techniken

T-01 · KLARHEIT

### Explizit formulieren

Umfangreiche Ergebnisse müssen ausdrücklich verlangt werden. „Baue ein vollständiges Dashboard mit allen sinnvollen Funktionen“ statt „ein Dashboard“.

T-02 · MOTIVATION

### Das Warum erklären

„Keine Abkürzungen, weil der Text vorgelesen wird“ generalisiert besser als „keine Abkürzungen“.

T-03 · STRUKTUR

### XML-Tags

Anweisung, Daten und Beispiele mit Tags wie <dokument>, <beispiel> trennen. Das verringert das Risiko, dass Claude Anweisungen und Daten verwechselt, ist allein aber kein Schutz gegen Manipulation (Kapitel 12).

T-04 · BEISPIELE

### Zeigen statt beschreiben

Die Dokumentation empfiehlt 3–5 Beispiele, vielfältig genug, dass Claude keine ungewollten Muster übernimmt. Am besten in <example>-Tags.

T-05 · DENKEN

### Raum zum Nachdenken

Bei komplexen Aufgaben adaptives Denken (Claude entscheidet selbst, wie lange es vor der Antwort überlegt) bzw. einen höheren Effort (Einstellung für die Gründlichkeit, siehe Teil 7) nutzen oder „überlege zuerst, dann antworte“ verlangen.

T-06 · REIHENFOLGE

### Daten oben, Frage unten

Lange Dokumente zuerst, die eigentliche Aufgabe ans Ende. Laut Anthropic-Doku in Tests bis zu 30 % bessere Antworten (Stand Dezember 2026), vor allem bei mehreren Dokumenten.

T-07 · ZITATE

### Erst belegen, dann folgern

„Extrahiere zuerst die relevanten Stellen wörtlich in <zitate>, dann analysiere.“ Das reduziert bei langen Dokumenten Halluzinationen.

T-08 · ERLAUBNIS

### „Weiss ich nicht“ erlauben

Ausdrücklich sagen: Unsicherheit benennen ist besser als raten. Laut Anthropic-Doku senkt das Halluzinationen.

T-09 · STIL

### Stil färbt ab

Ein Prompt in Fliesstext erzeugt eher Fliesstext, Markdown-Prompts eher Markdown. Den Prompt daher im Stil der gewünschten Antwort verfassen.

T-10 · ITERATION

### Gezielt korrigieren statt neu

Konkret benennen, was nicht passt („Abschnitt 2 zu technisch, Zielgruppe Laien“). Bei Sackgassen: neue Sitzung mit besserem Briefing.

So kommuniziert Claude

### Was Sie erwarten und einfordern können

Claude ist darauf ausgelegt, direkt und ehrlich zu antworten, Unsicherheit zu benennen und bei echter Mehrdeutigkeit nachzufragen. Sie steuern Ton, Tiefe und Form – dauerhaft über Präferenzen oder Memory, situativ im Prompt.

- Rückfragen erlauben: „Stell mir zuerst bis zu 3 Fragen, falls etwas unklar ist.“

- Widerspruch erlauben: „Sag mir, wenn mein Ansatz Schwächen hat.“

- Befund vs. Vermutung: „Kennzeichne gesicherte Aussagen und Annahmen getrennt.“

- Länge steuern: „Antworte in 3 Sätzen“ ist eindeutiger als „sei kurz“.

- Dauerhaft festlegen: Stil-Wünsche in Präferenzen / Projekt-Anweisungen.

Quellen: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) · [Claude's constitution](https://www.anthropic.com/constitution)

[Weiter: Teil 2 · Planen & Wissen](https://claudebuch.pages.dev/de-ch/teil2)

MADE IN SWITZERLAND ClaudeBuch · Blatt 1 von 7 [↑ Zum Anfang dieses Teils](https://claudebuch.pages.dev/de-ch/#s1)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
