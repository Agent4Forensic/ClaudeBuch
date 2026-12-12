<!-- Quelle: https://claudebuch.pages.dev/fr/teil4 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PARTIE 4

# Automatiser & qualité

Répartir des tâches entre plusieurs agents, construire des workflows répétables et garantir la qualité avec des grilles et de l'auto-amélioration.

[09 Orchestration](https://claudebuch.pages.dev/fr/teil4#s9)[10 Qualité](https://claudebuch.pages.dev/fr/teil4#s10)

09 — Orchestration & workflows

## Répartir les tâches de façon ciblée : des modèles pour le travail multi-agents

Orchestrer signifie : Claude décompose une grande tâche et en répartit les parties entre des passes ou des sous-agents spécialisés, chacun avec son propre contexte, vierge. Commencez toujours par le modèle le plus simple qui fonctionne.

### A · Chaînage

PROMPT CHAINING

Plan→Contrôle→Brouillon→Relecture

Séquence fixe, chaque étape utilise le résultat de la précédente. Des points de contrôle vérifiables entre les étapes. Quand : tâches clairement décomposables.

### B · Routing

ROUTING

Entrée⇉

Spécialiste codeSpécialiste texteSpécialiste données

Une classification décide quel déroulement spécialisé prend le relais. Quand : types de demandes très différents.

### C · Parallélisation

FAN-OUT / FAN-IN

Tâche⇉

Partie 1Partie 2Partie 3

⇉Fusionner

Des parties indépendantes en même temps. Ou la même tâche plusieurs fois, puis un vote. Quand : ampleur, rapidité, second avis.

### D · Orchestrateur–workers

DYNAMIQUE

Orchestrateur⇄

Worker · rechercheWorker · codeWorker · test

Un agent principal planifie à l'exécution, attribue des sous-tâches, collecte et évalue les résultats. Quand : les sous-tâches ne sont pas connues à l'avance.

### E · Générateur–évaluateur

EVALUATOR-OPTIMIZER

Générateur→ brouillon →Évaluateur↺ Feedback

L'un produit, l'autre évalue selon des critères clairs, jusqu'à ce que le résultat satisfasse ces critères. Quand : des critères de qualité mesurables existent.

### Aide à la décision

COÛT / BÉNÉFICE

- Chaque agent coûte ses propres tokens : selon Anthropic, les agents consomment environ 4 fois et les systèmes multi-agents environ 15 fois plus de tokens qu'un chat (mesure dans le propre système de recherche d'Anthropic, juin 2025).

- Rentable pour les tâches larges et parallélisables, rarement pour les tâches très imbriquées.

- Appréciation du manuel : un prompt unique bien conçu donne de meilleurs résultats que plusieurs agents mal briefés. Anthropic rapporte, à partir de plusieurs déploiements en entreprise, qu'un agent unique doté de skills a souvent surpassé les architectures à sous-agents en qualité, fréquemment avec un coût et une latence moindres (octobre 2026).

Fig. 9.1 · Une bonne sous-tâche – ce que chaque worker doit recevoir

Les sous-agents démarrent sans votre historique de conversation. Ils ne connaissent que ce qui figure dans la mission. C'est pourquoi chaque sous-tâche demande le même soin que votre propre prompt.

OBJECTIF

Que doit-il en sortir exactement ?

CONTEXTE

Chemins, sources, connaissances préalables, but.

LIMITES

Que ne pas toucher ? Où s'arrêter ?

OUTILS

Uniquement les droits nécessaires.

RETOUR

Format fixe : constat, preuves, points ouverts.

LEVIER 01

### D'abord le plan

Mode plan ou « planifie d'abord, puis attends la validation ». Les erreurs dans le plan coûtent peu, les erreurs dans le code coûtent cher.

LEVIER 02

### Liste de tâches visible

Une liste de tâches maintient les longues sessions sur la bonne voie et rend l'avancement visible. Sur les modèles récents, Claude Code ne tient la liste qu'après activation (CLAUDE_CODE_ENABLE_TODO_TOOLS=1) ; elle n'est active par défaut que jusqu'à Opus 4.7, Sonnet 4.6 et Haiku 4.5.

LEVIER 03

### Les hooks comme garde-fous

Formateur après chaque modification, blocage des commandes dangereuses – avec les hooks de commande, de façon déterministe plutôt que par prompt (types de hooks : chapitre 16).

LEVIER 04

### Non interactif & planifié

claude -p "…" (mode non interactif, anciennement « headless ») dans des scripts/CI ou des tâches planifiées pour les exécutions récurrentes.

PROMPT · Lancer une orchestration

```
Objectif : vérifier la base de code pour les risques de sécurité.

Démarche :
1. Crée d'abord un plan et une liste de tâches.
2. Lance trois sous-agents en parallèle :
   - A : validation des entrées dans src/api/
   - B : gestion des secrets et de la configuration
   - C : dépendances et vulnérabilités connues
   Chacun reçoit objectif, chemins, limites (lecture seule)
   et renvoie : constat | preuve (fichier:ligne) | risque.
3. Fusionne les résultats, supprime les doublons,
   signale les contradictions.
4. Fais vérifier par un agent de contrôle indépendant les trois
   constats les plus importants par rapport au code.
5. Ne modifie rien dans le code avant que je valide le rapport.
```

.claude/agents/code-reviewer.mdClaude Code

```
---
name: code-reviewer
description: Vérifie les modifications de code pour la justesse,
  la sécurité et la lisibilité. À utiliser de façon proactive
  après chaque modification importante.
tools: Read, Grep, Glob, Bash
model: sonnet
---
Tu es un relecteur expérimenté.
Détermine les fichiers modifiés avec git diff
et vérifie uniquement ceux-là.
Pour chaque constat, indique :
- fichier et ligne
- gravité (élevée / moyenne / faible)
- une proposition d'amélioration concrète
N'invente pas de problèmes ; si tout va bien, dis-le.
```

### Du passage unique au workflow répétable

Un workflow est un déroulement consigné qui fonctionne aussi bien sans nouveau briefing. Construisez-le à partir d'une session réussie et définissez quelles étapes relèvent du code, lesquelles du modèle et où les humains décident.

Fig. 9.2 · Plan d'un workflow

DÉCLENCHEUR

Commande, planning, arrivée de fichier, hook

ENTRÉE

Ce qui entre exactement, validé

ÉTAPES CODE

Analyser, filtrer, calculer – déterministe

ÉTAPES MODÈLE

Comprendre, évaluer, formuler

PORTES

Contrôles et validations humaines

SORTIE + JOURNAL

Résultat, journal, indicateurs

Où vit un workflow Skillcommande slash (aujourd'hui un skill)Sous-agentHooktâche planifiéeclaude -p dans un script / CI

### Représenter des workflows complexes dans un skill

Un skill peut porter toute une procédure, pas seulement des règles. Pour les tâches complexes, la documentation recommande de découper la procédure en étapes claires et successives et, pour les workflows particulièrement complexes, de fournir une liste de contrôle que Claude copie et coche. Les éléments ci-dessous proviennent de la documentation sur les skills et les sous-agents ; les étiquettes FIXED / FREE / APPROVAL sont une convention de ce manuel (chapitre 18).

WF-01

### Étapes et liste de contrôle

Étapes numérotées dans un ordre fixe ; sous forme de liste à cocher, Claude en saute moins souvent.

WF-02

### Degré de liberté par étape

Selon la documentation, la précision d’une instruction dépend de la fragilité et de la variabilité de l’étape. Ce manuel le signale ainsi : prescrire exactement les étapes fragiles (FIXED), ne donner que des principes pour les étapes ouvertes (FREE), rendre les validations explicites (APPROVAL).

WF-03

### Planifier, valider, exécuter

Pour les modifications en masse, destructrices ou à fort enjeu : créer d’abord un fichier de plan (p. ex. changes.json), le valider par un script, puis exécuter et vérifier le résultat.

WF-04

### Boucle de rétroaction

Lancer le validateur → corriger les erreurs → relancer. Des scripts avec des messages d’erreur précis aident Claude à corriger lui-même le problème.

WF-05

### Embranchements

Nommer explicitement les points de décision (« Création ? → procédure A. Modification ? → procédure B »). Placer les sous-procédures longues dans des fichiers de référence séparés, à un seul niveau de renvoi.

WF-06

### Intégrer des sous-agents

Dans Claude Code, context: fork (avec agent) exécute un skill dans un sous-agent – sans l’historique de la conversation ; les instructions doivent donc se suffire à elles-mêmes. À l’inverse, le champ skills d’un sous-agent précharge des skills comme connaissances métier.

Découper ou non ? La documentation recommande les sous-agents pour les étapes à sortie volumineuse, avec leurs propres droits d’outils ou pour un travail autonome qui renvoie un résumé ; la conversation principale pour les nombreux allers-retours et les phases qui partagent beaucoup de contexte. Recommandation du manuel : un skill par objectif, l’état intermédiaire dans des fichiers (chapitre 05), et ne découper en plusieurs skills que si les parties doivent aussi se déclencher séparément.

SKILL.md · ossature d’une procédure en plusieurs étapesexemple

```
---
name: rapport-trimestriel
description: Crée le rapport trimestriel à partir de l'export CSV et
  des tickets. À utiliser pour rapport trimestriel ou rapport T.
---
# Rapport trimestriel

## Procédure (copier cette liste et la cocher)
- [ ] 1. FIXED: python scripts/load.py data/ (écrit out/donnees.json)
- [ ] 2. FIXED: python scripts/check.py out/donnees.json
        Erreurs ? Les corriger, revérifier.
- [ ] 3. FREE: interpréter les anomalies, citer les preuves de donnees.json
- [ ] 4. Plan dans out/plan.md : sections, indicateurs, sources
- [ ] 5. APPROVAL: montrer le plan, attendre la validation
- [ ] 6. Rédiger le rapport selon assets/modele.md
- [ ] 7. FIXED: python scripts/verify.py out/rapport.md
        (tous les chiffres contre donnees.json)

## Embranchements
- Tickets manquants : créer seulement la partie A, signaler la lacune dans le rapport.
- Plus de 5 équipes : un sous-agent par équipe,
  retour : indicateurs | preuves | points ouverts.

## État
Avancement dans out/status.md ; au redémarrage, reprendre là.
```

### Mesurer et optimiser les workflows

Anthropic recommande de commencer par la solution la plus simple et de n’ajouter de la complexité que si elle améliore le résultat de manière démontrable (« you should consider adding complexity only when it demonstrably improves outcomes »). Optimiser signifie donc : mesurer, changer une chose, mesurer à nouveau.

OPT-01

### Référence et jeu d’évaluation

Exécuter quelques tâches réalistes, chacune dans une session neuve, avec et sans le skill ou le workflow, puis comparer. Selon la documentation, créer d’abord les évaluations, puis écrire les instructions.

OPT-02

### Mesurer par étape

Recommandation du manuel : pour chaque étape, noter si le résultat remplit les critères, quelles corrections ont été nécessaires et – si journalisés – les tokens et la durée (chapitre 11).

OPT-03

### Changer un seul levier

Commencer par l’étape la plus coûteuse ou la plus sujette aux erreurs : remplacer une étape de modèle par un script, un modèle plus petit, supprimer des étapes inutiles, déporter les étapes à sortie volumineuse dans un sous-agent.

OPT-04

### Observer l’usage

La documentation conseille d’observer comment Claude utilise réellement le skill : ordre de lecture inattendu, renvois manqués, fichiers jamais lus – et de restructurer en conséquence, pas sur des suppositions.

OPT-05

### N’adopter que les améliorations

Mesurer à nouveau par rapport à la référence ; adopter si c’est mieux et que rien d’existant ne casse. Versionner les changements ; auto-amélioration seulement avec limite de tours et validation (chapitre 10).

PROMPT · Revue de workflow après une exécutionpour Claude Code

```
Analyse la dernière exécution de [workflow/skill] à l'aide de
out/ et logs/. Crée un tableau par étape :
Étape | critères remplis ? | corrections | tokens/durée
(si journalisés) | cause supposée

Propose ensuite au plus trois changements, chacun avec l'effet
attendu, la manière de le mesurer et le risque pour la qualité.
De préférence : remplacer une étape de modèle par un script,
un modèle plus petit, supprimer des étapes. Plus d'agents
seulement avec justification. N'applique un changement qu'après
ma validation, puis exécute evals/ et compare avec la référence.
```

Règle empirique du manuel : un workflow s’améliore rarement avec davantage d’agents, plus souvent avec moins d’étapes de modèle, des critères plus nets et un contrôle au bon endroit.

Sources : [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) · [Doc sous-agents](https://code.claude.com/docs/en/sub-agents) · [Doc hooks](https://code.claude.com/docs/en/hooks) · [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) · [Documentation Skills (context: fork, évaluation)](https://code.claude.com/docs/en/skills) · [When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)

10 — Qualité : unslop, revue, auto-amélioration

## Garantir de bons résultats – et les faire progresser

La qualité repose sur trois piliers : des règles de style claires contre le texte d'IA générique, des grilles d'évaluation vérifiables et des boucles où réponses et workflows s'améliorent selon ces grilles. Le jugement final vous appartient.

### Unslop : éviter le texte d'IA générique

Motifs de slop typiques

✕ « Excellente question ! », « Avec plaisir ! »

✕ « Dans le monde trépidant d'aujourd'hui … »

✕ superlatifs creux : « révolutionnaire », « fluide »

✕ listes de trois par réflexe

✕ un résumé qui répète tout

✕ « Il est important de noter que … »

✕ cascades de précautions : « pourrait éventuellement »

✕ emojis, inflation du gras

✕ « nettement », « considérablement » sans chiffre

✕ offres de questions à la fin de chaque réponse

MODÈLE · Règles de styledans les préférences ou un skill

```
<style>
Écris comme un auteur technique expérimenté pour des collègues.
- Première phrase = message clé. Pas de formule d'introduction.
- Concret : chiffres, noms, exemples plutôt qu'adjectifs.
- Voix active, phrases courtes, une idée par paragraphe.
- Nommer l'incertitude une fois clairement, sans la disperser.
- Listes uniquement pour de vraies énumérations.
- Pas de résumé final, pas d'emojis.
Avant la sortie : supprime chaque phrase qui peut disparaître
sans perte d'information.
</style>
```

### Contrôles et revues selon une grille

Fig. 10.1 · Le processus de contrôle

1 · GÉNÉRER

Résultat avec preuves

→

2 · EXÉCUTER

Faire tourner tests, code, calculs

→

3 · CONTRE-VÉRIFIER

instance neuve selon une grille

→

4 · DÉCIDER

Un humain valide

MODÈLE · Grille de revuepour un agent de contrôle

```
Tu vérifies un résultat. Tu ne connais pas sa genèse –
évalue uniquement ce qui est présent.

<criteres>
C1 Justesse     – faits/code corrects ? (preuve !)
C2 Complet      – tous les critères d'acceptation remplis ?
C3 Preuves      – chaque affirmation vérifiable ?
C4 Séparation   – constat vs. hypothèse signalé ?
C5 Style        – règles de style respectées ?
</criteres>

Sortie en JSON par critère :
"note": 1–5 (5 = entièrement rempli), "preuve": "fichier:ligne / citation",
"defaut": "...", "correctif": "proposition concrète"
N'invente pas de défauts. Note 5 seulement avec preuve.
```

### Exiger des sources

Pour chaque affirmation, un fichier, une page ou une URL. Ce qui ne peut pas être prouvé se remarque.

### Constat ≠ interprétation

Des sections séparées pour les faits établis, les hypothèses et les questions ouvertes.

### Évaluateur sans connaissances préalables

Une nouvelle instance avec la mission, les critères, les règles de style et le résultat – sans l'historique. Sinon le travail s'évalue lui-même.

### Calculer plutôt qu'estimer

Vérifier les chiffres par du code – reproductible et traçable.

### Auto-amélioration : réponses et workflows

Fig. 10.2 · Une réponse s'améliore elle-même

① BROUILLON

selon l'objectif et le style

② CRITIQUE

selon la grille, avec preuves

④ STOP

toutes les notes ≥ 4 ou 3 tours max.

③ RÉVISER

seulement les défauts, le reste ne bouge pas

```
Rédige un brouillon. Évalue-le ensuite strictement
selon <criteres>. Révise uniquement les défauts.
Répète jusqu'à ce que toutes les notes soient ≥ 4, 3 fois au plus.
Donne la version finale et la dernière évaluation.
(Variante rapide ; fournir <criteres>. Un travail important est
en plus vérifié par un relecteur sans connaissance préalable, voir plus haut.)
```

Fig. 10.3 · Un workflow s'améliore lui-même

1 · Exécution

Exécuter normalement le workflow/skill

2 · Journal

Noter corrections, questions, erreurs

3 · Proposition

Claude propose une modification de SKILL.md / CLAUDE.md sous forme de diff

4 · Validation & éval

Appliquer après votre validation, faire tourner les cas de test : mieux et rien de cassé ?

5 · Adoption

Mieux : version dans Git. Sinon, abandonner.

```
À la fin de la tâche : qu'ai-je dû corriger
ou demander ? Propose pour cela des modifications minimales
de .claude/skills/x/SKILL.md sous forme de diff. Ne l'applique
qu'après ma validation, puis lance evals/.
```

GARDE-FOUS

L'auto-amélioration exige un jeu d'évaluation fixe, une limite de tours et une validation humaine. Sans ces trois éléments, le système optimise vers le mauvais objectif, s'allonge sans cesse ou laisse s'infiltrer des erreurs.

Sources : [Harness design for long-running apps (évaluateur séparé)](https://www.anthropic.com/research/harness-design-long-running-apps) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

[← Partie 3 · Outils & code](https://claudebuch.pages.dev/fr/teil3)[Suite : Partie 5 · Exploitation & pratique](https://claudebuch.pages.dev/fr/teil5)

MADE IN SWITZERLAND ClaudeBuch · Feuille 4 sur 7 [↑ Retour au début de cette partie](https://claudebuch.pages.dev/fr/teil4#s9)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
