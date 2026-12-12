<!-- Quelle: https://claudebuch.pages.dev/fr/teil6 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PARTIE 6

# Cutting edge

L'état actuel de la technique, les skills les plus utilisés en détail, le Skill-Builder de ce manuel – et les sources primaires pour aller plus loin.

[16 Cutting edge](https://claudebuch.pages.dev/fr/teil6#s16)[17 Skills disséqués](https://claudebuch.pages.dev/fr/teil6#s17)[18 Skill-Builder](https://claudebuch.pages.dev/fr/teil6#s18)[19 Sources](https://claudebuch.pages.dev/fr/teil6#s19)

16 — Cutting edge

## Ce que les meilleurs projets font différemment aujourd'hui

Vérifié par rapport à la documentation et au blog technique d'Anthropic (état décembre 2026). Des évolutions clés qui distinguent une solution qui fonctionne d'une solution qui fonctionne de façon fiable et économique pendant des heures.

Radar 1 · Context engineering plutôt que simple prompting

Anthropic décrit le contexte comme un budget d'attention limité (terme original : « attention budget ») : plus le nombre de tokens augmente, plus la capacité à retrouver précisément une information diminue (Context Rot). L'objectif est le plus petit ensemble de tokens très pertinents – pas la plus grande fenêtre.

- Juste à temps : garder chemins et requêtes dans le contexte, ne charger les contenus via des outils qu'au besoin.

- Notes structurées : l'avancement dans des fichiers (to-do list, PROGRESS.md – chapitre 05) hors de la fenêtre.

- Sous-agents : recherche et travail détaillé isolés, seul le condensé revient.

Source : [Anthropic Engineering – Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

BRIQUES D'API

Compaction côté serveur

Résume les longs historiques – selon la doc, la stratégie principale pour les longues conversations.

Context Editing

Supprime automatiquement les anciens résultats d'outils (remplacés par un texte de substitution) et, sur demande, les anciens blocs de réflexion. Bêta.

Memory Tool

Mémoire à base de fichiers sur votre propre infrastructure. Combinée au context editing, 39 % de performance en plus par rapport à la baseline dans l'évaluation interne d'Anthropic sur la recherche agentique.

Sources : [Anthropic – Managing context](https://claude.com/blog/context-management) · [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)

Radar 2 · Advanced Tool Use

De nombreux outils sans surcharger le contexte – trois briques de l'API Claude :

Tool Search

Marquer les outils avec defer_loading ; Claude ne les recherche qu'au besoin. Rentable avec beaucoup d'outils ou de grandes définitions.

Programmatic Tool Calling

Claude écrit du code qui appelle des outils dans un conteneur et y traite les résultats intermédiaires – moins d'allers-retours et de tokens.

Tool Use Examples

Des exemples d'appels directement dans la définition d'outil montrent les bons paramètres.

Source : [Anthropic Engineering – Introducing advanced tool use](https://www.anthropic.com/research/advanced-tool-use)

Radar 3 · Exécution de code avec MCP

Les serveurs MCP sont présentés à l'agent comme une API de code plutôt que comme des appels d'outils directs. Il ne charge que les définitions nécessaires et filtre les données dans l'environnement d'exécution.

direct : 150 000 tokens

en code : 2 000 tokens

Exemple tiré de l'article d'Anthropic (−98,7 %). Contrepartie : le code d'agent exige une sandbox sécurisée avec limites et surveillance (chapitre 12).

Source : [Anthropic Engineering – Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)

Radar 4 · Harnais pour les longues exécutions

Chaque nouvelle session démarre sans mémoire, et la compaction seule ne suffit pas – dans l'original : « compaction isn’t sufficient ». La réponse d'Anthropic est une structure de rôles et d'artefacts :

INITIALISATEUR

Uniquement à la première session : crée init.sh, le fichier d'avancement claude-progress.txt, une liste de fonctionnalités en JSON (tout d'abord « failing ») et un premier commit Git.

TRAVAILLEUR

Lit le journal Git et l'avancement, prend la fonctionnalité ouverte la plus importante – toujours une seule –, teste de bout en bout et termine par un commit et une note d'avancement.

ÉVALUATEUR

D'après l'article suivant : un évaluateur séparé, réglé pour être sceptique, avec des critères concrets, est plus facile à calibrer qu'un générateur autocritique.

PASSATION

Des artefacts structurés (statut JSON, journal Git, notes) transportent le contexte vers la session suivante.

Évolution : planificateur → générateur → évaluateur a produit chez Anthropic des applications full-stack complètes lors d'exécutions autonomes de plusieurs heures. Règle empirique : une structure encode des hypothèses sur ce que le modèle ne sait pas faire seul – re-tester ces hypothèses à chaque génération de modèle.

Sources : [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) · [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) · [Harnessing Claude’s intelligence](https://claude.com/resources/articles/harnessing-claudes-intelligence)

Radar 5 · Autonomie avec sandbox

Claude Code intègre une sandbox Bash avec isolation des fichiers et du réseau au niveau du système d'exploitation : Seatbelt sous macOS, bubblewrap (+ socat) sous Linux et WSL2. Commande : /sandbox.

- Par défaut, écriture uniquement dans le répertoire de travail, un répertoire temporaire propre et les répertoires ajoutés explicitement ; nouveaux domaines seulement après validation.

- Selon Anthropic, environ 84 % de demandes d'autorisation en moins en usage interne.

- Isolation des fichiers et du réseau vont ensemble : sans isolation réseau, fuite de données ; sans isolation des fichiers, évasion. Selon la documentation, la sandbox Bash n'est pas pour autant une frontière de sécurité ; pour cela, conteneur ou VM.

- À partir de v2.1.341, la sandbox masque aux commandes shell les emplacements courants d'identifiants (p. ex. ~/.ssh, ~/.aws) ; à partir de v2.1.345, sandbox.autoAllowBashIfSandboxed n'approuve plus aucune commande en mode auto.

- C'est Claude Code qui applique les droits, pas le modèle – des instructions dans CLAUDE.md n'accordent aucun droit.

Sources : [Doc sandboxing](https://code.claude.com/docs/en/sandboxing) · [Doc sandbox reference](https://code.claude.com/docs/en/sandbox-reference) · [Anthropic – Claude Code sandboxing](https://www.anthropic.com/research/claude-code-sandboxing) · [Doc permissions](https://code.claude.com/docs/en/permissions)

Radar 6 · Partager et standardiser
- Agent Skills, un standard ouvert (agentskills.io) : le même format fonctionne d'un outil à l'autre. Le 22 octobre 2026, Anthropic a cédé le standard à l'Agentic AI Foundation (AAIF) de la Linux Foundation ; selon Anthropic, plus de 70 plateformes d'agents l'ont intégré.

- Plugins regroupent skills, sous-agents, hooks, serveurs MCP et LSP ; installation via des marketplaces avec /plugin. Lire le code source avant – les plugins apportent du code exécutable.

- Hooks ne sont plus seulement des commandes shell : aussi des endpoints HTTP, des appels d'outils MCP, des prompts LLM ou des sous-agents.

- Les sous-agents peuvent être dotés de leurs propres prompts, restrictions d'outils, modes de droits, hooks et skills.

- Guides de prompting par modèle : chaque génération de modèle a ses propres consignes (p. ex. calibrage de l'effort) – à lire avant de nouveaux projets.

Sources : [Agent Skills Specification](https://agentskills.io/specification) · [Anthropic – Donating Agent Skills to the AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) · [Doc plugins](https://code.claude.com/docs/en/plugins/manifest-reference) · [Doc hooks](https://code.claude.com/docs/en/hooks) · [Doc sous-agents](https://code.claude.com/docs/en/sub-agents) · [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### Nouveau au second semestre 2026

Vérifié par rapport à la documentation et au changelog de Claude Code, aux notes de version de la plateforme et au blog technique (état au 12 décembre 2026). Beaucoup de ces fonctions sont en Research Preview, en bêta ou expérimentales – vérifier la documentation liée avant de les utiliser.

Radar 7 · Handoff – quatre significations, un objectif

Dans Claude Code, « handoff » n'est pas une commande intégrée – la référence officielle des commandes ne contient aucun /handoff. Le terme apparaît avec quatre significations attestées. Point commun à toutes : le travail change de lieu, la mémoire ne suit que dans la mesure où vous la transmettez.

A · TRANSFÉRER LA SESSION

La même session change d'interface. Le changelog qualifie expressément de « hand-off » le passage en arrière-plan.

- Terminal → arrière-plan : ← sur un prompt vide ou /background (/bg); /fork copie dans une nouvelle session en arrière-plan. Vue d'ensemble : claude agents.

- Cloud → terminal : claude --teleport ou /teleport (/tp), depuis un checkout du même dépôt.

- Terminal → cloud : uniquement comme nouvelle session avec claude --cloud "tâche". Selon la documentation, le transfert dans la CLI est « one-way ». Dans l'app de bureau : menu de session « Continue in cloud ».

- Terminal → app de bureau : /desktop (alias /app).

- Continuer en local, piloter depuis le mobile : /remote-control (/rc). Le code et les fichiers restent sur votre machine.

B · DOCUMENT DE PASSATION

Un agent neuf prend le relais via un fichier. Anthropic décrit cela pour les longues exécutions comme « structured handoff » : état et prochaines étapes dans un artefact (voir Radar 4).

Disponible clé en main dans le skill handoff de Matt Pocock (dépôt mattpocock/skills). Selon SKILL.md :

- écrit dans le dossier temporaire ($TMPDIR, /tmp, %TEMP%), pas dans le projet,

- commence par la date et l'heure et avertit que les informations peuvent être périmées,

- propose des skills pour la session suivante, renvoie aux specs, issues et commits au lieu de les copier,

- caviarde les clés, mots de passe et données personnelles.

Invocable uniquement à la main (disable-model-invocation: true): /handoff but de la prochaine session. Nous n'avons pas vérifié si la commande porte un préfixe de plugin après une installation via plugin.

C · TRANSMETTRE UN CONSTAT

Cross-Session Messaging : Claude trouve vos autres sessions (ListAgents) et leur envoie du texte (SendMessage). La documentation cite comme cas d'usage « Hand over a finding ».

- Seul du texte est transmis, jamais l'historique ni les fichiers.

- Un message entrant ne peut rien autoriser, les commandes qu'il contient ne s'exécutent pas.

- Vérifier avec /list-agents; à partir de v2.1.224 (macOS/Linux) ou v2.1.234 (Windows).

D · LE MODÈLE PASSE LA MAIN (API)

Si un modèle refuse une requête, un modèle de repli peut prendre le relais. Un bloc fallback dans la réponse marque, selon la documentation, « the handoff » ; le champ model indique le modèle qui a répondu. Détails dans le Radar 12.

CE QUI SE PERD LORS DU TRANSFERT

- Arrière-plan : les commandes shell, les sous-agents en arrière-plan et les tâches /loop suivent. Claude doit y redémarrer les workflows dynamiques, les moniteurs prennent fin.

- Teleport : ce qui a déjà été compacté dans le cloud n'arrive que sous forme de résumé. Le terminal travaille sur sa propre copie.

- Continue in cloud : la conversation suit sous forme de résumé. La boîte de dialogue indique si les fichiers déménagent aussi.

- Prérequis : Teleport, le cloud et Remote Control nécessitent une connexion claude.ai. Remote Control ne fonctionne pas avec des clés API.

RÈGLES EMPIRIQUES DE CE MANUEL

- Contexte presque plein, tâche pas terminée : faire écrire un document de passation, le vérifier, puis /clear. Vous décidez ainsi vous-même de ce qui est conservé. Avec /compact, c'est le résumé qui décide.

- Longue exécution, le terminal doit se libérer : /background. La machine reste allumée et vous souhaitez intervenir depuis le mobile : /remote-control.

- Travail recevable en justice : ne pas laisser le document de passation seulement dans le dossier temporaire, mais le versionner avec horodatage dans le dossier de l'affaire et vérifier les informations par rapport à l'état réel avant de poursuivre le travail.

- Avec des données sensibles, éviter les sessions cloud (--cloud, « Continue in cloud ») : par défaut, elles tournent sur une infrastructure gérée par Anthropic, le dépôt y est cloné ou téléversé. Teleport ne fait que ramener une telle session.

claude plugin install mattpocock-skills@claude-plugins-official # ou via la CLI Skills : npx skills@latest add mattpocock/skills

Sources : [Commands](https://code.claude.com/docs/en/commands) · [Agent view](https://code.claude.com/docs/en/agent-view) · [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web) · [Desktop application](https://code.claude.com/docs/en/desktop) · [Remote Control](https://code.claude.com/docs/en/remote-control) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) · [Claude Code CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps) · [mattpocock/skills: handoff](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/handoff/SKILL.md) · [mattpocock/skills README](https://raw.githubusercontent.com/mattpocock/skills/main/README.md) · [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)

Radar 8 · Dynamic Workflows

Claude écrit un script JavaScript qui orchestre de nombreux sous-agents. Le runtime l'exécute en arrière-plan, votre session reste utilisable. La différence avec les sous-agents : c'est le script qui tient le plan, pas Claude étape par étape. Les résultats intermédiaires se trouvent dans des variables plutôt que dans la fenêtre de contexte.

- Quand : audits à l'échelle du dépôt, migrations sur des centaines de fichiers, recherche avec des sources recoupées, plans sous plusieurs angles.

- Démarrer : ultracode dans le prompt ou « use a workflow ». /effort ultracode laisse Claude décider lui-même pour chaque tâche d'une certaine ampleur.

- Inclus : /deep-research <question> – recouper les sources, les confronter, rapport avec preuves.

- Observer : /workflows (pause p, arrêt x, enregistrer s dans .claude/workflows/ dans le projet ou ~/.claude/workflows/ pour vous seul).

- Limites : par défaut jusqu'à 16 agents simultanés (moins avec peu de CPU), 1 000 appels agent() par exécution, pas de questions en cours d'exécution. L'avertissement « Large workflow » apparaît au-delà de 25 agents au total ou de 1,5 million de tokens estimés (pas avec ultracode actif) ; il ne freine pas l'exécution.

Recommandation : tester d'abord sur un petit extrait (un dossier au lieu du dépôt entier). Enregistrer les bonnes exécutions – l'orchestration devient alors lisible, versionnable et répétable. Désactiver : "disableWorkflows": true.

Sources : [Dynamic workflows](https://code.claude.com/docs/en/workflows) · [Commands](https://code.claude.com/docs/en/commands)

Radar 9 · Travailler en parallèle dans Claude Code

Les schémas du chapitre 09 disposent désormais d'outils concrets. La documentation cite cinq façons de traiter plusieurs tâches en même temps :

Les sous-agents

Tâche annexe dans son propre contexte, seul le résumé revient.

Agent View

claude agents, claude --bg "tâche". Les sessions en arrière-plan continuent même si vous fermez le terminal. Avant la première modification, la session passe dans son propre worktree sous .claude/worktrees/. Research Preview.

Agent Teams

Un lead avec des coéquipiers, une liste de tâches commune et des messages directs. Expérimental, à activer avec CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1. Pas d'isolation par worktree – répartir les fichiers.

Workflows

Un script tient le plan (Radar 8).

Projects

Une conversation continue sur claude.ai/code ou dans l'app de bureau. Claude lance un fil par tâche, qui tourne dans le cloud ou, si vous le souhaitez, sur votre machine via Remote Control. Bêta publique (Pro, Max, Ultra, Team, Enterprise).

Selon la documentation : commencer les équipes avec 3–5 coéquipiers, de préférence d'abord pour la recherche et la revue plutôt que pour l'implémentation en parallèle. Chaque session parallèle consomme ses propres tokens.

Sources : [Run agents in parallel](https://code.claude.com/docs/en/agents) · [Agent view](https://code.claude.com/docs/en/agent-view) · [Agent teams](https://code.claude.com/docs/en/agent-teams) · [Projects](https://code.claude.com/docs/en/claude-projects)

Radar 10 · Skills : nouvelles voies et nouveaux outils

- Skills via MCP (bêta depuis le 24 novembre 2026) : les serveurs MCP fournissent leurs propres skills. Depuis le même jour, les fonctions MCP Tasks (travail de longue durée) et Elicitation (questions du serveur à l'utilisateur) sont disponibles pour tous dans Claude. Dans Claude et dans Claude Code à partir de v2.1.331. Activé par défaut pour Pro, Max et Ultra, pour Team et Enterprise seulement après validation par un Owner. Des champs comme allowed-tools, hooks ou paths sont ignorés ici par Claude Code, les commandes ! ne s'exécutent pas.

- Faire le tri avec /skill-doctor: affiche le coût en contexte et l'utilisation de chaque skill. Chaque skill listé coûte du contexte à chaque tour, même inutilisé.

- Skills en arrière-plan : avec context: fork, un skill tourne comme sous-agent, par défaut en arrière-plan. background: false attend le résultat. Depuis v2.1.337, un skill en cours peut être basculé après coup en arrière-plan dans les sessions de bureau, cloud et Remote Control.

- Empiler : /skill-a /skill-b texte charge jusqu'à six skills à la fois (uniquement au prompt du terminal).

- API : Agent Skills et Skills API (/v1/skills) sont utilisables sans en-tête bêta depuis le 19 août 2026.

Recommandation : traiter les skills de serveurs MCP tiers comme des plugins – les lire avant la première validation. En mode auto, un classificateur décide sans lire le skill. En mode manuel et en mode acceptEdits, Claude Code demande ; « Allow this version » vaut jusqu'à ce que le serveur modifie les fichiers du skill. Si vous souhaitez être interrogé à chaque fois, définissez une règle ask comme Skill(mcp__docs__*).

Sources : [MCP servers now deliver skills](https://claude.com/changelog/mcp-servers-now-deliver-skills) · [Extend Claude with skills](https://code.claude.com/docs/en/skills) · [Claude Code: MCP](https://code.claude.com/docs/en/mcp) · [Commands](https://code.claude.com/docs/en/commands) · [Claude Code changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · [Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) · [Skills over MCP, Tasks and more](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)

Radar 11 · Mémoire en couches, Dreaming

Un article d'Anthropic du 6 novembre 2026 classe la mémoire des agents entre les sessions en une hiérarchie de quatre composants :

Contexte injecté – petit, se charge dans chaque session

Représentations – structurées, p. ex. un wiki avec liens

Notes – ce que Claude consigne pendant le travail

Transcriptions – journal consultable de toutes les étapes

- Dreaming : Claude réfléchit en arrière-plan sur les journaux, vérifie les notes par rapport aux transcriptions d'origine, corrige les erreurs et peut réorganiser les notes ou les promouvoir dans la couche injectée. Dans Claude Managed Agents depuis mai 2026, en Research Preview.

- Selon l'article : dire aux modèles actuels à quoi sert la mémoire, et non comment. Avec la règle fixe « ne noter que les échecs », Opus 5 et Opus 4.7 ont perdu une grande partie de l'avantage que leur apportait la mémoire.

- Selon l'article, la couche injectée doit rester petite : elle coûte des tokens, et une note erronée se retrouve dans chaque session.

Transposé à Claude Code (recommandation) : CLAUDE.md et MEMORY.md constituent la couche injectée. Les vérifier régulièrement avec /memory par rapport à l'état réel (voir chapitre 12).

Sources : [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) · [New in Claude Managed Agents](https://claude.com/blog/new-in-claude-managed-agents)

Radar 12 · Claude API & plateforme : ce qui a changé pour vos propres pipelines

REPLI EN CAS DE REFUS

Si un modèle s'interrompt avec stop_reason: "refusal" (catégories notamment cyber, bio), un modèle de repli configuré peut répondre. Côté serveur (bêta) : fallbacks="default" ou une liste de trois modèles au maximum, en-tête server-side-fallback-2026-07-01. Côté client via un middleware du SDK. Pas dans la Batch API, pas de repli côté serveur pour Haiku 5.5.

COMPACTION À LA DEMANDE

Depuis le 14 septembre 2026, le résumé côté serveur peut être déclenché de façon ciblée (paramètre compaction, en-tête bêta compact-2026-09-04). Complète le Radar 1.

SORTIS DE LA BÊTA

Le 19 août 2026 : Files API, Agent Skills et Skills API, outil Computer Use. S'y est ajouté un nouvel outil Browser Use (browser_toolset_20260801).

MODÈLES & SDK

Opus 5.5 (22 sept.), Sonnet 5.5 (28 sept.), Haiku 5.5 avec 1 million de tokens de contexte (7 oct.), Fable/Mythos 5.2 (9 nov.). Le 21 octobre 2026 sont arrivées la version d'API 2026-10-21 et de nouvelles versions majeures des SDK (p. ex. Python 2.0.0, TypeScript 1.0.0).

Recommandation pour le travail de forensique et de sécurité : selon la documentation, la catégorie cyber peut aussi toucher du travail de sécurité inoffensif (« Benign cybersecurity work can also trigger this category. », source : Refusals and fallback). Au lieu d'intercepter les refus à la main, configurer un repli vers un modèle qui traite la tâche – et consigner dans le journal quel modèle a produit chaque réponse (champ model). Avant de passer aux nouvelles versions majeures des SDK, tester vos propres scripts. Dans Claude Code, vous activez l'approche conseiller (chapitre 04) avec /advisor fable|opus|sonnet et vous la désactivez avec /advisor off .

Sources : [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) · [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) · [Claude Code commands](https://code.claude.com/docs/en/commands)

17 — Les skills les plus utilisés, disséqués

## Ce que les best-sellers font différemment

Nous avons examiné des skills fréquemment installés du registre ouvert skills.sh et un plugin de skills très utilisé pour Claude Code. Les chiffres proviennent de différents annuaires et dates (indiqués à chaque fois). Ils donnent des ordres de grandeur, pas un classement. Dans le classement de Skillselion (état au 11 déc. 2026, consulté le 12 déc. 2026), find-skills occupait la 1re place, grill-me la 6e et frontend-design la 13e. Skillselion est un classement tiers, donc une source secondaire. Tous les chiffres sont des instantanés datés et évoluent en permanence.

SKILL

AUTEUR

BUT

INSTALLATIONS

•

find-skills

Vercel Labs

Trouve, vérifie et installe d'autres skills

4 785 234 (skills.sh, 12 déc. 2026)

•

grill-me

Matt Pocock

Vous interroge sur un plan ou un design jusqu'à ce que tout soit clair

1 705 808 (skills.sh, 12 déc. 2026)

•

frontend-design

Anthropic

Un design d'interface original plutôt que le look IA uniforme

1 244 853 (skills.sh, 12 déc. 2026)

•

vercel-react-best-practices

Vercel

Jeu de règles priorisé pour React et Next.js

983 724 (skills.sh, 12 déc. 2026)

•

skill-creator

Anthropic

Concevoir, tester et améliorer des skills

460 125 (skills.sh, 12 déc. 2026)

•

Superpowers

Jesse Vincent (obra)

Plugin de skills méthodologiques : TDD, débogage, brainstorming, plans

1 009 371 installations du plugin (claude.com, déc. 2026)

•

stop-slop

Hardik Pandya

Supprime les formules creuses typiques de l'IA dans les textes

22 344 (skills.sh, 12 déc. 2026)

À noter : dans le classement de Skillselion du 11 déc. 2026, les dix skills les plus installés provenaient de seulement trois éditeurs – HeyGen (4), Matt Pocock (4) et Vercel Labs (2). Explication possible (appréciation du manuel) : des éditeurs connus et des dépôts regroupant plusieurs skills. stop-slop ne fait pas partie des skills les plus installés ; il figure ici pour sa technique. La popularité ne remplace pas pour autant la vérification : lire le SKILL.md et les scripts avant d'installer.

### Disséqué : quelle technique se cache derrière ?

### find-skills

Méta-skill

Au lieu d'improviser, le skill fait passer chaque question « comment faire X ? » par une procédure fixe : clarifier le besoin → consulter le classement → chercher via la CLI → vérifier la qualité → présenter des options → installer seulement après accord.

- Seuils explicites : nombre d'installations, éditeurs officiels, étoiles GitHub.

- Un humain décide avant chaque installation.

À reprendre : donner à l'agent une procédure de décision avec des critères mesurables plutôt qu'un vague « choisis le meilleur ».

### grill-me

Posture

Le skill inverse les rôles – ce n'est pas vous qui interrogez l'IA, c'est elle qui vous interroge jusqu'à une compréhension commune. Il parcourt l'arbre de décision branche par branche.

- Questions par séries : toutes les questions dont les préalables sont réglés, numérotées et accompagnées d'une réponse recommandée (version antérieure : une question à la fois).

- D'abord vérifier soi-même : l'agent établit lui-même les faits de l'environnement, dans la version actuelle via un sous-agent ; les décisions restent à l'utilisateur.

- Déclencheur : grill-me ne s'appelle qu'à la main et appelle le skill « grilling ».

Remarque (état au 6 déc. 2026) : grill-me ne contient plus que l'appel à « grilling » du même auteur. D'après le CHANGELOG du dépôt, « grilling » est passé d'une question à la fois à des séries de questions.

À reprendre : selon l'appréciation du manuel, un skill peut changer un comportement plutôt que fournir du savoir – une posture claire compte plus que la longueur.

### frontend-design

Anti-Defaults

Nomme concrètement les clichés qui trahissent les interfaces générées et exige des décisions conscientes et audacieuses. La version livrée avec Claude fonctionne en deux passes : établir un plan → le vérifier par rapport à la demande et à la liste de clichés → seulement ensuite construire.

- Catalogue négatif des looks standard typiques.

- Autocritique avant et après la construction.

À reprendre : indiquer quelle solution standard on ne veut pas – selon l'appréciation du manuel, cela complète efficacement la consigne positive sans la remplacer.

### vercel-react-best-practices

Catalogue de règles

70 règles en huit catégories (selon SKILL.md, état décembre 2026), triées par impact de CRITICAL à LOW, avec des préfixes comme async- ou bundle-. Chaque règle se trouve dans son propre fichier avec un exemple de code incorrect et un correct.

- SKILL.md comme index, les détails seulement au besoin.

- Priorité explicite : l'important d'abord.

À reprendre : le savoir spécialisé sous forme de règles individuelles priorisées avec exemple avant/après – idéal pour les conventions de votre équipe.

### skill-creator

Les skills comme logiciel

Guide à travers entretien, brouillon, requêtes de test et évaluation. Mesure si le skill améliore vraiment les résultats et optimise la description pour qu'il se déclenche au bon moment.

- Des evals plutôt que l'intuition.

- Optimisation du déclenchement comme étape à part entière.

À reprendre : traiter les skills comme du code – avec cas de test, mesure et versions.

### Superpowers

Portes strictes

Toute une méthode de travail sous forme de skills enchaînés : brainstorming → écrire le plan → exécuter le plan, plus TDD et débogage systématique. Les skills imposent des règles qu'on ne peut pas contourner par des arguments.

- Portes : voir d'abord le test échouer ; d'abord la cause, ensuite la correction ; après trois échecs, remettre en question l'architecture ; validation humaine avant la mise en œuvre.

- Règle anti-excuses, citation du skill TDD : « Violating the letter of the rules is violating the spirit of the rules. » (en substance : violer la lettre de la règle, c'est violer son esprit.)

- Skills obligatoires : un skill d'entrée exige de vérifier les skills adaptés avant chaque réponse.

À reprendre : là où la discipline compte, formuler les portes comme un ordre non négociable – avec justification.

### stop-slop

Liste noire

Une liste noire de formules typiques de l'IA – selon le README notamment introductions creuses, béquilles d'insistance, jargon d'entreprise, affirmations vagues et méta-commentaires –, placée dans references/phrases.md.

- Concret plutôt qu'abstrait : de vraies formules, pas une description de style.

- Fichier de référence garde le SKILL.md léger.

À reprendre : pour les questions de style, des exemples concrets fonctionnent mieux que des adjectifs comme « naturel » ou « concis ».

### Ce qu'aucun best-seller ne fait

Appréciation du manuel : tous ont un objectif étroitement délimité et une description avec des déclencheurs concrets. Ils répètent rarement des connaissances générales que Claude possède déjà. Les plus grands placent le savoir détaillé dans des fichiers séparés au lieu de tout mettre dans SKILL.md.

Sources de l'analyse : [vercel-labs/skills](https://github.com/vercel-labs/skills) · [mattpocock/skills](https://github.com/mattpocock/skills) · [anthropics/skills](https://github.com/anthropics/skills) · [vercel-react-best-practices (skills.sh)](https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices) · [obra/superpowers](https://github.com/obra/superpowers) · [claude.com/plugins/superpowers](https://claude.com/plugins/superpowers) · [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) · [Classement Skillselion](https://skillselion.com/leaderboard)

Fig. 17.1 · Huit motifs récurrents chez les best-sellers

M1 · FOCUS

Une tâche, un nom sans équivoque.

M2 · DÉCLENCHEUR

« À utiliser quand … » avec les formulations que les utilisateurs emploient vraiment.

M3 · POSTURE

Changer un comportement plutôt que fournir un lexique.

M4 · PORTES

Ordre fixe, conditions d'arrêt, validations.

M5 · CATALOGUE NÉGATIF

Nommer concrètement ce qu'il faut éviter.

M6 · INDEX + DÉTAILS

SKILL.md léger, savoir dans des fichiers de règles et de référence.

M7 · COMPOSITION

Les skills s'enchaînent ou trouvent d'autres skills.

M8 · TESTÉ

Tests de déclenchement, evals, tests sous pression avec des sous-agents.

MODÈLE · Plan best-seller pour vos propres skillsles huit motifs

```
---
name: [activite-en-deux-mots]
description: [Ce que fait le skill, une phrase]. À utiliser quand
  [vraies formulations, types de fichiers, situations]. Pas pour
  [délimitation].
---

# [Nom]

## Posture
[2–3 phrases : comment Claude se comporte ici et pourquoi.]

## Déroulement (l'ordre est obligatoire)
1. [Étape] – porte : [condition sans laquelle on ne continue pas]
2. [Étape] – en cas de doute : une question, puis attendre
3. [Étape de contrôle, p. ex. exécuter scripts/validate.py]
Arrêt après 3 échecs : signaler la cause, ne pas continuer à deviner.

## À éviter
Voir references/anti-patterns.md (exemples concrets).

## Règles par priorité
CRITICAL: references/rules/critical-*.md
HIGH:     references/rules/high-*.md

## Skills liés
En général ensuite : [autre-skill]

## Tests
evals/ : 5 requêtes qui doivent déclencher, 5 qui ne doivent pas.
```

18 — Le Skill-Builder ClaudeBuch

## Construire un skill par entretien : le Skill-Builder

L'ensemble de ce manuel sous forme de skill installable : claudbuch-skill-builder vous guide à travers un court entretien et construit exactement le skill dont vous avez besoin – avec déclencheurs, déroulement, portes, scripts, cas de test et instructions d'installation. Le cas échéant, il indique qu'un skill n'est pas l'outil approprié.

Fig. 18.1 · Les phases du Skill-Builder

0 · UN SKILL CONVIENT-IL ?

Ou plutôt prompt, préférences, CLAUDE.md, serveur MCP, sous-agent, hook, script ?

1 · EXPLORER

D'abord lire les fichiers, le code, l'historique et les skills existants, puis poser des questions.

2 · ENTRETIEN

3 questions max. par tour, 2–4 options de réponse chacune, généralement 3–5 tours.

3 · SKILL-BRIEF · PORTE

Fiche signalétique à confirmer. Sans votre accord, rien n'est construit.

4 · GÉNÉRER

SKILL.md, references/, scripts/, evals/ selon le plan de construction des best-sellers.

5 · VÉRIFIER · PORTE

Le script de validation et la liste de contrôle qualité doivent passer.

6 · LIVRER

Fichiers, ZIP, instructions d'installation pour votre environnement.

Blocs de questions A Problème & objectifB DéclencheursC Déroulement & degré de libertéD Connaissances & matérielE Outils, code, modèleF Qualité & styleG Sécurité & limitesH Environnement

Chaque étape du déroulement généré reçoit une étiquette : FIXED (s'exécute exactement ainsi, p. ex. quand la valeur probante compte), FREE (seulement des principes, Claude choisit le chemin) ou APPROVAL (s'arrêter et attendre votre validation). Cela met en œuvre la règle empirique du chapitre 04 : imposer le chemin là où c'est fragile ; sinon des principes.

Quatre langues

DE · DeutschDE-CH · Schweizer HochdeutschEN · EnglishFR · Français

Le skill détecte votre langue et mène l'entretien et rédige le skill généré dans cette langue. Pour l'allemand standard suisse, il écrit systématiquement « ss » au lieu de « ß ». Si la langue n'est pas claire, il demande une fois. Les questions se trouvent dans references/questions.md en allemand, anglais et français.

Télécharger

[Télécharger claudbuch-skill-builder.zip](https://claudebuch.pages.dev/downloads/claudbuch-skill-builder.zip) [Voir le dossier source sur GitHub →](https://github.com/Agent4Forensic/ClaudeBuch/tree/main/skills/claudbuch-skill-builder)

ZIP avec le dossier claudbuch-skill-builder/ au niveau supérieur – comme claude.ai l'attend pour le téléversement. Lisez SKILL.md et les deux scripts Python avant l'installation ; tous deux n'utilisent que la bibliothèque standard et ne modifient pas le dossier vérifié.

### Installer

Selon Anthropic, les skills personnalisés ne se synchronisent pas entre claude.ai et l'API. Claude Code (à partir de v2.1.273, connecté avec le même compte Claude) télécharge toutefois automatiquement les skills activés dans claude.ai vers ~/.claude/skills/synced/ – uniquement dans ce sens, pas en cas de connexion par clé API ni chez des fournisseurs cloud comme Amazon Bedrock. Là où cette synchronisation ne s'applique pas – par exemple sur l'API –, installez le skill là où vous l'utilisez.

A · claude.ai / application de bureauTéléverser le ZIP

- Prérequis : exécution de code activée. Pour les forfaits individuels, sous Settings > Capabilities (« Create and edit files ») ; pour Team activée par défaut, pour Enterprise un Owner doit activer dans les paramètres de l'organisation à la fois l'exécution de code et la création de fichiers, ainsi que les skills.

- Étape 1 : télécharger le ZIP ci-dessus (ne pas le décompresser).

- Étape 2 : ouvrir Customize > Skills, cliquer sur +, choisir Create skill puis Upload a skill, sélectionner le ZIP.

- Étape 3 : activer le skill dans la liste et le tester avec une phrase de départ ci-dessous.

Forfaits : le Help Center cite Free, Pro, Max, Ultra, Team et Enterprise ; la documentation de la plateforme cite pour les skills personnalisés Pro, Max, Ultra, Team et Enterprise. Pour Team et Enterprise, les Owners peuvent désactiver les skills personnalisés. Pour les téléversements, le Help Center indique une description de 200 caractères max., le guide plus récent sur claude.com/docs 1 024 caractères (comme la spécification Agent Skills). Par précaution, le Skill-Builder s'en tient à 200.

B · Claude Code, personneltous vos projets

```
# Linux / macOS – dans le dossier contenant le ZIP
mkdir -p ~/.claude/skills
unzip claudbuch-skill-builder.zip -d ~/.claude/skills/
# Résultat : ~/.claude/skills/claudbuch-skill-builder/SKILL.md

# Windows (PowerShell)
Expand-Archive claudbuch-skill-builder.zip `
  -DestinationPath "$HOME\.claude\skills"
```

Claude Code détecte les nouveaux skills dans la session en cours ; s'il n'apparaît pas, /reload-skills aide. Démarrer avec /claudbuch-skill-builder ou simplement avec une phrase comme « Je veux construire un skill ». Les skills personnels ne s'appliquent pas dans les sessions Cowork et cloud.

C · Claude Code, dans le projetpour toute l'équipe

```
# dans le dossier racine de votre dépôt
mkdir -p .claude/skills
unzip claudbuch-skill-builder.zip -d .claude/skills/
git add .claude/skills/claudbuch-skill-builder
git commit -m "Ajout du skill claudbuch-skill-builder"
```

Le skill se trouve alors sous .claude/skills/claudbuch-skill-builder/ et s'applique à toutes les sessions dans ce dépôt – quiconque le clone l'a aussi.

D · Skills CLI directement depuis GitHubnpx skills

```
# dans le projet actuel (.claude/skills/)
npx skills add Agent4Forensic/ClaudeBuch \
  --skill claudbuch-skill-builder -a claude-code

# global (~/.claude/skills/) : ajouter -g
# en alternative, indiquer directement le sous-dossier :
npx skills add https://github.com/Agent4Forensic/ClaudeBuch/tree/main/skills/claudbuch-skill-builder
```

La CLI de Vercel Labs nécessite Node.js, cherche les skills entre autres dans skills/<name>/SKILL.md et connaît Claude Code comme cible. C'est un logiciel tiers, pas d'Anthropic – à vérifier au préalable comme toute source d'installation.

Sources : [Use skills in Claude (Help Center)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [How to create custom skills (Help Center)](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Create custom skills](https://claude.com/docs/skills/how-to) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills) · [skills CLI: Commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) · [skills CLI: Supported agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · [skills CLI: Creating skills](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md)

### Comment l'utiliser

Une phrase sur le problème suffit. Idéalement juste après une session dans laquelle vous avez résolu la tâche avec Claude – le Skill-Builder distille alors le skill à partir du déroulement réel (astuce 04 du chapitre 06). Fournissez d'emblée fichiers, modèles et exemples de résultats : ce qu'il peut lire lui-même, il ne le demande pas.

PHRASES DE DÉPART · en quatre langues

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

Claude Code, directement :   /claudbuch-skill-builder
```

### Résultats obtenus

Résultat de l'entretien

- Examen préalable objectif : recommandation de prompt, préférences, CLAUDE.md, serveur MCP, sous-agent, hook ou script, si cela convient mieux.

- Skill-Brief à confirmer : but, non-objectifs, déclencheurs, étapes avec FIXED / FREE / APPROVAL, critères d'acceptation, limites, hypothèses.

- Dossier de skill prêt : SKILL.md avec un frontmatter conforme aux règles, references/, scripts/ pour les étapes déterministes.

- evals/evals.json: 5 requêtes qui doivent déclencher, 5 quasi-correspondances qui ne doivent pas, et au moins 3 tâches de test avec contrôles d'acceptation.

- Rapport de vérification issu du script de validation et de la liste de contrôle qualité (M1–M8, sécurité, Unslop).

- Instructions d'installation pour votre environnement, pour claude.ai avec le ZIP.

Contenu du dossier du skill

```
claudbuch-skill-builder/
├── LICENSE.txt              ← licence (CC BY-NC-ND 4.0)
├── SKILL.md                 ← posture, déroulement, portes
├── references/
│   ├── questions.md         ← banque de questions A–H, DE/EN/FR
│   ├── quality-checklist.md ← liste de contrôle avant sortie
│   ├── skill-template.md    ← plan de construction des best-sellers
│   └── install.md           ← installation par environnement
├── scripts/
│   ├── validate_skill.py    ← vérifie frontmatter & règles
│   └── package_skill.py     ← construit le ZIP à téléverser
└── evals/
    └── evals.json           ← tests de déclenchement propres
```

Recommandation : tester le skill généré dans une session neuve qui ne connaît pas l'entretien (astuce 08 du chapitre 06), et le versionner comme du code.

Règles pour name et description dans le script de validation : [Agent Skills Specification](https://agentskills.io/specification) · [Agent Skills overview (mots réservés, pas de balises XML)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [How to create custom skills (Help Center : 200 caractères pour les téléversements)](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Create custom skills (claude.com/docs : 1 024 caractères)](https://claude.com/docs/skills/how-to). Le déroulement de l'entretien, la banque de questions et la liste de contrôle sont des recommandations de ce manuel.

### Deuxième skill : le guide de travail ClaudeBuch

Le Skill Builder construit de nouveaux skills. Pour le travail quotidien, il existe un deuxième skill, léger : claudbuch-work-guide regroupe les règles de ce manuel sous forme d’instructions concises pour Claude, chacune avec un renvoi au chapitre. Il vérifie et améliore les prompts, propose le bon emplacement pour le contexte, aide pour les questions de modèle, d’outils et d’API, pour les workflows, les revues et une configuration sûre. Il ne contient aucun script, seulement du Markdown.

[Télécharger claudbuch-work-guide.zip](https://claudebuch.pages.dev/downloads/claudbuch-work-guide.zip)
- claude.ai : téléverser le ZIP comme décrit plus haut pour le Skill Builder.

- Claude Code : copier le dossier dans ~/.claude/skills/claudbuch-work-guide/ (personnel) ou .claude/skills/claudbuch-work-guide/ (projet).

- Démarrer : « Vérifie mon prompt selon le ClaudeBuch » ou « Comment organiser au mieux ce workflow ? »

Toutes les règles du skill sont des recommandations du manuel, pas des indications d’Anthropic. Les preuves figurent dans les chapitres concernés.

```
claudbuch-work-guide/
├── LICENSE.txt                  ← licence (CC BY-NC-ND 4.0)
├── SKILL.md                     ← déroulement, 16 règles clés
├── references/
│   ├── prompting.md             ← chapitres 01, 03, 04, 13, 14
│   ├── context-and-skills.md    ← chapitres 05, 06, 17
│   ├── models-tools-api.md      ← chapitres 02, 07, 08, 11
│   ├── orchestration-quality.md ← chapitres 09, 10, 15
│   └── security.md              ← chapitre 12
└── evals/
    └── evals.json               ← tâches de déclenchement et de test
```

19 — Sources & lectures complémentaires

## Sources primaires pour approfondir

Les produits évoluent rapidement. Vérifiez les détails dans la documentation actuelle avant de les utiliser.

### Prompting & contexte

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

- [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

- [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)

### Skills & outils

- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

- [Agent Skills Specification](https://agentskills.io/specification)

- [Advanced tool use](https://www.anthropic.com/research/advanced-tool-use)

- [Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)

### Agents & Claude Code

- [Harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

- [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps)

- [Sous-agents](https://code.claude.com/docs/en/sub-agents) · [Hooks](https://code.claude.com/docs/en/hooks)

- [Sandboxing](https://code.claude.com/docs/en/sandboxing)

### Modèles, motifs & outils

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (modèles d'orchestration)

- [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

- [Claude Fable 5.2 & Mythos 5.2](https://www.anthropic.com/news/claude-fable-and-mythos-5-2)

- [Doc MCP dans Claude Code](https://code.claude.com/docs/en/mcp)

- [Doc permissions](https://code.claude.com/docs/en/permissions)

- [Claude Code plugins](https://claude.com/blog/claude-code-plugins)

### Écosystème des skills

- [skills.sh – registre & classement](https://skills.sh)

- [anthropics/skills](https://github.com/anthropics/skills)

- [obra/superpowers](https://github.com/obra/superpowers)

- [mattpocock/skills](https://github.com/mattpocock/skills)

- [vercel-react-best-practices (skills.sh)](https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices)

[← Partie 5 · Exploitation & pratique](https://claudebuch.pages.dev/fr/teil5)[Suite : Partie 7 · Catalogue des techniques](https://claudebuch.pages.dev/fr/teil7)

MADE IN SWITZERLAND ClaudeBuch · Feuille 6 sur 7 [↑ Retour au début de cette partie](https://claudebuch.pages.dev/fr/teil6#s16)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
