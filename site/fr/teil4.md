<!-- Quelle: https://claudebuch.pages.dev/fr/teil4 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PARTIE 4

# Automatiser & qualité

Répartir des tâches entre plusieurs agents, construire des workflows répétables et garantir la qualité avec des grilles et de l'auto-amélioration.

[09 Orchestration](https://claudebuch.pages.dev/fr/teil4#s9)[10 Qualité](https://claudebuch.pages.dev/fr/teil4#s10)

09 — Orchestration & workflows

## Répartir les tâches de façon ciblée : des modèles pour le travail multi-agents

Orchestrer signifie : Claude décompose une grande tâche et en répartit les parties entre des passes ou des sous-agents spécialisés, chacun avec son propre contexte. Commencez toujours par le modèle le plus simple qui fonctionne.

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

- Un prompt unique bien conçu donne de meilleurs résultats que plusieurs agents mal briefés.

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

Une liste de tâches maintient les longues sessions sur la bonne voie et rend l'avancement visible. Selon la version et le modèle, Claude Code ne l'affiche que sur demande.

LEVIER 03

### Les hooks comme garde-fous

Formateur après chaque modification, blocage des commandes dangereuses – avec les hooks de commande, de façon déterministe plutôt que par prompt (types de hooks : chapitre 16).

LEVIER 04

### Headless & planifié

claude -p "…" dans des scripts/CI ou des tâches planifiées pour les exécutions récurrentes.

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
tools: Read, Grep, Glob
model: sonnet
---
Tu es un relecteur expérimenté.
Vérifie uniquement les fichiers modifiés.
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

Où vit un workflow SkillCommande slashSous-agentHooktâche planifiéeclaude -p dans un script / CI

Sources : [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) · [Doc sous-agents](https://code.claude.com/docs/en/sub-agents) · [Doc hooks](https://code.claude.com/docs/en/hooks)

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
```

Fig. 10.3 · Un workflow s'améliore lui-même

1 · Exécution

Exécuter normalement le workflow/skill

2 · Journal

Noter corrections, questions, erreurs

3 · Proposition

Claude propose une modification de SKILL.md / CLAUDE.md sous forme de diff

4 · Éval

Faire tourner les cas de test : mieux et rien de cassé ?

5 · Validation

Adoption par vous, versionnement dans Git

```
À la fin de la tâche : qu'ai-je dû corriger
ou demander ? Propose pour cela des modifications minimales
de skills/x/SKILL.md sous forme de diff. Ne modifie rien
sans ma validation. Lance ensuite evals/.
```

GARDE-FOUS

L'auto-amélioration exige un jeu d'évaluation fixe, une limite de tours et une validation humaine. Sans ces trois éléments, le système optimise vers le mauvais objectif, s'allonge sans cesse ou laisse s'infiltrer des erreurs.

Sources : [Harness design for long-running apps (évaluateur séparé)](https://www.anthropic.com/research/harness-design-long-running-apps) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

[← Partie 3 · Outils & code](https://claudebuch.pages.dev/fr/teil3)[Suite : Partie 5 · Exploitation & pratique](https://claudebuch.pages.dev/fr/teil5)

MADE IN SWITZERLAND ClaudeBuch · Feuille 4 sur 6 [↑ Retour au début de cette partie](https://claudebuch.pages.dev/fr/teil4#s9)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
