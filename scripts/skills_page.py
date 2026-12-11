#!/usr/bin/env python3
"""Erzeugt den Skill-Katalog site/{de,en,fr}/skills.html aus den Daten in dieser Datei.

Inhalt der Seite:
  24  Katalog: empfehlenswerte Skill-Sammlungen auf GitHub, gruppiert, mit Stärken und Sternzahl
  25  Bedarfsfinder: Profile (z. B. Kommandozeile, Software-Entwicklung, Datenanalyse) mit
      Auswahl, Anweisung für Claude Code und Terminal-Befehl (ohne JavaScript, per :target)
  26  Installieren und automatisch nutzen, Prüfen vor der Installation, Entfernen

Pflege (siehe MAINTENANCE.md):
  1. Sternzahlen und Inhalte gegen die GitHub-Seiten prüfen, STARS_DATE anpassen.
  2. python3 scripts/skills_page.py
  3. python3 scripts/check_site.py --sync-de-ch && python3 scripts/site_meta.py && python3 scripts/check_site.py

Die Seiten nutzen Kopf und Fuß von teil7.html derselben Sprache als Vorlage.
"""
from __future__ import annotations

import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
LANGS = ["de", "en", "fr"]
GH = "https://github.com/"

STARS_DATE = {"de": "11. Dez. 2026", "en": "11 Dec 2026", "fr": "11 déc. 2026"}

# --------------------------------------------------------------------------- Texte
T = {
    "de": {
        "title": "Skill-Katalog",
        "tab": "Skill-Katalog",
        "kicker": "ANHANG",
        "lead": "Die empfehlenswertesten Skill-Sammlungen auf GitHub, nach Einsatzgebiet gruppiert – mit kurzer Einschätzung, Sternzahl und direktem Link. Darunter der Bedarfsfinder: Gebiet wählen, Auswahl ansehen, als Anweisung an Claude Code oder als Terminal-Befehl übernehmen.",
        "nav": ["24 Katalog", "25 Bedarfsfinder", "26 Installieren & nutzen"],
        "s24_lbl": "24 — Skill-Katalog",
        "s24_h": "Die besten Skills <br>nach Einsatzgebiet",
        "s24_p": "Ausgewählt nach Einschätzung des Handbuchs: Herausgeber (offizielle Teams zuerst), Verbreitung und ob die Skills eine klar umrissene Aufgabe gut lösen. Je Karte: was die Sammlung gut kann, einige enthaltene Skills und die Zahl der GitHub-Sterne. Sterne messen Beliebtheit, nicht Qualität oder Sicherheit – vor jeder Installation SKILL.md und Skripte lesen (Abschnitt 26).",
        "stars_note": "Sterne: GitHub, abgerufen am {d}; gerundet, wie GitHub sie anzeigt.",
        "contains": "Enthält u. a.",
        "open": "Auf GitHub ansehen",
        "s24_src": "Quellen: die verlinkten GitHub-Repositories (Inhalt und Sterne abgerufen am 11.12.2026) · ",
        "s24_src_link": "Verzeichnis claude-plugins-official (marketplace.json)",
        "s25_lbl": "25 — Bedarfsfinder",
        "s25_h": "Welche Skills <br>brauche ich wofür?",
        "s25_p": "Wählen Sie ein Einsatzgebiet. Sie sehen die empfohlene Auswahl als Liste, eine fertige Anweisung für Claude Code und den gleichwertigen Terminal-Befehl. Die Auswahl ist eine Empfehlung des Handbuchs; sie installiert nur die genannten Skills, nicht ganze Sammlungen.",
        "hint": "Noch kein Gebiet gewählt – oben auf eine Karte klicken.",
        "pick_lbl": "Auswahl",
        "why": "Wofür",
        "prompt_lbl": "Anweisung für Claude Code (kopieren und einfügen)",
        "term_lbl": "Oder im Terminal (Node.js nötig)",
        "back": "↑ Anderes Gebiet wählen",
        "s25_src": "Quellen: ",
        "s26_lbl": "26 — Installieren & automatisch nutzen",
        "s26_h": "Installieren, prüfen, <br>wieder entfernen",
        "s26_cards": [
            ("Automatisch genutzt", "Installierte Skills muss niemand aufrufen. Laut Doku: „Claude uses skills when relevant, or you can invoke one directly with <code>/skill-name</code>.“ (Claude nutzt Skills, wenn sie passen; von Hand per <code>/skill-name</code>.) Entscheidend ist die <code>description</code> im Frontmatter."),
            ("Benutzerweit installieren", "Der Schalter <code>-g</code> des Skills-CLI legt die Skills unter <code>~/.claude/skills/</code> ab. Laut Doku: „Personal skills are available across all your projects.“ (Persönliche Skills gelten in allen Projekten.) Ohne <code>-g</code> landen sie im Projekt unter <code>.claude/skills/</code>."),
            ("Vorher prüfen", "Skills können Skripte mitbringen, Plugins zusätzlich Hooks und MCP-Server. Empfehlung des Handbuchs: SKILL.md und Skripte vor der Installation lesen – die Anweisung oben lässt Claude genau das tun und auf Ihre Freigabe warten (siehe Kapitel 12 und 17)."),
            ("Wieder entfernen", "Einzelne Skills: <code>npx skills remove --global &lt;name&gt; -a claude-code</code>. Plugins aus einem Marketplace entfernt <code>/plugin uninstall</code> in Claude Code. Danach eine neue Sitzung starten."),
        ],
        "s26_plugin": "Alternative ohne Node.js: Viele Sammlungen sind auch als Plugin im offiziellen Verzeichnis <code>claude-plugins-official</code> enthalten (z. B. <code>superpowers</code>, <code>mattpocock-skills</code>, <code>expo</code>, <code>cloudflare</code>, <code>duckdb-skills</code>, <code>huggingface-skills</code>). Dann genügt im Terminal <code>claude plugin install superpowers@claude-plugins-official</code> – das installiert die ganze Sammlung, nicht nur eine Auswahl.",
        "s26_src": "Quellen: ",
        "src_names": ["Claude Code: Skills", "Claude Code: Discover plugins", "Skills-CLI: Befehle"],
        "prev": "← Teil 7 · Technikkatalog",
        "home": "Zurück zum Anfang",
        "sheet": "ClaudeBuch · Anhang Skill-Katalog",
        "top": "↑ Zum Anfang dieser Seite",
        "prompt": [
            "Installiere mir die folgenden Agent Skills für Claude Code, damit du sie künftig automatisch nutzt, wenn sie zur Aufgabe passen.",
            "",
            "1. Prüfe, ob Node.js mit npx verfügbar ist. Wenn nicht: sag es mir und brich ab.",
            "2. Lies vor der Installation je Skill die SKILL.md und mitgelieferte Skripte im GitHub-Repository. Fasse je Skill in einem Satz zusammen, was er tut und ob er Befehle ausführt oder ins Netz geht. Warte dann auf meine Freigabe.",
            "3. Installiere nach Freigabe benutzerweit (gilt in allen Projekten):",
            "{cmds}",
            "4. Prüfe, dass die Skills unter ~/.claude/skills/ liegen, und nenne mir je Skill eine typische Bitte, bei der du ihn von selbst verwendest.",
            "",
            "Auswahl:",
            "{list}",
        ],
        "term_head": "# Installiert benutzerweit nach ~/.claude/skills/ (gilt in allen Projekten)",
        "term_rm": "# Wieder entfernen:",
    },
    "en": {
        "title": "Skill Catalogue",
        "tab": "Skill Catalogue",
        "kicker": "APPENDIX",
        "lead": "The most recommendable skill collections on GitHub, grouped by area – each with a short assessment, star count and direct link. Below it, the needs finder: pick an area, review the selection, and take it as an instruction for Claude Code or as a terminal command.",
        "nav": ["24 Catalogue", "25 Needs finder", "26 Install & use"],
        "s24_lbl": "24 — Skill catalogue",
        "s24_h": "The best skills <br>by area",
        "s24_p": "Selected in this handbook's assessment: publisher (official teams first), adoption, and whether the skills solve a clearly defined task well. Each card shows what the collection does well, some of the skills it contains and its number of GitHub stars. Stars measure popularity, not quality or safety – read SKILL.md and any scripts before installing (section 26).",
        "stars_note": "Stars: GitHub, retrieved on {d}; rounded as GitHub displays them.",
        "contains": "Includes",
        "open": "View on GitHub",
        "s24_src": "Sources: the linked GitHub repositories (content and stars retrieved on 2026-12-11) · ",
        "s24_src_link": "claude-plugins-official directory (marketplace.json)",
        "s25_lbl": "25 — Needs finder",
        "s25_h": "Which skills <br>do I need for what?",
        "s25_p": "Choose an area. You will see the recommended selection as a list, a ready-made instruction for Claude Code and the equivalent terminal command. The selection is this handbook's recommendation; it installs only the skills named, not whole collections.",
        "hint": "No area chosen yet – click a card above.",
        "pick_lbl": "Selection",
        "why": "For",
        "prompt_lbl": "Instruction for Claude Code (copy and paste)",
        "term_lbl": "Or in the terminal (requires Node.js)",
        "back": "↑ Choose another area",
        "s25_src": "Sources: ",
        "s26_lbl": "26 — Install & use automatically",
        "s26_h": "Install, review, <br>remove again",
        "s26_cards": [
            ("Used automatically", "Nobody has to call installed skills. According to the docs: “Claude uses skills when relevant, or you can invoke one directly with <code>/skill-name</code>.” What matters is the <code>description</code> in the frontmatter."),
            ("Install for your user", "The skills CLI's <code>-g</code> switch places the skills in <code>~/.claude/skills/</code>. According to the docs: “Personal skills are available across all your projects.” Without <code>-g</code> they go into the project under <code>.claude/skills/</code>."),
            ("Review first", "Skills can bring scripts; plugins can also bring hooks and MCP servers. This handbook recommends reading SKILL.md and the scripts before installing – the instruction above has Claude do exactly that and wait for your approval (see chapters 12 and 17)."),
            ("Remove again", "Individual skills: <code>npx skills remove --global &lt;name&gt; -a claude-code</code>. Plugins from a marketplace are removed with <code>/plugin uninstall</code> in Claude Code. Then start a new session."),
        ],
        "s26_plugin": "Alternative without Node.js: many collections are also plugins in the official <code>claude-plugins-official</code> directory (e.g. <code>superpowers</code>, <code>mattpocock-skills</code>, <code>expo</code>, <code>cloudflare</code>, <code>duckdb-skills</code>, <code>huggingface-skills</code>). Then <code>claude plugin install superpowers@claude-plugins-official</code> in the terminal is enough – it installs the whole collection, not just a selection.",
        "s26_src": "Sources: ",
        "src_names": ["Claude Code: Skills", "Claude Code: Discover plugins", "Skills CLI: commands"],
        "prev": "← Part 7 · Technique Catalogue",
        "home": "Back to the start",
        "sheet": "ClaudeBuch · Appendix Skill Catalogue",
        "top": "↑ To the top of this page",
        "prompt": [
            "Install the following agent skills for Claude Code so that from now on you use them automatically whenever they fit the task.",
            "",
            "1. Check that Node.js with npx is available. If not, tell me and stop.",
            "2. Before installing, read each skill's SKILL.md and any bundled scripts in its GitHub repository. Summarise in one sentence per skill what it does and whether it runs commands or accesses the network. Then wait for my approval.",
            "3. After approval, install for my user (applies in all projects):",
            "{cmds}",
            "4. Check that the skills are in ~/.claude/skills/ and give me, per skill, a typical request for which you will use it on your own.",
            "",
            "Selection:",
            "{list}",
        ],
        "term_head": "# Installs for your user into ~/.claude/skills/ (applies in all projects)",
        "term_rm": "# Remove again:",
    },
    "fr": {
        "title": "Catalogue de skills",
        "tab": "Catalogue de skills",
        "kicker": "ANNEXE",
        "lead": "Les collections de skills les plus recommandables sur GitHub, regroupées par domaine – avec une brève appréciation, le nombre d’étoiles et un lien direct. En dessous, l’outil de choix : choisissez un domaine, consultez la sélection et reprenez-la comme instruction pour Claude Code ou comme commande de terminal.",
        "nav": ["24 Catalogue", "25 Outil de choix", "26 Installer & utiliser"],
        "s24_lbl": "24 — Catalogue de skills",
        "s24_h": "Les meilleurs skills <br>par domaine",
        "s24_p": "Sélection selon l’appréciation du manuel : éditeur (équipes officielles d’abord), diffusion et capacité des skills à bien résoudre une tâche clairement délimitée. Chaque carte indique ce que la collection fait bien, quelques skills qu’elle contient et son nombre d’étoiles GitHub. Les étoiles mesurent la popularité, pas la qualité ni la sécurité – lisez SKILL.md et les scripts avant toute installation (section 26).",
        "stars_note": "Étoiles : GitHub, consulté le {d} ; arrondies comme GitHub les affiche.",
        "contains": "Contient notamment",
        "open": "Voir sur GitHub",
        "s24_src": "Sources : les dépôts GitHub liés (contenu et étoiles consultés le 11/12/2026) · ",
        "s24_src_link": "Répertoire claude-plugins-official (marketplace.json)",
        "s25_lbl": "25 — Outil de choix",
        "s25_h": "De quels skills <br>ai-je besoin, et pour quoi ?",
        "s25_p": "Choisissez un domaine. Vous voyez la sélection recommandée sous forme de liste, une instruction prête à l’emploi pour Claude Code et la commande de terminal équivalente. La sélection est une recommandation du manuel ; elle n’installe que les skills cités, pas des collections entières.",
        "hint": "Aucun domaine choisi – cliquez sur une carte ci-dessus.",
        "pick_lbl": "Sélection",
        "why": "Pour",
        "prompt_lbl": "Instruction pour Claude Code (copier-coller)",
        "term_lbl": "Ou dans le terminal (Node.js requis)",
        "back": "↑ Choisir un autre domaine",
        "s25_src": "Sources : ",
        "s26_lbl": "26 — Installer & utiliser automatiquement",
        "s26_h": "Installer, vérifier, <br>désinstaller",
        "s26_cards": [
            ("Utilisés automatiquement", "Personne n’a besoin d’appeler les skills installés. Selon la documentation : « Claude uses skills when relevant, or you can invoke one directly with <code>/skill-name</code>. » (Claude utilise les skills quand ils sont pertinents ; à la main avec <code>/skill-name</code>.) La <code>description</code> du frontmatter est déterminante."),
            ("Installer pour l’utilisateur", "L’option <code>-g</code> du CLI skills place les skills dans <code>~/.claude/skills/</code>. Selon la documentation : « Personal skills are available across all your projects. » (Les skills personnels valent dans tous vos projets.) Sans <code>-g</code>, ils vont dans le projet sous <code>.claude/skills/</code>."),
            ("Vérifier avant", "Les skills peuvent apporter des scripts, les plugins aussi des hooks et des serveurs MCP. Le manuel recommande de lire SKILL.md et les scripts avant l’installation – l’instruction ci-dessus demande précisément cela à Claude et attend votre accord (voir chapitres 12 et 17)."),
            ("Désinstaller", "Skills individuels : <code>npx skills remove --global &lt;name&gt; -a claude-code</code>. Les plugins d’une marketplace se retirent avec <code>/plugin uninstall</code> dans Claude Code. Démarrez ensuite une nouvelle session."),
        ],
        "s26_plugin": "Alternative sans Node.js : beaucoup de collections existent aussi comme plugin dans le répertoire officiel <code>claude-plugins-official</code> (p. ex. <code>superpowers</code>, <code>mattpocock-skills</code>, <code>expo</code>, <code>cloudflare</code>, <code>duckdb-skills</code>, <code>huggingface-skills</code>). Il suffit alors de <code>claude plugin install superpowers@claude-plugins-official</code> dans le terminal – cela installe toute la collection, pas seulement une sélection.",
        "s26_src": "Sources : ",
        "src_names": ["Claude Code : Skills", "Claude Code : Discover plugins", "CLI skills : commandes"],
        "prev": "← Partie 7 · Catalogue des techniques",
        "home": "Retour au début",
        "sheet": "ClaudeBuch · Annexe Catalogue de skills",
        "top": "↑ Haut de cette page",
        "prompt": [
            "Installe-moi les agent skills suivants pour Claude Code, afin que tu les utilises désormais automatiquement quand ils conviennent à la tâche.",
            "",
            "1. Vérifie que Node.js avec npx est disponible. Sinon, dis-le-moi et arrête.",
            "2. Avant l’installation, lis pour chaque skill le SKILL.md et les scripts fournis dans le dépôt GitHub. Résume en une phrase par skill ce qu’il fait et s’il exécute des commandes ou accède au réseau. Attends ensuite mon accord.",
            "3. Après accord, installe pour mon utilisateur (valable dans tous les projets) :",
            "{cmds}",
            "4. Vérifie que les skills se trouvent dans ~/.claude/skills/ et donne-moi, pour chaque skill, une demande typique pour laquelle tu l’utiliseras de toi-même.",
            "",
            "Sélection :",
            "{list}",
        ],
        "term_head": "# Installe pour l’utilisateur dans ~/.claude/skills/ (valable dans tous les projets)",
        "term_rm": "# Désinstaller :",
    },
}

SOURCES = ["https://code.claude.com/docs/en/skills",
           "https://code.claude.com/docs/en/discover-plugins",
           "https://github.com/vercel-labs/skills/blob/main/docs/commands.md"]
MARKETPLACE = "https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json"

GROUPS = [
    ("anthropic", {"de": "Offiziell von Anthropic", "en": "Official from Anthropic", "fr": "Officiels d’Anthropic"}),
    ("method", {"de": "Arbeitsmethodik & Code-Qualität", "en": "Working method & code quality", "fr": "Méthode de travail & qualité du code"}),
    ("web", {"de": "Web, Frontend & Design", "en": "Web, frontend & design", "fr": "Web, frontend & design"}),
    ("mobile", {"de": "Mobile Apps", "en": "Mobile apps", "fr": "Applications mobiles"}),
    ("cloud", {"de": "Cloud, Infrastruktur & Datenbanken", "en": "Cloud, infrastructure & databases", "fr": "Cloud, infrastructure & bases de données"}),
    ("data", {"de": "Daten & Analyse", "en": "Data & analysis", "fr": "Données & analyse"}),
    ("science", {"de": "Forschung & KI-Modelle", "en": "Research & AI models", "fr": "Recherche & modèles d’IA"}),
    ("security", {"de": "Sicherheit", "en": "Security", "fr": "Sécurité"}),
    ("writing", {"de": "Schreiben, Wissen & Marketing", "en": "Writing, knowledge & marketing", "fr": "Rédaction, connaissances & marketing"}),
    ("media", {"de": "Automatisierung, Web-Daten & Video", "en": "Automation, web data & video", "fr": "Automatisation, données web & vidéo"}),
    ("dirs", {"de": "Verzeichnisse zum Weitersuchen", "en": "Directories for further searching", "fr": "Répertoires pour chercher plus loin"}),
]

# repo, Gruppe, Sterne (wie auf GitHub angezeigt, abgerufen am 11.12.2026), Beispiel-Skills, Beschreibung
REPOS = [
    ("anthropics/skills", "anthropic", "206.9k", ["docx", "pdf", "pptx", "xlsx", "skill-creator", "mcp-builder", "webapp-testing", "frontend-design"],
     {"de": "Die offiziellen Beispiel-Skills: Word-, PDF-, PowerPoint- und Excel-Dateien lesen und erzeugen, eigene Skills bauen und messen, MCP-Server entwerfen, Web-Apps mit Playwright testen.",
      "en": "The official example skills: read and create Word, PDF, PowerPoint and Excel files, build and measure your own skills, design MCP servers, test web apps with Playwright.",
      "fr": "Les skills d’exemple officiels : lire et créer des fichiers Word, PDF, PowerPoint et Excel, construire et mesurer ses propres skills, concevoir des serveurs MCP, tester des applications web avec Playwright."}),
    ("anthropics/knowledge-work-plugins", "anthropic", "37.9k", ["data", "engineering", "finance", "legal", "marketing", "sales"],
     {"de": "Rollen-Plugins für Wissensarbeit, laut Beschreibung vor allem für Cowork: u. a. Daten (Analyse, SQL, Statistik, Visualisierung), Engineering, Finanzen, Recht, Vertrieb und Marketing.",
      "en": "Role plugins for knowledge work, mainly for Cowork according to the description: including data (analysis, SQL, statistics, visualisation), engineering, finance, legal, sales and marketing.",
      "fr": "Plugins par rôle pour le travail intellectuel, surtout pour Cowork selon la description : notamment données (analyse, SQL, statistiques, visualisation), ingénierie, finance, juridique, ventes et marketing."}),
    ("mattpocock/skills", "method", "344.6k", ["grill-me", "handoff", "git-guardrails-claude-code", "setup-pre-commit", "wizard", "research"],
     {"de": "Skills aus der Praxis von Matt Pocock: Pläne im Interview schärfen (grill-me, Kapitel 17), Übergaben an neue Sitzungen, Git-Schutz per Hook, Pre-Commit-Prüfungen, Recherche in Primärquellen.",
      "en": "Skills from Matt Pocock’s practice: sharpen plans through interviews (grill-me, chapter 17), hand-offs to new sessions, git protection via hooks, pre-commit checks, research in primary sources.",
      "fr": "Skills tirés de la pratique de Matt Pocock : affiner des plans par entretien (grill-me, chapitre 17), passages de relais vers de nouvelles sessions, protection git par hook, contrôles pre-commit, recherche dans les sources primaires."}),
    ("obra/superpowers", "method", "336.1k", ["brainstorming", "writing-plans", "test-driven-development", "systematic-debugging", "verification-before-completion", "requesting-code-review"],
     {"de": "Eine ganze Entwicklungsmethodik als verkettete Skills: Brainstorming, Plan, Umsetzung mit Subagenten, testgetriebene Entwicklung, systematisches Debugging und Prüfung vor dem „fertig“ (Kapitel 17).",
      "en": "A complete development method as chained skills: brainstorming, plan, implementation with subagents, test-driven development, systematic debugging and verification before “done” (chapter 17).",
      "fr": "Toute une méthode de développement sous forme de skills enchaînés : brainstorming, plan, mise en œuvre avec des sous-agents, développement piloté par les tests, débogage systématique et vérification avant le « terminé » (chapitre 17)."}),
    ("garrytan/gstack", "method", "143.5k", ["careful", "guard", "design-review", "benchmark", "ci-audit"],
     {"de": "Werkzeugkasten, um agentisch geschriebenem Code vertrauen zu können: Review, QA, Schutz vor zerstörerischen Befehlen und Pull Requests (laut Repository-Beschreibung).",
      "en": "A toolkit for being able to trust agent-written code: review, QA, a guard against destructive commands, and pull requests (according to the repository description).",
      "fr": "Boîte à outils pour pouvoir faire confiance au code écrit par des agents : revue, QA, garde contre les commandes destructrices et pull requests (selon la description du dépôt)."}),
    ("wshobson/agents", "method", "43.4k", ["bash-defensive-patterns", "bats-testing-patterns", "shellcheck-configuration", "python-packaging"],
     {"de": "Große Sammlung von Plugins mit Agenten, Skills und Befehlen: Backend, Frontend, Tests, Shell-Skripte, Dokumentation, Git-Workflows und mehr.",
      "en": "A large collection of plugins with agents, skills and commands: backend, frontend, testing, shell scripts, documentation, git workflows and more.",
      "fr": "Grande collection de plugins avec agents, skills et commandes : backend, frontend, tests, scripts shell, documentation, workflows git et plus encore."}),
    ("jeffallan/claude-skills", "method", "12.7k", ["cli-developer", "code-reviewer", "debugging-wizard", "api-designer"],
     {"de": "Laut Repository 72 Spezialisten-Skills für Full-Stack-Entwicklung: von Sprachen und Frameworks über CLI-Werkzeuge bis zu API-Design und Code-Review.",
      "en": "72 specialist skills for full-stack development according to the repository: from languages and frameworks to CLI tools, API design and code review.",
      "fr": "72 skills spécialisés pour le développement full-stack selon le dépôt : des langages et frameworks aux outils CLI, à la conception d’API et à la revue de code."}),
    ("getsentry/skills", "method", "1.2k", ["code-review", "find-bugs", "commit", "pr-writer", "security-review"],
     {"de": "Die Skills des Sentry-Teams für den Entwickleralltag: Code-Review, Fehlersuche, Commits und PR-Texte, Sicherheits-Review, Prüfung von GitHub-Actions-Workflows.",
      "en": "The Sentry team’s skills for everyday development: code review, bug finding, commits and PR descriptions, security review, review of GitHub Actions workflows.",
      "fr": "Les skills de l’équipe Sentry pour le quotidien du développement : revue de code, recherche de bugs, commits et descriptions de PR, revue de sécurité, contrôle des workflows GitHub Actions."}),
    ("nextlevelbuilder/ui-ux-pro-max-skill", "web", "162.3k", ["ui-ux-pro-max", "design-system", "ui-styling"],
     {"de": "Design-Wissen für professionelle Oberflächen auf mehreren Plattformen: Stile, Farben, Typografie und Designsysteme.",
      "en": "Design knowledge for professional interfaces across platforms: styles, colours, typography and design systems.",
      "fr": "Savoir de design pour des interfaces professionnelles sur plusieurs plateformes : styles, couleurs, typographie et systèmes de design."}),
    ("pbakaus/impeccable", "web", "125.2k", ["impeccable", "audit"],
     {"de": "Design-Vokabular für Coding-Agenten: steuert und prüft Oberflächen und erkennt den KI-typischen Einheitslook.",
      "en": "A design vocabulary for coding agents: steers and reviews interfaces and detects the typical AI look.",
      "fr": "Vocabulaire de design pour agents de code : oriente et vérifie les interfaces et repère le look uniforme typique de l’IA."}),
    ("vercel-labs/agent-skills", "web", "35.8k", ["vercel-react-best-practices", "web-design-guidelines", "deploy-to-vercel"],
     {"de": "Vercels offizielle Skills: priorisierte Regeln für React und Next.js (Kapitel 17), Prüfung gegen Web-Interface-Richtlinien inklusive Barrierefreiheit, Deployment auf Vercel.",
      "en": "Vercel’s official skills: prioritised rules for React and Next.js (chapter 17), review against web interface guidelines including accessibility, deployment to Vercel.",
      "fr": "Les skills officiels de Vercel : règles priorisées pour React et Next.js (chapitre 17), contrôle selon des lignes directrices d’interface web y compris l’accessibilité, déploiement sur Vercel."}),
    ("stripe/ai", "web", "2.1k", ["stripe-best-practices", "stripe-docs", "stripe-implementation-planner"],
     {"de": "Offizielle Stripe-Skills: Zahlungen nach Best Practices planen und integrieren, in der Stripe-Doku nachschlagen.",
      "en": "Official Stripe skills: plan and integrate payments following best practices, look things up in the Stripe docs.",
      "fr": "Skills officiels de Stripe : planifier et intégrer des paiements selon les bonnes pratiques, consulter la documentation Stripe."}),
    ("expo/skills", "mobile", "4.4k", ["expo-router", "expo-native-ui", "expo-upgrade", "eas-update"],
     {"de": "Offizielle Expo-Skills für React-Native-Apps: Routing, native Oberflächen, Upgrades, Updates und Builds über EAS.",
      "en": "Official Expo skills for React Native apps: routing, native UI, upgrades, updates and builds via EAS.",
      "fr": "Skills officiels d’Expo pour les applications React Native : routage, interfaces natives, mises à niveau, mises à jour et builds via EAS."}),
    ("callstackincubator/agent-skills", "mobile", "1.7k", ["react-native-best-practices", "upgrading-react-native", "react-native-testing"],
     {"de": "React-Native-Skills von Callstack: Best Practices, Upgrades, Tests und Migration bestehender Apps.",
      "en": "React Native skills from Callstack: best practices, upgrades, testing and migration of existing apps.",
      "fr": "Skills React Native de Callstack : bonnes pratiques, mises à niveau, tests et migration d’applications existantes."}),
    ("cloudflare/skills", "cloud", "3.7k", ["workers-best-practices", "wrangler", "durable-objects", "agents-sdk"],
     {"de": "Offizielle Cloudflare-Skills: Workers, Durable Objects, Agents SDK und das Kommandozeilenwerkzeug Wrangler.",
      "en": "Official Cloudflare skills: Workers, Durable Objects, the Agents SDK and the Wrangler command-line tool.",
      "fr": "Skills officiels de Cloudflare : Workers, Durable Objects, Agents SDK et l’outil en ligne de commande Wrangler."}),
    ("microsoft/skills", "cloud", "3.3k", ["azure-ai-projects-py", "azure-advisor", "aks-troubleshooting"],
     {"de": "Skills von Microsoft für die Azure-SDKs (Python, .NET, TypeScript, Java) und Azure-Dienste; per <code>--list</code> die passenden auswählen.",
      "en": "Skills from Microsoft for the Azure SDKs (Python, .NET, TypeScript, Java) and Azure services; pick the right ones with <code>--list</code>.",
      "fr": "Skills de Microsoft pour les SDK Azure (Python, .NET, TypeScript, Java) et les services Azure ; choisir les bons avec <code>--list</code>."}),
    ("supabase/agent-skills", "cloud", "3.2k", ["supabase-postgres-best-practices", "supabase"],
     {"de": "Supabase-Skills, darunter Postgres-Best-Practices, die laut Beschreibung für Postgres überall gelten, nicht nur bei Supabase.",
      "en": "Supabase skills, including Postgres best practices that, according to the description, apply to Postgres anywhere, not just on Supabase.",
      "fr": "Skills Supabase, dont des bonnes pratiques Postgres valables, selon la description, pour Postgres partout, pas seulement chez Supabase."}),
    ("hashicorp/agent-skills", "cloud", "956", ["terraform-style-guide", "terraform-test", "refactor-module", "new-terraform-provider"],
     {"de": "HashiCorp-Skills für Terraform (Stil, Tests, Module, Provider-Entwicklung) und für Images mit Packer.",
      "en": "HashiCorp skills for Terraform (style, tests, modules, provider development) and for images with Packer.",
      "fr": "Skills HashiCorp pour Terraform (style, tests, modules, développement de providers) et pour les images avec Packer."}),
    ("dbt-labs/dbt-agent-skills", "data", "785", ["using-dbt-for-analytics-engineering", "running-dbt-commands", "adding-dbt-unit-test"],
     {"de": "Skills von dbt Labs für Analytics Engineering: Modelle bauen, dbt-Befehle ausführen, Unit-Tests, Semantic Layer und Migrationen.",
      "en": "Skills from dbt Labs for analytics engineering: build models, run dbt commands, unit tests, semantic layer and migrations.",
      "fr": "Skills de dbt Labs pour l’analytics engineering : construire des modèles, exécuter des commandes dbt, tests unitaires, couche sémantique et migrations."}),
    ("duckdb/duckdb-skills", "data", "631", ["read-file", "query", "convert-file", "attach-db"],
     {"de": "Offizielle DuckDB-Skills: Datendateien lesen, per SQL abfragen und umwandeln, Datenbanken anhängen – ohne Datenbankserver.",
      "en": "Official DuckDB skills: read data files, query and convert them with SQL, attach databases – without a database server.",
      "fr": "Skills officiels de DuckDB : lire des fichiers de données, les interroger et les convertir en SQL, attacher des bases – sans serveur de base de données."}),
    ("posit-dev/skills", "data", "587", ["r-tidyverse-style", "quarto-authoring", "r-testthat", "shiny-bslib"],
     {"de": "Skills von Posit für R und Python: Tidyverse-Stil, Pakete und Tests, Quarto-Dokumente und Shiny-Apps.",
      "en": "Skills from Posit for R and Python: tidyverse style, packages and tests, Quarto documents and Shiny apps.",
      "fr": "Skills de Posit pour R et Python : style tidyverse, paquets et tests, documents Quarto et applications Shiny."}),
    ("astronomer/agents", "data", "466", ["authoring-dags", "testing-dags", "debugging-dags", "migrating-airflow-2-to-3"],
     {"de": "Data Engineering mit Apache Airflow: DAGs schreiben, testen und debuggen, Datenherkunft (Lineage) verfolgen, auf Airflow 3 migrieren.",
      "en": "Data engineering with Apache Airflow: write, test and debug DAGs, trace lineage, migrate to Airflow 3.",
      "fr": "Data engineering avec Apache Airflow : écrire, tester et déboguer des DAG, suivre le lignage des données, migrer vers Airflow 3."}),
    ("K-Dense-AI/claude-scientific-skills", "science", "60.2k", ["exploratory-data-analysis", "statistical-analysis", "scikit-learn", "polars", "literature-review"],
     {"de": "Laut Repository 177 geprüfte Skills für die Forschung: Datenanalyse, Statistik, Machine Learning, Bioinformatik, Chemie und Literaturrecherche, mit über 100 Fachdatenbanken.",
      "en": "177 validated skills for research according to the repository: data analysis, statistics, machine learning, bioinformatics, chemistry and literature search, with over 100 scientific databases.",
      "fr": "177 skills validés pour la recherche selon le dépôt : analyse de données, statistiques, apprentissage automatique, bioinformatique, chimie et recherche bibliographique, avec plus de 100 bases scientifiques."}),
    ("huggingface/skills", "science", "11.5k", ["hf-cli", "huggingface-datasets", "trl-training", "transformers-js"],
     {"de": "Offizielle Hugging-Face-Skills: Modelle, Datensätze und Spaces nutzen, Modelle trainieren und bereitstellen.",
      "en": "Official Hugging Face skills: use models, datasets and Spaces, train and deploy models.",
      "fr": "Skills officiels de Hugging Face : utiliser modèles, jeux de données et Spaces, entraîner et déployer des modèles."}),
    ("langchain-ai/langchain-skills", "science", "1.4k", ["langchain-fundamentals", "langgraph-fundamentals", "langchain-rag"],
     {"de": "Skills zu LangChain, LangGraph und Deep Agents: Agenten bauen, RAG, Auswertung und Tracing.",
      "en": "Skills for LangChain, LangGraph and Deep Agents: build agents, RAG, evaluation and tracing.",
      "fr": "Skills pour LangChain, LangGraph et Deep Agents : construire des agents, RAG, évaluation et traçage."}),
    ("trailofbits/skills", "security", "8.8k", ["differential-review", "codeql", "entry-point-analyzer", "audit-context-building"],
     {"de": "Skills der Sicherheitsfirma Trail of Bits: Sicherheitsforschung, Schwachstellensuche (u. a. CodeQL, Fuzzing) und Audit-Abläufe.",
      "en": "Skills from the security firm Trail of Bits: security research, vulnerability detection (including CodeQL and fuzzing) and audit workflows.",
      "fr": "Skills de la société de sécurité Trail of Bits : recherche en sécurité, détection de vulnérabilités (notamment CodeQL, fuzzing) et processus d’audit."}),
    ("blader/humanizer", "writing", "79.3k", ["humanizer"],
     {"de": "Entfernt Merkmale KI-generierter Texte, damit sie natürlicher klingen.",
      "en": "Removes signs of AI-generated writing so that texts read more naturally.",
      "fr": "Supprime les marques des textes générés par IA pour qu’ils paraissent plus naturels."}),
    ("coreyhaines31/marketingskills", "writing", "65.7k", ["copywriting", "ai-seo", "cro", "analytics"],
     {"de": "Marketing-Skills: Werbetexte, SEO, Conversion-Optimierung, Analytics und Wachstum.",
      "en": "Marketing skills: copywriting, SEO, conversion rate optimisation, analytics and growth.",
      "fr": "Skills marketing : rédaction publicitaire, SEO, optimisation de la conversion, analytics et croissance."}),
    ("kepano/obsidian-skills", "writing", "58.0k", ["obsidian-markdown", "obsidian-bases", "json-canvas", "obsidian-cli", "defuddle"],
     {"de": "Skills vom Obsidian-Gründer: Obsidian-Markdown, Bases, JSON Canvas, die Obsidian-CLI und sauberes Markdown aus Webseiten.",
      "en": "Skills from Obsidian’s founder: Obsidian Markdown, Bases, JSON Canvas, the Obsidian CLI and clean Markdown from web pages.",
      "fr": "Skills du fondateur d’Obsidian : Markdown Obsidian, Bases, JSON Canvas, la CLI Obsidian et du Markdown propre à partir de pages web."}),
    ("hardikpandya/stop-slop", "writing", "19.6k", ["stop-slop"],
     {"de": "Entfernt typische KI-Floskeln aus Texten (in Kapitel 17 seziert).",
      "en": "Removes typical AI phrasing from texts (dissected in chapter 17).",
      "fr": "Supprime les tournures typiques de l’IA dans les textes (disséqué au chapitre 17)."}),
    ("heygen-com/hyperframes", "media", "98.5k", ["hyperframes", "hyperframes-cli"],
     {"de": "Videos aus HTML erzeugen und eigenes Material schneiden, gesteuert aus Claude Code (Open Source von HeyGen).",
      "en": "Create videos from HTML and edit your own footage, driven from Claude Code (open source from HeyGen).",
      "fr": "Créer des vidéos à partir de HTML et monter ses propres images, piloté depuis Claude Code (open source de HeyGen)."}),
    ("remotion-dev/skills", "media", "9.1k", ["remotion-best-practices", "remotion-render"],
     {"de": "Videos mit React programmieren und rendern (Remotion).",
      "en": "Program and render videos with React (Remotion).",
      "fr": "Programmer et rendre des vidéos avec React (Remotion)."}),
    ("czlonkowski/n8n-skills", "media", "6.8k", ["n8n-workflow-patterns", "n8n-node-configuration", "n8n-expression-syntax", "n8n-validation-expert"],
     {"de": "n8n-Workflows bauen und prüfen: Muster, Knoten, Ausdrücke und Validierung, zusammen mit dem n8n-MCP-Server.",
      "en": "Build and check n8n workflows: patterns, nodes, expressions and validation, together with the n8n MCP server.",
      "fr": "Construire et vérifier des workflows n8n : modèles, nœuds, expressions et validation, avec le serveur MCP n8n."}),
    ("firecrawl/cli", "media", "709", ["firecrawl-search", "firecrawl-scrape", "firecrawl-crawl"],
     {"de": "Websuche, Scraping und Crawling aus dem Terminal über den Dienst Firecrawl.",
      "en": "Web search, scraping and crawling from the terminal via the Firecrawl service.",
      "fr": "Recherche web, scraping et crawling depuis le terminal via le service Firecrawl."}),
    ("ComposioHQ/awesome-claude-skills", "dirs", "81.4k", [],
     {"de": "Kuratierte Liste von Claude-Skills, Ressourcen und Werkzeugen.",
      "en": "A curated list of Claude skills, resources and tools.",
      "fr": "Liste organisée de skills Claude, de ressources et d’outils."}),
    ("anthropics/claude-plugins-official", "dirs", "49.6k", ["superpowers", "expo", "cloudflare", "duckdb-skills"],
     {"de": "Offizielles, von Anthropic gepflegtes Verzeichnis von Claude-Code-Plugins; viele Sammlungen dieser Seite sind dort als Plugin enthalten (316 Einträge, Stand 11.12.2026).",
      "en": "The official directory of Claude Code plugins maintained by Anthropic; many collections on this page are included there as plugins (316 entries as of 2026-12-11).",
      "fr": "Répertoire officiel de plugins Claude Code, maintenu par Anthropic ; beaucoup de collections de cette page y figurent comme plugin (316 entrées au 11/12/2026)."}),
    ("vercel-labs/skills", "dirs", "43.2k", ["find-skills"],
     {"de": "Das Skills-CLI (<code>npx skills</code>), mit dem diese Seite installiert, und der Skill find-skills, der passende Skills sucht (Kapitel 17).",
      "en": "The skills CLI (<code>npx skills</code>) that this page uses for installation, and the find-skills skill that searches for suitable skills (chapter 17).",
      "fr": "Le CLI skills (<code>npx skills</code>) utilisé par cette page pour l’installation, et le skill find-skills qui cherche des skills adaptés (chapitre 17)."}),
    ("VoltAgent/awesome-agent-skills", "dirs", "38.0k", [],
     {"de": "Kuratierte Sammlung von laut Beschreibung über 1000 Skills offizieller Entwicklerteams und der Community.",
      "en": "A curated collection of, according to the description, over 1000 skills from official developer teams and the community.",
      "fr": "Collection organisée de plus de 1000 skills, selon la description, issus d’équipes officielles et de la communauté."}),
    ("travisvn/awesome-claude-skills", "dirs", "16.1k", [],
     {"de": "Kuratierte Liste von Claude-Skills und Werkzeugen, mit Schwerpunkt Claude Code.",
      "en": "A curated list of Claude skills and tools, with a focus on Claude Code.",
      "fr": "Liste organisée de skills et d’outils Claude, axée sur Claude Code."}),
]
REPO = {r[0]: r for r in REPOS}

# Bedarfsprofile: id, Titel, Erläuterung, [(repo, [skills], Zweck)]
PROFILES = [
    ("start", {"de": "Einstieg für alle", "en": "Starter for everyone", "fr": "Démarrage pour tous"},
     {"de": "Eine kleine Grundausstattung, die in fast jedem Projekt hilft: passende Skills finden, eigene bauen, Pläne klären, Ergebnisse prüfen.",
      "en": "A small basic kit that helps in almost every project: find suitable skills, build your own, clarify plans, verify results.",
      "fr": "Un petit équipement de base utile dans presque tout projet : trouver des skills adaptés, créer les siens, clarifier les plans, vérifier les résultats."},
     [("vercel-labs/skills", ["find-skills"], {"de": "weitere Skills finden", "en": "find more skills", "fr": "trouver d’autres skills"}),
      ("anthropics/skills", ["skill-creator"], {"de": "eigene Skills bauen und messen", "en": "build and measure your own skills", "fr": "créer et mesurer ses skills"}),
      ("mattpocock/skills", ["grill-me", "grilling"], {"de": "Pläne im Interview klären", "en": "clarify plans through interviews", "fr": "clarifier les plans par entretien"}),
      ("obra/superpowers", ["verification-before-completion"], {"de": "erst prüfen, dann „fertig“", "en": "verify before “done”", "fr": "vérifier avant « terminé »"})]),
    ("cli", {"de": "Kommandozeile & Skripte (CMD, PowerShell, Bash, CLI-Tools)", "en": "Command line & scripts (CMD, PowerShell, Bash, CLI tools)", "fr": "Ligne de commande & scripts (CMD, PowerShell, Bash, outils CLI)"},
     {"de": "Für Shell-Skripte und Kommandozeilenprogramme. Hinweis (Stand 11.12.2026): In den hier geprüften Sammlungen fand sich kein eigener Skill für CMD oder PowerShell; die Auswahl deckt Bash, CLI-Design, Tests und Debugging ab. Für Windows-Skripte lohnt ein eigener Skill mit dem Skill-Builder (Kapitel 18).",
      "en": "For shell scripts and command-line programs. Note (as of 2026-12-11): the collections reviewed here contained no dedicated skill for CMD or PowerShell; the selection covers Bash, CLI design, testing and debugging. For Windows scripts, consider your own skill built with the Skill Builder (chapter 18).",
      "fr": "Pour les scripts shell et les programmes en ligne de commande. Remarque (au 11/12/2026) : les collections examinées ici ne contenaient aucun skill dédié à CMD ou PowerShell ; la sélection couvre Bash, la conception de CLI, les tests et le débogage. Pour les scripts Windows, un skill propre créé avec le Skill Builder (chapitre 18) vaut la peine."},
     [("wshobson/agents", ["bash-defensive-patterns", "bats-testing-patterns", "shellcheck-configuration"], {"de": "robuste Bash-Skripte, Tests, ShellCheck", "en": "robust Bash scripts, tests, ShellCheck", "fr": "scripts Bash robustes, tests, ShellCheck"}),
      ("jeffallan/claude-skills", ["cli-developer"], {"de": "CLI-Design, Argumente, Shell-Vervollständigung", "en": "CLI design, arguments, shell completion", "fr": "conception de CLI, arguments, complétion shell"}),
      ("obra/superpowers", ["test-driven-development", "systematic-debugging"], {"de": "testgetrieben entwickeln, Fehler systematisch suchen", "en": "test-driven development, systematic debugging", "fr": "développement piloté par les tests, débogage systématique"}),
      ("mattpocock/skills", ["git-guardrails-claude-code", "wizard"], {"de": "gefährliche Git-Befehle blockieren, interaktive Bash-Assistenten", "en": "block dangerous git commands, interactive Bash wizards", "fr": "bloquer les commandes git dangereuses, assistants Bash interactifs"})]),
    ("software", {"de": "Software-Entwicklung", "en": "Software development", "fr": "Développement logiciel"},
     {"de": "Methodik von der Idee bis zum Merge: klären, planen, testgetrieben bauen, prüfen, Review und saubere Commits.",
      "en": "Method from idea to merge: clarify, plan, build test-first, verify, review and clean commits.",
      "fr": "Méthode de l’idée au merge : clarifier, planifier, construire en testant d’abord, vérifier, revue et commits propres."},
     [("obra/superpowers", ["brainstorming", "writing-plans", "executing-plans", "test-driven-development", "systematic-debugging", "requesting-code-review", "verification-before-completion"], {"de": "durchgängige Methodik mit harten Prüfpunkten", "en": "end-to-end method with hard checkpoints", "fr": "méthode complète avec points de contrôle stricts"}),
      ("mattpocock/skills", ["grill-me", "grilling", "handoff", "setup-pre-commit"], {"de": "Anforderungen klären, Übergaben, Pre-Commit-Prüfungen", "en": "clarify requirements, hand-offs, pre-commit checks", "fr": "clarifier les exigences, passages de relais, contrôles pre-commit"}),
      ("getsentry/skills", ["code-review", "find-bugs", "commit", "pr-writer"], {"de": "Review, Fehlersuche, Commits und PR-Texte", "en": "review, bug finding, commits and PR texts", "fr": "revue, recherche de bugs, commits et textes de PR"}),
      ("anthropics/skills", ["mcp-builder"], {"de": "eigene MCP-Server entwerfen", "en": "design your own MCP servers", "fr": "concevoir ses propres serveurs MCP"})]),
    ("web", {"de": "Web & Frontend", "en": "Web & frontend", "fr": "Web & frontend"},
     {"de": "Für Websites und Web-Apps: eigenständiges Design statt Einheitslook, React-Regeln, Barrierefreiheit und Tests im Browser.",
      "en": "For websites and web apps: distinctive design instead of the uniform look, React rules, accessibility and browser tests.",
      "fr": "Pour les sites et applications web : un design affirmé plutôt qu’un look uniforme, règles React, accessibilité et tests dans le navigateur."},
     [("anthropics/skills", ["frontend-design", "webapp-testing"], {"de": "Design-Richtung, Tests mit Playwright", "en": "design direction, tests with Playwright", "fr": "direction de design, tests avec Playwright"}),
      ("vercel-labs/agent-skills", ["vercel-react-best-practices", "web-design-guidelines"], {"de": "React/Next.js-Regeln, UI- und Barrierefreiheits-Review", "en": "React/Next.js rules, UI and accessibility review", "fr": "règles React/Next.js, revue UI et accessibilité"}),
      ("pbakaus/impeccable", ["impeccable"], {"de": "Design prüfen, KI-Einheitslook vermeiden", "en": "review design, avoid the AI look", "fr": "vérifier le design, éviter le look IA"}),
      ("nextlevelbuilder/ui-ux-pro-max-skill", ["ui-ux-pro-max"], {"de": "Stile, Farben, Typografie", "en": "styles, colours, typography", "fr": "styles, couleurs, typographie"})]),
    ("mobile", {"de": "Mobile Apps", "en": "Mobile apps", "fr": "Applications mobiles"},
     {"de": "Für Apps mit React Native und Expo: Navigation, native Oberflächen, Upgrades, Tests und Auslieferung.",
      "en": "For apps with React Native and Expo: navigation, native UI, upgrades, testing and delivery.",
      "fr": "Pour les applications React Native et Expo : navigation, interfaces natives, mises à niveau, tests et livraison."},
     [("expo/skills", ["expo-router", "expo-native-ui", "expo-upgrade", "eas-update"], {"de": "Expo-Routing, native UI, Upgrades, Updates", "en": "Expo routing, native UI, upgrades, updates", "fr": "routage Expo, UI native, mises à niveau, mises à jour"}),
      ("callstackincubator/agent-skills", ["react-native-best-practices", "upgrading-react-native", "react-native-testing"], {"de": "React-Native-Regeln, Upgrades, Tests", "en": "React Native rules, upgrades, tests", "fr": "règles React Native, mises à niveau, tests"})]),
    ("cloud", {"de": "Cloud & Infrastruktur", "en": "Cloud & infrastructure", "fr": "Cloud & infrastructure"},
     {"de": "Für Infrastruktur als Code und Serverless: Terraform, Cloudflare Workers und Postgres.",
      "en": "For infrastructure as code and serverless: Terraform, Cloudflare Workers and Postgres.",
      "fr": "Pour l’infrastructure as code et le serverless : Terraform, Cloudflare Workers et Postgres."},
     [("hashicorp/agent-skills", ["terraform-style-guide", "terraform-test", "refactor-module"], {"de": "Terraform-Stil, Tests, Module", "en": "Terraform style, tests, modules", "fr": "style Terraform, tests, modules"}),
      ("cloudflare/skills", ["workers-best-practices", "wrangler"], {"de": "Workers und Wrangler", "en": "Workers and Wrangler", "fr": "Workers et Wrangler"}),
      ("supabase/agent-skills", ["supabase-postgres-best-practices"], {"de": "Postgres-Schema, Abfragen, Indizes", "en": "Postgres schema, queries, indexes", "fr": "schéma Postgres, requêtes, index"})]),
    ("data", {"de": "Datenanalyse", "en": "Data analysis", "fr": "Analyse de données"},
     {"de": "Für Auswertungen von Tabellen und Datendateien: erkunden, abfragen, Statistik, Visualisierung und Excel.",
      "en": "For analysing tables and data files: explore, query, statistics, visualisation and Excel.",
      "fr": "Pour analyser des tableaux et des fichiers de données : explorer, interroger, statistiques, visualisation et Excel."},
     [("anthropics/knowledge-work-plugins", ["explore-data", "analyze", "sql-queries", "statistical-analysis", "data-visualization", "validate-data"], {"de": "Daten erkunden, SQL, Statistik, Diagramme, Plausibilität", "en": "explore data, SQL, statistics, charts, validation", "fr": "explorer les données, SQL, statistiques, graphiques, contrôle de plausibilité"}),
      ("duckdb/duckdb-skills", ["read-file", "query", "convert-file"], {"de": "CSV, Parquet und Co. direkt abfragen", "en": "query CSV, Parquet and the like directly", "fr": "interroger directement CSV, Parquet, etc."}),
      ("anthropics/skills", ["xlsx"], {"de": "Excel-Dateien lesen und erzeugen", "en": "read and create Excel files", "fr": "lire et créer des fichiers Excel"}),
      ("K-Dense-AI/claude-scientific-skills", ["exploratory-data-analysis", "polars", "seaborn"], {"de": "explorative Analyse mit Python", "en": "exploratory analysis with Python", "fr": "analyse exploratoire avec Python"})]),
    ("dataeng", {"de": "Data Engineering & Pipelines", "en": "Data engineering & pipelines", "fr": "Data engineering & pipelines"},
     {"de": "Für Datenmodelle und Pipelines: dbt, Apache Airflow, Postgres und DuckDB.",
      "en": "For data models and pipelines: dbt, Apache Airflow, Postgres and DuckDB.",
      "fr": "Pour les modèles de données et les pipelines : dbt, Apache Airflow, Postgres et DuckDB."},
     [("dbt-labs/dbt-agent-skills", ["using-dbt-for-analytics-engineering", "running-dbt-commands", "adding-dbt-unit-test"], {"de": "dbt-Modelle, Befehle, Unit-Tests", "en": "dbt models, commands, unit tests", "fr": "modèles dbt, commandes, tests unitaires"}),
      ("astronomer/agents", ["authoring-dags", "testing-dags", "debugging-dags"], {"de": "Airflow-DAGs schreiben, testen, debuggen", "en": "write, test, debug Airflow DAGs", "fr": "écrire, tester, déboguer des DAG Airflow"}),
      ("supabase/agent-skills", ["supabase-postgres-best-practices"], {"de": "Postgres-Best-Practices", "en": "Postgres best practices", "fr": "bonnes pratiques Postgres"}),
      ("duckdb/duckdb-skills", ["query", "attach-db"], {"de": "lokale Analyse-Datenbank", "en": "local analytics database", "fr": "base d’analyse locale"})]),
    ("science", {"de": "Forschung & KI-Modelle", "en": "Research & AI models", "fr": "Recherche & modèles d’IA"},
     {"de": "Für wissenschaftliches Arbeiten und eigene KI-Anwendungen: Literatur, Statistik, Machine Learning, Modelle trainieren, Agenten bauen.",
      "en": "For scientific work and your own AI applications: literature, statistics, machine learning, training models, building agents.",
      "fr": "Pour le travail scientifique et ses propres applications d’IA : littérature, statistiques, apprentissage automatique, entraînement de modèles, construction d’agents."},
     [("K-Dense-AI/claude-scientific-skills", ["literature-review", "scientific-writing", "statistical-analysis", "scikit-learn"], {"de": "Literatur, Schreiben, Statistik, ML", "en": "literature, writing, statistics, ML", "fr": "littérature, rédaction, statistiques, ML"}),
      ("huggingface/skills", ["hf-cli", "huggingface-datasets", "trl-training"], {"de": "Hugging Face nutzen, Modelle trainieren", "en": "use Hugging Face, train models", "fr": "utiliser Hugging Face, entraîner des modèles"}),
      ("langchain-ai/langchain-skills", ["langchain-fundamentals", "langgraph-fundamentals"], {"de": "Agenten mit LangChain und LangGraph", "en": "agents with LangChain and LangGraph", "fr": "agents avec LangChain et LangGraph"})]),
    ("security", {"de": "Sicherheit", "en": "Security", "fr": "Sécurité"},
     {"de": "Für Sicherheitsprüfungen von Code und Abläufen: Audits, Änderungs-Reviews, CodeQL, GitHub Actions und Schutz vor gefährlichen Befehlen.",
      "en": "For security reviews of code and workflows: audits, change reviews, CodeQL, GitHub Actions and protection against dangerous commands.",
      "fr": "Pour les contrôles de sécurité du code et des processus : audits, revues de modifications, CodeQL, GitHub Actions et protection contre les commandes dangereuses."},
     [("trailofbits/skills", ["differential-review", "codeql", "entry-point-analyzer", "audit-context-building"], {"de": "Audit, Änderungs-Review, CodeQL", "en": "audit, change review, CodeQL", "fr": "audit, revue de modifications, CodeQL"}),
      ("getsentry/skills", ["security-review", "gha-security-review"], {"de": "Sicherheits-Review, GitHub-Actions-Prüfung", "en": "security review, GitHub Actions review", "fr": "revue de sécurité, contrôle GitHub Actions"}),
      ("mattpocock/skills", ["git-guardrails-claude-code"], {"de": "gefährliche Git-Befehle blockieren", "en": "block dangerous git commands", "fr": "bloquer les commandes git dangereuses"})]),
    ("docs", {"de": "Dokumente & Schreiben", "en": "Documents & writing", "fr": "Documents & rédaction"},
     {"de": "Für Büroarbeit und Texte: Word, PDF, PowerPoint, Excel, gemeinsames Schreiben, natürlichere Texte und Notizen in Obsidian.",
      "en": "For office work and texts: Word, PDF, PowerPoint, Excel, co-writing, more natural texts and notes in Obsidian.",
      "fr": "Pour la bureautique et les textes : Word, PDF, PowerPoint, Excel, rédaction à plusieurs, textes plus naturels et notes dans Obsidian."},
     [("anthropics/skills", ["docx", "pdf", "pptx", "xlsx", "doc-coauthoring"], {"de": "Office-Dateien und PDF, gemeinsames Schreiben", "en": "Office files and PDF, co-writing", "fr": "fichiers Office et PDF, rédaction à plusieurs"}),
      ("blader/humanizer", ["humanizer"], {"de": "KI-Merkmale aus Texten entfernen", "en": "remove AI signs from texts", "fr": "retirer les marques d’IA des textes"}),
      ("hardikpandya/stop-slop", ["stop-slop"], {"de": "KI-Floskeln streichen", "en": "cut AI phrasing", "fr": "supprimer les tournures IA"}),
      ("kepano/obsidian-skills", ["obsidian-markdown", "obsidian-bases", "json-canvas"], {"de": "Notizen in Obsidian", "en": "notes in Obsidian", "fr": "notes dans Obsidian"})]),
    ("marketing", {"de": "Marketing, Video & Automatisierung", "en": "Marketing, video & automation", "fr": "Marketing, vidéo & automatisation"},
     {"de": "Für Inhalte und Abläufe: Texte und SEO, Videos aus Code, Workflows in n8n und Webdaten.",
      "en": "For content and processes: copy and SEO, videos from code, workflows in n8n and web data.",
      "fr": "Pour les contenus et les processus : textes et SEO, vidéos à partir de code, workflows n8n et données web."},
     [("coreyhaines31/marketingskills", ["copywriting", "ai-seo", "cro"], {"de": "Texte, SEO, Conversion", "en": "copy, SEO, conversion", "fr": "textes, SEO, conversion"}),
      ("remotion-dev/skills", ["remotion-best-practices"], {"de": "Videos mit React", "en": "videos with React", "fr": "vidéos avec React"}),
      ("czlonkowski/n8n-skills", ["n8n-workflow-patterns", "n8n-node-configuration"], {"de": "n8n-Workflows", "en": "n8n workflows", "fr": "workflows n8n"}),
      ("firecrawl/cli", ["firecrawl-search", "firecrawl-scrape"], {"de": "Webrecherche und Scraping", "en": "web research and scraping", "fr": "recherche web et scraping"})]),
]


# --------------------------------------------------------------------------- Hilfen
def e(s: str) -> str:
    return html.escape(s, quote=False)


def stars(raw: str, lang: str) -> str:
    if raw.endswith("k"):
        num = raw[:-1]
        return {"de": num.replace(".", ",") + " Tsd.", "en": raw, "fr": num.replace(".", ",") + " k"}[lang]
    return raw


def cmd(repo: str, skills: list[str]) -> str:
    sk = " ".join(f"--skill {s}" for s in skills)
    return f"npx skills add {repo} {sk} -g -a claude-code -y"


def chips(names: list[str]) -> str:
    return "".join(f'<span class="box" style="font-size: 11px; padding: 3px 7px">{e(n)}</span>' for n in names)


STYLE = """<style>
.skc{display:flex;flex-direction:column;gap:10px;padding:20px}
.skc .top{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.star{font-family:'JetBrains Mono',Consolas,monospace;font-size:12px;font-weight:600;background:#1B1B19;color:#F3F1EA;padding:3px 8px;border-radius:3px;white-space:nowrap}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.pick{display:block;text-decoration:none;color:#1B1B19;padding:16px 18px}
.pick:hover,.pick:focus-visible{background:#F6E3D9}
.prof{display:none;scroll-margin-top:16px;margin-top:40px;padding:28px}
.prof:target{display:block}
.finder:has(.prof:target) .hint{display:none}
.finder:has(.prof:target) .pick{opacity:.7}
.term{background:#1B1B19;color:#F3F1EA;padding:18px;border-radius:4px;overflow-x:auto;font-size:12.5px}
.cmds{white-space:pre;word-break:normal}
</style>
"""


def main_html(lang: str) -> str:
    t = T[lang]
    out = []

    # Einleitung
    out.append(f"""
<!-- INTRO -->
<section style="max-width: 1200px; margin: 0 auto; padding: 80px 32px 0; box-sizing: border-box">
<div style="margin-top: 24px; display: flex; flex-wrap: wrap; gap: 32px; align-items: flex-end">
<div style="flex: 1 1 560px; min-width: 0">
<p class="mono" style="font-size: 16px; font-weight: 600; color: #A8481F">{t['kicker']}</p>
<h1 style="margin: 8px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: clamp(44px, 6vw, 80px); line-height: .98; letter-spacing: -0.03em; font-weight: 700">{e(t['title'])}</h1>
<p style="font-size: 19px; line-height: 1.6; margin-top: 20px; max-width: 640px; color: #3A3832">{e(t['lead'])}</p>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 10px">""" + "".join(
        f'<a href="#s{24 + i}" class="box" style="text-decoration: none; color: #1B1B19; font-size: 13px; padding: 8px 12px">{e(n)}</a>'
        for i, n in enumerate(t["nav"])) + "</div>\n</div>\n</section>")

    # 24 Katalog
    out.append(f"""<!-- 24 -->
<section id="s24" class="sec">
<div style="display: flex; align-items: center; gap: 14px; margin-bottom: 18px"><span class="lbl">{e(t['s24_lbl'])}</span><span class="dim"></span></div>
<h2>{t['s24_h']}</h2>
<p style="font-size: 18px; line-height: 1.6; max-width: 820px; margin-top: 18px; color: #3A3832">{e(t['s24_p'])}</p>
<p class="mono" style="font-size: 12px; margin-top: 12px; color: #55524A">{e(t['stars_note'].format(d=STARS_DATE[lang]))}</p>""")
    for gid, gname in GROUPS:
        items = sorted([r for r in REPOS if r[1] == gid], key=lambda r: -starval(r[2]))
        out.append(f'<p class="lbl" style="margin-top: 44px; color: #1B1B19; font-weight: 600">{e(gname[lang])}</p>\n<div class="auto" style="margin-top: 16px">')
        for repo, _, st, hl, desc in items:
            owner, name = repo.split("/")
            ch = (f'<p class="mono" style="font-size: 11px; color: #55524A">{e(t["contains"])}:</p><div class="chips">{chips(hl)}</div>' if hl else "")
            out.append(f'<div class="card skc"><div class="top"><p class="mono" style="font-size: 12px; color: #A8481F; font-weight: 600">{e(owner)}</p> '
                       f'<span class="star" title="GitHub">★ {stars(st, lang)}</span></div>'
                       f'<h3 style="font-size: 17px">{e(name)}</h3>'
                       f'<p style="font-size: 14px; line-height: 1.55">{desc[lang]}</p>{ch}'
                       f'<a rel="noopener" href="{GH}{repo}" class="mono" style="font-size: 13px; margin-top: auto">{e(t["open"])} →</a></div>')
        out.append("</div>")
    out.append(f'<p style="font-size: 12px; line-height: 2.1; margin-top: 24px; color: #55524A">{e(t["s24_src"])}'
               f'<a rel="noopener" href="{MARKETPLACE}">{e(t["s24_src_link"])}</a></p>\n</section>')

    # 25 Bedarfsfinder
    out.append(f"""<!-- 25 -->
<section id="s25" class="sec finder">
<div style="display: flex; align-items: center; gap: 14px; margin-bottom: 18px"><span class="lbl">{e(t['s25_lbl'])}</span><span class="dim"></span></div>
<h2>{t['s25_h']}</h2>
<p style="font-size: 18px; line-height: 1.6; max-width: 820px; margin-top: 18px; color: #3A3832">{e(t['s25_p'])}</p>
<div id="gebiete" class="auto" style="margin-top: 32px">""")
    for i, (pid, title, _, entries) in enumerate(PROFILES, 1):
        n = sum(len(s) for _, s, _ in entries)
        out.append(f'<a href="#p-{pid}" class="card tab pick"><span class="mono" style="font-size: 12px; color: #A8481F; font-weight: 600">{i:02d} · {n} Skills</span> '
                   f'<span style="display: block; margin-top: 6px; font-family: \'Space Grotesk\', sans-serif; font-weight: 700; font-size: 17px; line-height: 1.25">{e(title[lang])}</span></a>')
    out.append(f'</div>\n<p class="hint mono" style="margin-top: 28px; font-size: 13px; color: #55524A; border-left: 3px solid #D97757; padding-left: 12px">{e(t["hint"])}</p>')
    for i, (pid, title, intro, entries) in enumerate(PROFILES, 1):
        cmds = [cmd(r, s) for r, s, _ in entries]
        allskills = [x for _, s, _ in entries for x in s]
        lst = "\n".join(f"- {r}: {', '.join(s)} ({why[lang]})" for r, s, why in entries)
        prompt = "\n".join(t["prompt"]).replace("{cmds}", "\n".join("   " + c for c in cmds)).replace("{list}", lst)
        term = "\n".join([t["term_head"]] + cmds + ["", t["term_rm"], "npx skills remove --global " + " ".join(allskills) + " -a claude-code"])
        out.append(f'<div id="p-{pid}" class="card prof">'
                   f'<p class="mono" style="font-size: 12px; color: #A8481F; font-weight: 600">{i:02d} · {e(t["pick_lbl"])}</p>'
                   f'<h3 style="margin-top: 6px; font-size: 26px">{e(title[lang])}</h3>'
                   f'<p style="font-size: 15px; line-height: 1.6; margin-top: 10px; max-width: 860px">{e(intro[lang])}</p>'
                   '<div class="auto" style="margin-top: 20px">')
        for repo, sk, why in entries:
            st = REPO[repo][2]
            out.append(f'<div class="card skc" style="box-shadow: 3px 3px 0 #1B1B19"><div class="top">'
                       f'<a rel="noopener" href="{GH}{repo}" class="mono" style="font-size: 13px; font-weight: 600">{e(repo)}</a> '
                       f'<span class="star">★ {stars(st, lang)}</span></div>'
                       f'<p style="font-size: 13px; line-height: 1.5"><b>{e(t["why"])}:</b> {e(why[lang])}</p><div class="chips">{chips(sk)}</div></div>')
        out.append('</div><div class="auto2" style="margin-top: 24px">'
                   f'<div><p class="lbl" style="color: #1B1B19; font-weight: 600">{e(t["prompt_lbl"])}</p><pre class="term" style="margin-top: 10px">{e(prompt)}</pre></div>'
                   f'<div><p class="lbl" style="color: #1B1B19; font-weight: 600">{e(t["term_lbl"])}</p><pre class="term cmds" style="margin-top: 10px">{e(term)}</pre></div>'
                   f'</div><p style="margin-top: 18px"><a href="#gebiete" class="mono" style="font-size: 13px">{e(t["back"])}</a></p></div>')
    out.append(f'<p style="font-size: 12px; line-height: 2.1; margin-top: 32px; color: #55524A">{e(t["s25_src"])}'
               f'<a rel="noopener" href="{SOURCES[2]}">{e(t["src_names"][2])}</a> · <a rel="noopener" href="{SOURCES[0]}">{e(t["src_names"][0])}</a></p>\n</section>')

    # 26 Installieren
    out.append(f"""<!-- 26 -->
<section id="s26" class="sec">
<div style="display: flex; align-items: center; gap: 14px; margin-bottom: 18px"><span class="lbl">{e(t['s26_lbl'])}</span><span class="dim"></span></div>
<h2>{t['s26_h']}</h2>
<div class="auto2" style="margin-top: 32px">""")
    for h, body in t["s26_cards"]:
        out.append(f'<div class="card" style="padding: 22px"><h3 style="font-size: 17px">{e(h)}</h3><p style="font-size: 14px; line-height: 1.6; margin-top: 8px">{body}</p></div>')
    out.append(f'</div>\n<p style="font-size: 15px; line-height: 1.6; margin-top: 28px; max-width: 860px; border-left: 3px solid #D97757; padding-left: 14px">{t["s26_plugin"]}</p>')
    out.append(f'<p style="font-size: 12px; line-height: 2.1; margin-top: 24px; color: #55524A">{e(t["s26_src"])}'
               + " · ".join(f'<a rel="noopener" href="{u}">{e(n)}</a>' for u, n in zip(SOURCES, t["src_names"]))
               + "</p>\n</section>\n")
    return "\n".join(out)


def selected_style() -> str:
    """Hebt die Karte des gewählten Gebiets hervor (ohne Skript, per :target)."""
    sel = ",".join(f'.finder:has(#p-{p[0]}:target) a[href="#p-{p[0]}"]' for p in PROFILES)
    return f"<style>{sel}{{opacity:1;background:#D97757}}</style>"


def starval(s: str) -> float:
    return float(s[:-1]) * 1000 if s.endswith("k") else float(s)


def build(lang: str) -> str:
    t = T[lang]
    doc = open(os.path.join(SITE, lang, "teil7.html"), encoding="utf-8").read()
    old_title = re.search(r"<title>(.*?)</title>", doc).group(1)
    part7 = old_title.split("–", 1)[1].strip()          # z. B. "Teil 7: Technikkatalog"
    doc = doc.replace(f"<title>{old_title}</title>", f"<title>ClaudeBuch – {e(t['title'])}</title>")
    # Kopf: aktueller Eintrag im Menü
    doc = re.sub(r'(<span class="sr">[^<]*</span><span>)[^<]*(</span></summary>)', lambda m: m.group(1) + e(t["tab"]) + m.group(2), doc, count=1)
    doc = doc.replace(' aria-current="page" style="font-size: 13px; color: #1B1B19; border: 1.5px solid #1B1B19; padding: 6px 10px; text-decoration: none; background: #D97757; font-weight: 600">',
                      ' style="font-size: 13px; color: #1B1B19; border: 1.5px solid #1B1B19; padding: 6px 10px; text-decoration: none; background: #FFFDF8">', 1)
    doc = re.sub(r'<a href="skills\.html" class="mono tab"[^>]*>',
                 '<a href="skills.html" class="mono tab" aria-current="page" style="font-size: 13px; color: #1B1B19; border: 1.5px solid #1B1B19; padding: 6px 10px; text-decoration: none; background: #D97757; font-weight: 600">', doc, count=1)
    # Sprachumschalter im Kopf
    doc = re.sub(r'href="\.\./(de|de-ch|en|fr)/teil7\.html"', r'href="../\1/skills.html"', doc)
    # Kapitelnavigation
    doc = re.sub(r'(<nav aria-label="[^"]*" style="max-width: 1200px; margin: 0 auto; padding: 14px 32px 14px;[^>]*>\n<span class="lbl"[^>]*>[^<]*</span>\n)(.*?)(</nav>)',
                 lambda m: m.group(1) + "".join(f'<a href="#s{24 + i}" class="mono" style="font-size: 13px; color: #1B1B19">{e(n)}</a>\n'
                                                for i, n in enumerate(t["nav"])) + m.group(3), doc, count=1, flags=re.S)
    # Inhalt
    doc = re.sub(r'(<main id="inhalt" tabindex="-1">\n).*?(</main>)', lambda m: m.group(1) + main_html(lang) + "\n" + m.group(2), doc, count=1, flags=re.S)
    # Fuß
    doc = re.sub(r'<a href="teil6\.html" class="card mono tab"([^>]*)>[^<]*</a>', lambda m: f'<a href="teil7.html" class="card mono tab"{m.group(1)}>{e(t["prev"])}</a>', doc, count=1)
    doc = re.sub(r'<span class="mono" style="font-size: 12px; color: #55524A">ClaudeBuch · [^<]*</span>',
                 f'<span class="mono" style="font-size: 12px; color: #55524A">{e(t["sheet"])}</span>', doc, count=1)
    doc = re.sub(r'<a href="#s20" class="mono" style="font-size: 12px">[^<]*</a>',
                 f'<a href="#s24" class="mono" style="font-size: 12px">{e(t["top"])}</a>', doc, count=1)
    # seitenspezifische Stile
    doc = doc.replace("<style>main code{overflow-wrap:anywhere}</style>", "<style>main code{overflow-wrap:anywhere}</style>\n" + STYLE.strip() + "\n" + selected_style(), 1)
    assert part7 and "skills.html" in doc
    return doc


def main() -> int:
    for lang in LANGS:
        src = os.path.join(SITE, lang, "teil7.html")
        if 'href="skills.html"' not in open(src, encoding="utf-8").read():
            sys.exit(f"{src}: Menüeintrag skills.html fehlt (zuerst ins Menü aller Seiten aufnehmen)")
        path = os.path.join(SITE, lang, "skills.html")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(build(lang))
        print(f"geschrieben: {os.path.relpath(path, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
