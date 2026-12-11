<!-- Quelle: https://claudebuch.pages.dev/fr/ · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

En développement

# Travailler avec Claude – du premier prompt à l’équipe d’agents.

Un manuel en sept parties et vingt-trois chapitres : comment Claude traite le contexte, comment formuler clairement, créer des skills et répartir des tâches entre plusieurs agents. Avec des diagrammes, des modèles à copier, un catalogue des techniques à consulter et des sources primaires.

[Commencer](https://claudebuch.pages.dev/fr/#grundgesetz) [Catalogue des techniques](https://claudebuch.pages.dev/fr/teil7)

RÈGLE DE BASE

Claude ne sait que ce qui figure dans son contexte. Toutes les techniques présentées sur cette page en sont des applications : fournir le bon contexte, au bon moment, dans la bonne quantité.

01 — Comprendre le modèle

## Ce qui se passe dans Claude

Claude est un modèle de langage doté d'une mémoire de travail limitée – la fenêtre de contexte. Tout ce qui influence une réponse doit y entrer : instructions système, votre prompt, fichiers, résultats d'outils, historique.

Fig. 1.1 · Anatomie de la fenêtre de contexte← limitée · tous les éléments partagent l’espace →

Système

Mémoire · CLAUDE.md

Métadonnées des skills

Historique · vos prompts

Fichiers · résultats d'outils

libre pour la réflexion + la réponse

CONSÉQUENCE 1

Ce qui n'est pas dans le contexte n'existe pas. Claude ne connaît votre projet, vos conventions et votre objectif que si vous les lui fournissez.

CONSÉQUENCE 2

Davantage de contexte n'est pas forcément mieux. Les informations superflues diluent l'attention – les longues sessions perdent en précision.

CONSÉQUENCE 3

Chaque nouvelle session démarre vide. Le savoir récurrent va dans la mémoire, CLAUDE.md, les projets ou les skills.

CONSÉQUENCE 4

Le savoir intégré s'arrête à la date d'entraînement. Pour le présent : recherche web, connecteurs ou vos propres fichiers.

Forces
- Lire et condenser de longs documents et bases de code

- Écrire, restructurer, traduire de façon structurée

- Planifier, écrire, déboguer, refactoriser du code

- Traiter de façon autonome des tâches en plusieurs étapes avec des outils

Connaître les faiblesses (appréciation du manuel)
- Peut sembler sûr de lui et pourtant se tromper

- Calcul mental exact – mieux vaut faire exécuter du code

- Les demandes floues sont complétées de façon plausible, mais fausse

- Sessions très longues : les premiers détails s'estompent

Ce qui en découle
- Toujours nommer explicitement l'objectif et le critère de réussite

- Exiger des preuves et des sources

- Déléguer calculs et vérifications aux outils

- Un contexte neuf et propre par tâche

Sources : [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) · [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)

02 — La boîte à outils

## Où travailler avec Claude – et pour quelles tâches

Un même modèle, trois environnements de travail. Le choix dépend de la tâche, non de l’habitude.

### Claude App

WEB · DESKTOP · MOBILE

Pour réfléchir, écrire, rechercher et obtenir des résultats finis.

- Projets – fichiers fixes + instructions par thème

- Mémoire – préférences d'une session à l'autre

- Artifacts – documents, pages, designs à partager

- Connecteurs – mail, agenda, Drive, Notion …

- Skills – savoir spécialisé réutilisable

### Claude Code

TERMINAL · IDE · WEB

Travail agentique directement dans votre dépôt.

- CLAUDE.md – mémoire du projet, chargée automatiquement

- Sous-agents – assistants spécialisés avec leur propre contexte

- Mode plan – d'abord le plan, ensuite les modifications

- Hooks – actions automatiques lors d'événements du déroulement, p. ex. avant/après les appels d'outils ou au démarrage de la session

- Sandbox & checkpoints – limiter le risque du travail autonome, annuler des modifications

- Plugins – partager skills, agents, hooks, MCP en un paquet

### API & Agent SDK

VOS PROPRES APPLICATIONS

Intégrer Claude dans vos logiciels et pipelines.

- Tool Use – Claude appelle vos fonctions

- Prompt Caching – longs préfixes fixes à moindre coût

- Batch – nombreuses requêtes en asynchrone

- Structured Output – JSON fiable

- Agent SDK – la boucle de Claude Code comme boîte à outils

Règle empirique question ponctuelle → app· thème récurrent → projet· code & fichiers → Claude Code· produit / pipeline → API

Sources : [Extend Claude Code](https://code.claude.com/docs/en/features-overview) · [Checkpointing](https://code.claude.com/docs/en/checkpointing) · [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) · [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)

03 — Communication

## Communiquer avec Claude pour obtenir des réponses précises

Considérez Claude comme une nouvelle collègue très compétente à son premier jour : qualifiée, mais sans aucune connaissance préalable de vous, de votre projet ni de vos exigences. Plus le briefing est clair, meilleur est le résultat.

Fig. 3.1 · Anatomie d'un prompt solide

01

### Rôle & public

Qui écrit pour qui ? « Pour des enquêteurs sans formation informatique ».

02

### Contexte & pourquoi

Contexte et objectif. Le pourquoi permet à Claude de prendre lui-même de bonnes décisions.

03

### Tâche

Un verbe clair, un résultat clair. Pour plusieurs étapes : les numéroter.

04

### Limites

Qu'est-ce qui s'applique, qu'est-ce qui ne s'applique pas ? Formuler de préférence positivement : « Écris en texte suivi » plutôt que « pas de listes ».

05

### Format

Longueur, structure, forme de sortie – idéalement avec un modèle.

06

### Exemples & critères

3 à 5 exemples variés et la façon dont on mesure le « bon ».

AVANTvague · Claude doit deviner

```
Résume le rapport.
```

- Pour qui ? Quelle longueur ? Quel angle ?

- Qu'est-ce qui compte comme réussi ?

- Résultat : générique et de longueur moyenne

APRÈSprécis · vérifiable

```
<contexte>
Le rapport joint est destiné à la direction du service,
qui décide demain du budget de la phase 2.
</contexte>

<tache>
Résume le rapport en 200 mots maximum.
1. Une phrase de message clé
2. Trois constats avec numéro de page
3. Risques ouverts, clairement séparés des constats
</tache>

Si une information manque, écris [MANQUANT]
au lieu d'estimer.
```

### Dix techniques éprouvées

T-01 · CLARTÉ

### Être explicite

Pour obtenir davantage, il faut le demander explicitement. « Construis un tableau de bord complet avec toutes les fonctions utiles » plutôt que « un tableau de bord ».

T-02 · MOTIVATION

### Expliquer la raison

« Pas d'abréviations, car le texte sera lu à voix haute » se généralise mieux que « pas d'abréviations ».

T-03 · STRUCTURE

### Balises XML

Séparez les instructions, les données et les exemples à l'aide de balises comme <document>, <exemple>. Réduit le risque que Claude confonde instructions et données – mais ne protège pas seul contre la manipulation (chapitre 12).

T-04 · EXEMPLES

### Montrer plutôt que décrire

La doc recommande 3 à 5 exemples, assez variés pour que Claude ne reprenne pas de motifs involontaires. Idéalement dans des balises <example>.

T-05 · RÉFLEXION

### De la place pour réfléchir

Pour les tâches complexes, utilisez la réflexion adaptative (Claude décide lui-même combien de temps il réfléchit avant de répondre) ou un niveau d'effort plus élevé (le réglage de la minutie, voir partie 7), ou demandez « réfléchis d'abord, puis réponds ».

T-06 · ORDRE

### Données en haut, question en bas

Les longs documents d'abord, la tâche proprement dite à la fin. Selon la doc d'Anthropic, jusqu'à 30 % de réponses meilleures dans les tests (état décembre 2026), surtout avec plusieurs documents.

T-07 · CITATIONS

### D'abord prouver, ensuite conclure

« Extrais d'abord mot pour mot les passages pertinents dans <citations>, puis analyse. » Réduit les hallucinations sur les longs documents.

T-08 · PERMISSION

### Autoriser « je ne sais pas »

Le dire explicitement : nommer l'incertitude vaut mieux que deviner. Selon la doc d'Anthropic, cela réduit les hallucinations.

T-09 · STYLE

### Le style du prompt se transmet

Un prompt en texte suivi produit plutôt du texte suivi, un prompt en Markdown plutôt du Markdown. Rédigez le prompt dans le style attendu pour la réponse.

T-10 · ITÉRATION

### Corriger de façon ciblée plutôt que recommencer

Indiquez concrètement ce qui ne convient pas (« Section 2 trop technique, public de non-spécialistes »). En cas d'impasse : nouvelle session avec un meilleur briefing.

Comment Claude communique

### Ce que l'on peut attendre – et exiger

Claude est conçu pour répondre de façon directe et honnête, nommer l'incertitude et poser des questions en cas de réelle ambiguïté. Vous contrôlez le ton, la profondeur et la forme – durablement via les préférences ou la mémoire, ponctuellement dans le prompt.

- Autoriser les questions : « Pose-moi d'abord jusqu'à 3 questions si quelque chose n'est pas clair. »

- Autoriser la contradiction : « Dis-moi si mon approche a des faiblesses. »

- Constat vs. supposition : « Distingue les affirmations établies des hypothèses. »

- Contrôler la longueur : « Réponds en 3 phrases » est plus clair que « sois bref ».

- Fixer durablement : Souhaits de style dans les préférences / instructions du projet.

Sources : [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) · [Claude's constitution](https://www.anthropic.com/constitution)

[Suite : Partie 2 · Planifier & savoir](https://claudebuch.pages.dev/fr/teil2)

MADE IN SWITZERLAND ClaudeBuch · Feuille 1 sur 7 [↑ Retour au début de cette partie](https://claudebuch.pages.dev/fr/#s1)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
