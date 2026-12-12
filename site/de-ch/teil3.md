<!-- Quelle: https://claudebuch.pages.dev/de-ch/teil3 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

TEIL 3

# Werkzeuge & Code

Wie Claude mit Software interagiert, wann Code das bessere Werkzeug ist, welches Modell passt – und wie eine eigene, offline laufende KI entsteht.

[07 Anbindung](https://claudebuch.pages.dev/de-ch/teil3#s7)[08 Code · Agent · Modell](https://claudebuch.pages.dev/de-ch/teil3#s8)

07 — Anbindung: MCP & Software

## Claude mit Software arbeiten lassen

Claude handelt über Werkzeuge. Je strukturierter die Schnittstelle, desto schneller, günstiger und verlässlicher die Arbeit. Empfehlung des Handbuchs: die oberste Stufe der Leiter wählen (① ist die oberste), die die Software anbietet.

Abb. 7.1 · Die Schnittstellen-Leiter – von verlässlich bis Notlösung

① MCP-Server / APItypisiert · schnell

Eigene Funktionen mit klaren Parametern. Erste Wahl für Datenbanken, Fachanwendungen, interne Dienste.

② Kommandozeile / Skripteflexibel

Claude Code führt Shell-Befehle aus. Jedes Tool mit CLI ist sofort nutzbar – Befehle in CLAUDE.md dokumentieren.

③ Browser-Automatisierungfür Web-Oberflächen

Seiten lesen und bedienen, etwa per Playwright oder Browser-Werkzeug. Für Webapps ohne API.

④ Computer Uselangsam · letzte Option

Screenshots, Klicks, Tastatur. Für Desktop-Programme ohne jede Schnittstelle.

Abb. 7.2 · So funktioniert MCP

HOST

Claude App / Code

⇅

stdio · HTTP

⇅

MCP-SERVER

Tools · Ressourcen · Prompts

↓

Datenbank, Dateien, Dienst

- Tools: Funktionen, die Claude aufruft (z. B. query_db).

- Ressourcen: lesbare Daten, die der Server bereitstellt.

- Prompts: vordefinierte Prompt-Vorlagen, ebenfalls vom Server.

- Lokal per stdio (Prozess auf dem eigenen Rechner) oder entfernt per HTTP.

server.py · minimaler MCP-ServerPython-SDK

```
from mcp.server import MCPServer
import sqlite3

mcp = MCPServer("sqlite-tools")

@mcp.tool()
def list_tables(db_path: str) -> list[str]:
    """Listet alle Tabellen einer SQLite-Datei.
    Öffnet die Datei nur lesend."""
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    rows = con.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")
    return [r[0] for r in rows]

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

```
# in Claude Code registrieren
claude mcp add sqlite-tools -- python server.py
# fürs Team: --scope project (schreibt .mcp.json ins Repo)
```

### Werkzeuge so bauen, dass Claude sie richtig nutzt

TOOL-01

### Beschreibung = Prompt

Name, Beschreibung (Docstring) und Parameterschema mit Typen sind alles, was Claude vom Tool sieht. Sie sollte erklären, wann, wozu und mit welchen Grenzen das Tool einzusetzen ist – so ausführlich wie für neue Teammitglieder.

TOOL-02

### Wenige, starke Werkzeuge

Lieber find_messages(chat, zeitraum) als zehn Low-Level-Aufrufe. Jede Tool-Definition kostet Kontext.

TOOL-03

### Knappe, sinnvolle Rückgaben

Nur relevante Felder, paginiert, lesbare IDs. Keine 5-MB-JSON-Antworten in den Kontext laden.

TOOL-04

### Hilfreiche Fehlermeldungen

„Datum muss ISO-8601 sein, z. B. 2026-12-06“ statt „Error 400“. Claude korrigiert sich dann selbst.

TOOL-05

### Lesen und Schreiben trennen

Read-only-Tools frei geben, schreibende Tools einzeln freigeben lassen.

TOOL-06

### Software im Prompt benennen

„Nutze für Abfragen das Tool query_db, nicht Python.“ Oder in CLAUDE.md: Befehle, Pfade, Konventionen.

Quellen: [Doku MCP in Claude Code](https://code.claude.com/docs/en/mcp) · [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) · [MCP Python SDK: Migration Guide](https://py.sdk.modelcontextprotocol.io/migration/)

08 — Code, Agent oder eigenes Modell

## Das richtige Werkzeug für jeden Arbeitsschritt

Ein Sprachmodell ist das teuerste und am wenigsten deterministische der verfügbaren Werkzeuge. Die Grundregel: Code, wo es geht. Ein einzelner Modellaufruf, wo Sprachverständnis nötig ist. Ein Agent nur, wo Schritte nicht vorhersehbar sind.

Abb. 8.1 · Entscheidungsbaum pro Arbeitsschritt

FRAGE 1

Lässt sich die Regel exakt formulieren (Parsen, Filtern, Rechnen, Umwandeln)?

ja →

Code / Algorithmus

Claude schreibt ihn einmal, er läuft beliebig oft.

nein ↓

FRAGE 2

Braucht es Sprachverständnis, aber jeder Fall läuft gleich ab (klassifizieren, extrahieren, zusammenfassen)?

ja →

Ein Modellaufruf pro Fall

Kleines Modell, festes Schema, Batch – im Code eingebettet.

nein ↓

FRAGE 3

Hängen die nächsten Schritte von Zwischenergebnissen ab, mit Werkzeugen und Urteilen?

ja →

Agent

Plant, nutzt Tools, prüft sich – mit klaren Grenzen.

nein → Aufgabe neu zuschneiden oder von Hand erledigen · Querfrage für die Zweige mit Modell ↓

FRAGE 4

Dürfen die Daten die Umgebung nicht verlassen, oder ist die Aufgabe sehr eng, sehr häufig und messbar?

ja →

Eigenes lokales Modell

Claude baut, testet und paketiert es – Betrieb offline.

CLAUDE.md · Arbeitsregel „Code zuerst“dauerhaft

```
## Arbeitsweise mit Daten
- Verarbeite Daten mit Code (Python, DuckDB, jq),
  nicht durch Lesen in den Kontext. Lies nur
  Stichproben, um die Struktur zu verstehen.
- Wiederholbare Schritte werden zu Skripten in
  scripts/ – mit Tests und kurzer Doku.
- Ein LLM-Aufruf nur für Schritte, die
  Sprachverständnis brauchen. Dann: festes
  JSON-Schema, kleinstes passendes Modell.
- Einen Agenten/Subagenten nur, wenn die Schritte
  vorab nicht festlegbar sind. Begründe das kurz.
- Zahlen, Zeiträume, Summen: immer berechnen,
  nie schätzen.
```

PROMPT · Algorithmus entwickeln lassenmit Absicherung

```
Entwickle einen Algorithmus für [Problem].

Eingabe: [Format, Grösse, Randfälle]
Ausgabe: [Format, Garantien]
Anforderungen: [Laufzeit z. B. O(n log n),
  Speicher, deterministisch, keine Netzwerkzugriffe]

Vorgehen:
1. Zwei Ansätze skizzieren, Komplexität vergleichen,
   einen begründet wählen.
2. Einfache Referenzimplementierung schreiben.
3. Tests: Randfälle + zufallsbasierte Tests, die
   die optimierte Version gegen die Referenz prüfen.
4. Optimieren, Benchmark auf [Datengrösse].
5. Annahmen und Grenzen dokumentieren.
```

### Welches Claude-Modell für welche Aufgabe?

Anthropic empfiehlt, für die meisten Coding- und Wissensaufgaben mit Opus 5.5 zu starten und je nach Umfang zu Fable auf- oder zu Sonnet bzw. Haiku abzusteigen. Laut Doku ist der Effort oft der bessere Hebel als ein Modellwechsel; Fable 5.2 empfiehlt sie, wenn Evals auf Opus 5.5 auch mit xhigh oder max nicht genügen. Bei grossen Stückzahlen lohnt das kleinste Modell, das die Abnahmekriterien zuverlässig erfüllt – an echten Beispielen getestet (Empfehlung des Handbuchs). Modellversionen: Stand Dezember 2026.

KLEIN · SCHNELL

### Haiku 5.5

- Klassifizieren, Extrahieren, Routing

- Hohe Stückzahl, Batch

- Einfache Subagenten-Aufgaben

AUSGEWOGEN

### Sonnet 5.5

- Standardaufgaben mit Blick auf Kosten

- Worker in Multi-Agenten-Setups

- Gutes Verhältnis Qualität zu Kosten

STARTPUNKT LAUT ANTHROPIC

### Opus 5.5

- Die meisten Coding- und Wissensaufgaben

- Lange, selbstständige Agentenläufe

- Orchestrator, Planung, Review

SPITZENKLASSE

### Fable 5.2

- Die schwersten Probleme

- Auch als Berater oder Orchestrator kleinerer Modelle

- Schutzmechanismen blockieren die meisten Cybersecurity-Aufgaben und die meisten Aufgaben der Forschungsbiologie

Kombination Haiku sortiert vor→Opus plant→Sonnet arbeitet→Opus prüft

### Eine eigene KI bauen lassen – offline, in einer VM

Wenn Daten die Umgebung nicht verlassen dürfen oder eine sehr spezifische Aufgabe millionenfach anfällt, kann Claude ein eigenes, lokal laufendes Modell entwickeln. Wichtig: Claude selbst läuft nicht lokal, sondern braucht eine Verbindung zur Cloud – zu Anthropic oder einem Cloud-Anbieter wie AWS, Google Cloud oder Microsoft Azure. Claude baut die Lösung, das lokale Modell betreibt sie ohne Verbindung nach aussen. Dürfen die Daten die Umgebung nicht verlassen, gilt das auch für die Entwicklung: Claude schreibt dann nur den Code und arbeitet mit synthetischen oder freigegebenen Beispielen; Training und Evaluation auf den echten Daten laufen lokal, ohne dass Claude sie liest.

Abb. 8.2 · Pipeline vom Problem zum eingebundenen lokalen Modell

1 · SPEZIFIKATION

Aufgabe, Ein-/Ausgabe, Zielmetrik

2 · EVAL-SET

Gelabelte Beispiele, inkl. Grenzfälle

3 · BASELINE

Regeln oder klassisches ML – reicht das schon?

4 · MODELL

Offenes Modell wählen; Prompting, dann ggf. Fine-Tuning (LoRA: trainiert nur kleine Zusatzgewichte)

5 · EVALUIEREN

Gegen Baseline und Metrik messen

6 · PAKETIEREN

VM-/Container-Image mit Gewichten, Server, Abhängigkeiten

7 · EINBINDEN

Lokale HTTP-API oder MCP-Server im Workflow

PROMPT · Lokale KI für Spezialaufgabe bauenfür Claude Code / Opus

```
<ziel>
Baue eine lokal laufende KI für: [Aufgabe].
Betrieb: VM ohne Internet, nur [CPU / GPU, x GB VRAM].
Einbindung: als MCP-Server mit Tool [name(params)].
</ziel>

<abnahmekriterien>
- Metrik [z. B. F1 ≥ 0,9] auf data/eval/ (nicht im Training)
- Falls ein Modell nötig ist: besser als die Baseline
- Startet offline: alle Gewichte und Pakete im Image
- Keine ausgehenden Verbindungen (Test enthalten)
- README: Start, Update, Grenzen des Modells
</abnahmekriterien>

<vorgehen>
1. Erst Baseline ohne LLM bauen und messen.
2. Nur wenn sie nicht reicht: kleinstes offenes
   Modell wählen, Lizenz prüfen, begründen.
3. Prompting vor Fine-Tuning.
4. Paketieren, zur Laufzeit ohne Netzwerk starten (z. B. docker run --network none), testen.
Frag nach, bevor du Trainingsdaten veränderst.
</vorgehen>
```

Wer macht was?

Opus / Fable

Architektur, Modellwahl, Bewertung der Ergebnisse, Fehleranalyse (bei vertraulichen Daten nur anhand von Kennzahlen und freigegebenen Beispielen).

Sonnet

Trainings-, Eval- und Paketierungs-Code schreiben, Tests, Doku.

Haiku

Daten vorsortieren, Labels vorschlagen (vom Menschen geprüft) – nur bei Daten, die die Umgebung verlassen dürfen; sonst übernimmt das der Mensch oder das lokale Modell.

Lokales Modell

Die eigentliche Aufgabe im Betrieb – offline, reproduzierbar, versioniert.

Mensch

Ziel, Eval-Labels, Freigabe für den Einsatz.

Warnsignal: Lässt sich das Eval-Set nicht definieren, ist das Problem noch nicht reif für ein eigenes Modell – zurück zu Kapitel 04.

### Die Claude API direkt nutzen: Streaming, Tokens, Fehler, Limits

Wer Claude in eigene Software einbaut, spricht mit der Claude API, einer REST-Schnittstelle unter api.anthropic.com. Der zentrale Endpunkt ist POST /v1/messages; daneben gibt es unter anderem Message Batches, Token Counting, Models und Files. Die offiziellen SDKs setzen Authentifizierung, anthropic-version und content-type selbst und bringen Wiederholungen, Timeouts und Streaming mit (Stand Dezember 2026). Aktuelle SDK-Hauptversionen senden die API-Version 2026-10-21; mit ihr lehnt die API temperature, top_p und top_k mit Fehler 400 ab, auch beim Standardwert. Beim Umstieg den Migrationsleitfaden durchgehen.

API-01

### Streaming

Mit "stream": true kommt die Antwort als Server-Sent Events: message_start, je Inhaltsblock content_block_start, content_block_delta, content_block_stop, dann message_delta und message_stop, dazwischen ping. Fehler können nach einer 200-Antwort als error-Event im Stream kommen.

API-02

### Tokens vorab zählen

POST /v1/messages/count_tokens nimmt dieselben Eingaben wie eine Nachricht (System-Prompt, Tools, Bilder, PDFs) und liefert eine Schätzung der Eingabe-Tokens. Server-Tools (ausser dem Advisor Tool), der MCP-Connector und Bilder oder Dokumente, die per URL oder Datei-Quelle referenziert statt direkt eingebettet sind, werden dort abgelehnt.

API-03

### Fehler lesen

Fehler sind JSON mit error.type, error.message und request_id. Wichtige Codes: 400 ungültige Anfrage, 401 Authentifizierung, 403 Berechtigung, 413 zu gross, 429 Limit erreicht, 500 interner Fehler, 529 überlastet. Manche Fehler nennen die Ursache zusätzlich in error.details.error_code. Ein 429 ohne retry-after kann bedeuten, dass die monatliche Ausgabengrenze der Nutzungsstufe erreicht ist; dann helfen Wiederholungen nicht. Nach einem starken Nutzungsanstieg ist ein 429 auch unterhalb der Rate Limits möglich (Ramp Limits). Anfragen an Messages und Token Counting dürfen seit Oktober 2026 bis zu 128 MB gross sein.

API-04

### Wiederholen, aber richtig

Die SDKs wiederholen standardmässig bis zu zweimal (einstellbar mit max_retries); setzt die Antwort den Header x-should-retry, folgen sie ihm, sonst wiederholen sie bei Verbindungsfehlern, Timeouts, 408, 409, 429 und 5xx. Sie warten auf retry-after, sonst exponentiell. Ein Fehler mitten im Stream wird nicht wiederholt.

API-05

### Rate Limits

Gemessen in Anfragen (RPM), Eingabe-Tokens (ITPM) und Ausgabe-Tokens (OTPM) pro Minute, je Nutzungsstufe der Organisation, nachgefüllt nach dem Token-Bucket-Prinzip. Aus dem Cache gelesene Tokens zählen nicht zum ITPM-Limit; max_tokens zählt nicht zum OTPM-Limit.

API-06

### Zitate (Citations)

Bei Dokumenten (Text, PDF, eigene Inhalte) kann Claude Belegstellen zurückgeben: char_location, page_location oder content_block_location mit cited_text, das nicht als Ausgabe-Token zählt. Nicht kombinierbar mit Structured Outputs (Fehler 400).

Cloud-Plattformen: Claude ist auch über Amazon Bedrock, Claude Platform on AWS, Claude Models on Google Cloud (von Google oder von Anthropic betrieben) und Microsoft Foundry erreichbar – mit Abrechnung und Rechteverwaltung des jeweiligen Cloud-Anbieters, eigenen Zugangsdaten und je nach Plattform unterschiedlichem Funktionsumfang. Vor dem Einsatz die Seite der Plattform prüfen.

PROMPT · API-Anbindung robust bauenfür Claude Code

```
<ziel>
Binde die Claude API in [Dienst] ein (offizielles SDK, [Sprache]).
</ziel>

<abnahmekriterien>
- Antworten werden gestreamt; Fehler-Events im Stream werden behandelt
- Vor grossen Anfragen Tokens zählen, Grenze [n] einhalten
- Wiederholungen nur über max_retries des SDK, retry-after beachten
- 400/401/403 nicht wiederholen, sondern klar melden
- request_id jedes Fehlers wird geloggt, der API-Schlüssel nie
- Tests mit simulierten 429-, 529- und Stream-Fehlern
</abnahmekriterien>
Prüfe Parameter und Header gegen die aktuelle Doku, nicht aus dem Gedächtnis.
```

Empfehlung des Handbuchs: Lange Antworten immer streamen (die Doku rät bei langen Anfragen, besonders über 10 Minuten, zu Streaming oder Message Batches), Tokens vor teuren Läufen zählen, request_id mitloggen und 429/529 nicht mit eigenen Schleifen ohne Wartezeit beantworten.

Quellen: [Claude Fable 5.2 & Mythos 5.2 (Modellempfehlung, Schutzmechanismen)](https://www.anthropic.com/news/claude-fable-and-mythos-5-2) · [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [API overview (Endpunkte, Header, Cloud-Plattformen)](https://platform.claude.com/docs/en/api/overview) · [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming) · [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) · [API errors (Fehlercodes, Wiederholungen)](https://platform.claude.com/docs/en/api/errors) · [Migrating to API version 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21) · [Rate limits](https://platform.claude.com/docs/en/api/rate-limits) · [Citations](https://platform.claude.com/docs/en/build-with-claude/citations)

[← Teil 2 · Planen & Wissen](https://claudebuch.pages.dev/de-ch/teil2)[Weiter: Teil 4 · Automatisieren & Qualität](https://claudebuch.pages.dev/de-ch/teil4)

MADE IN SWITZERLAND ClaudeBuch · Blatt 3 von 7 [↑ Zum Anfang dieses Teils](https://claudebuch.pages.dev/de-ch/teil3#s7)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
