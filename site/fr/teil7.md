<!-- Quelle: ClaudeBuch, fr/teil7.html · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-14 -->

PARTIE 7

# Catalogue des techniques

Toutes les techniques au même endroit : prompting et contexte, les briques de la plateforme Claude et de l’API, les fonctions de Claude Code – avec, pour chacune, le principe, l’usage et la limite. Pour consulter et pour apprendre.

[20 Prompt & contexte](#s20)[21 Plateforme & API](#s21)[22 Claude Code](#s22)[23 Problème → technique](#s23)

20 — Techniques de prompt et de contexte

## Techniques de prompt et de contexte en un coup d’œil

Chaque carte nomme la technique, son principe et sa limite. L’ordre forme un parcours : d’abord les bases (P-01 à P-08), puis le pilotage de la réflexion et du format (P-09 à P-12), puis les agents, la qualité et la sécurité (P-13 à P-21), enfin le réglage fin du comportement (P-22 à P-28). Les chapitres 03 à 14 approfondissent ces techniques.

Bases

P-01

### Formuler clairement et directement

Écrivez ce que vous voulez : but, périmètre, forme. Claude exécute ce qui est écrit, pas ce qui était sous-entendu – ce qui manque est deviné. Approfondissement : chapitre 03.

P-02

### Donner le contexte et la raison

Expliquez à quoi sert une consigne. À partir de la raison, Claude peut déduire les cas que la règle ne cite pas ; une règle nue n’est suivie qu’à la lettre.

P-03

### Donner des exemples (few-shot)

Les exemples pilotent le format, le ton et la structure de façon très fiable. La documentation conseille 3 à 5 exemples : proches du cas d’usage, assez variés, placés dans des balises <example>. Limite : Claude imite les exemples de près – des exemples trop semblables donnent des sorties trop semblables.

P-04

### Structurer avec des balises XML

Des balises comme <instructions>, <contexte>, <donnees> séparent consigne, matériau et entrée. Cela réduit la probabilité que Claude lise des données comme une tâche ; ce n’est pas une barrière de sécurité (chapitre 12). Les noms sont libres, mais doivent rester cohérents.

P-05

### Rôle dans le prompt système

Un rôle dans le prompt système oriente le comportement et le ton vers l’usage ; selon la documentation, une seule phrase fait déjà une différence. Un rôle ne remplace pas le savoir : ce que Claude doit savoir va dans le contexte, comme matériau (chapitre 04).

P-06

### Données longues en haut, question en bas

Les longs documents vont au début du prompt, la question et les consignes à la fin ; selon la documentation, cela améliore les résultats sur tous les modèles. Placez chaque document dans ses propres balises, avec sa source.

P-07

### Citer d’abord, conclure ensuite

Pour les longs documents, faites d’abord extraire des citations mot pour mot et fondez l’analyse uniquement sur elles. La réponse reste ainsi liée au texte ; si Claude ne trouve aucun passage, il doit le dire.

P-08

### Autoriser l’incertitude

Autorisez expressément « je n’ai pas assez d’informations ». Sans cette permission, un modèle de langage comble les lacunes par un texte plausible. La documentation en fait la première mesure contre les hallucinations.

Piloter la réflexion, le format et le déroulement

P-09

### Orienter la réflexion plutôt que la forcer

Les modèles actuels réfléchissent de façon adaptative : Claude décide à chaque requête s’il réfléchit et combien, selon l’effort et la difficulté (A-01, A-02). Dans le prompt, vous orientez ce sur quoi il réfléchit, par exemple « après chaque résultat d’outil, vérifier sa qualité, puis choisir l’étape suivante ».

P-10

### Piloter le format de sortie

Quatre leviers selon la documentation : dire ce que Claude doit faire (plutôt que ce qu’il ne doit pas faire) ; indiquer des balises de format ; écrire le prompt dans le style voulu, car le style du prompt déteint sur la réponse ; donner des consignes détaillées pour des préférences de format précises. Pour un JSON garanti valide : les sorties structurées (A-03).

P-11

### Préremplissage : plus disponible

On pouvait autrefois imposer le début de la réponse (préremplissage). À partir de la génération 4.6, un dernier message assistant prérempli renvoie une erreur 400 selon la documentation. Remplacement : sorties structurées, consignes de format dans le prompt système, balises de format.

P-12

### Enchaîner les prompts

Découpez une tâche en plusieurs appels lorsque des résultats intermédiaires doivent être vérifiés, journalisés ou servir d’aiguillage. Schéma le plus courant : brouillon → revue selon des critères → révision. Pour le seul raisonnement, l’enchaînement est plus rarement nécessaire : la réflexion adaptative s’en charge. Approfondissement : chapitre 09.

Agents, qualité et sécurité

P-13

### Boucle de vérification et seconde instance

Donnez à Claude une vérification qu’il peut lancer lui-même (tests, build, comparaison) et faites évaluer les résultats par une instance neuve, sans connaissance préalable. Sans vérification, seule l’apparence décide si le travail est terminé. Approfondissement : chapitres 10 et 15.

P-14

### Conserver l’état dans des fichiers

Pour un travail sur plusieurs fenêtres de contexte : données structurées (p. ex. état des tests) en JSON, notes d’avancement en texte libre, git comme journal et point de restauration. Une nouvelle session repart alors de l’état des fichiers et non d’un résumé avec pertes. Approfondissement : chapitre 05.

P-15

### Lire d’abord, affirmer ensuite

Pour le code, posez la règle : ne jamais spéculer sur des fichiers non ouverts ; lire les fichiers cités avant de répondre. La documentation recommande précisément cette consigne contre les hallucinations en programmation agentique.

P-16

### Appels d’outils en parallèle

Les modèles actuels lancent d’eux-mêmes en parallèle les appels d’outils indépendants (plusieurs recherches, plusieurs fichiers). Un prompt peut renforcer ou freiner ce comportement. Condition : les appels ne dépendent pas les uns des autres.

P-17

### Critères de réussite et évaluations

Avant d’affiner un prompt, fixez la mesure du succès : spécifique, mesurable, atteignable, pertinente. Construisez ensuite des cas de test et mesurez chaque modification. Sans évaluation, « mieux » n’est qu’une impression. Approfondissement : chapitres 09 et 10.

P-18

### Augmenter la cohérence

Des sorties homogènes naissent d’un format imposé avec précision, d’exemples et d’un corpus fixe à partir duquel Claude répond (retrieval). Pour un JSON conforme à un schéma, la documentation désigne les sorties structurées comme le moyen prévu à cet effet.

P-19

### Retrieval (RAG) et embeddings

Si les documents ne tiennent pas dans le contexte, une étape en amont cherche les passages utiles et ne transmet que ceux-là. Selon la documentation, Anthropic ne propose pas de modèle d’embedding propre et renvoie à des fournisseurs comme Voyage AI. Transmettez les passages sous forme de blocs « search result » avec les citations activées (citations.enabled) : Claude peut alors les citer (A-18).

P-20

### Un contenu tiers n’est pas une consigne

La documentation distingue deux menaces : le jailbreak (l’utilisateur est l’attaquant) et l’injection de prompt indirecte (un contenu tiers – pages web, e-mails, résultats d’outils – contient des consignes). Parades : filtrage des entrées, séparation nette entre données et tâche, droits restreints. Approfondissement : chapitre 12.

P-21

### Garder le prompt système confidentiel

Aucune méthode n’empêche de façon sûre l’extraction d’un prompt. La documentation conseille d’abord de surveiller et filtrer les sorties, et avertit : les consignes défensives dans le prompt compliquent la tâche et peuvent faire baisser la qualité. Les secrets n’ont donc pas leur place dans le prompt.

Affiner le comportement

P-22

### Agir ou proposer

Claude prend la formulation au pied de la lettre : selon la documentation, qui demande des suggestions obtient parfois des suggestions plutôt qu’une mise en œuvre. Dites donc explicitement si Claude doit modifier ou seulement recommander ; le comportement par défaut se fixe dans le prompt système.

P-23

### Vérifier la réversibilité avant d’agir

Pour les agents, la documentation propose un exemple de consigne invitant à considérer la réversibilité et l’impact avant d’agir : les étapes locales et réversibles sans demander, mais une confirmation pour les actions destructrices, difficiles à annuler ou visibles par d’autres. Cette consigne ne remplace pas les limites techniques (C-05, C-07).

P-24

### Éviter la surconception et les astuces de test

La documentation décrit, pour certains modèles, une tendance à créer des fichiers supplémentaires et des abstractions inutiles. Parade : limiter explicitement le périmètre (seulement ce qui est demandé, pas de fonctions en plus). Pour les tests, la documentation précise qu’ils vérifient l’exactitude et ne définissent pas la solution – demandez donc des solutions générales, non ajustées aux cas de test.

P-25

### Longueur, langue et attente

Pilotez la longueur par un nombre de paragraphes ou de phrases plutôt que par un nombre exact de mots. Pour les applications en production, indiquez explicitement la langue cible dans le prompt système. Les modèles actuels utilisent LaTeX par défaut pour les formules ; pour du texte brut, il faut le demander. Contre l’attente, la documentation cite notamment le choix d’un modèle adapté et des prompts et sorties plus courts (A-07).

P-26

### Noter les évals : trois méthodes

La documentation distingue trois méthodes de notation : par code (la plus rapide et la plus fiable, mais sans nuance pour les questions de jugement), par des humains (souple et de grande qualité, mais lente et coûteuse) et par un modèle (passe à l’échelle ; vérifier d’abord sa fiabilité, puis généraliser). Complète P-17.

P-27

### Recherche avec hypothèses concurrentes

Pour les tâches de recherche, la documentation conseille de faire développer à Claude plusieurs hypothèses concurrentes, de consigner son degré de confiance dans des notes d’avancement et de lui faire examiner régulièrement son propre travail d'un œil critique. Cela évite de s’arrêter trop tôt à la première explication plausible.

P-28

### Guides propres à chaque modèle

Les modèles actuels ont leurs propres guides de prompting. Exemple Fable 5.2 (état décembre 2026) : selon la documentation, l’essentiel du gain de capacité est déjà atteint avec l’effort high ; l’effort influe peu sur la longueur des réponses, c’est le rôle du prompt ; le modèle traite une consigne contenant « never » comme absolue – nommez donc explicitement les exceptions. En changeant de modèle, lisez le guide du nouveau modèle.

PROMPT · Clarifier la mission avant de résoudrepour Claude

```
<tache>
[Tâche en une phrase]
</tache>

<materiau>
[Documents, données, exemples – ou « aucun »]
</materiau>

Avant de résoudre la tâche :
1. Indique ce qui te manque pour un bon résultat (but, public, format, critères).
2. Propose comment vérifier le résultat.
3. Dis quand des informations manquent – ne devine pas.
Ne résous la tâche qu’une fois les points 1 et 2 confirmés par moi.
```

Recommandation du manuel : N’appliquez pas toutes les techniques à la fois. Commencez par P-01 à P-03, mesurez le résultat (P-17) et n’ajoutez que la technique qui corrige une erreur observée.

Sources : [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) · [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) · [Increase output consistency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency) · [Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) · [Reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak) · [Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings) · [Search results](https://platform.claude.com/docs/en/build-with-claude/search-results) · [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency) · [Multilingual support](https://platform.claude.com/docs/en/build-with-claude/multilingual-support)

21 — Plateforme et API

## Les briques de la plateforme Claude et de l’API

Qui intègre Claude dans son propre logiciel combine ces briques. Les indications suivent la vue d’ensemble officielle des fonctions et, pour A-26 à A-39, les pages de documentation correspondantes (état décembre 2026). Les fonctions marquées « bêta » ou « research preview » peuvent changer ; chaque page de documentation précise les modèles et plateformes pris en charge. Bases de l’API : chapitre 08.

Réflexion et sortie

A-01

### Réflexion adaptative

Avec thinking: {"type": "adaptive"}, Claude décide à chaque requête s’il réfléchit avant de répondre, et combien. Sur Fable 5.x, Mythos 5.x et Opus 5.5, la réflexion est toujours active ; Sonnet 5.5 refuse "disabled", mais renonce à la réflexion préalable avec "between_tools" jusqu’à l’effort high. Un budget fixe (budget_tokens) n’existe plus que sur les anciens modèles ; les modèles actuels le refusent avec une erreur 400. Ce qui revient n’est jamais le raisonnement brut mais, selon display, un résumé ("summarized") ou un bloc vide ("omitted", valeur par défaut sur de nombreux modèles). La facturation est identique dans les deux cas.

A-02

### Effort

output_config.effort règle le nombre de tokens que Claude consacre à une réponse – réflexion, appels d’outils et texte. Niveaux : low, medium, high, xhigh, max ; tous les modèles ne prennent pas en charge tous les niveaux. La valeur par défaut est high, et medium sur Opus 5.5 et Haiku 5.5. Plus haut, c’est plus approfondi, mais plus lent et plus coûteux.

A-03

### Sorties structurées

Un schéma JSON dans output_config.format (type: "json_schema") impose cette forme à la réponse : la sortie est contrainte par le schéma dès la génération (constrained decoding) et reste donc valide et analysable – sauf si la réponse se termine par stop_reason refusal ou max_tokens (A-05). Des restrictions s’appliquent par rapport au JSON Schema complet. C’est la forme qui est garantie, pas l’exactitude du contenu. Non combinable avec les citations.

A-04

### Strict tool use

strict: true sur une définition d’outil garantit que les entrées produites par Claude pour cet outil respectent toujours son schéma JSON. Votre code n’a alors plus à intercepter des champs manquants ou mal typés.

A-05

### Stop reasons et refus

Chaque réponse indique dans stop_reason pourquoi elle s’arrête : end_turn, max_tokens, stop_sequence, tool_use, pause_turn, refusal ou model_context_window_exceeded. Vérifiez toujours cette valeur avant de lire le contenu. Un refus des classifieurs de sécurité arrive comme une réponse normale, pas comme une erreur ; des mécanismes de repli côté serveur (bêta) et côté client permettent de relancer sur un autre modèle.

A-06

### Task budgets (bêta)

Un task budget indique à Claude combien de tokens sont disponibles pour toute une boucle agentique (réflexion, appels d’outils, résultats, sortie). Le modèle voit un décompte et répartit son travail. Le budget est une indication pour le modèle, pas un plafond strict – la limite appliquée par requête reste max_tokens ; la réponse de l’API ne contient pas de solde.

A-07

### Mode rapide

Le même modèle avec une sortie jusqu’à 2,5 fois plus rapide, à un tarif plus élevé et seulement sur certains modèles et plateformes (en research preview pour certains d’entre eux). Utile pour le travail interactif où l’attente gêne ; pour les traitements de masse sans urgence, préférez le batch (A-14).

Contexte et coûts

A-08

### Fenêtre de contexte

La fenêtre de contexte est tout ce à quoi le modèle peut se référer en répondant, réponse comprise : prompt système, messages, définitions et résultats d’outils, images, documents, réflexion. Les modèles actuels (Fable 5.x, Opus à partir de 4.6, Sonnet à partir de 4.6, Haiku 5.5) disposent de 1 M de tokens, les autres de 200 000 ; sur les modèles à 1 M, une réponse peut atteindre 128 000 tokens (en synchrone ; dans l’API Batch, avec un en-tête bêta, jusqu’à 300 000 sur de nombreux modèles). Plus de contexte n’est pas automatiquement mieux : précision et rappel se dégradent avec la longueur (« context rot »).

A-09

### Prompt caching

Un début de prompt inchangé est mis en cache, puis relu à moindre coût et plus vite à la requête suivante. Le cache couvre le préfixe dans l’ordre tools → system → messages ; si un élément y change, tout ce qui suit est considéré comme nouveau. D’où : le stable en tête, le variable à la fin. Durée de vie de 5 minutes (prolongée à chaque usage) ou de 1 heure ; automatique via un cache_control au niveau supérieur (le point d’arrêt suit le dernier bloc – adapté aux conversations qui s’allongent) ou avec des points d’arrêt explicites à la fin de la partie stable (nécessaire si seul le dernier message change). Contrôle par usage.cache_read_input_tokens et les diagnostics de cache.

A-10

### Compaction (bêta)

L’API remplace les parties anciennes d’une conversation par un résumé que Claude rédige côté serveur – à la demande ou automatiquement à partir d’un seuil de tokens. Les longues exécutions d’agents restent ainsi dans la fenêtre de contexte. Un résumé perd des détails ; ce qui doit absolument subsister va dans des fichiers (P-14).

A-11

### Context editing (bêta)

Retire de l’historique, selon des règles, des contenus choisis avant que le prompt n’atteigne le modèle : anciens résultats d’outils (clear_tool_uses_20250919) ou anciens blocs de réflexion (clear_thinking_20251015). Différence avec la compaction : ici, on efface, on ne résume pas.

A-12

### Outil mémoire

Claude range des informations dans des fichiers sous /memories et les relit lors de conversations ultérieures. L’outil fonctionne côté client : Claude demande des opérations sur fichiers, votre application les exécute et décide où et combien de temps les données sont conservées. Recommandation du manuel : traitez le contenu de la mémoire comme une donnée et vérifiez-le avant de vous y fier.

A-13

### Messages système et threads

Un message de role: "system" au milieu de messages ajoute une consigne sans modifier le prompt système, donc sans toucher au préfixe mis en cache. Les message threads (bêta) laissent l’API conserver brièvement la conversation, de sorte que chaque requête n’envoie que les nouveaux messages ; ils sont expressément « best effort » – l’application doit garder sa propre copie de la conversation.

A-14

### Message batches

De nombreuses requêtes asynchrones dans un même lot, moins chères que des appels unitaires. Limites selon la documentation : 100 000 requêtes ou 256 Mo par lot ; la plupart des lots sont terminés en une heure, les requêtes non traitées expirent après 24 heures ; les résultats restent disponibles 29 jours. Chaque requête porte un custom_id qui permet d’associer le résultat.

A-15

### Files API, images et PDF

Claude lit les images et les PDF, texte, illustrations, graphiques et tableaux compris. Avec la Files API, un fichier est téléversé une fois puis référencé par son file_id ; les fichiers créés par des skills ou par l’exécution de code se téléchargent par ce biais.

Outils

A-16

### Tool use : outils client et serveur

Claude décide, d’après la demande et la description de l’outil, s’il appelle un outil. Les outils client (vos outils, ainsi que bash, text_editor, computer use) sont exécutés par votre application : Claude répond avec stop_reason: "tool_use", votre code renvoie un tool_result. Les outils serveur (recherche web, web fetch, exécution de code, tool search) tournent chez Anthropic. Plusieurs appels dans une même réponse sont possibles ; tous les résultats vont alors dans un seul message utilisateur. Si l’un de vos outils prend plusieurs minutes (tests, build), votre code peut depuis décembre 2026 renvoyer aussitôt un tool_result avec status: "running" et fournir le résultat plus tard ; Claude continue de travailler entre-temps (async tools).

A-17

### Tool search et programmatic tool calling

Deux moyens contre les outils qui remplissent le contexte. Tool search : les outils marqués defer_loading: true ne sont chargés que lorsque Claude les recherche – les catalogues passent ainsi à des centaines, voire des milliers d’outils. Programmatic tool calling : Claude écrit du code qui appelle les outils dans le conteneur d’exécution de code ; les résultats intermédiaires restent dans le code au lieu de repasser par le modèle à chaque appel.

A-18

### Recherche web, web fetch, citations

La recherche web fournit des informations récentes, web fetch le contenu complet d’une page ou d’un PDF à une URL donnée. Les versions récentes filtrent les résultats par du code avant qu’ils n’atteignent le contexte (dynamic filtering). Avec les citations, Claude appuie ses affirmations sur vos documents par les passages exacts ; vos propres résultats de recherche se transmettent en blocs « search result » et se citent de la même façon. Les pages récupérées sont des contenus tiers (P-20).

A-19

### Exécution de code, ordinateur et navigateur

L’outil d’exécution de code permet à Claude de lancer du Python et du Bash dans un conteneur isolé chez Anthropic. Computer use donne à Claude les captures d’écran, la souris et le clavier d’un environnement de bureau ; l’outil browser use lui fait manipuler des pages web dans un navigateur que vous fournissez. Les interfaces graphiques sont l’accès le plus lent et le plus fragile (chapitre 07 : API avant CLI avant navigateur avant computer use).

A-20

### Connecteur MCP et skills dans l’API

Le connecteur MCP (bêta) relie Claude à des serveurs MCP distants directement depuis l’API, sans client MCP propre ; les tunnels MCP (research preview) atteignent des serveurs d’un réseau privé par une connexion uniquement sortante. Les Agent Skills existent aussi dans l’API : skills prêts à l’emploi pour PowerPoint, Excel, Word et PDF, et skills personnels téléversés dans le workspace. Bases : chapitres 06 et 07.

A-21

### Advisor tool (bêta)

Un modèle exécutant plus rapide demande conseil, en cours de travail, à un modèle conseiller plus capable – pour un plan ou une correction de trajectoire. On allie ainsi la vitesse du petit modèle au jugement du grand (répartition des rôles : chapitre 04). Seules certaines paires de modèles sont admises.

Exploiter des agents

A-22

### Quatre voies vers un agent

(1) Votre propre boucle sur la Messages API : contrôle total, tout est à construire. (2) Le tool runner des SDK (bêta) : le SDK gère la boucle, vous fournissez les outils. (3) Claude Agent SDK : Claude Code en bibliothèque Python et TypeScript, avec outils intégrés, sur votre infrastructure. (4) Claude Managed Agents (bêta) : Anthropic exploite la boucle et le bac à sable ; depuis novembre 2026, le service entier peut aussi tourner sur votre propre infrastructure, et depuis décembre 2026 il est disponible en bêta sur Amazon Bedrock. Ces voies diffèrent par qui fournit la boucle et qui fournit l’environnement d’exécution.

A-23

### Managed Agents : configuration et session

Une configuration d’agent regroupe, de façon versionnée, le modèle, le prompt système, les outils, les serveurs MCP et les skills ; chaque session exécute une telle configuration dans un bac à sable : un conteneur Linux isolé chez Anthropic ou un bac à sable auto-hébergé sur votre infrastructure. Les sessions ont un état : les transcriptions sont conservées jusqu’à ce que vous les supprimiez. Adapté au travail long et asynchrone.

A-24

### Outcomes : un objectif avec évaluateur

Un outcome décrit le résultat visé d’une session, accompagné d’une grille d’évaluation. Un évaluateur distinct contrôle le travail de l’agent ; l’agent révise jusqu’à ce que l’objectif soit atteint ou que le nombre maximal d’itérations (3 par défaut, 20 au plus) soit épuisé. C’est le schéma générateur–évaluateur du chapitre 09 en fonction de plateforme ; la qualité dépend de la grille.

A-25

### Mémoire, multi-agents, planification, droits

Les memory stores conservent des documents texte d’une session à l’autre ; les « dreams » (research preview) réorganisent un store à partir des sessions passées. L’orchestration multi-agents permet à un agent de confier du travail à des sous-agents ou à des workflows. Les scheduled deployments lancent des sessions selon un planning cron. Les permission policies fixent si les outils s’exécutent automatiquement, attendent une validation ou sont contrôlés par le serveur à chaque appel ; les vaults conservent les identifiants, les session budgets posent une limite de dépense stricte par session.

Réglage fin de la requête

A-26

### Preserved thinking

Si votre code renvoie tels quels les blocs de réflexion des tours précédents, Claude peut s’appuyer sur son raisonnement antérieur. Un bloc de réflexion est lié à tout ce qui le précède ; si un élément change, il échoue au contrôle de préfixe et la requête peut se terminer par une erreur 400. N’ajoutez donc qu’à la fin d’une conversation, sans la modifier après coup. Les blocs qu’un autre modèle ne peut pas utiliser ne provoquent pas d’erreur.

A-27

### tool_choice : piloter le choix d’outil

tool_choice accepte auto (par défaut), any (un outil quelconque), tool (un outil précis) et none. Les appels forcés ne fonctionnent pas partout : sur Fable 5.1/5.2, Mythos 5.1/5.2, Opus 5.5 et Sonnet 5.5, any et tool renvoient une erreur 400 selon la documentation (état décembre 2026) ; utilisez alors auto avec strict tool use (A-04). Modifier tool_choice invalide les blocs de messages en cache.

A-28

### Effort par message (bêta)

Un message système au contenu vide portant output_config.effort, placé au milieu de messages, fixe un nouveau niveau d’effort pour les tours suivants. La valeur au niveau supérieur de la requête ne change pas ; le préfixe en cache reste donc valable (A-09). Complète A-02 et A-13.

A-29

### Fallback credit (bêta)

Les caches de prompt valent par modèle. Si vous relancez vous-même sur un autre modèle après un refus, le préfixe devrait y être réécrit. Le refus contient pour cela un jeton que vous transmettez dans fallback_credit_token ; la relance est alors facturée comme si la conversation avait eu lieu dès le départ sur le nouveau modèle. Utile seulement si vous construisez la relance vous-même ; les replis côté serveur et côté client (A-05) l’appliquent d’eux-mêmes.

A-30

### Fine-grained tool streaming

Avec eager_input_streaming: true sur un outil, l’API livre son entrée pendant la génération, sans mise en tampon côté serveur ni validation JSON. Les gros paramètres (contenus de fichiers, code) arrivent plus tôt. Limite : vous pouvez recevoir un JSON partiel ou invalide – la validation revient à votre code.

A-31

### Coordonnées et cadres dans les images

Claude peut localiser des zones dans une image et renvoyer des coordonnées. Ces coordonnées sont des positions en pixels dans l’image que Claude traite – donc dans l’image éventuellement réduite, pas dans l’original. La documentation conseille des coordonnées absolues en pixels plutôt que normalisées. Complète A-15.

A-32

### Combiner les outils

La documentation cite des associations éprouvées, par exemple éditeur de texte et bash : l’éditeur lit et modifie les fichiers, bash lance tests et builds – la boucle habituelle du développement logiciel. L’outil bash est un outil client : votre application maintient un processus bash d’un appel à l’autre, de sorte que l’état persiste entre les commandes. Complète A-16.

Exploitation et écosystème

A-33

### Identifiants de modèle et retraits

Selon la documentation, un identifiant de modèle désigne une version fixe : derrière l’identifiant, le modèle reste le même pendant toute sa durée de vie. Les modèles passent par les étapes legacy, deprecated et retired ; les dates figurent sur la page des retraits. En exploitation : fixez l’identifiant, suivez les retraits et testez avec des évals avant de changer (P-17). Pour les modèles publics, Anthropic annonce le retrait au moins 60 jours à l’avance ; ensuite, les requêtes renvoient une erreur 404. Exemple (état au 12/12/2026) : Sonnet 4.5 est retiré depuis le 30/11/2026, Opus 4.5 suivra le 22/01/2027.

A-34

### Résidence des données

Deux réglages distincts : « inference geo » fixe où le modèle calcule – par requête via inference_geo ou comme valeur par défaut du workspace ; « workspace geo » fixe où les données sont stockées. La documentation précise ce qui est réglable sur chaque plateforme.

A-35

### Authentification sans clés statiques

La workload identity federation remplace les clés d’API de longue durée par des jetons OIDC de courte durée émis par votre fournisseur d’identité. App Attest permet aux applications iOS et macOS d’appeler l’API sans clé embarquée (via le paquet Swift « Claude for Foundation Models », bêta) ; les jetons sont limités à votre workspace et expirent au bout d’une heure. Les deux réduisent les dégâts d’un secret divulgué (chapitre 12).

A-36

### Filigrane de texte

Selon la documentation, le texte des modèles pris en charge porte un filigrane d’Anthropic. Il n’ajoute ni tokens ni caractères cachés et ne contient aucune information sur vous ou votre organisation. Si une requête fixe certains paramètres d’échantillonnage à une valeur autre que la valeur par défaut, la sortie peut ne pas porter le filigrane.

A-37

### Outils pour développeurs

La CLI ant donne accès à l’API Claude depuis le terminal. Un fournisseur Terraform (bêta) gère les ressources sous forme de code. Le middleware des SDK exécute votre code avant l’envoi d’une requête et après la réception de la réponse. Selon la documentation, la compatibilité avec le SDK OpenAI sert à tester et comparer et n’est pas considérée, pour la plupart des cas d’usage, comme une solution durable ou prête pour la production.

A-38

### Managed Agents : webhooks, threads, workflows (bêta)

Les webhooks signalent les événements avec leur type et leur identifiant, pas l’objet complet – votre code va chercher les détails. Dans les sessions multi-agents, chaque agent travaille dans son propre thread ; le flux d’événements de la session est le thread principal, avec une vue condensée de tous (au plus 25 threads enfants à la fois). Un workflow est un programme qu’un agent écrit pour faire tourner de nombreux agents et combiner leurs résultats. Complète A-23 à A-25.

A-39

### Bases de l’API : renvoi

Pas de cartes séparées, car le chapitre 08 les traite en détail : streaming par server-sent events, comptage des tokens avant l’envoi, codes d’erreur et relances, limites de débit et plateformes cloud où tourne l’API. Le choix du modèle y figure aussi.

EXEMPLE · Plusieurs briques dans une requêtePOST /v1/messages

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
          "constat": {"type": "string"},
          "preuves": {"type": "array", "items": {"type": "string"}}
        },
        "required": ["constat", "preuves"],
        "additionalProperties": false
      }
    }
  },
  "system": [
    {"type": "text",
     "text": "[consignes et matériau stables – mis en cache]",
     "cache_control": {"type": "ephemeral"}}
  ],
  "messages": [{"role": "user", "content": "[la question qui change]"}]
}
```

Recommandation du manuel : Ordre de construction : d’abord un appel unique avec un prompt clair, puis les sorties structurées pour la forme, puis le cache pour les coûts, et seulement ensuite les outils et les agents. Chaque niveau ajoute des sources d’erreur ; ne passez au suivant que si le précédent est, mesure à l’appui, insuffisant. Vérifiez les paramètres dans la documentation actuelle avant emploi.

Sources : [Features overview](https://platform.claude.com/docs/en/build-with-claude/overview) · [Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking) · [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) · [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) · [Strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) · [Stop reasons and fallback](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) · [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) · [Task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) · [Fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode) · [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Cache diagnostics](https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics) · [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) · [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) · [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) · [Mid-conversation messages](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages) · [Message threads](https://platform.claude.com/docs/en/build-with-claude/message-threads) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) · [Files API](https://platform.claude.com/docs/en/build-with-claude/files) · [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) · [PDF support](https://platform.claude.com/docs/en/build-with-claude/pdf-support) · [Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · [Async tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools) · [Parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) · [Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) · [Programmatic tool calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling) · [Web search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) · [Web fetch tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool) · [Citations](https://platform.claude.com/docs/en/build-with-claude/citations) · [Code execution tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) · [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) · [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) · [Skills in the API](https://platform.claude.com/docs/en/build-with-claude/skills-guide) · [Advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) · [Tool runner](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner) · [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview) · [Define outcomes](https://platform.claude.com/docs/en/managed-agents/define-outcomes) · [Memory stores](https://platform.claude.com/docs/en/managed-agents/memory) · [Dreams](https://platform.claude.com/docs/en/managed-agents/dreams) · [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) · [Scheduled deployments](https://platform.claude.com/docs/en/managed-agents/scheduled-deployments) · [Permission policies](https://platform.claude.com/docs/en/managed-agents/permission-policies) · [Preserved thinking](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking) · [Per-message effort](https://platform.claude.com/docs/en/build-with-claude/effort-per-message) · [Fallback credit](https://platform.claude.com/docs/en/build-with-claude/fallback-credit) · [Fine-grained tool streaming](https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming) · [Coordinates and bounding boxes](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates) · [Tool combinations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-combinations) · [Bash tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/bash-tool) · [Model IDs and versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency) · [Workload identity federation](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation) · [App Attest](https://platform.claude.com/docs/en/manage-claude/app-attest) · [Text watermark](https://platform.claude.com/docs/en/build-with-claude/text-watermark) · [ant CLI quickstart](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart) · [Terraform provider](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform) · [SDK middleware](https://platform.claude.com/docs/en/cli-sdks-libraries/middleware) · [OpenAI SDK compatibility](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk) · [Managed Agents webhooks](https://platform.claude.com/docs/en/managed-agents/webhooks) · [Session threads](https://platform.claude.com/docs/en/managed-agents/session-threads) · [Workflow runs](https://platform.claude.com/docs/en/managed-agents/workflow-runs) · [MCP tunnels](https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview)

22 — Claude Code

## Les techniques de Claude Code en un coup d’œil

Claude Code est le harnais autour du modèle : il fournit les outils, la gestion du contexte, le contrôle des droits et la boucle qui enchaîne les étapes. Les cartes suivent le glossaire officiel et, pour C-23 à C-35, les pages de documentation correspondantes (état décembre 2026). Les fonctions marquées expérimentales ou research preview peuvent changer ou disparaître. Approfondissement : chapitres 05, 09, 12, 15 et 16.

Principe de base et mémoire

C-01

### Boucle agentique

Claude traite chaque tâche en cycle : rassembler le contexte, agir, vérifier le résultat, recommencer. Chaque résultat d’outil nourrit l’étape suivante ; vous pouvez interrompre et réorienter à tout moment. Un « tour » est une réponse complète, tous appels d’outils compris.

C-02

### CLAUDE.md, AGENTS.md et rules

CLAUDE.md contient des consignes durables que vous rédigez ; il est chargé au début de chaque session. Les fichiers des niveaux utilisateur, projet et organisation sont concaténés, non écrasés. Si un dépôt n’a qu’un AGENTS.md, Claude Code le lit. Les règles de .claude/rules/ peuvent être limitées à des motifs de fichiers avec paths: et ne se chargent alors qu’au besoin.

C-03

### Mémoire automatique

Des notes que Claude rédige lui-même à partir de vos corrections et préférences, par dépôt git, sous ~/.claude/projects/. Au démarrage de la session, le début de l’index MEMORY.md est chargé (les 200 premières lignes ou 25 Ko). Pendant du CLAUDE.md : l’un est écrit par vous, l’autre par Claude.

C-04

### Gérer le contexte

/context montre ce qui occupe de la place. Quand la conversation approche de la limite, Claude Code résume automatiquement (compaction) ; /compact le déclenche à la main, éventuellement avec un point d’attention. Le CLAUDE.md à la racine du projet et la mémoire automatique survivent à la compaction ; les consignes données seulement dans la conversation, pas à coup sûr. /clear ouvre une nouvelle session ; l’ancienne reste accessible par /resume.

Droits et sécurité

C-05

### Modes de permission et règles

Le mode fixe le comportement de base pour les validations : default (appelé « Manual » dans l’interface), acceptEdits, plan, auto, dontAsk, bypassPermissions ; on en change avec Shift+Tab. S’y ajoutent des règles pour chaque appel d’outil, évaluées dans l’ordre deny → ask → allow. En mode plan, Claude explore et présente un plan ; ses outils de fichiers ne modifient rien avant la validation, mais les commandes shell lancées pour explorer peuvent modifier des fichiers. Le skill fourni /fewer-permission-prompts analyse les sessions précédentes et ajoute les appels Bash et MCP courants en lecture seule comme liste d’autorisations dans le .claude/settings.json du projet ; recommandation du manuel : relire le résultat avant de le conserver.

C-06

### Mode auto

Un modèle classifieur distinct examine les actions à votre place, de sorte que la plupart s’exécutent sans question ; pour les actions correspondant à vos règles ask, Claude Code continue de demander. Le classifieur bloque notamment l’extension du périmètre, les infrastructures non fiables et l’injection de prompt. Il réduit le risque, mais ne remplace ni les règles deny ni un bac à sable.

C-07

### Bac à sable et checkpoints

Le bac à sable Bash restreint les commandes shell par des mécanismes du système d’exploitation : vous définissez les fichiers et destinations réseau accessibles. Selon la documentation, ce n’est pas une frontière de sécurité : qui peut influencer les commandes, par exemple via un dépôt piégé, peut le contourner ; pour les exécutions sans surveillance, placez Claude Code dans un conteneur ou une VM. Il ne couvre que les commandes shell ; les outils de fichiers, les serveurs MCP et les hooks s’exécutent en dehors. Les checkpoints sauvegardent, à chaque prompt, les fichiers que Claude modifie ; /rewind ou deux fois Esc restaure le code, la conversation ou les deux. Les modifications faites par des commandes Bash ne sont pas annulées si Claude n’avait pas déjà modifié ce fichier avec ses outils de fichiers.

Étendre

C-08

### Skills et commandes

Un skill est un SKILL.md contenant des consignes, un savoir ou un déroulé. Claude le charge de lui-même lorsqu’il convient à la tâche, ou vous l’appelez avec /nom. Les skills sont le successeur recommandé des commandes personnalisées ; les fichiers de .claude/commands/ continuent de fonctionner. Les skills fournis comme /code-review, /debug, /batch ou /loop sont des prompts, pas une logique figée. Approfondissement : chapitre 06.

C-09

### Hooks

Un hook s’exécute automatiquement à un point fixe du déroulement, par exemple avant un appel d’outil, après une modification de fichier ou au démarrage de la session. Il se compose d’un événement, d’un matcher et d’un handler ; les handlers peuvent être une commande shell, un point de terminaison HTTP, un outil MCP, un prompt LLM ou un sous-agent. Le moment est fixe ; seul un handler sans modèle (commande, HTTP, outil MCP) donne un résultat indépendant du jugement d’un modèle. Approfondissement : chapitres 09 et 15.

C-10

### MCP, connecteurs, tool search

Les serveurs MCP donnent de nouveaux outils à Claude ; on les connecte via /mcp, claude mcp add ou .mcp.json. Un connecteur est un serveur MCP rattaché au compte claude.ai, qui apparaît aussi dans Claude Code après connexion. MCP tool search ne charge au démarrage que les noms et les indications des serveurs ; Claude récupère le schéma complet à la demande. Approfondissement : chapitre 07.

C-11

### Plugins, marketplaces, mods

Un plugin regroupe skills, hooks, sous-agents et serveurs MCP en une unité installable ; les skills de plugin portent l’espace de noms plugin-name:skill-name. La diffusion passe par des marketplaces. Un mod est un plugin fait de handlers JavaScript ou TypeScript qui modifie l’apparence et le comportement de Claude Code lui-même. Les plugins exécutent du code et des consignes de tiers : liste de contrôle au chapitre 12.

C-12

### Styles de sortie

Un style de sortie fixe le rôle, le ton et le format de réponse pour toute la session. Contrairement au CLAUDE.md, qui ajoute le contexte du projet aux consignes par défaut, un style personnalisé peut omettre les consignes par défaut de génie logiciel et faire ainsi de Claude Code autre chose, par exemple un assistant de rédaction.

Déléguer et travailler en parallèle

C-13

### Sous-agents

Un sous-agent travaille dans sa propre fenêtre de contexte, avec son propre prompt système et ses propres droits d’outils, et ne renvoie qu’un résumé. Intérêt : les explorations volumineuses restent hors du contexte principal. Explore, Plan et general-purpose sont intégrés. Un sous-agent ne connaît que ce que dit la mission – elle doit être complète (chapitre 04).

C-14

### Cinq façons de travailler en parallèle

La documentation en cite cinq : les sous-agents (dans une session), l’agent view (claude agents : un écran pour les sessions en arrière-plan ; research preview), les agent teams (plusieurs sessions avec un chef d’équipe, une liste de tâches commune et des échanges directs ; expérimental, désactivé par défaut), les workflows dynamiques (un script qui pilote de nombreux sous-agents) et les Projects (sessions parallèles, appelées threads, depuis une conversation, dans le cloud ou sur votre ordinateur via Remote Control ; bêta publique). Les worktrees git (-w) donnent à chaque session sa propre copie de travail. Approfondissement : chapitres 15 et 16.

C-15

### Boucle de vérification et /goal

Une boucle de vérification donne à Claude un contrôle exécutable (tests, build, comparaison d’images) sur lequel il travaille jusqu’à ce qu’il passe. /goal s’appuie dessus : vous énoncez une condition d’achèvement, un modèle juge après chaque tour si elle est remplie, sinon Claude continue. L’évaluateur n’exécute aucune commande et ne lit aucun fichier lui-même ; il juge d’après ce qui est visible dans la conversation. L’objectif prend fin quand la condition est remplie, jugée impossible, ou qu’une erreur exige votre intervention. Sans condition vérifiable, seule l’apparence décide.

Automatiser et piloter à distance

C-16

### Mode non interactif et Agent SDK

claude -p "…" exécute un prompt puis se termine – pour la CI, les scripts et les pipes (anciennement « headless »). --bare démarre sans hooks, skills, commandes, sous-agents, serveurs MCP, mémoire automatique ni CLAUDE.md, et est recommandé pour la CI. L’Agent SDK offre la même boucle sous forme de bibliothèque Python et TypeScript.

C-17

### Planification et événements

/loop répète un prompt à intervalles dans la session en cours. Les tâches planifiées dans le cloud (anciennement « routines », research preview) s’exécutent selon un planning, sur appel d’API ou sur événements GitHub, même machine éteinte. Les channels (research preview) sont des serveurs MCP qui poussent des événements – résultats de CI, messages de chat – dans une session ouverte. Les événements entrants sont des contenus tiers (P-20).

C-18

### Sessions cloud et Remote Control

Une session cloud continue de tourner sur une infrastructure cloud même ordinateur fermé ; elle part d’un clone neuf du dépôt et ne lit pas votre ~/.claude/ local. Remote Control, à l’inverse, pilote une session locale depuis le téléphone ou le navigateur : code et fichiers restent sur votre machine. /teleport rapatrie une session cloud dans le terminal local, --cloud envoie une tâche dans le cloud.

C-19

### Navigateur et écran

Avec l’extension « Claude in Chrome », Claude Code teste des applications web dans le navigateur visible et partage son état de connexion – il atteint donc tout ce à quoi vous êtes connecté. Computer use dans la CLI (macOS ; bêta publique pour les offres Team et Enterprise) permet à Claude d’ouvrir des applications, de cliquer, de saisir et de voir l’écran. À réserver aux tâches que ni une API ni une CLI ne résolvent, et pas dans des comptes à privilèges élevés.

Qualité, modèle et confort

C-20

### Revue de code à quatre niveaux

Pendant l’écriture : le plugin security-guidance fait vérifier à Claude ses propres modifications à la recherche de vulnérabilités. Dans la session : /code-review examine les modifications de la branche ; en complément, /security-review examine la différence avec la branche par défaut d’origin à la recherche de vulnérabilités comme l’injection, les failles d’authentification et l’exposition de données (nécessite un remote origin), et /simplify remet les modifications au propre sans chercher de bogues. Dans le cloud : /code-review ultra (ultrareview, research preview) lance de nombreux agents de revue. Sur GitHub : le service géré Code Review examine chaque pull request. Aucun niveau ne remplace la validation humaine (chapitre 15).

C-21

### Modèle, effort, vitesse, conseiller

/model choisit le modèle, /effort la profondeur de réflexion, /fast le mode rapide (plus rapide, plus cher, même qualité ; certains modèles seulement). L’advisor tool (expérimental) permet au modèle principal de consulter un modèle plus fort aux moments clés : /advisor opus (aussi fable, sonnet ou un identifiant de modèle complet) l’active et enregistre le choix sous advisorModel, /advisor off le désactive, claude --advisor opus ne vaut que pour une session. Le conseiller doit être classé au moins au niveau du modèle principal ; Haiku 4.5 peut en appeler un, mais ne peut pas l’être. Claude décide lui-même quand le consulter, mais vous pouvez demander une consultation dans le prompt. Selon la doc, il est utile pour les tâches longues en plusieurs étapes et apporte peu aux tâches courtes. Chaque appel lit toute la conversation et compte dans la consommation (/usage) ; contrairement à un changement avec /model, l’activer ou le désactiver ne vide pas le cache de prompt. Indisponible sur Amazon Bedrock, dans l’Agent Platform de Google Cloud et dans Microsoft Foundry. Code Mode (expérimental, désactivé par défaut) fait écrire à Claude du JavaScript qui exécute plusieurs appels d’outils en une étape.

C-22

### Artefacts, messages, liens, voix

Les artefacts publient le résultat d’une session sous forme de page interactive à une adresse privée sur claude.ai. La messagerie inter-sessions permet à Claude d’envoyer des messages texte à vos autres sessions. Les deep links (claude-cli://) ouvrent Claude Code avec un répertoire de travail et un prompt prérempli, non encore envoyé. /voice active la dictée vocale ; l’enregistrement est envoyé aux serveurs d’Anthropic pour transcription.

Session et interfaces

C-23

### Reprendre et dupliquer des sessions

Une session est une conversation enregistrée, liée à un répertoire de projet. claude --continue ouvre la dernière, claude --resume un sélecteur, --from-pr le sélecteur limité aux sessions d’une pull request. /branch copie la conversation en cours et bascule dans la copie ; l’original reste intact – utile pour tenter une seconde approche. L’application de bureau, le web et l’extension VS Code tiennent leurs propres listes de sessions. /rename nomme la session (sans nom, Claude Code en génère un), /export écrit la conversation en texte brut, /cd déplace la session vers un autre répertoire de travail, /add-dir ouvre l’accès aux fichiers d’un répertoire supplémentaire ; l’essentiel de sa configuration .claude/ n’est pas reprise.

C-24

### Mode interactif : /btw, ! et file d’attente

/btw pose une question annexe sur le travail en cours sans allonger l’historique ; elle n’a pas accès aux outils et ne répond qu’à partir de ce qui est déjà dans le contexte. Un ! en début de ligne exécute une commande shell directement, sans passer par Claude ; sa sortie entre dans le contexte. Un message envoyé pendant le travail est mis en file au lieu d’interrompre le tour. /diff montre les modifications. /recap résume la session en une ligne, /copy copie la dernière réponse (avec un nombre, une réponse antérieure ; dans le sélecteur, w écrit dans un fichier, utile par SSH), /tasks affiche le travail en arrière-plan, y compris les sous-agents terminés.

C-25

### Interfaces : IDE, bureau, mobile

Outre le terminal, il existe l’extension VS Code (interface graphique dans l’IDE), un plugin dédié aux IDE JetBrains et l’application de bureau, où Claude Code est l’onglet « Code ». L’application mobile est un client de sessions, pas un lieu d’exécution du code : le code tourne dans le cloud ou sur votre ordinateur via Remote Control (C-18).

C-26

### Consommation et ligne d’état

/usage affiche sous « Session » la consommation de tokens de la session en cours. La ligne d’état est une barre personnalisable : votre script reçoit les données de session en JSON sur stdin et imprime ce qui s’affiche – par exemple le modèle, le remplissage du contexte ou la branche git. /cost et /stats sont des alias. /insights génère un rapport HTML sur vos sessions récentes sur cet ordinateur (projets, usage, points de friction, fonctions à essayer) ; indisponible dans les sessions cloud. Pour réduire la consommation : chapitre 11.

C-27

### Personnaliser et partager

/keybindings ouvre le fichier des raccourcis personnalisés. L’affichage plein écran (/tui fullscreen) est en research preview. Un mode lecteur d’écran s’active sur demande. Les sessions cloud et Remote Control se partagent par un lien pour que d’autres lisent la conversation – vérifiez d’abord ce qu’elle contient. /powerup propose de courtes leçons interactives avec démos animées sur les fonctions de Claude Code ; recommandation du manuel : une bonne entrée en matière pour les nouveaux utilisateurs.

Équipe, cloud et livraison

C-28

### Claude Tag : Claude dans Slack

Avec Claude Tag, toute personne d’un canal Slack peut faire intervenir Claude sur un problème et lui confier du travail. Claude travaille dans un bac à sable éphémère, pas sur votre ordinateur, et n’a au départ aucun accès propre à vos systèmes – les administrateurs le configurent. Disponible pour tous depuis le 08/12/2026 pour les offres Team et Enterprise, pas pour les offres individuelles. Indisponible pour les organisations avec zero data retention ou des clés de chiffrement gérées par le client ; la résidence des données n'est pas prise en charge (état décembre 2026).

C-29

### Claude Ship : de la pull request au merge

Claude Ship réunit des agents qui préparent les pull requests GitHub au merge : Code Review (disponibilité générale), ainsi que PR Steward et Claude Approvals (bêta publique). PR Steward traite les retours de revue et les checks en échec, mais il est conçu pour ne ni approuver ni fusionner. Approvals est un check qui indique qui doit encore approuver. /ship ouvre la pull request depuis la CLI (à partir de v2.1.330). Complète C-20.

C-30

### Claude Security : analyse de vulnérabilités

Le plugin lance dans une session une analyse multi-agents de la base de code : des agents recherchent les vulnérabilités et vérifient chaque constat de façon indépendante avant la rédaction du rapport. Il fonctionne aussi dans GitHub Actions. La documentation impose de n’analyser que du code qui vous appartient ou que vous êtes autorisé à tester. Une analyse ne remplace pas un audit de sécurité par des spécialistes.

C-31

### Configurer les environnements cloud

Un environnement cloud définit ce que trouve une session cloud (C-18) : niveau d’accès réseau, variables d’environnement et script d’installation. Un nouvel environnement démarre au niveau « Limited » avec les gestionnaires de paquets autorisés. Les environnements auto-hébergés exécutent les sessions cloud sur votre propre infrastructure (bêta publique pour Team et Enterprise, désactivés par défaut).

C-32

### Tâches planifiées locales (bureau)

Outre les tâches cloud (C-17), l’application de bureau propose des tâches planifiées locales : elles tournent sur votre machine avec un accès direct aux fichiers et aux outils, mais ne se déclenchent que si l’application est ouverte et l’ordinateur éveillé. Pour des exécutions indépendantes de votre machine, restez sur les tâches cloud.

C-33

### Workflows dynamiques

Un workflow dynamique est un script JavaScript qui orchestre de nombreux sous-agents à la fois. Claude écrit le script pour la tâche décrite et un environnement d’exécution le lance en arrière-plan ; /workflows montre l’avancement par phase. Adapté aux travaux larges et homogènes comme les audits ou les migrations ; le coût croît avec le nombre d’agents. Approfondissement : chapitre 16.

C-34

### L’Agent SDK en détail

L’Agent SDK (A-22) apporte ses propres briques : vous définissez des outils personnalisés avec le serveur MCP intégré au processus du SDK. Les sorties structurées fournissent, à la fin du travail d’un agent, un JSON validé dans la forme voulue. Les sessions peuvent être poursuivies (continue), reprises (resume) ou dupliquées (fork) pour tenter une autre approche sans perdre l’original.

C-35

### CI, évals et passerelles

Outre GitHub Actions (chapitre 15), il existe Claude Code pour GitLab CI/CD (bêta). claude plugin eval exécute un plugin sur une série de cas de test et note les résultats – des évals (P-17) pour les plugins. Une passerelle est un proxy qu’une organisation place entre Claude Code et le fournisseur de modèles, par exemple pour l’authentification et la journalisation centralisées.

AIDE-MÉMOIRE · Commandes de ce chapitreClaude Code

```
/context            Qu’est-ce qui occupe le contexte ?
/compact [focus]    Résumer la conversation
/clear   /resume    Nouvelle session · reprendre une ancienne
/plan               Mode plan : le plan d’abord, les modifications ensuite
/rewind  (Esc Esc)  Revenir à un checkpoint
/goal    Travailler jusqu’à ce que la condition soit remplie
/loop   Exécuter un prompt de façon répétée
/code-review        Examiner les modifications de la branche
/security-review    Chercher des vulnérabilités dans les modifications
/simplify           Remettre les modifications au propre (sans chasse aux bogues)
/model  /effort  /fast   Modèle · profondeur de réflexion · vitesse
/advisor opus|off   Modèle plus fort comme conseiller (expérimental)
/mcp  /config       Serveurs MCP · réglages
/recap  /copy       Résumé en une ligne · copier la dernière réponse
/rename  /export    Nommer la session · enregistrer la conversation en texte
/cd  /add-dir       Changer de répertoire · ajouter un répertoire
/usage  /tasks      Consommation · travail en arrière-plan
/powerup            Leçons interactives sur les fonctions

claude -p "…"       Non interactif (CI, scripts)
claude -w           Session dans son propre worktree git
claude agents       Agent view pour les sessions en arrière-plan
claude --cloud      Exécuter une tâche dans le cloud
```

Recommandation du manuel : Ordre d’apprentissage : d’abord C-01 à C-05 (boucle, mémoire, contexte, droits), puis C-07 et C-15 (revenir en arrière, vérifier), puis C-08 à C-13 (étendre, déléguer). Le travail en parallèle et l’automatisation (C-14, C-16 à C-18) seulement lorsqu’une session unique livre de façon fiable des résultats vérifiables.

Sources : [Claude Code glossary](https://code.claude.com/docs/en/glossary) · [Extend Claude Code](https://code.claude.com/docs/en/features-overview) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Explore the context window](https://code.claude.com/docs/en/context-window) · [Choose a permission mode](https://code.claude.com/docs/en/permission-modes) · [Sandboxing](https://code.claude.com/docs/en/sandboxing) · [Checkpointing](https://code.claude.com/docs/en/checkpointing) · [Skills](https://code.claude.com/docs/en/skills) · [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide) · [MCP in Claude Code](https://code.claude.com/docs/en/mcp) · [Plugins overview](https://code.claude.com/docs/en/plugins/overview) · [Mods overview](https://code.claude.com/docs/en/plugins/mods/overview) · [Output styles](https://code.claude.com/docs/en/output-styles) · [Subagents](https://code.claude.com/docs/en/sub-agents) · [Run agents in parallel](https://code.claude.com/docs/en/agents) · [Worktrees](https://code.claude.com/docs/en/worktrees) · [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal) · [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) · [Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks) · [Automate work with scheduled tasks](https://code.claude.com/docs/en/routines) · [Channels](https://code.claude.com/docs/en/channels) · [Remote Control](https://code.claude.com/docs/en/remote-control) · [Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome) · [Computer use from the CLI](https://code.claude.com/docs/en/computer-use) · [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local) · [Ultrareview](https://code.claude.com/docs/en/ultrareview) · [Security guidance plugin](https://code.claude.com/docs/en/security-guidance) · [Commands](https://code.claude.com/docs/en/commands) · [Fast mode in Claude Code](https://code.claude.com/docs/en/fast-mode) · [Advisor tool in Claude Code](https://code.claude.com/docs/en/advisor) · [Code Mode](https://code.claude.com/docs/en/code-mode) · [Artifacts](https://code.claude.com/docs/en/artifacts) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) · [Deep links](https://code.claude.com/docs/en/deep-links) · [Voice dictation](https://code.claude.com/docs/en/voice-dictation) · [Manage sessions](https://code.claude.com/docs/en/sessions) · [Interactive mode](https://code.claude.com/docs/en/interactive-mode) · [VS Code](https://code.claude.com/docs/en/vs-code) · [JetBrains IDEs](https://code.claude.com/docs/en/jetbrains) · [Desktop app](https://code.claude.com/docs/en/desktop) · [Mobile](https://code.claude.com/docs/en/mobile) · [Costs](https://code.claude.com/docs/en/costs) · [Status line](https://code.claude.com/docs/en/statusline) · [Keybindings](https://code.claude.com/docs/en/keybindings) · [Fullscreen rendering](https://code.claude.com/docs/en/fullscreen) · [Accessibility](https://code.claude.com/docs/en/accessibility) · [Share sessions](https://code.claude.com/docs/en/share-sessions) · [Work with Claude Tag](https://claude.com/docs/claude-tag/overview) · [Claude Ship](https://code.claude.com/docs/en/claude-ship) · [PR Steward](https://code.claude.com/docs/en/pr-steward) · [Claude Approvals](https://code.claude.com/docs/en/approvals) · [/ship](https://code.claude.com/docs/en/ship-command) · [Claude Security](https://code.claude.com/docs/en/claude-security) · [Cloud environments](https://code.claude.com/docs/en/cloud-environments) · [Self-hosted environments](https://code.claude.com/docs/en/self-hosted-environments) · [Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks) · [Dynamic workflows](https://code.claude.com/docs/en/workflows) · [Agent SDK: custom tools](https://code.claude.com/docs/en/agent-sdk/custom-tools) · [Agent SDK: structured outputs](https://code.claude.com/docs/en/agent-sdk/structured-outputs) · [Agent SDK: sessions](https://code.claude.com/docs/en/agent-sdk/sessions) · [GitLab CI/CD](https://code.claude.com/docs/en/gitlab-ci-cd) · [Plugin evals](https://code.claude.com/docs/en/plugin-evals) · [Gateways](https://code.claude.com/docs/en/gateways) · [Claude Tag generally available in Slack](https://claude.com/resources/articles/claude-tag-generally-available-in-slack)

23 — Du problème à la technique

## Quelle technique pour quel problème ?

Le tableau associe des problèmes observés aux techniques de ce catalogue. C’est une recommandation du manuel, non une indication de l’éditeur. Cherchez la ligne qui correspond à votre observation et vérifiez d’abord la mission et le contexte : la plupart des problèmes viennent de la mission ou du contexte, pas du modèle.

ObservationCause probableTechniqueApprofondissement Le résultat manque le butBut, public ou critères absents de la missionP-01, P-02, P-17[Chapitre 03](index.md#s3) La forme ou le ton varieFormat seulement décrit, pas montréP-03, P-10, P-18, A-03[Chapitre 03](index.md#s3) Faits ou citations inventésSavoir absent du contexte ; incertitude non autoriséeP-07, P-08, P-15, P-19, A-18[Chapitre 10](teil4.md#s10) La qualité baisse dans les longues sessionsContexte saturé (« context rot »)P-14, A-08, A-10, A-11, C-04, C-13[Chapitre 05](teil2.md#s5) Claude oublie les règles du projetLa règle n’existait que dans la conversationC-02, C-03, C-09[Chapitre 05](teil2.md#s5) Annoncé « terminé », mais défectueuxAucune vérification exécutableP-13, C-15, C-20, A-24[Chapitre 15](teil5.md#s15) Trop d’outils, mauvais choixDescriptions floues ; le catalogue remplit le contexteA-16, A-17, C-10[Chapitre 07](teil3.md#s7) Coûts ou attente trop élevésLe préfixe change ; effort ou modèle surdimensionnéA-02, A-09, A-21 ; coûts seulement : A-14 (allonge l’attente) ; attente seulement : A-07 (augmente les coûts)[Chapitre 11](teil5.md#s11) Tâche trop grande pour une sessionPas de découpage, pas d’état hors du contexteP-12, P-14, C-13, C-14[Chapitre 09](teil4.md#s9) Claude suit des consignes issues d’un contenu tiersDonnées et tâche non séparées ; droits trop largesP-04, P-20, C-05, C-06, C-07[Chapitre 12](teil5.md#s12) Le même déroulé est réexpliqué sans cesseLe savoir n’existe que dans les têtes ou dans le chatC-02, C-08, C-11, A-20[Chapitre 06](teil2.md#s6) Le travail doit tourner sans surveillanceVérification, limites et arrêt non définisC-06, C-07, C-15, C-16, C-17, C-18, A-06, A-25[Chapitre 15](teil5.md#s15)

Recommandation du manuel : Si une technique n’aide pas, réexaminez d’abord la cause au lieu d’en empiler une deuxième. Des parades superposées rendent les prompts longs et contradictoires – donc moins fiables.

Sources : [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

[← Partie 6 · Cutting edge](teil6.md)[Retour au début](index.md)

MADE IN SWITZERLAND ClaudeBuch · Feuille 7 sur 7 [↑ Retour au début de cette partie](#s20)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
