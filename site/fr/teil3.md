<!-- Quelle: https://claudebuch.pages.dev/fr/teil3 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PARTIE 3

# Outils & code

Comment Claude dialogue avec les logiciels, quand le code est le meilleur outil, quel modèle convient – et comment créer votre propre IA hors ligne.

[07 Intégration](https://claudebuch.pages.dev/fr/teil3#s7)[08 Code · agent · modèle](https://claudebuch.pages.dev/fr/teil3#s8)

07 — Intégration : MCP & logiciels

## Faire travailler Claude avec des logiciels

Claude agit à travers des outils. Plus l'interface est structurée, plus le travail est rapide, économique et fiable. Recommandation du manuel : choisir l'échelon le plus haut de l'échelle (① est le plus haut) que propose le logiciel.

Fig. 7.1 · L'échelle des interfaces – du fiable au dernier recours

① Serveur MCP / APItypé · rapide

Vos propres fonctions avec des paramètres clairs. Premier choix pour les bases de données, applications métier, services internes.

② Ligne de commande / scriptsflexible

Claude Code exécute des commandes shell. Tout outil doté d'une CLI est immédiatement utilisable – documenter les commandes dans CLAUDE.md.

③ Automatisation du navigateurpour les interfaces web

Lire et utiliser des pages, p. ex. via Playwright ou un outil navigateur. Pour les web apps sans API.

④ Computer Uselent · dernière option

Captures d'écran, clics, clavier. Pour les programmes de bureau sans aucune interface.

Fig. 7.2 · Comment fonctionne MCP

HÔTE

Claude App / Code

⇅

stdio · HTTP

⇅

SERVEUR MCP

Outils · ressources · prompts

↓

Base de données, fichiers, service

- Outils : fonctions que Claude appelle (p. ex. query_db).

- Ressources : données lisibles fournies par le serveur.

- Prompts : modèles de prompts prédéfinis, également fournis par le serveur.

- En local via stdio (processus sur votre machine) ou à distance via HTTP.

server.py · serveur MCP minimalSDK Python

```
from mcp.server import MCPServer
import sqlite3

mcp = MCPServer("sqlite-tools")

@mcp.tool()
def list_tables(db_path: str) -> list[str]:
"""Liste toutes les tables d'un fichier SQLite.
Ouvre le fichier en lecture seule."""
con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
rows = con.execute(
"SELECT name FROM sqlite_master WHERE type='table'")
return [r[0] for r in rows]

if __name__ == "__main__":
mcp.run()   # stdio
```

```
# enregistrer dans Claude Code
claude mcp add sqlite-tools -- python server.py
# pour l'équipe : --scope project (écrit .mcp.json dans le dépôt)
```

### Construire des outils que Claude utilise correctement

OUTIL-01

### Description = prompt

Le nom, la description (docstring) et le schéma typé des paramètres sont tout ce que Claude voit de l'outil. Expliquez quand, dans quel but et dans quelles limites – comme pour une nouvelle collègue.

OUTIL-02

### Peu d'outils, mais puissants

Plutôt find_messages(chat, periode) que dix appels bas niveau. Chaque définition d'outil coûte du contexte.

OUTIL-03

### Retours concis et utiles

Seulement les champs pertinents, paginés, des ID lisibles. Ne pas charger un JSON de 5 Mo dans le contexte.

OUTIL-04

### Messages d'erreur utiles

« La date doit être au format ISO 8601, p. ex. 2026-12-06 » plutôt que « Error 400 ». Claude se corrige alors lui-même.

OUTIL-05

### Séparer lecture et écriture

Autoriser librement les outils en lecture seule, faire valider individuellement les outils qui écrivent.

OUTIL-06

### Nommer le logiciel dans le prompt

« Utilise l'outil query_db pour les requêtes, pas Python. » Ou dans CLAUDE.md : commandes, chemins, conventions.

Sources : [Doc MCP dans Claude Code](https://code.claude.com/docs/en/mcp) · [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) · [MCP Python SDK: Migration Guide](https://py.sdk.modelcontextprotocol.io/migration/)

08 — Code, agent ou modèle maison

## Le bon outil pour chaque étape

Un modèle de langage est l'outil le plus cher et le moins déterministe de votre boîte à outils. La règle de base : Du code là où c'est possible. Un seul appel au modèle là où il faut comprendre la langue. Un agent seulement là où les étapes ne sont pas prévisibles.

Fig. 8.1 · Arbre de décision par étape

QUESTION 1

La règle peut-elle être formulée exactement (analyser, filtrer, calculer, convertir) ?

oui →

Code / algorithme

Claude l'écrit une fois, il tourne autant de fois que voulu.

non ↓

QUESTION 2

Faut-il comprendre la langue, mais chaque cas se déroule de la même façon (classer, extraire, résumer) ?

oui →

Un appel au modèle par cas

Petit modèle, schéma fixe, batch – intégré dans le code.

non ↓

QUESTION 3

Les étapes suivantes dépendent-elles de résultats intermédiaires, avec des outils et du jugement ?

oui →

Agent

Planifie, utilise des outils, se vérifie – dans des limites claires.

non → redécouper la tâche ou la faire à la main · question transversale pour chaque branche ↓

QUESTION 4

Les données ne doivent-elles pas quitter l'environnement, ou la tâche est-elle très étroite, très fréquente et mesurable ?

oui →

Modèle local maison

Claude le construit, le teste et l'empaquette – exploitation hors ligne.

CLAUDE.md · règle de travail « code d'abord »permanent

```
## Travailler avec des données
- Traite les données avec du code (Python, DuckDB, jq),
pas en les lisant dans le contexte. Ne lis que
des échantillons pour comprendre la structure.
- Les étapes répétables deviennent des scripts dans
scripts/ – avec tests et courte doc.
- Un appel LLM seulement pour les étapes qui exigent
de comprendre la langue. Alors : schéma JSON
fixe, plus petit modèle adapté.
- Un agent/sous-agent seulement si les étapes
ne peuvent pas être fixées à l'avance. Justifie-le brièvement.
- Nombres, périodes, sommes : toujours calculer,
jamais estimer.
```

PROMPT · Faire développer un algorithmeavec garde-fous

```
Développe un algorithme pour [problème].

Entrée : [format, taille, cas limites]
Sortie : [format, garanties]
Exigences : [temps d'exécution p. ex. O(n log n),
mémoire, déterministe, aucun accès réseau]

Démarche :
1. Esquisser deux approches, comparer la complexité,
en choisir une de façon motivée.
2. Écrire une implémentation de référence simple.
3. Tests : cas limites + tests aléatoires qui
comparent la version optimisée à la référence.
4. Optimiser, benchmark sur [taille des données].
5. Documenter hypothèses et limites.
```

### Quel modèle Claude pour quelle tâche ?

Anthropic recommande de commencer avec Opus 5.5 pour la plupart des tâches de code et de connaissance, puis de monter vers Fable ou de descendre vers Sonnet ou Haiku selon l'ampleur. Pour de gros volumes, le plus petit modèle qui remplit de façon fiable les critères d'acceptation est rentable – testé sur de vrais exemples (recommandation du manuel). Versions des modèles : décembre 2026.

PETIT · RAPIDE

### Haiku 5.5

- Classer, extraire, router

- Gros volumes, batch

- Tâches simples de sous-agents

ÉQUILIBRÉ

### Sonnet 5.5

- Tâches standard en surveillant les coûts

- Workers dans des configurations multi-agents

- Bon rapport qualité-prix

POINT DE DÉPART SELON ANTHROPIC

### Opus 5.5

- La plupart des tâches de code et de connaissance

- Longues sessions d'agents autonomes

- Orchestrateur, planification, revue

HAUT DE GAMME

### Fable 5.2

- Les problèmes les plus difficiles

- Aussi comme conseiller ou orchestrateur de modèles plus petits

- Les protections bloquent la plupart des tâches de cybersécurité et la plupart des tâches de recherche en biologie

Combinaison Haiku pré-trie→Opus planifie→Sonnet travaille→Opus vérifie

### Faire construire sa propre IA – hors ligne, dans une VM

Si les données ne doivent pas quitter l'environnement ou si une tâche très spécifique revient des millions de fois, vous pouvez faire développer par Claude votre propre modèle exécuté en local. Important : Claude lui-même ne tourne pas en local, il a besoin d'une connexion au cloud – vers Anthropic ou un fournisseur cloud comme AWS, Google Cloud ou Microsoft Azure. Claude construit la solution, le modèle local l'exploite sans aucune connexion vers l'extérieur.

Fig. 8.2 · Pipeline du problème au modèle local intégré

1 · SPÉCIFICATION

Tâche, entrée/sortie, métrique cible

2 · JEU D'ÉVALUATION

Exemples étiquetés, y compris cas limites

3 · BASELINE

Règles ou ML classique – est-ce déjà suffisant ?

4 · MODÈLE

Choisir un modèle ouvert ; prompting, puis fine-tuning (LoRA : n'entraîne que de petits poids additionnels) si besoin

5 · ÉVALUER

Mesurer par rapport à la baseline et à la métrique

6 · EMPAQUETER

Image VM/conteneur avec poids, serveur, dépendances

7 · INTÉGRER

API HTTP locale ou serveur MCP dans le workflow

PROMPT · Construire une IA locale pour une tâche spécialepour Claude Code / Opus

```
<objectif>
Construis une IA tournant en local pour : [tâche].
Exploitation : VM sans internet, uniquement [CPU / GPU, x Go de VRAM].
Intégration : comme serveur MCP avec l'outil [nom(params)].
</objectif>

<criteres_acceptation>
- Métrique [p. ex. F1 ≥ 0,9] sur data/eval/ (pas dans l'entraînement)
- Meilleure que la baseline à base de règles
- Démarre hors ligne : tous les poids et paquets dans l'image
- Aucune connexion sortante (test inclus)
- README : démarrage, mise à jour, limites du modèle
</criteres_acceptation>

<demarche>
1. D'abord construire et mesurer une baseline sans LLM.
2. Seulement si elle ne suffit pas : choisir le plus petit
modèle ouvert, vérifier la licence, justifier.
3. Prompting avant fine-tuning.
4. Empaqueter, démarrer sans réseau à l'exécution (p. ex. docker run --network none), tester.
Demande avant de modifier les données d'entraînement.
</demarche>
```

Qui fait quoi ?

Opus / Fable

Architecture, choix du modèle, évaluation des résultats, analyse des erreurs.

Sonnet

Écrire le code d'entraînement, d'évaluation et d'empaquetage, tests, doc.

Haiku

Pré-trier les données, proposer des étiquettes (vérifiées par des humains).

Modèle local

La tâche proprement dite en exploitation – hors ligne, reproductible, versionnée.

Humain

Objectif, étiquettes d'évaluation, validation pour la mise en service.

Signal d'alarme : Si vous ne pouvez pas définir le jeu d'évaluation, le problème n'est pas encore mûr pour un modèle maison – retour au chapitre 04.

Sources : [Claude Fable 5.2 & Mythos 5.2 (recommandation de modèle, protections)](https://www.anthropic.com/news/claude-fable-and-mythos-5-2) · [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

[← Partie 2 · Planifier & savoir](https://claudebuch.pages.dev/fr/teil2)[Suite : Partie 4 · Automatiser & qualité](https://claudebuch.pages.dev/fr/teil4)

MADE IN SWITZERLAND ClaudeBuch · Feuille 3 sur 6 [↑ Retour au début de cette partie](https://claudebuch.pages.dev/fr/teil3#s7)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
