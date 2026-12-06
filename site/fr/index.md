<!-- Quelle: https://claudbuch.pages.dev/fr/ · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

Feuille 00 · Vue d'ensemble · Rév. 12/2026

# Maîtriser Claude. Un plan de construction pour le vrai travail.

Six parties, dix-huit chapitres : comment Claude pense, comment communiquer avec précision, comment écrire des skills qui se déclenchent de façon fiable et comment répartir des tâches entre plusieurs agents – avec des principes, des diagrammes et des modèles à copier.

[Commencer](https://claudbuch.pages.dev/fr/#s1)

RÈGLE DE BASE

Claude ne sait que ce qui figure dans son contexte. Chaque bonne technique de cette page en est une variante : le bon contexte, au bon moment, dans la bonne quantité – à fournir.

01 — Comprendre le modèle

## Ce qui se passe dans la tête de Claude

Claude est un modèle de langage doté d'une mémoire de travail limitée – la fenêtre de contexte. Tout ce qui influence une réponse doit y entrer : instructions système, ton prompt, fichiers, résultats d'outils, historique.

Fig. 1.1 · Anatomie de la fenêtre de contexte← limitée · tout se dispute la place →

Système

Mémoire · CLAUDE.md

Métadonnées des skills

Historique · tes prompts

Fichiers · résultats d'outils

libre pour la réflexion + la réponse

CONSÉQUENCE 1

Ce qui n'est pas dans le contexte n'existe pas. Claude ne connaît ton projet, tes conventions et ton objectif que si tu les fournis.

CONSÉQUENCE 2

Plus n'est pas mieux. L'inutile dilue l'attention – les longues sessions deviennent moins précises.

CONSÉQUENCE 3

Chaque nouvelle session démarre vide. Le savoir récurrent va dans la mémoire, CLAUDE.md, les projets ou les skills.

CONSÉQUENCE 4

Le savoir intégré s'arrête à la date d'entraînement. Pour le présent : recherche web, connecteurs ou tes fichiers.

Forces
- Lire et condenser de longs documents et bases de code

- Écrire, restructurer, traduire de façon structurée

- Planifier, écrire, déboguer, refactoriser du code

- Traiter de façon autonome des tâches en plusieurs étapes avec des outils

Connaître les faiblesses
- Peut sembler sûr de lui et pourtant se tromper

- Calcul mental exact – mieux vaut faire exécuter du code

- Les demandes floues sont complétées de façon plausible, mais fausse

- Sessions très longues : les premiers détails s'estompent

Ce qui en découle
- Toujours nommer explicitement l'objectif et le critère de réussite

- Exiger des preuves et des sources

- Déléguer calculs et vérifications aux outils

- Un contexte neuf et propre par tâche

Sources : [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

02 — La boîte à outils

## Où tu travailles avec Claude – et pour quoi

Le même modèle, trois postes de travail. Choisis selon la tâche, pas par habitude.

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

Travail agentique directement dans ton dépôt.

- CLAUDE.md – mémoire du projet, chargée automatiquement

- Sous-agents – assistants spécialisés avec leur propre contexte

- Mode plan – d'abord le plan, ensuite les modifications

- Hooks – actions automatiques avant/après les appels d'outils

- Sandbox & checkpoints – travailler en autonomie en sécurité, annuler des modifications

- Plugins – partager skills, agents, hooks, MCP en un paquet

### API & Agent SDK

TES PROPRES APPLICATIONS

Intégrer Claude dans tes logiciels et pipelines.

- Tool Use – Claude appelle tes fonctions

- Prompt Caching – longs préfixes fixes à moindre coût

- Batch – nombreuses requêtes en asynchrone

- Structured Output – JSON fiable

- Agent SDK – la boucle de Claude Code comme boîte à outils

Règle empirique question ponctuelle → app· thème récurrent → projet· code & fichiers → Claude Code· produit / pipeline → API

03 — Communication

## Comment parler à Claude pour qu'il réponde avec précision

Traite Claude comme une brillante nouvelle collègue à son premier jour : très compétente, mais sans aucune connaissance préalable de toi, de ton projet et de tes exigences. Plus le briefing est clair, meilleur est le résultat.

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

Qu'est-ce qui s'applique, qu'est-ce qui ne s'applique pas ? Formuler positivement : « Écris en texte suivi » plutôt que « pas de listes ».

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

### Dix techniques qui marchent vraiment

T-01 · CLARTÉ

### Sois explicite

Qui veut plus doit demander plus. « Construis un tableau de bord complet avec toutes les fonctions utiles » plutôt que « un tableau de bord ».

T-02 · MOTIVATION

### Explique le pourquoi

« Pas d'abréviations, car le texte sera lu à voix haute » se généralise mieux que « pas d'abréviations ».

T-03 · STRUCTURE

### Balises XML

Sépare instructions, données et exemples avec des balises comme <document>, <exemple>. Évite que des données soient lues comme des ordres.

T-04 · EXEMPLES

### Montrer plutôt que décrire

La doc recommande 3 à 5 exemples, assez variés pour que Claude ne reprenne pas de motifs involontaires. Idéalement dans des balises <example>.

T-05 · RÉFLEXION

### De la place pour réfléchir

Pour les tâches complexes, utilise l'extended thinking ou demande « réfléchis d'abord, puis réponds ».

T-06 · ORDRE

### Données en haut, question en bas

Les longs documents d'abord, la tâche proprement dite à la fin. Selon la doc d'Anthropic, jusqu'à 30 % de réponses meilleures dans les tests, surtout avec plusieurs documents.

T-07 · CITATIONS

### D'abord prouver, ensuite conclure

« Extrais d'abord mot pour mot les passages pertinents dans <citations>, puis analyse. » Réduit les hallucinations.

T-08 · PERMISSION

### Autoriser « je ne sais pas »

Le dire explicitement : nommer l'incertitude vaut mieux que deviner. Claude le fera alors vraiment.

T-09 · STYLE

### Le style déteint

Un prompt en texte suivi produit plutôt du texte suivi, un prompt en Markdown plutôt du Markdown. Écris comme tu veux la réponse.

T-10 · ITÉRATION

### Corriger plutôt que recommencer

Dis concrètement ce qui ne va pas (« Section 2 trop technique, public de non-spécialistes »). En cas d'impasse : nouvelle session avec un meilleur briefing.

Comment Claude communique

### Ce que tu peux attendre – et exiger

Claude est conçu pour répondre de façon directe et honnête, nommer l'incertitude et poser des questions en cas de réelle ambiguïté. Tu contrôles le ton, la profondeur et la forme – durablement via les préférences ou la mémoire, ponctuellement dans le prompt.

- Autoriser les questions : « Pose-moi d'abord jusqu'à 3 questions si quelque chose n'est pas clair. »

- Autoriser la contradiction : « Dis-moi si mon approche a des faiblesses. »

- Constat vs. supposition : « Distingue les affirmations établies des hypothèses. »

- Contrôler la longueur : « Réponds en 3 phrases » est plus clair que « sois bref ».

- Fixer durablement : Souhaits de style dans les préférences / instructions du projet.

Sources : [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Long-context tips](https://platform.claude.com/docs/build-with-claude/prompt-engineering/long-context-tips)

[Suite : Partie 2 · Planifier & savoir](https://claudbuch.pages.dev/fr/teil2)

Indépendant · non commercial · sources primaires ClaudBuch · Feuille 1 sur 6 [Juridique & confidentialité](https://claudbuch.pages.dev/fr/rechtliches) [Code source sur GitHub](https://github.com/Agent4Forensic/ClaudBuch) [↑ Retour au début de cette partie](https://claudbuch.pages.dev/fr/#s1)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
