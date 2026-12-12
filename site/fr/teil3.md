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
    mcp.run(transport="stdio")
```

```
# enregistrer dans Claude Code
claude mcp add sqlite-tools -- python server.py
# pour l'équipe : --scope project (écrit .mcp.json dans le dépôt)
```

### Construire des outils que Claude utilise correctement

OUTIL-01

### Description = prompt

Le nom, la description (docstring) et le schéma typé des paramètres sont tout ce que Claude voit de l'outil. Elle doit expliquer quand, dans quel but et dans quelles limites utiliser l'outil – avec autant de détail que pour une nouvelle collègue.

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

non → redécouper la tâche ou la faire à la main · question transversale pour les branches avec modèle ↓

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

Anthropic recommande de commencer avec Opus 5.5 pour la plupart des tâches de code et de connaissance, puis de monter vers Fable ou de descendre vers Sonnet ou Haiku selon l'ampleur. Selon la documentation, régler l'effort est souvent un meilleur levier que changer de modèle ; elle conseille Fable 5.2 lorsque les évals sur Opus 5.5 restent insuffisantes même en xhigh ou max. Pour de gros volumes, le plus petit modèle qui remplit de façon fiable les critères d'acceptation est rentable – testé sur de vrais exemples (recommandation du manuel). Versions des modèles : décembre 2026.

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

Si les données ne doivent pas quitter l'environnement ou si une tâche très spécifique revient des millions de fois, vous pouvez faire développer par Claude votre propre modèle exécuté en local. Important : Claude lui-même ne tourne pas en local, il a besoin d'une connexion au cloud – vers Anthropic ou un fournisseur cloud comme AWS, Google Cloud ou Microsoft Azure. Claude construit la solution, le modèle local l'exploite sans aucune connexion vers l'extérieur. Si les données ne doivent pas quitter l'environnement, cela vaut aussi pour le développement : Claude n'écrit alors que le code et travaille avec des exemples synthétiques ou autorisés ; l'entraînement et l'évaluation sur les données réelles se font en local, sans que Claude les lise.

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
- Si un modèle est nécessaire : meilleur que la baseline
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

Architecture, choix du modèle, évaluation des résultats, analyse des erreurs (avec des données confidentielles, uniquement à partir d'indicateurs et d'exemples autorisés).

Sonnet

Écrire le code d'entraînement, d'évaluation et d'empaquetage, tests, doc.

Haiku

Pré-trier les données, proposer des étiquettes (vérifiées par des humains) – uniquement pour des données qui peuvent quitter l'environnement ; sinon, un humain ou le modèle local s'en charge.

Modèle local

La tâche proprement dite en exploitation – hors ligne, reproductible, versionnée.

Humain

Objectif, étiquettes d'évaluation, validation pour la mise en service.

Signal d'alarme : Si vous ne pouvez pas définir le jeu d'évaluation, le problème n'est pas encore mûr pour un modèle maison – retour au chapitre 04.

### Utiliser directement l’API Claude : streaming, tokens, erreurs, limites

Pour intégrer Claude à votre propre logiciel, vous passez par l’API Claude, une interface REST sur api.anthropic.com. Le point de terminaison central est POST /v1/messages ; il existe aussi notamment Message Batches, Token Counting, Models et Files. Les SDK officiels gèrent l’authentification, anthropic-version et content-type, et intègrent nouvelles tentatives, délais d’attente et streaming (état décembre 2026). Les versions majeures actuelles des SDK envoient la version d’API 2026-10-21 ; avec elle, l’API refuse temperature, top_p et top_k avec une erreur 400, même à la valeur par défaut. Suivez le guide de migration lors de la mise à niveau.

API-01

### Streaming

Avec "stream": true, la réponse arrive en server-sent events : message_start, pour chaque bloc content_block_start, content_block_delta, content_block_stop, puis message_delta et message_stop, avec des ping entre les deux. Des erreurs peuvent arriver après une réponse 200, sous forme d’événement error dans le flux.

API-02

### Compter les tokens d’abord

POST /v1/messages/count_tokens accepte les mêmes entrées qu’un message (prompt système, outils, images, PDF) et renvoie une estimation des tokens d’entrée. Les outils serveur (sauf l’advisor tool), le connecteur MCP et les images ou documents référencés par URL ou par fichier au lieu d’être intégrés directement y sont refusés.

API-03

### Lire les erreurs

Les erreurs sont du JSON avec error.type, error.message et request_id. Codes importants : 400 requête invalide, 401 authentification, 403 autorisation, 413 trop volumineux, 429 limite atteinte, 500 erreur interne, 529 surchargé. Certaines erreurs précisent en plus la cause dans error.details.error_code. Un 429 sans retry-after peut signifier que le plafond de dépenses mensuel du palier d’usage est atteint ; les nouvelles tentatives n’aident pas alors. Après une forte hausse d’usage, un 429 est possible même sous les rate limits (ramp limits). Depuis octobre 2026, les requêtes Messages et Token Counting peuvent atteindre 128 Mo.

API-04

### Réessayer, mais correctement

Par défaut, les SDK réessaient jusqu’à deux fois (réglable avec max_retries) ; si la réponse porte l’en-tête x-should-retry, ils le suivent, sinon ils réessaient en cas d’erreur de connexion, de délai dépassé, 408, 409, 429 et 5xx. Ils attendent retry-after, sinon un délai exponentiel. Une erreur au milieu d’un flux n’est pas réessayée.

API-05

### Limites de débit

Mesurées en requêtes (RPM), tokens d’entrée (ITPM) et tokens de sortie (OTPM) par minute, selon le niveau d’usage de l’organisation, réapprovisionnées selon le principe du seau à jetons. Les tokens lus dans le cache ne comptent pas pour la limite ITPM ; max_tokens ne compte pas pour la limite OTPM.

API-06

### Citations

Pour des documents (texte, PDF, contenu personnalisé), Claude peut renvoyer les passages justificatifs : char_location, page_location ou content_block_location avec cited_text, qui ne compte pas comme tokens de sortie. Incompatible avec les structured outputs (erreur 400).

Plateformes cloud : Claude est aussi disponible via Amazon Bedrock, Claude Platform on AWS, Claude Models on Google Cloud (géré par Google ou par Anthropic) et Microsoft Foundry – avec la facturation et la gestion des droits du fournisseur cloud, ses propres identifiants et des fonctionnalités qui varient selon la plateforme. Vérifiez la page de la plateforme avant de compter sur une fonction.

PROMPT · Construire une intégration API robustepour Claude Code

```
<objectif>
Intègre l'API Claude dans [service] (SDK officiel, [langage]).
</objectif>

<criteres_acceptation>
- Les réponses sont streamées ; les événements d'erreur du flux sont traités
- Compter les tokens avant les grosses requêtes, rester sous [n]
- Nouvelles tentatives uniquement via max_retries du SDK, respecter retry-after
- Ne pas réessayer 400/401/403, les signaler clairement
- Journaliser le request_id de chaque erreur, jamais la clé API
- Tests avec erreurs 429, 529 et de flux simulées
</criteres_acceptation>
Vérifie paramètres et en-têtes dans la documentation actuelle, pas de mémoire.
```

Recommandation du manuel : toujours streamer les longues réponses (la documentation recommande le streaming ou Message Batches pour les longues requêtes, surtout au-delà de 10 minutes), compter les tokens avant les traitements coûteux, journaliser le request_id et ne jamais répondre à un 429/529 par des boucles maison sans attente.

Sources : [Claude Fable 5.2 & Mythos 5.2 (recommandation de modèle, protections)](https://www.anthropic.com/news/claude-fable-and-mythos-5-2) · [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [API overview (points de terminaison, en-têtes, plateformes cloud)](https://platform.claude.com/docs/en/api/overview) · [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming) · [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) · [API errors (codes d’erreur, nouvelles tentatives)](https://platform.claude.com/docs/en/api/errors) · [Migrating to API version 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21) · [Rate limits](https://platform.claude.com/docs/en/api/rate-limits) · [Citations](https://platform.claude.com/docs/en/build-with-claude/citations)

[← Partie 2 · Planifier & savoir](https://claudebuch.pages.dev/fr/teil2)[Suite : Partie 4 · Automatiser & qualité](https://claudebuch.pages.dev/fr/teil4)

MADE IN SWITZERLAND ClaudeBuch · Feuille 3 sur 7 [↑ Retour au début de cette partie](https://claudebuch.pages.dev/fr/teil3#s7)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
