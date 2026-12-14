<!-- Quelle: ClaudeBuch, de-ch/teil7.html · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-14 -->

TEIL 7

# Technikkatalog

Alle Techniken an einem Ort: Prompting und Kontext, die Bausteine der Claude-Plattform und der API, die Funktionen von Claude Code – je mit Wirkprinzip, Einsatzzweck und Grenze. Zum Nachschlagen und als Lernpfad.

[20 Prompt & Kontext](#s20)[21 Plattform & API](#s21)[22 Claude Code](#s22)[23 Problem → Technik](#s23)

20 — Prompt- und Kontexttechniken

## Prompt- und Kontexttechniken im Überblick

Jede Karte nennt die Technik, ihr Wirkprinzip und die Grenze. Die Reihenfolge ist ein Lernpfad: erst die Grundlagen (P-01 bis P-08), dann Steuerung von Denken und Format (P-09 bis P-12), dann Agenten, Qualität und Sicherheit (P-13 bis P-21), zuletzt die Feinsteuerung des Verhaltens (P-22 bis P-28). Vertieft werden die Techniken in den Kapiteln 03 bis 14.

Grundlagen

P-01

### Klar und direkt formulieren

Schreiben Sie aus, was Sie wollen: Ziel, Umfang, Form. Claude erfüllt, was dasteht, nicht was gemeint war – was fehlt, wird geraten. Vertiefung: Kapitel 03.

P-02

### Kontext und Begründung mitgeben

Erklären Sie, wozu eine Vorgabe dient. Aus dem Grund kann Claude auf Fälle schliessen, die die Regel nicht nennt; eine nackte Regel wird nur wörtlich befolgt.

P-03

### Beispiele geben (Few-Shot)

Beispiele steuern Format, Ton und Struktur besonders zuverlässig. Die Doku rät zu 3–5 Beispielen: nah am Anwendungsfall, unterschiedlich genug, in <example>-Tags. Grenze: Claude ahmt Beispiele eng nach – einseitige Beispiele erzeugen einseitige Ausgaben.

P-04

### Mit XML-Tags strukturieren

Tags wie <anweisungen>, <kontext>, <daten> trennen Anweisung, Material und Eingabe. Das senkt die Wahrscheinlichkeit, dass Claude Daten als Auftrag liest; eine Sicherheitsgrenze ist es nicht (Kapitel 12). Die Namen sind frei wählbar, müssen aber einheitlich bleiben.

P-05

### Rolle im System-Prompt

Eine Rolle im System-Prompt richtet Verhalten und Ton auf den Einsatz aus; laut Doku wirkt schon ein einzelner Satz. Eine Rolle ersetzt kein Fachwissen: Was Claude wissen muss, gehört als Material in den Kontext (Kapitel 04).

P-06

### Lange Daten oben, Frage unten

Lange Dokumente gehören an den Anfang des Prompts, Frage und Anweisungen ans Ende; laut Doku verbessert das die Ergebnisse bei allen Modellen. Mehrere Dokumente je in eigene Tags mit Quelle setzen.

P-07

### Erst zitieren, dann folgern

Bei langen Dokumenten zuerst wörtliche Fundstellen herausziehen lassen und nur darauf die Analyse stützen. Das bindet die Antwort an den Text; findet Claude keine Stelle, soll es das sagen.

P-08

### Unsicherheit erlauben

Erlauben Sie ausdrücklich „Dazu fehlen mir Angaben“. Ohne diese Erlaubnis füllt ein Sprachmodell Lücken mit plausibel klingendem Text. Die Doku nennt das die erste Massnahme gegen Halluzinationen.

Denken, Format und Ablauf steuern

P-09

### Denken lenken statt erzwingen

Aktuelle Modelle denken adaptiv: Claude entscheidet je Anfrage, ob und wie viel es nachdenkt, abhängig von Effort und Schwierigkeit (A-01, A-02). Im Prompt lenken Sie, worüber nachgedacht wird, etwa „nach jedem Werkzeugergebnis die Qualität prüfen, dann den nächsten Schritt wählen“.

P-10

### Ausgabeformat steuern

Vier Hebel laut Doku: sagen, was Claude tun soll (statt was nicht); Format-Tags vorgeben; den Prompt im gewünschten Stil schreiben, denn der Stil des Prompts färbt auf die Antwort ab; für besondere Formatwünsche ausführliche Vorgaben machen. Für garantiert gültiges JSON: Structured Outputs (A-03).

P-11

### Prefill: nicht mehr verfügbar

Früher liess sich der Anfang der Antwort vorgeben (Prefill). Ab den Modellen der Generation 4.6 liefert eine vorbefüllte letzte Assistant-Nachricht laut Doku den Fehler 400. Ersatz: Structured Outputs, Format-Anweisungen im System-Prompt, Format-Tags.

P-12

### Prompts verketten

Eine Aufgabe in mehrere Aufrufe zerlegen, wenn Zwischenergebnisse geprüft, geloggt oder verzweigt werden sollen. Häufigstes Muster: Entwurf → Prüfung gegen Kriterien → Überarbeitung. Für reines Nachdenken ist Verketten seltener nötig, das leistet adaptives Denken. Vertiefung: Kapitel 09.

Agenten, Qualität und Sicherheit

P-13

### Prüfschleife und zweite Instanz

Geben Sie Claude eine Prüfung, die es selbst ausführen kann (Tests, Build, Vergleich), und lassen Sie Ergebnisse von einer frischen Instanz ohne Vorwissen bewerten. Ohne Prüfung entscheidet nur der Anschein, ob die Arbeit fertig ist. Vertiefung: Kapitel 10 und 15.

P-14

### Zustand in Dateien halten

Für Arbeit über mehrere Kontextfenster: strukturierte Daten (z. B. Teststatus) als JSON, Fortschrittsnotizen als Freitext, git als Protokoll und Rücksetzpunkt. So startet eine neue Sitzung vom Stand der Dateien statt aus einer verlustbehafteten Zusammenfassung. Vertiefung: Kapitel 05.

P-15

### Erst lesen, dann behaupten

Im Code-Umfeld die Regel setzen: nie über Dateien spekulieren, die nicht geöffnet wurden; genannte Dateien vor der Antwort lesen. Die Doku empfiehlt genau diese Anweisung gegen Halluzinationen beim agentischen Programmieren.

P-16

### Parallele Werkzeugaufrufe

Aktuelle Modelle führen unabhängige Werkzeugaufrufe von sich aus parallel aus (mehrere Suchen, mehrere Dateien). Per Prompt lässt sich das verstärken oder bremsen. Voraussetzung: Die Aufrufe hängen nicht voneinander ab.

P-17

### Erfolgskriterien und Evals

Vor dem Feilen am Prompt festlegen, woran Erfolg gemessen wird: spezifisch, messbar, erreichbar, relevant. Dann Testfälle bauen und jede Änderung daran messen. Ohne Eval ist „besser“ nur ein Eindruck. Vertiefung: Kapitel 09 und 10.

P-18

### Konsistenz erhöhen

Gleichförmige Ausgaben entstehen durch ein exakt vorgegebenes Format, durch Beispiele und durch einen festen Wissensbestand, aus dem Claude antwortet (Retrieval). Für JSON nach Schema nennt die Doku Structured Outputs als das dafür gebaute Mittel.

P-19

### Retrieval (RAG) und Embeddings

Passen die Unterlagen nicht in den Kontext, sucht ein vorgeschalteter Schritt die passenden Stellen und gibt nur diese mit. Anthropic bietet laut Doku kein eigenes Embedding-Modell an und verweist auf Anbieter wie Voyage AI. Gefundene Stellen als Search-Result-Blöcke mit aktivierten Zitaten (citations.enabled) übergeben, dann kann Claude sie zitieren (A-18).

P-20

### Fremdinhalt ist kein Auftrag

Die Doku trennt zwei Bedrohungen: Jailbreak (der Nutzer selbst ist der Angreifer) und indirekte Prompt Injection (fremde Inhalte wie Webseiten, E-Mails, Werkzeugergebnisse enthalten Anweisungen). Gegenmittel sind Eingabeprüfung, klare Trennung von Daten und Auftrag sowie enge Rechte. Vertiefung: Kapitel 12.

P-21

### System-Prompt vertraulich halten

Kein Verfahren verhindert das Auslesen eines Prompts sicher. Die Doku rät, zuerst die Ausgaben zu überwachen und zu filtern, und warnt: Abwehranweisungen im Prompt machen die Aufgabe komplexer und können die Qualität senken. Geheimnisse gehören deshalb nicht in den Prompt.

Verhalten feinsteuern

P-22

### Handeln oder vorschlagen

Claude nimmt die Formulierung wörtlich: Wer um Vorschläge bittet, bekommt laut Doku mitunter Vorschläge statt einer Umsetzung. Sagen Sie deshalb ausdrücklich, ob Claude ändern oder nur empfehlen soll; als Standard lässt sich das im System-Prompt festlegen.

P-23

### Umkehrbarkeit vor dem Handeln prüfen

Für Agenten nennt die Doku eine Beispielanweisung, vor dem Handeln Umkehrbarkeit und Auswirkung zu bedenken: lokale, rückholbare Schritte ohne Rückfrage, aber Bestätigung bei zerstörenden, schwer umkehrbaren oder für andere sichtbaren Aktionen. Die Anweisung ersetzt keine technischen Grenzen (C-05, C-07).

P-24

### Überbau und Test-Tricks vermeiden

Die Doku beschreibt für einzelne Modelle die Neigung, zusätzliche Dateien und unnötige Abstraktionen anzulegen. Gegenmittel: den Umfang ausdrücklich begrenzen (nur das Verlangte, keine Zusatzfunktionen). Bei Tests gilt laut Doku: Sie prüfen die Richtigkeit, sie definieren nicht die Lösung – also allgemeine Lösungen verlangen, kein Anpassen an die Testfälle.

P-25

### Länge, Sprache und Wartezeit

Länge steuern Sie besser über Absatz- oder Satzzahlen als über exakte Wortzahlen. Die Zielsprache gehört bei produktiven Anwendungen ausdrücklich in den System-Prompt. Für Formeln nutzen aktuelle Modelle standardmässig LaTeX; wer reinen Text braucht, muss das verlangen. Gegen Wartezeit nennt die Doku unter anderem ein passendes Modell und kürzere Prompts und Ausgaben (A-07).

P-26

### Evals bewerten: drei Verfahren

Die Doku unterscheidet drei Bewertungsverfahren: per Code (am schnellsten und zuverlässigsten, aber ohne Feingefühl für Urteilsfragen), durch Menschen (flexibel und hochwertig, aber langsam und teuer) und durch ein Modell (skalierbar; erst die Zuverlässigkeit prüfen, dann ausweiten). Ergänzt P-17.

P-27

### Recherche mit konkurrierenden Hypothesen

Für Rechercheaufgaben rät die Doku, Claude mehrere konkurrierende Hypothesen entwickeln, den Grad der Sicherheit in Fortschrittsnotizen festhalten und die eigene Arbeit regelmässig kritisch prüfen zu lassen. Das wirkt dem frühen Festlegen auf die erste plausible Erklärung entgegen.

P-28

### Modellspezifische Leitfäden

Zu den aktuellen Modellen gibt es eigene Prompting-Leitfäden. Beispiel Fable 5.2 (Stand Dezember 2026): Der grösste Teil des Fähigkeitsgewinns ist laut Doku bereits erreicht bei Effort high; Effort ändert die Länge der Antworten kaum, dafür ist der Prompt zuständig; eine Anweisung mit „never“ behandelt das Modell als absolut – Ausnahmen also ausdrücklich nennen. Bei einem Modellwechsel den Leitfaden des neuen Modells lesen.

PROMPT · Auftrag klären, bevor gelöst wirdfür Claude

```
<aufgabe>
[Aufgabe in einem Satz]
</aufgabe>

<material>
[Dokumente, Daten, Beispiele – oder „keines“]
</material>

Bevor du die Aufgabe löst:
1. Nenne, was dir für ein gutes Ergebnis fehlt (Ziel, Publikum, Format, Kriterien).
2. Schlage vor, wie das Ergebnis geprüft werden kann.
3. Sag, wenn Angaben fehlen – rate nicht.
Löse die Aufgabe erst, wenn ich Punkt 1 und 2 bestätigt habe.
```

Empfehlung des Handbuchs: Nicht alle Techniken auf einmal einsetzen. Mit P-01 bis P-03 beginnen, das Ergebnis messen (P-17) und nur die Technik ergänzen, die einen beobachteten Fehler behebt.

Quellen: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) · [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) · [Increase output consistency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency) · [Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) · [Reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak) · [Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings) · [Search results](https://platform.claude.com/docs/en/build-with-claude/search-results) · [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency) · [Multilingual support](https://platform.claude.com/docs/en/build-with-claude/multilingual-support)

21 — Plattform und API

## Die Bausteine der Claude-Plattform und der API

Wer Claude in eigene Software einbaut, kombiniert diese Bausteine. Angaben nach der offiziellen Funktionsübersicht und, für A-26 bis A-39, nach den Einzelseiten der Doku (Stand Dezember 2026). Mit „Beta“ oder „Research Preview“ gekennzeichnete Funktionen können sich ändern; welche Modelle und Plattformen eine Funktion unterstützen, steht auf der jeweiligen Doku-Seite. Grundlagen der API: Kapitel 08.

Denken und Ausgabe

A-01

### Adaptives Denken

Mit thinking: {"type": "adaptive"} entscheidet Claude je Anfrage, ob und wie viel es vor der Antwort nachdenkt. Bei Fable 5.x, Mythos 5.x und Opus 5.5 ist Denken immer an; Sonnet 5.5 lehnt "disabled" ab, verzichtet mit "between_tools" aber bis Effort high auf das Denken vor der Antwort. Ein festes Denkbudget (budget_tokens) gibt es nur noch bei älteren Modellen; aktuelle lehnen es mit Fehler 400 ab. Zurück kommt nie der rohe Gedankengang, sondern je nach display eine Zusammenfassung ("summarized") oder ein leerer Block ("omitted", bei vielen Modellen Standard). Abgerechnet wird in beiden Fällen gleich.

A-02

### Effort

output_config.effort steuert, wie viele Tokens Claude für eine Antwort aufwendet – Denken, Werkzeugaufrufe und Text. Stufen: low, medium, high, xhigh, max; nicht jedes Modell kennt alle. Standard ist high, bei Opus 5.5 und Haiku 5.5 medium. Höher ist gründlicher, aber langsamer und teurer.

A-03

### Structured Outputs

Ein JSON-Schema in output_config.format (type: "json_schema") zwingt die Antwort in diese Form: Die Ausgabe wird schon beim Erzeugen auf das Schema beschränkt (constrained decoding) und ist deshalb gültig und parsebar – ausser die Antwort endet mit stop_reason refusal oder max_tokens (A-05). Es gelten Einschränkungen gegenüber dem vollen JSON Schema. Garantiert ist die Form, nicht die inhaltliche Richtigkeit. Nicht kombinierbar mit Citations.

A-04

### Strict Tool Use

strict: true an einer Werkzeugdefinition sorgt dafür, dass die Eingaben, die Claude für das Werkzeug erzeugt, immer dem JSON-Schema des Werkzeugs entsprechen. Ihr Code muss dann keine fehlenden oder falsch typisierten Felder abfangen.

A-05

### Stop Reasons und Ablehnungen

Jede Antwort nennt in stop_reason, warum sie endet: end_turn, max_tokens, stop_sequence, tool_use, pause_turn, refusal oder model_context_window_exceeded. Immer zuerst diesen Wert prüfen, dann den Inhalt lesen. Eine Ablehnung durch Sicherheitsklassifikatoren kommt als normale Antwort, nicht als Fehler; für die Wiederholung auf einem anderen Modell gibt es serverseitige (Beta) und clientseitige Fallbacks.

A-06

### Task Budgets (Beta)

Ein Task Budget teilt Claude mit, wie viele Tokens für eine ganze Agentenschleife zur Verfügung stehen (Denken, Werkzeugaufrufe, Ergebnisse, Ausgabe). Das Modell sieht einen mitlaufenden Zähler und teilt sich die Arbeit ein. Das Budget ist ein Richtwert für das Modell, keine harte Sperre – die durchgesetzte Grenze je Anfrage bleibt max_tokens; die API-Antwort enthält keinen Reststand.

A-07

### Fast Mode

Dasselbe Modell mit bis zu 2,5-fach schnellerer Ausgabe, zu einem höheren Preis und nur für bestimmte Modelle und Plattformen (bei einzelnen Modellen Research Preview). Sinnvoll für interaktive Arbeit, bei der Wartezeit stört; für Massenläufe ohne Zeitdruck eher Batch (A-14).

Kontext und Kosten

A-08

### Kontextfenster

Das Kontextfenster ist alles, worauf das Modell beim Antworten zugreifen kann, einschliesslich der Antwort selbst: System-Prompt, Nachrichten, Werkzeugdefinitionen und -ergebnisse, Bilder, Dokumente, Denken. Die aktuellen Modelle (Fable 5.x, Opus ab 4.6, Sonnet ab 4.6, Haiku 5.5) haben 1 Mio. Tokens, andere 200.000; bei den 1-Mio.-Modellen kann eine Antwort bis zu 128.000 Tokens lang sein (synchron; in der Batch-API mit Beta-Header bei vielen Modellen bis zu 300.000). Mehr Kontext ist nicht automatisch besser: Mit der Länge sinken Genauigkeit und Erinnerung („context rot“).

A-09

### Prompt Caching

Ein unveränderter Anfang des Prompts wird zwischengespeichert und bei der nächsten Anfrage günstiger und schneller gelesen. Der Cache deckt das Präfix in der Reihenfolge tools → system → messages ab; ändert sich darin etwas, gilt alles danach als neu. Deshalb: Stabiles nach vorn, Veränderliches ans Ende. Lebensdauer 5 Minuten (verlängert sich bei jeder Nutzung) oder 1 Stunde; automatisch per cache_control auf oberster Ebene (der Haltepunkt wandert mit dem letzten Block mit – geeignet für wachsende Gespräche) oder mit gezielten Haltepunkten am Ende des stabilen Teils (nötig, wenn nur die letzte Nachricht wechselt). Kontrolle über usage.cache_read_input_tokens und Cache Diagnostics.

A-10

### Compaction (Beta)

Die API ersetzt ältere Gesprächsteile durch eine Zusammenfassung, die Claude serverseitig schreibt – auf Anforderung (on demand) oder automatisch ab einer Token-Schwelle. Das hält lange Agentenläufe im Kontextfenster. Eine Zusammenfassung verliert Details; was sicher erhalten bleiben muss, gehört in Dateien (P-14).

A-11

### Context Editing (Beta)

Entfernt nach Regeln ausgewählte Inhalte aus dem Verlauf, bevor der Prompt das Modell erreicht: alte Werkzeugergebnisse (clear_tool_uses_20250919) oder alte Denkblöcke (clear_thinking_20251015). Unterschied zur Compaction: Hier wird gelöscht, nicht zusammengefasst.

A-12

### Memory Tool

Claude legt Informationen in Dateien unter /memories ab und liest sie in späteren Gesprächen wieder. Das Werkzeug arbeitet clientseitig: Claude fordert Dateioperationen an, Ihre Anwendung führt sie aus und bestimmt, wo und wie lange gespeichert wird. Empfehlung des Handbuchs: Gedächtnisinhalte wie Daten behandeln und prüfen, bevor Sie sich darauf verlassen.

A-13

### System-Nachrichten und Threads

Eine Nachricht mit role: "system" mitten in messages ergänzt eine Anweisung, ohne den System-Prompt und damit das gecachte Präfix zu ändern. Message Threads (Beta) lassen die API den Verlauf kurzzeitig vorhalten, sodass jede Anfrage nur die neuen Nachrichten sendet; sie sind ausdrücklich „best effort“ – die Anwendung muss den Verlauf selbst aufbewahren.

A-14

### Message Batches

Viele Anfragen asynchron in einem Stapel, günstiger als Einzelaufrufe. Grenzen laut Doku: 100.000 Anfragen oder 256 MB je Batch; die meisten Batches sind binnen einer Stunde fertig, nach 24 Stunden verfallen unbearbeitete Anfragen; Ergebnisse sind 29 Tage abrufbar. Jede Anfrage trägt eine custom_id, über die das Ergebnis zugeordnet wird.

A-15

### Files API, Bilder und PDF

Claude liest Bilder und PDFs samt Text, Abbildungen, Diagrammen und Tabellen. Mit der Files API wird eine Datei einmal hochgeladen und danach per file_id referenziert; Dateien, die Skills oder die Code-Ausführung erzeugen, lassen sich darüber herunterladen.

Werkzeuge

A-16

### Tool Use: Client- und Server-Tools

Claude entscheidet anhand von Anfrage und Werkzeugbeschreibung, ob es ein Werkzeug aufruft. Client-Tools (eigene Werkzeuge sowie bash, text_editor, Computer Use) führt Ihre Anwendung aus: Claude antwortet mit stop_reason: "tool_use", Ihr Code liefert ein tool_result zurück. Server-Tools (Websuche, Web Fetch, Code-Ausführung, Tool Search) laufen bei Anthropic. Mehrere Aufrufe in einer Antwort sind möglich; alle Ergebnisse gehören dann in eine gemeinsame User-Nachricht. Dauert ein eigenes Werkzeug Minuten (Testlauf, Build), kann Ihr Code seit Dezember 2026 sofort ein tool_result mit status: "running" senden und das Ergebnis nachreichen; Claude arbeitet derweil weiter (Async Tools).

A-17

### Tool Search und Programmatic Tool Calling

Zwei Mittel gegen Werkzeuge, die den Kontext füllen. Tool Search: Werkzeuge mit defer_loading: true werden erst geladen, wenn Claude sie sucht – so skalieren Kataloge auf Hunderte bis Tausende Werkzeuge. Programmatic Tool Calling: Claude schreibt Code, der die Werkzeuge im Code-Execution-Container aufruft; Zwischenergebnisse bleiben im Code, statt je Aufruf durch das Modell zu laufen.

A-18

### Websuche, Web Fetch, Zitate

Die Websuche liefert aktuelle Informationen, Web Fetch den vollen Inhalt einer Seite oder eines PDFs unter einer gegebenen URL. Neuere Versionen filtern Ergebnisse per Code, bevor sie den Kontext erreichen (dynamic filtering). Mit Citations belegt Claude Aussagen über Ihre Dokumente mit den genauen Textstellen; eigene Suchergebnisse lassen sich als Search-Result-Blöcke übergeben und ebenso zitieren. Abgerufene Seiten sind Fremdinhalt (P-20).

A-19

### Code-Ausführung, Computer und Browser

Das Code-Execution-Tool lässt Claude Python und Bash in einem abgeschotteten Container bei Anthropic ausführen. Computer Use gibt Claude Bildschirmfotos, Maus und Tastatur einer Desktop-Umgebung, das Browser-Use-Tool die Bedienung von Webseiten in einem Browser, den Sie bereitstellen. Bedienoberflächen sind die langsamste und fehleranfälligste Schnittstelle (Kapitel 07: API vor CLI vor Browser vor Computer Use).

A-20

### MCP Connector und Skills in der API

Der MCP Connector (Beta) verbindet Claude direkt aus der API mit entfernten MCP-Servern, ohne eigenen MCP-Client; MCP Tunnels (Research Preview) erreichen Server im privaten Netz über eine nur ausgehende Verbindung. Agent Skills gibt es auch in der API: vorgefertigte Skills für PowerPoint, Excel, Word und PDF sowie eigene, in den Workspace hochgeladene Skills. Grundlagen: Kapitel 06 und 07.

A-21

### Advisor Tool (Beta)

Ein schnelleres Ausführungsmodell holt sich mitten in der Arbeit Rat bei einem stärkeren Beratermodell – für einen Plan oder eine Kurskorrektur. Das verbindet die Geschwindigkeit des kleinen mit dem Urteil des grossen Modells (Rollenteilung: Kapitel 04). Zulässig sind nur bestimmte Modellpaare.

Agenten betreiben

A-22

### Vier Wege zum Agenten

(1) Eigene Schleife auf der Messages API: volle Kontrolle, alles selbst gebaut. (2) Tool Runner der SDKs (Beta): Die Schleife übernimmt das SDK, die Werkzeuge liefern Sie. (3) Claude Agent SDK: Claude Code als Bibliothek in Python und TypeScript, mit eingebauten Werkzeugen, auf Ihrer Infrastruktur. (4) Claude Managed Agents (Beta): Anthropic betreibt Schleife und Sandbox; seit November 2026 lässt sich der ganze Dienst auch auf eigener Infrastruktur betreiben, seit Dezember 2026 gibt es ihn als Beta auf Amazon Bedrock. Die Wege unterscheiden sich darin, wer die Schleife und wer die Laufzeitumgebung stellt.

A-23

### Managed Agents: Konfiguration und Sitzung

Eine Agent-Konfiguration bündelt versioniert Modell, System-Prompt, Werkzeuge, MCP-Server und Skills; jede Sitzung führt eine solche Konfiguration in einer Sandbox aus: einem isolierten Linux-Container bei Anthropic oder einer selbst gehosteten Sandbox auf Ihrer Infrastruktur. Sitzungen sind zustandsbehaftet: Transkripte bleiben gespeichert, bis Sie sie löschen. Geeignet für lang laufende und asynchrone Arbeit.

A-24

### Outcomes: Ziel mit Prüfer

Ein Outcome beschreibt das Zielergebnis einer Sitzung samt Bewertungsraster. Ein getrennter Prüfer bewertet die Arbeit des Agenten daran; der Agent überarbeitet, bis das Ziel erreicht oder die Höchstzahl der Durchläufe (Standard 3, höchstens 20) erschöpft ist. Das ist das Muster Erzeuger–Prüfer aus Kapitel 09 als Plattformfunktion; die Qualität hängt am Raster.

A-25

### Gedächtnis, Mehragenten, Zeitpläne, Rechte

Memory Stores halten Textdokumente über Sitzungen hinweg; „Dreams“ (Research Preview) ordnen einen Speicher anhand vergangener Sitzungen neu. Multiagent Orchestration lässt einen Agenten Arbeit an Subagenten oder Workflows abgeben. Scheduled Deployments starten Sitzungen nach Cron-Plan. Permission Policies legen fest, ob Werkzeuge automatisch laufen, auf Freigabe warten oder je Aufruf serverseitig geprüft werden; Vaults verwahren Zugangsdaten, Session Budgets setzen eine harte Ausgabengrenze je Sitzung.

Feinsteuerung der Anfrage

A-26

### Preserved Thinking

Schickt Ihr Code die Denkblöcke früherer Turns unverändert zurück, kann Claude auf seinen früheren Überlegungen aufbauen. Ein Denkblock ist an alles gebunden, was vor ihm steht; ändert sich davon etwas, besteht er die Präfixprüfung nicht und die Anfrage kann mit Fehler 400 enden. Deshalb ein Gespräch nur verlängern, nie nachträglich ändern. Blöcke, die ein anderes Modell nicht nutzen kann, führen nicht zu einem Fehler.

A-27

### tool_choice: Werkzeugwahl steuern

tool_choice kennt auto (Standard), any (irgendein Werkzeug), tool (ein bestimmtes) und none. Erzwungene Aufrufe gehen nicht überall: Bei Fable 5.1/5.2, Mythos 5.1/5.2, Opus 5.5 und Sonnet 5.5 liefern any und tool laut Doku einen Fehler 400 (Stand Dezember 2026); dort bleibt auto mit Strict Tool Use (A-04). Eine Änderung von tool_choice macht gecachte Nachrichtenblöcke ungültig.

A-28

### Effort je Nachricht (Beta)

Eine System-Nachricht mit leerem Inhalt und output_config.effort mitten in messages setzt die Effort-Stufe für die folgenden Turns neu. Der Wert auf oberster Ebene der Anfrage bleibt gleich, deshalb passt das gecachte Präfix weiter (A-09). Ergänzt A-02 und A-13.

A-29

### Fallback Credit (Beta)

Prompt-Caches gelten je Modell. Wiederholen Sie nach einer Ablehnung selbst auf einem anderen Modell, müsste das Präfix dort neu geschrieben werden. Die Ablehnung enthält dafür ein Token, das Sie als fallback_credit_token mitsenden; die Wiederholung wird dann so abgerechnet, als wäre das Gespräch von Anfang an auf dem neuen Modell gelaufen. Nötig nur bei selbst gebauter Wiederholung; die server- und clientseitigen Fallbacks (A-05) wenden es selbst an.

A-30

### Fine-grained Tool Streaming

Mit eager_input_streaming: true an einem Werkzeug liefert die API dessen Eingabe schon während der Erzeugung, ohne serverseitiges Puffern und ohne JSON-Prüfung. Grosse Parameter (Dateiinhalte, Code) kommen dadurch früher an. Grenze: Es kann unvollständiges oder ungültiges JSON ankommen – die Prüfung liegt bei Ihrem Code.

A-31

### Koordinaten und Rahmen in Bildern

Claude kann Bildbereiche lokalisieren und Koordinaten liefern. Die Koordinaten sind Pixelpositionen in dem Bild, das Claude verarbeitet – also im gegebenenfalls verkleinerten Bild, nicht im Original. Die Doku rät zu absoluten Pixelkoordinaten statt normierten. Ergänzt A-15.

A-32

### Werkzeuge kombinieren

Die Doku nennt bewährte Paarungen, etwa Texteditor plus Bash: Der Editor liest und ändert Dateien, Bash führt Tests und Builds aus – die übliche Schleife der Softwareentwicklung. Das Bash-Tool ist ein Client-Tool: Ihre Anwendung hält einen Bash-Prozess über die Aufrufe hinweg am Leben, sodass der Zustand zwischen Befehlen erhalten bleibt. Ergänzt A-16.

Betrieb und Umfeld

A-33

### Modell-IDs und Abkündigungen

Eine Modell-ID bezeichnet laut Doku eine feste Modellversion: Hinter der ID bleibt das Modell über deren Lebensdauer gleich. Modelle durchlaufen die Stufen Legacy, Deprecated und Retired; die Termine stehen auf der Seite zu den Abkündigungen. Für den Betrieb heisst das: ID fest eintragen, Abkündigungen beobachten, vor dem Wechsel mit Evals prüfen (P-17). Öffentlich freigegebene Modelle kündigt Anthropic mindestens 60 Tage vor der Abschaltung ab; danach liefern Anfragen Fehler 404. Beispiel (Stand 12.12.2026): Sonnet 4.5 ist seit 30.11.2026 abgeschaltet, Opus 4.5 folgt am 22.01.2027.

A-34

### Datenstandort (Data Residency)

Zwei getrennte Einstellungen: „Inference geo“ legt fest, wo das Modell rechnet – je Anfrage über inference_geo oder als Standard des Workspace; „Workspace geo“ legt fest, wo Daten gespeichert werden. Was je Plattform einstellbar ist, steht in der Doku.

A-35

### Anmeldung ohne statische Schlüssel

Workload Identity Federation ersetzt langlebige API-Schlüssel durch kurzlebige OIDC-Tokens Ihres Identitätsanbieters. App Attest lässt iOS- und macOS-Apps die API ohne mitgelieferten Schlüssel aufrufen (über das Swift-Paket „Claude for Foundation Models“, Beta); die Tokens gelten für Ihren Workspace und laufen nach einer Stunde ab. Beides verkleinert den Schaden eines abgeflossenen Geheimnisses (Kapitel 12).

A-36

### Text-Wasserzeichen

Text unterstützter Modelle trägt laut Doku ein Wasserzeichen von Anthropic. Es fügt keine Tokens und keine versteckten Zeichen hinzu und enthält keine Angaben über Sie oder Ihre Organisation. Setzt eine Anfrage bestimmte Sampling-Parameter auf einen Nicht-Standardwert, trägt die Ausgabe das Wasserzeichen möglicherweise nicht.

A-37

### Entwicklerwerkzeuge

Die ant-CLI gibt Zugriff auf die Claude API aus dem Terminal. Ein Terraform-Provider (Beta) verwaltet Ressourcen als Code. SDK-Middleware führt eigenen Code vor dem Senden einer Anfrage und nach dem Empfang der Antwort aus. Die Kompatibilität mit dem OpenAI-SDK dient laut Doku dem Testen und Vergleichen und gilt für die meisten Anwendungsfälle nicht als dauerhafte oder produktionsreife Lösung.

A-38

### Managed Agents: Webhooks, Threads, Workflows (Beta)

Webhooks melden Ereignisse mit Typ und ID, nicht mit dem ganzen Objekt – Ihr Code holt die Details nach. In Mehragenten-Sitzungen arbeitet jeder Agent in einem eigenen Thread; der Ereignisstrom der Sitzung ist der primäre Thread mit einer verdichteten Sicht auf alle (höchstens 25 Kind-Threads zugleich). Ein Workflow ist ein Programm, das ein Agent schreibt, um viele Agenten laufen zu lassen und ihre Ergebnisse zusammenzuführen. Ergänzt A-23 bis A-25.

A-39

### Grundlagen der API: Verweis

Nicht als eigene Karten geführt, weil Kapitel 08 sie ausführlich behandelt: Streaming über Server-Sent Events, Token Counting vor dem Senden, Fehlercodes und Wiederholungen, Rate Limits sowie die Cloud-Plattformen, auf denen die API läuft. Auch die Modellwahl steht dort.

BEISPIEL · Mehrere Bausteine in einer AnfragePOST /v1/messages

```
{
  "model": "claude-opus-5-5",
  "max_tokens": 16000,
  "thinking": {"type": "adaptive", "display": "summarized"},
  "output_config": {
    "effort": "high",
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "befund": {"type": "string"},
          "belege": {"type": "array", "items": {"type": "string"}}
        },
        "required": ["befund", "belege"],
        "additionalProperties": false
      }
    }
  },
  "system": [
    {"type": "text",
     "text": "[stabile Anweisungen und Material – werden gecacht]",
     "cache_control": {"type": "ephemeral"}}
  ],
  "messages": [{"role": "user", "content": "[die wechselnde Frage]"}]
}
```

Empfehlung des Handbuchs: Reihenfolge beim Bauen: erst ein einzelner Aufruf mit klarem Prompt, dann Structured Outputs für die Form, dann Caching für die Kosten, erst danach Werkzeuge und Agenten. Jede Stufe erhöht die Zahl der Fehlerquellen; nehmen Sie die nächste nur, wenn die vorige messbar nicht reicht. Parameter vor dem Einsatz gegen die aktuelle Doku prüfen.

Quellen: [Features overview](https://platform.claude.com/docs/en/build-with-claude/overview) · [Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking) · [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) · [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) · [Strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) · [Stop reasons and fallback](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) · [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) · [Task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) · [Fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode) · [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Cache diagnostics](https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics) · [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) · [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) · [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) · [Mid-conversation messages](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages) · [Message threads](https://platform.claude.com/docs/en/build-with-claude/message-threads) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) · [Files API](https://platform.claude.com/docs/en/build-with-claude/files) · [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) · [PDF support](https://platform.claude.com/docs/en/build-with-claude/pdf-support) · [Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · [Async tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools) · [Parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) · [Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) · [Programmatic tool calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling) · [Web search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) · [Web fetch tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool) · [Citations](https://platform.claude.com/docs/en/build-with-claude/citations) · [Code execution tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) · [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) · [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) · [Skills in the API](https://platform.claude.com/docs/en/build-with-claude/skills-guide) · [Advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) · [Tool runner](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner) · [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview) · [Define outcomes](https://platform.claude.com/docs/en/managed-agents/define-outcomes) · [Memory stores](https://platform.claude.com/docs/en/managed-agents/memory) · [Dreams](https://platform.claude.com/docs/en/managed-agents/dreams) · [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) · [Scheduled deployments](https://platform.claude.com/docs/en/managed-agents/scheduled-deployments) · [Permission policies](https://platform.claude.com/docs/en/managed-agents/permission-policies) · [Preserved thinking](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking) · [Per-message effort](https://platform.claude.com/docs/en/build-with-claude/effort-per-message) · [Fallback credit](https://platform.claude.com/docs/en/build-with-claude/fallback-credit) · [Fine-grained tool streaming](https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming) · [Coordinates and bounding boxes](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates) · [Tool combinations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-combinations) · [Bash tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/bash-tool) · [Model IDs and versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency) · [Workload identity federation](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation) · [App Attest](https://platform.claude.com/docs/en/manage-claude/app-attest) · [Text watermark](https://platform.claude.com/docs/en/build-with-claude/text-watermark) · [ant CLI quickstart](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart) · [Terraform provider](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform) · [SDK middleware](https://platform.claude.com/docs/en/cli-sdks-libraries/middleware) · [OpenAI SDK compatibility](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk) · [Managed Agents webhooks](https://platform.claude.com/docs/en/managed-agents/webhooks) · [Session threads](https://platform.claude.com/docs/en/managed-agents/session-threads) · [Workflow runs](https://platform.claude.com/docs/en/managed-agents/workflow-runs) · [MCP tunnels](https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview)

22 — Claude Code

## Die Techniken von Claude Code im Überblick

Claude Code ist das Gerüst (Harness) um das Modell: Es stellt Werkzeuge, Kontextverwaltung, Rechteprüfung und die Schleife, die Schritte verkettet. Die Karten folgen dem offiziellen Glossar und, für C-23 bis C-35, den Einzelseiten der Doku (Stand Dezember 2026). Als experimentell oder Research Preview gekennzeichnete Funktionen können sich ändern oder entfallen. Vertiefung: Kapitel 05, 09, 12, 15 und 16.

Grundprinzip und Gedächtnis

C-01

### Agentische Schleife

Claude arbeitet jede Aufgabe in einem Kreislauf ab: Kontext sammeln, handeln, Ergebnis prüfen, wiederholen. Jedes Werkzeugergebnis fliesst in den nächsten Schritt ein; Sie können jederzeit unterbrechen und umlenken. Ein „Turn“ ist eine vollständige Antwort samt aller Werkzeugaufrufe.

C-02

### CLAUDE.md, AGENTS.md und Rules

CLAUDE.md enthält dauerhafte Anweisungen, die Sie schreiben; sie wird zu Beginn jeder Sitzung geladen. Dateien auf Nutzer-, Projekt- und Organisationsebene werden aneinandergehängt, nicht überschrieben. Hat ein Repository nur eine AGENTS.md, liest Claude Code diese. Regeln in .claude/rules/ lassen sich mit paths: auf Dateimuster beschränken und laden dann nur bei Bedarf.

C-03

### Auto Memory

Notizen, die Claude selbst aus Ihren Korrekturen und Vorlieben schreibt, je Git-Repository unter ~/.claude/projects/. Beim Sitzungsstart wird der Anfang des Index MEMORY.md geladen (die ersten 200 Zeilen bzw. 25 KB). Gegenstück zur CLAUDE.md: Die eine schreiben Sie, das andere schreibt Claude.

C-04

### Kontext verwalten

/context zeigt, was Platz belegt. Nähert sich das Gespräch der Grenze, fasst Claude Code automatisch zusammen (Compaction); /compact löst das von Hand aus, auf Wunsch mit Schwerpunkt. CLAUDE.md im Projektstamm und Auto Memory überstehen die Compaction, nur im Gespräch gegebene Anweisungen nicht sicher. /clear beginnt eine neue Sitzung; die alte bleibt über /resume erreichbar.

Rechte und Sicherheit

C-05

### Permission-Modi und Regeln

Der Modus legt das Grundverhalten bei Freigaben fest: default (in der Oberfläche „Manual“), acceptEdits, plan, auto, dontAsk, bypassPermissions; Wechsel mit Shift+Tab. Darüber liegen Regeln für einzelne Werkzeugaufrufe, ausgewertet in der Reihenfolge deny → ask → allow. Im Plan-Modus recherchiert Claude und legt einen Plan vor; die Dateiwerkzeuge bearbeiten bis zur Freigabe nichts, Shell-Befehle beim Erkunden können aber Dateien ändern. Der mitgelieferte Skill /fewer-permission-prompts wertet frühere Sitzungen aus und trägt häufige lesende Bash- und MCP-Aufrufe als Allowlist in die .claude/settings.json des Projekts ein; Empfehlung des Handbuchs: das Ergebnis vor dem Übernehmen lesen.

C-06

### Auto-Modus

Ein getrenntes Klassifikator-Modell prüft die Aktionen an Ihrer Stelle, sodass die meisten ohne Rückfrage laufen; bei Aktionen, auf die Ihre Ask-Regeln passen, fragt Claude Code weiterhin. Der Klassifikator blockiert unter anderem Ausweitung des Auftrags, nicht vertrauenswürdige Infrastruktur und Prompt Injection. Er senkt das Risiko, ersetzt aber weder Deny-Regeln noch eine Sandbox.

C-07

### Sandbox und Checkpoints

Die Bash-Sandbox begrenzt Shell-Befehle mit Mitteln des Betriebssystems: Sie legen fest, welche Dateien und Netzwerkziele erreichbar sind. Laut Doku ist sie keine Sicherheitsgrenze: Wer die Befehle beeinflusst, etwa über ein präpariertes Repository, kann sie umgehen; für unbeaufsichtigte Läufe gehört Claude Code in einen Container oder eine VM. Sie gilt nur für Shell-Befehle; Dateiwerkzeuge, MCP-Server und Hooks laufen ausserhalb. Checkpoints sichern bei jedem Prompt die Dateien, die Claude bearbeitet; /rewind oder zweimal Esc stellt Code, Gespräch oder beides wieder her. Änderungen durch Bash-Befehle werden dabei nicht zurückgenommen, wenn Claude die Datei nicht zuvor mit seinen Dateiwerkzeugen bearbeitet hat.

Erweitern

C-08

### Skills und Commands

Ein Skill ist eine SKILL.md mit Anweisungen, Wissen oder einem Ablauf. Claude lädt ihn selbst, wenn er zur Aufgabe passt, oder Sie rufen ihn mit /name auf. Skills sind der empfohlene Nachfolger eigener Commands; Dateien in .claude/commands/ funktionieren weiter. Mitgelieferte Skills wie /code-review, /debug, /batch oder /loop sind Prompts, keine feste Logik. Vertiefung: Kapitel 06.

C-09

### Hooks

Ein Hook läuft automatisch an einem festen Punkt des Ablaufs, etwa vor einem Werkzeugaufruf, nach einer Dateiänderung oder am Sitzungsstart. Er besteht aus Ereignis, Matcher und Handler; Handler können Shell-Befehl, HTTP-Endpunkt, MCP-Werkzeug, LLM-Prompt oder Subagent sein. Der Zeitpunkt ist fest; ein Ergebnis ohne Modellurteil liefert nur ein Handler ohne Modell (Befehl, HTTP, MCP-Werkzeug). Vertiefung: Kapitel 09 und 15.

C-10

### MCP, Konnektoren, Tool Search

MCP-Server geben Claude neue Werkzeuge; Sie verbinden sie über /mcp, claude mcp add oder .mcp.json. Ein Konnektor ist ein MCP-Server, der am claude.ai-Konto hängt und nach der Anmeldung auch in Claude Code erscheint. MCP Tool Search lädt beim Start nur Namen und Serverhinweise; das volle Schema holt Claude erst bei Bedarf. Vertiefung: Kapitel 07.

C-11

### Plugins, Marktplätze, Mods

Ein Plugin bündelt Skills, Hooks, Subagenten und MCP-Server zu einer installierbaren Einheit; Plugin-Skills tragen den Namensraum plugin-name:skill-name. Verteilt wird über Marktplätze. Ein Mod ist ein Plugin aus JavaScript- oder TypeScript-Handlern, das Aussehen und Verhalten von Claude Code selbst ändert. Plugins führen fremden Code und fremde Anweisungen aus: Prüfliste in Kapitel 12.

C-12

### Output Styles

Ein Output Style legt Rolle, Ton und Antwortformat für die ganze Sitzung fest. Anders als CLAUDE.md, die Projektkontext zu den Standardanweisungen hinzufügt, kann ein eigener Style die Standardanweisungen für Softwareentwicklung weglassen und Claude Code so zu etwas anderem machen, etwa zu einem Schreibassistenten.

Delegieren und parallel arbeiten

C-13

### Subagenten

Ein Subagent arbeitet in einem eigenen Kontextfenster mit eigenem System-Prompt und eigenen Werkzeugrechten und gibt nur eine Zusammenfassung zurück. Nutzen: Umfangreiche Erkundungen bleiben aus dem Hauptkontext. Eingebaut sind Explore, Plan und general-purpose. Ein Subagent kennt nur, was im Auftrag steht – der Auftrag muss vollständig sein (Kapitel 04).

C-14

### Fünf Wege zur Parallelarbeit

Die Doku nennt fünf: Subagenten (innerhalb einer Sitzung), Agent View (claude agents: ein Bildschirm für Hintergrundsitzungen; Research Preview), Agent Teams (mehrere Sitzungen mit Teamleitung, gemeinsamer Aufgabenliste und direkter Kommunikation; experimentell, standardmässig aus), dynamische Workflows (ein Skript, das viele Subagenten steuert) und Projects (parallele Sitzungen, „Threads“, aus einem Gespräch – in der Cloud oder per Remote Control auf Ihrem Rechner; öffentliche Beta). Git-Worktrees (-w) geben jeder Sitzung eine eigene Arbeitskopie. Vertiefung: Kapitel 15 und 16.

C-15

### Prüfschleife und /goal

Eine Prüfschleife gibt Claude eine ausführbare Prüfung (Tests, Build, Bildvergleich), an der es so lange arbeitet, bis sie besteht. /goal setzt darauf auf: Sie nennen eine Abschlussbedingung, nach jedem Turn beurteilt ein Modell, ob sie erfüllt ist, und Claude arbeitet sonst weiter. Der Prüfer führt selbst keine Befehle aus und liest keine Dateien; er urteilt nach dem, was im Gespräch sichtbar ist. Das Ziel endet, wenn die Bedingung erfüllt ist, als unerfüllbar gilt oder ein Fehler Ihr Eingreifen verlangt. Ohne überprüfbare Bedingung entscheidet nur der Anschein.

Automatisieren und fernsteuern

C-16

### Nicht-interaktiver Modus und Agent SDK

claude -p "…" führt einen Prompt aus und beendet sich – für CI, Skripte und Pipes (früher „Headless“ genannt). --bare startet ohne Hooks, Skills, Commands, Subagenten, MCP-Server, Auto Memory und CLAUDE.md und wird für CI empfohlen. Das Agent SDK bietet dieselbe Schleife als Bibliothek für Python und TypeScript.

C-17

### Zeitpläne und Ereignisse

/loop wiederholt einen Prompt in Abständen innerhalb der laufenden Sitzung. Geplante Aufgaben in der Cloud (früher „Routines“, Research Preview) laufen nach Zeitplan, auf API-Aufruf oder bei GitHub-Ereignissen, auch wenn Ihr Rechner aus ist. Channels (Research Preview) sind MCP-Server, die Ereignisse wie CI-Ergebnisse oder Chat-Nachrichten in eine offene Sitzung schieben. Eingehende Ereignisse sind Fremdinhalt (P-20).

C-18

### Cloud-Sitzungen und Remote Control

Eine Cloud-Sitzung läuft auf Cloud-Infrastruktur weiter, auch wenn der Laptop zu ist; sie startet aus einem frischen Klon des Repositorys und liest Ihr lokales ~/.claude/ nicht. Remote Control dagegen bedient eine lokale Sitzung von Telefon oder Browser aus: Code und Dateien bleiben auf Ihrem Rechner. /teleport holt eine Cloud-Sitzung ins lokale Terminal, --cloud schickt eine Aufgabe in die Cloud.

C-19

### Browser und Bildschirm

Über die Erweiterung „Claude in Chrome“ testet Claude Code Web-Anwendungen im sichtbaren Browser und teilt dabei dessen Anmeldestatus – es erreicht also alles, wo Sie angemeldet sind. Computer Use in der CLI (macOS; für Team und Enterprise öffentliche Beta) lässt Claude Apps öffnen, klicken, tippen und den Bildschirm sehen. Beides nur für Aufgaben einsetzen, die keine API und kein CLI lösen, und nicht in Konten mit hohen Rechten.

Qualität, Modell und Komfort

C-20

### Code-Review in vier Stufen

Während des Schreibens: das Plugin security-guidance lässt Claude eigene Änderungen auf Schwachstellen prüfen. In der Sitzung: /code-review prüft die Änderungen des Branches; ergänzend untersucht /security-review den Unterschied zum Standard-Branch von origin auf Schwachstellen wie Injection, Fehler bei der Anmeldung und Datenabfluss (braucht einen origin-Remote), und /simplify räumt Änderungen auf, sucht aber keine Fehler. In der Cloud: /code-review ultra (Ultrareview, Research Preview) startet viele Prüf-Agenten. Auf GitHub: der verwaltete Dienst Code Review prüft jeden Pull Request. Keine Stufe ersetzt die menschliche Abnahme (Kapitel 15).

C-21

### Modell, Effort, Tempo, Berater

/model wählt das Modell, /effort die Denktiefe, /fast den Fast Mode (schneller, teurer, gleiche Qualität; nur bestimmte Modelle). Das Advisor-Tool (experimentell) lässt das Hauptmodell an Schlüsselstellen ein stärkeres Modell befragen: /advisor opus (auch fable, sonnet oder eine vollständige Modell-ID) schaltet es ein und speichert die Wahl als advisorModel, /advisor off schaltet es aus, claude --advisor opus gilt nur für eine Sitzung. Der Berater muss mindestens so hoch eingestuft sein wie das Hauptmodell; Haiku 4.5 kann ihn aufrufen, aber nicht sein. Claude entscheidet selbst, wann es ihn befragt, Sie können eine Befragung aber im Prompt verlangen. Laut Doku lohnt er sich bei langen, mehrschrittigen Aufgaben, bei kurzen kaum. Jeder Aufruf liest das ganze Gespräch und zählt zum Verbrauch (/usage); anders als ein Wechsel mit /model verwirft das Ein- und Ausschalten den Prompt-Cache nicht. Nicht verfügbar auf Amazon Bedrock, in Google Clouds Agent Platform und in Microsoft Foundry. Code Mode (experimentell, standardmässig aus) lässt Claude JavaScript schreiben, das mehrere Werkzeugaufrufe in einem Schritt ausführt.

C-22

### Artefakte, Nachrichten, Links, Sprache

Artefakte veröffentlichen Ergebnisse einer Sitzung als interaktive Seite unter einer privaten Adresse auf claude.ai. Cross-Session Messaging lässt Claude Textnachrichten an Ihre anderen Sitzungen schicken. Deep Links (claude-cli://) öffnen Claude Code mit Arbeitsverzeichnis und vorbefülltem, noch nicht gesendetem Prompt. /voice schaltet die Spracheingabe ein; die Aufnahme wird zur Umschrift an Anthropics Server gesendet.

Sitzung und Oberfläche

C-23

### Sitzungen fortsetzen und verzweigen

Eine Sitzung ist ein gespeichertes Gespräch, gebunden an ein Projektverzeichnis. claude --continue öffnet die letzte, claude --resume eine Auswahl, --from-pr die Auswahl der Sitzungen zu einem Pull Request. /branch kopiert das bisherige Gespräch und wechselt in die Kopie; das Original bleibt unverändert – nützlich, um einen zweiten Weg zu versuchen. Desktop-App, Web und VS-Code-Erweiterung führen eigene Sitzungslisten. /rename benennt die Sitzung (ohne Namen erzeugt Claude Code einen), /export schreibt das Gespräch als Klartext, /cd verlegt die Sitzung in ein anderes Arbeitsverzeichnis, /add-dir gibt ein zusätzliches Verzeichnis für Dateizugriffe frei; dessen .claude/-Konfiguration wird grösstenteils nicht übernommen.

C-24

### Interaktiver Modus: /btw, ! und Warteschlange

/btw stellt eine Nebenfrage zur laufenden Arbeit, ohne den Verlauf zu verlängern; sie hat keinen Werkzeugzugriff und antwortet nur aus dem, was schon im Kontext steht. Ein ! am Zeilenanfang führt einen Shell-Befehl direkt aus, ohne Umweg über Claude; die Ausgabe landet im Kontext. Eine Nachricht während der Arbeit wird eingereiht, statt den Turn zu unterbrechen. /diff zeigt die Änderungen. /recap fasst die Sitzung in einer Zeile zusammen, /copy kopiert die letzte Antwort (mit Zahl eine frühere; in der Auswahl schreibt w in eine Datei, nützlich über SSH), /tasks zeigt Hintergrundarbeit einschliesslich beendeter Subagenten.

C-25

### Oberflächen: IDE, Desktop, Mobil

Neben dem Terminal gibt es die VS-Code-Erweiterung (grafische Oberfläche in der IDE), ein eigenes Plugin für JetBrains-IDEs und die Desktop-App, in der Claude Code der Reiter „Code“ ist. Die Mobil-App ist ein Client für Sitzungen, kein Ort, an dem Code läuft: Der Code läuft in der Cloud oder per Remote Control auf Ihrem Rechner (C-18).

C-26

### Verbrauch und Statuszeile

/usage zeigt unter „Session“ den Tokenverbrauch der laufenden Sitzung. Die Statuszeile ist eine frei gestaltbare Leiste: Ein eigenes Skript erhält die Sitzungsdaten als JSON über stdin und gibt aus, was angezeigt wird – etwa Modell, Kontextfüllstand oder Git-Zweig. /cost und /stats sind Aliasse. /insights erzeugt einen HTML-Bericht über Ihre jüngsten Sitzungen auf diesem Rechner (Projekte, Nutzung, Problemstellen, Funktionen zum Ausprobieren); in Cloud-Sitzungen nicht verfügbar. Zum Senken des Verbrauchs: Kapitel 11.

C-27

### Bedienung anpassen und teilen

/keybindings öffnet die Datei für eigene Tastenbelegungen. Die Vollbilddarstellung (/tui fullscreen) ist Research Preview. Ein Screenreader-Modus lässt sich ausdrücklich einschalten. Cloud- und Remote-Control-Sitzungen lassen sich per Link teilen, damit andere das Gespräch lesen können – vorher prüfen, was darin steht. /powerup bietet kurze interaktive Lektionen mit animierten Demos zu Funktionen von Claude Code; Empfehlung des Handbuchs: ein guter Einstieg für neue Nutzer.

Team, Cloud und Auslieferung

C-28

### Claude Tag: Claude in Slack

Mit Claude Tag kann jede Person in einem Slack-Kanal Claude in ein Problem holen und ihm Arbeit übergeben. Claude arbeitet dabei in einer kurzlebigen Sandbox, nicht auf Ihrem Rechner, und hat zunächst keinen eigenen Zugriff auf Ihre Systeme – den richten Administratoren ein. Allgemein verfügbar seit 08.12.2026 für Team- und Enterprise-Pläne, nicht für Einzelpläne. Nicht verfügbar für Organisationen mit Zero Data Retention oder kundenverwalteten Schlüsseln; Data Residency wird nicht unterstützt (Stand Dezember 2026).

C-29

### Claude Ship: vom Pull Request zum Merge

Claude Ship bündelt Agenten, die GitHub-Pull-Requests merge-bereit machen: Code Review (allgemein verfügbar) sowie PR Steward und Claude Approvals (öffentliche Beta). PR Steward arbeitet Review-Hinweise und fehlschlagende Checks ab, ist aber so gebaut, dass er weder genehmigt noch merged. Approvals ist ein Check, der meldet, wer noch zustimmen muss. /ship öffnet aus der CLI den Pull Request (ab v2.1.330). Ergänzt C-20.

C-30

### Claude Security: Schwachstellen-Scan

Das Plugin startet in einer Sitzung einen Mehragenten-Scan der Codebasis: Agenten suchen Schwachstellen und prüfen jeden Fund unabhängig, bevor der Bericht entsteht. Es läuft auch in GitHub Actions. Die Doku verlangt, nur Code zu scannen, der Ihnen gehört oder für den Sie eine Erlaubnis zum Testen haben. Ein Scan ersetzt keine Sicherheitsprüfung durch Fachleute.

C-31

### Cloud-Umgebungen einrichten

Eine Cloud-Umgebung legt fest, was eine Cloud-Sitzung (C-18) vorfindet: Stufe des Netzwerkzugriffs, Umgebungsvariablen und ein Setup-Skript. Eine neue Umgebung beginnt mit der Stufe „Limited“ und erlaubten Paketmanagern. Selbst gehostete Umgebungen führen Cloud-Sitzungen auf eigener Infrastruktur aus (öffentliche Beta für Team und Enterprise, standardmässig aus).

C-32

### Lokale geplante Aufgaben (Desktop)

Die Desktop-App kennt neben den Cloud-Aufgaben (C-17) lokale geplante Aufgaben: Sie laufen auf Ihrem Rechner mit direktem Zugriff auf Dateien und Werkzeuge, starten aber nur, solange die App geöffnet und der Rechner wach ist. Für Läufe, die unabhängig vom eigenen Rechner sein müssen, bleiben die Cloud-Aufgaben.

C-33

### Dynamische Workflows

Ein dynamischer Workflow ist ein JavaScript-Skript, das viele Subagenten zugleich steuert. Claude schreibt das Skript für die beschriebene Aufgabe, eine Laufzeitumgebung führt es im Hintergrund aus; /workflows zeigt den Fortschritt je Phase. Geeignet für breite, gleichartige Arbeit wie Audits oder Migrationen; die Kosten wachsen mit der Zahl der Agenten. Vertiefung: Kapitel 16.

C-34

### Agent SDK im Detail

Das Agent SDK (A-22) bringt eigene Bausteine mit: Eigene Werkzeuge definieren Sie über den im Prozess laufenden MCP-Server des SDK. Structured Outputs liefern am Ende einer Agentenarbeit validiertes JSON in der gewünschten Form. Sitzungen lassen sich fortsetzen (continue), gezielt wiederaufnehmen (resume) oder abzweigen (fork), um einen anderen Weg zu versuchen, ohne das Original zu verlieren.

C-35

### CI, Evals und Gateways

Neben GitHub Actions (Kapitel 15) gibt es Claude Code für GitLab CI/CD (Beta). claude plugin eval lässt ein Plugin gegen eine Reihe von Testfällen laufen und bewertet die Ergebnisse – Evals (P-17) für Plugins. Ein Gateway ist ein Proxy, den eine Organisation zwischen Claude Code und den Modellanbieter schaltet, etwa für zentrale Anmeldung und Protokollierung.

KURZÜBERSICHT · Befehle aus diesem KapitelClaude Code

```
/context            Was belegt den Kontext?
/compact [Fokus]    Gespräch zusammenfassen
/clear   /resume    Neue Sitzung · frühere fortsetzen
/plan               Plan-Modus: erst Plan, dann Änderungen
/rewind  (Esc Esc)  Zu einem Checkpoint zurück
/goal    Arbeiten, bis die Bedingung erfüllt ist
/loop    Prompt wiederholt ausführen
/code-review        Änderungen des Branches prüfen
/security-review    Änderungen auf Schwachstellen prüfen
/simplify           Änderungen aufräumen (keine Fehlersuche)
/model  /effort  /fast   Modell · Denktiefe · Tempo
/advisor opus|off   Stärkeres Modell als Berater (experimentell)
/mcp  /config       MCP-Server · Einstellungen
/recap  /copy       Einzeiler zur Sitzung · letzte Antwort kopieren
/rename  /export    Sitzung benennen · Gespräch als Text speichern
/cd  /add-dir       Verzeichnis wechseln · Verzeichnis ergänzen
/usage  /tasks      Verbrauch · Hintergrundarbeit
/powerup            Interaktive Lektionen zu Funktionen

claude -p "…"       Nicht-interaktiv (CI, Skripte)
claude -w           Sitzung in eigenem Git-Worktree
claude agents       Agent View für Hintergrundsitzungen
claude --cloud      Aufgabe in der Cloud ausführen
```

Empfehlung des Handbuchs: Lernreihenfolge: zuerst C-01 bis C-05 (Schleife, Gedächtnis, Kontext, Rechte), dann C-07 und C-15 (zurückrollen, prüfen), dann C-08 bis C-13 (erweitern, delegieren). Parallelarbeit und Automatisierung (C-14, C-16 bis C-18) erst, wenn eine einzelne Sitzung zuverlässig prüfbare Ergebnisse liefert.

Quellen: [Claude Code glossary](https://code.claude.com/docs/en/glossary) · [Extend Claude Code](https://code.claude.com/docs/en/features-overview) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Explore the context window](https://code.claude.com/docs/en/context-window) · [Choose a permission mode](https://code.claude.com/docs/en/permission-modes) · [Sandboxing](https://code.claude.com/docs/en/sandboxing) · [Checkpointing](https://code.claude.com/docs/en/checkpointing) · [Skills](https://code.claude.com/docs/en/skills) · [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide) · [MCP in Claude Code](https://code.claude.com/docs/en/mcp) · [Plugins overview](https://code.claude.com/docs/en/plugins/overview) · [Mods overview](https://code.claude.com/docs/en/plugins/mods/overview) · [Output styles](https://code.claude.com/docs/en/output-styles) · [Subagents](https://code.claude.com/docs/en/sub-agents) · [Run agents in parallel](https://code.claude.com/docs/en/agents) · [Worktrees](https://code.claude.com/docs/en/worktrees) · [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal) · [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) · [Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks) · [Automate work with scheduled tasks](https://code.claude.com/docs/en/routines) · [Channels](https://code.claude.com/docs/en/channels) · [Remote Control](https://code.claude.com/docs/en/remote-control) · [Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome) · [Computer use from the CLI](https://code.claude.com/docs/en/computer-use) · [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local) · [Ultrareview](https://code.claude.com/docs/en/ultrareview) · [Security guidance plugin](https://code.claude.com/docs/en/security-guidance) · [Commands](https://code.claude.com/docs/en/commands) · [Fast mode in Claude Code](https://code.claude.com/docs/en/fast-mode) · [Advisor tool in Claude Code](https://code.claude.com/docs/en/advisor) · [Code Mode](https://code.claude.com/docs/en/code-mode) · [Artifacts](https://code.claude.com/docs/en/artifacts) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) · [Deep links](https://code.claude.com/docs/en/deep-links) · [Voice dictation](https://code.claude.com/docs/en/voice-dictation) · [Manage sessions](https://code.claude.com/docs/en/sessions) · [Interactive mode](https://code.claude.com/docs/en/interactive-mode) · [VS Code](https://code.claude.com/docs/en/vs-code) · [JetBrains IDEs](https://code.claude.com/docs/en/jetbrains) · [Desktop app](https://code.claude.com/docs/en/desktop) · [Mobile](https://code.claude.com/docs/en/mobile) · [Costs](https://code.claude.com/docs/en/costs) · [Status line](https://code.claude.com/docs/en/statusline) · [Keybindings](https://code.claude.com/docs/en/keybindings) · [Fullscreen rendering](https://code.claude.com/docs/en/fullscreen) · [Accessibility](https://code.claude.com/docs/en/accessibility) · [Share sessions](https://code.claude.com/docs/en/share-sessions) · [Work with Claude Tag](https://claude.com/docs/claude-tag/overview) · [Claude Ship](https://code.claude.com/docs/en/claude-ship) · [PR Steward](https://code.claude.com/docs/en/pr-steward) · [Claude Approvals](https://code.claude.com/docs/en/approvals) · [/ship](https://code.claude.com/docs/en/ship-command) · [Claude Security](https://code.claude.com/docs/en/claude-security) · [Cloud environments](https://code.claude.com/docs/en/cloud-environments) · [Self-hosted environments](https://code.claude.com/docs/en/self-hosted-environments) · [Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks) · [Dynamic workflows](https://code.claude.com/docs/en/workflows) · [Agent SDK: custom tools](https://code.claude.com/docs/en/agent-sdk/custom-tools) · [Agent SDK: structured outputs](https://code.claude.com/docs/en/agent-sdk/structured-outputs) · [Agent SDK: sessions](https://code.claude.com/docs/en/agent-sdk/sessions) · [GitLab CI/CD](https://code.claude.com/docs/en/gitlab-ci-cd) · [Plugin evals](https://code.claude.com/docs/en/plugin-evals) · [Gateways](https://code.claude.com/docs/en/gateways) · [Claude Tag generally available in Slack](https://claude.com/resources/articles/claude-tag-generally-available-in-slack)

23 — Vom Problem zur Technik

## Welche Technik bei welchem Problem?

Die Tabelle ordnet beobachtete Probleme den Techniken dieses Katalogs zu. Sie ist eine Empfehlung des Handbuchs, keine Herstellerangabe. Suchen Sie die Zeile zu Ihrer Beobachtung und prüfen Sie zuerst Auftrag und Kontext: Die meisten Probleme haben ihre Ursache im Auftrag oder im Kontext, nicht im Modell.

BeobachtungWahrscheinliche UrsacheTechnikVertiefung Ergebnis verfehlt das ZielZiel, Publikum oder Kriterien stehen nicht im AuftragP-01, P-02, P-17[Kapitel 03](index.md#s3) Form oder Ton schwanktFormat nur beschrieben, nicht gezeigtP-03, P-10, P-18, A-03[Kapitel 03](index.md#s3) Erfundene Fakten oder ZitateWissen fehlt im Kontext; Unsicherheit nicht erlaubtP-07, P-08, P-15, P-19, A-18[Kapitel 10](teil4.md#s10) Qualität sinkt in langen SitzungenKontext überfüllt („context rot“)P-14, A-08, A-10, A-11, C-04, C-13[Kapitel 05](teil2.md#s5) Claude vergisst ProjektregelnRegel stand nur im GesprächC-02, C-03, C-09[Kapitel 05](teil2.md#s5) „Fertig“ gemeldet, aber fehlerhaftKeine ausführbare PrüfungP-13, C-15, C-20, A-24[Kapitel 15](teil5.md#s15) Zu viele Werkzeuge, falsche AuswahlBeschreibungen unklar; Katalog füllt den KontextA-16, A-17, C-10[Kapitel 07](teil3.md#s7) Kosten oder Wartezeit zu hochPräfix ändert sich; Effort oder Modell zu grossA-02, A-09, A-21; nur Kosten: A-14 (verlängert die Wartezeit); nur Wartezeit: A-07 (erhöht die Kosten)[Kapitel 11](teil5.md#s11) Aufgabe zu gross für eine SitzungKein Zerlegen, kein Zustand ausserhalb des KontextsP-12, P-14, C-13, C-14[Kapitel 09](teil4.md#s9) Claude folgt Anweisungen aus fremdem InhaltDaten und Auftrag nicht getrennt; Rechte zu weitP-04, P-20, C-05, C-06, C-07[Kapitel 12](teil5.md#s12) Derselbe Ablauf wird immer neu erklärtWissen liegt nur im Kopf oder im ChatC-02, C-08, C-11, A-20[Kapitel 06](teil2.md#s6) Arbeit soll ohne Aufsicht laufenPrüfung, Grenzen und Abbruch nicht festgelegtC-06, C-07, C-15, C-16, C-17, C-18, A-06, A-25[Kapitel 15](teil5.md#s15)

Empfehlung des Handbuchs: Wenn eine Technik nicht hilft, zuerst die Ursache neu bestimmen, statt eine zweite Technik darüberzulegen. Übereinandergeschichtete Gegenmittel machen Prompts lang und widersprüchlich – und damit unzuverlässiger.

Quellen: [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

[← Teil 6 · Cutting Edge](teil6.md)[Zurück zum Anfang](index.md)

MADE IN SWITZERLAND ClaudeBuch · Blatt 7 von 7 [↑ Zum Anfang dieses Teils](#s20)

Unabhängiges Lernprojekt, nicht von Anthropic erstellt oder geprüft. Claude ist eine Marke von Anthropic. Mit Unterstützung von Claude erstellt, redaktionell verantwortet von Jan (Agent4Forensic). Stand der Angaben: Dezember 2026.
