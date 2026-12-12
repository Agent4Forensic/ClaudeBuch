<!-- Quelle: https://claudebuch.pages.dev/fr/teil2 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PARTIE 2

# Planifier & savoir

Avant que Claude ne commence : un objectif clair, le bon contexte et des skills qui regroupent le savoir récurrent.

[04 Objectifs](https://claudebuch.pages.dev/fr/teil2#s4)[05 Contexte](https://claudebuch.pages.dev/fr/teil2#s5)[06 Skills](https://claudebuch.pages.dev/fr/teil2#s6)

04 — Objectifs & démarches

## Fixer le quoi et le comment séparément

La plupart des résultats faibles ne viennent pas d'une mauvaise formulation, mais d'un objectif flou. Décrivez d'abord à quoi l'on reconnaît un résultat terminé – puis décidez délibérément quelle part de la démarche vous imposez.

Fig. 4.1 · Objectif × chemin – quatre modes de travail

CHEMIN IMPOSÉ

CHEMIN LIBRE

OBJECTIF CLAIR

### Exécuter

Checklist, script, skill. Claude suit exactement.

### Déléguer

L'agent choisit le chemin, les critères d'acceptation garantissent le résultat.

OBJECTIF FLOU

### Explorer avec méthode

Étapes d'exploration fixes, p. ex. entretien, examen des données.

### Clarifier d'abord

Questions, prototype, options – ne pas encore construire.

Un bon objectif est …

S

Spécifique : un artefact concret – fichier, rapport, fonction, tableau.

V

Vérifiable : des critères auxquels on répond par oui/non ou par un test.

D

Délimité : nommer les non-objectifs – ce qui n'en fait explicitement pas partie.

J

Justifié : à quoi sert le résultat – cela oriente toutes les décisions de détail.

S

Sous contrôle : quand s'arrêter, quand demander, ce qui ne se fait jamais sans validation.

MODÈLE · Objectif & acceptationle quoi

```
<objectif>
Résultat : [artefact concret, emplacement, format]
But : [qui l'utilise pour quoi]
</objectif>

<criteres_acceptation>
- [ ] [critère vérifiable, p. ex. « tous les tests au vert »]
- [ ] [« chaque affirmation avec source fichier:ligne »]
- [ ] [« 2 pages max., public non spécialiste »]
</criteres_acceptation>

<non_objectifs>
- [ce qui ne sera explicitement pas fait]
</non_objectifs>

<stop>
Demande si [condition]. Jamais sans validation :
[supprimer / pousser / envoyer / modifier l'original].
</stop>
```

MODÈLE · Démarchele comment

```
<demarche mode="imposee">
1. [Étape avec outil, p. ex. « calculer le hash »]
2. [Méthode, p. ex. « DuckDB plutôt que pandas »]
3. [Étape de contrôle, p. ex. « script de validation »]
Écarts uniquement après demande.
</demarche>

<!-- ou -->

<demarche mode="libre">
Choisis toi-même le chemin. Principes :
- la solution la plus simple qui remplit tous les critères
- du code pour le traitement des données, pas du travail manuel
- privilégier les bibliothèques déjà présentes dans le dépôt
Justifie ton approche en 3 phrases avant de commencer.
</demarche>
```

Règle empirique fragile · réglementé · recevable en justice → imposer le chemin· créatif · exploratoire → imposer des principes· toujours imposer les critères

### Modèles de rôles et de direction : comment déléguer

Deux questions déterminent la qualité de la délégation à Claude : quel rôle attribuez-vous à Claude – et quel rôle assumez-vous vous-même ? Plus Claude assume de responsabilités, moins vous avez besoin de consignes étape par étape, mais plus l'objectif, les critères d'acceptation et les points de contrôle deviennent importants.

Fig. 4.2 · L'escalier de la délégation – de l'outil au mode PDG (modèle de ce manuel)

NIVEAU 1

### Outil

Vous donnez des instructions exactes, Claude exécute.

NIVEAU 2

### Junior

Tâche étroite, étapes imposées, contrôles fréquents.

NIVEAU 3

### Senior / expert métier

Objectif et critères, chemin libre, contradiction bienvenue.

NIVEAU 4

### Chef d'équipe

Claude décompose, répartit entre des sous-agents, vérifie et fusionne.

NIVEAU 5

### Mode PDG

Vous fixez la vision, le budget, les garde-fous et l'acceptation. Claude planifie et pilote une équipe d'agents sur une longue durée.

← davantage de consignes étape par étape de votre partplus d'autonomie, plus de critères d'acceptation, plus d'isolation →

### Donner un rôle à Claude – ce que cela apporte et ce que cela n'apporte pas

- Anthropic : un rôle dans le prompt système oriente le comportement et le ton vers votre cas d'usage ; une seule phrase fait déjà une différence.

- Recherche : une étude portant sur 162 rôles et 2 410 questions factuelles (EMNLP 2024) a constaté que les personas dans le prompt système n'améliorent pas en moyenne la précision sur des questions objectives ; l'effet de chaque rôle était largement aléatoire.

- Ce qui en découle : utiliser les rôles pour la perspective, le vocabulaire, les exigences et le ton – la précision vient du contexte, du matériel, des exemples et des vérifications, pas du titre « expert ».

Sources : [Prompting best practices (Give Claude a role)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Zheng et al., Findings of EMNLP 2024](https://aclanthology.org/2024.findings-emnlp.888/)

MODÈLE · Briefing de rôlechoisir un niveau, le reste ne change pas

```
<role>
Tu travailles comme [analyste forensique senior / analyste junior /
chef d'une équipe d'agents] pour [public].
</role>

<mandat>
[Ne garder qu'UN seul niveau, supprimer les autres]
Niveau 2 · Junior :  Suis exactement ces étapes : [...]
                     Rends compte brièvement après chaque étape.
Niveau 3 · Senior :  Objectif et critères ci-dessous. Choisis le chemin,
                     contredis-moi si mon approche est faible.
Niveau 4 · Chef :    Décompose, répartis entre des sous-agents, vérifie
                     chaque résultat partiel selon les critères.
</mandat>

<limites>
Budget : [temps / tokens]. Jamais sans validation : [...].
En cas de doute : poser une question, puis attendre.
</limites>
```

### Combiner un grand et un petit modèle

Souvent appelé « big fish, small fish ». Aucune méthode Google portant ce nom n'a pu être trouvée dans une source primaire. Trois schémas de répartition du travail, avec des rôles de direction différents, sont documentés :

Fig. 4.3 · Qui dirige ? Trois modèles pour grand et petit

ORCHESTRATEUR · LE GRAND DIRIGE

grand modèle↓ ↓ ↓

petitpetitpetit

Un modèle central décompose et répartit, d'autres modèles apportent leur contribution ; la source ne précise pas la taille des modèles – un grand modèle avec de plus petits exécutants est une répartition courante. Idéal pour : des tâches larges dont les sous-étapes ne sont pas claires à l'avance.

CONSEILLER · LE PETIT DIRIGE

petit modèle⇅ pour les décisions difficilesle grand modèle conseille

Le petit modèle accomplit lui-même la tâche et ne demande conseil que pour les décisions difficiles. Selon Anthropic, une intelligence proche du grand modèle pour un coût proche du petit (état avril 2026). Idéal pour : de longues exécutions d'agents avec peu de points difficiles.

CASCADE · LE PETIT D'ABORD

petit modèle↓ seulement les cas difficilesgrand modèle

Le petit modèle répond aux cas faciles, une règle transmet les cas difficiles au grand modèle – étudié notamment par Google Research. Idéal pour : gros volumes, cas surtout simples.

Sources : [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [The advisor strategy](https://claude.com/resources/articles/the-advisor-strategy) · [Google Research: Speculative cascades](https://research.google/blog/speculative-cascades-a-hybrid-approach-for-smarter-faster-llm-inference/)

QUELLE APPROCHE QUAND – RÈGLES EMPIRIQUES DE CE MANUEL

APPROCHE

CONVIENT QUAND …

PRUDENCE QUAND …

Outil / junior

le chemin est fixé, des règles s'appliquent ou la valeur probante compte

vous ne connaissez pas vous-même le meilleur chemin

Senior / expert métier

l'objectif est clair, le chemin ouvert et vous souhaitez des contre-arguments

il n'existe pas de critères vérifiables

Sparring / entretien

l'objectif lui-même n'est pas encore clair

un résultat est nécessaire rapidement

Chef d'équipe

la tâche est large et parallélisable

les parties sont très imbriquées – les coûts en tokens augmentent fortement

Mode PDG

un grand projet tourne pendant des heures, avec evals, sandbox et acceptation claire

les critères d'acceptation ou l'isolation manquent

Grand + petit

les coûts comptent et la difficulté varie fortement

chaque décision est difficile – alors directement le grand modèle

Des « entreprises » d'agents ont été étudiées par la recherche – avec des rôles tels que PDG, CTO, programmeur et testeur (ChatDev) ou chef de produit, architecte, ingénieur et QA (MetaGPT). MetaGPT fixe des procédures (SOP) entre les rôles et rapporte des solutions plus cohérentes que les systèmes multi-agents antérieurs fondés sur le chat. Appréciation du manuel : le levier, ce ne sont pas les titres, mais des passations et des vérifications claires.

Sources : [ChatDev (Qian et al.)](https://arxiv.org/abs/2307.07924) · [MetaGPT (Hong et al., ICLR 2024)](https://arxiv.org/abs/2308.00352) · [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps)

05 — Contexte & mémoire

## Ranger le savoir au bon endroit

Le context engineering est la suite du prompting : quelle information se trouve où, quand est-elle chargée – et qu'est-ce qui reste dehors ?

EMPLACEMENT

CONTENU

CHARGÉ

EXEMPLE

Préférences / mémoire

Qui vous êtes, quel type de réponses vous souhaitez

à chaque session

« Réponds en français, de façon technique, avec des exemples de code »

Projet

Fichiers + instructions sur un thème

dans les chats du projet

Supports de cours, guide de style

CLAUDE.md

Commandes, architecture, conventions d'un dépôt

au démarrage de Claude Code

« Tests avec cargo test, pas de unwrap() »

Skill → chapitre 06

Flux de travail réutilisable

nom et description toujours, contenu uniquement pour une tâche adaptée

Modèle de rapport, workflow d'analyse

MCP / connecteur → chapitre 07

Accès à des systèmes externes

noms d'outils au démarrage de la session, schémas et résultats à l'appel

Notion, Drive, base de données, système de tickets

Prompt

Tout ce qui est ponctuel pour la tâche en cours

maintenant

Objectif, données, format de cette demande

### Garder CLAUDE.md léger

Uniquement ce qui sert dans presque chaque session. Placer les détails dans des fichiers séparés et les lier.

### Découper proprement les sessions

Nouvelle tâche → nouveau chat ou /clear. Condenser les longues sessions avec /compact .

### L'état dans des fichiers

Pour les longs projets, faire consigner l'avancement dans un fichier de notes – la session suivante reprend là.

Sources : [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

### Démarrage de projet : instructions initiales, éléments à créer, structure

La première heure d'un projet détermine combien de fois vous devrez réexpliquer la même chose plus tard. Objectif du démarrage : Claude connaît l'objectif et les critères d'acceptation, dispose d'un emplacement fixe pour le savoir durable (instructions de projet ou CLAUDE.md), de limites claires grâce aux droits et d'une vérification à l'aune de laquelle il peut mesurer son travail. Cela vaut pour les projets dans l'app Claude comme pour les dépôts avec Claude Code.

Fig. · Démarrage de projet en six étapes (recommandation)

01

### Clarifier objectif & acceptation

Se faire interviewer par Claude, consigner le résultat dans SPEC.md.

02

### Créer le projet

App Claude : projet. Claude Code : dépôt Git avec un premier commit.

03

### Mettre en place le contexte

Instructions de projet + connaissances, ou /init → raccourcir CLAUDE.md.

04

### Droits & sécurité

deny pour les secrets, ask pour les commandes risquées.

05

### Première tâche en mode plan

Session neuve, SPEC.md comme base, valider le plan, puis construire.

06

### Consigner les acquis

Corrigé deux fois → CLAUDE.md. Processus → skills.

→ L'étape 06 n'est pas une fin, mais une boucle : la configuration grandit à chaque correction, pas par anticipation.

Sources : [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Permission modes](https://code.claude.com/docs/en/permission-modes)

### Instructions initiales

MODÈLE · Prompt de lancementpremier message

```
<projet>
Nom : [nom du projet]
Objectif : [ce qui existe à la fin : artefact, emplacement, format]
But & public : [qui l'utilise pour quoi]
</projet>

<criteres_acceptation>
- [ ] [vérifiable, p. ex. « tous les tests dans tests/ au vert »]
- [ ] [« fonctionne hors ligne sous Windows 11 »]
- [ ] [« chaque affirmation avec source fichier:ligne »]
</criteres_acceptation>

<cadre>
Technique : [langage, frameworks, versions]
Limites : [p. ex. pas de services cloud, pas de nouvelles
  dépendances sans demander]
Non-objectifs : [ce qui n'en fait explicitement pas partie]
</cadre>

<demarche>
1. Ne construis rien pour l'instant. Pose-moi des questions
   (volontiers à choix multiples) jusqu'à ce que tu
   puisses écrire une spécification.
   Écris-la, avec cette démarche (points 2–5) et
   <termine_si>, dans SPEC.md et arrête-toi ; je lance
   le plan et la réalisation dans une nouvelle session
   fondée sur SPEC.md.
2. Ensuite : un plan avec les étapes, les fichiers
   concernés et les risques. Attends la validation.
3. Petites étapes. Après chaque étape,
   lance les tests/checks et montre la commande
   plus la sortie comme preuve.
4. Tiens l'état à jour dans PROGRESS.md :
   fait / ouvert / décisions.
5. Jamais sans validation : [supprimer, pousser, …]
</demarche>

<termine_si>
Tous les critères d'acceptation remplis et prouvés,
PROGRESS.md à jour, points ouverts listés.
</termine_si>
```

Pourquoi ces éléments

1

D'abord se faire interviewer. Anthropic recommande, quand l'objectif n'est pas clair, de demander à Claude un entretien jusqu'à ce qu'une spécification soit établie, puis de l'écrire dans SPEC.md. Ensuite, construire dans une session neuve, pour que le contexte soit propre et qu'une définition écrite de « terminé » existe.

2

Le plan avant le code. En mode plan, Claude lit des fichiers, explore et écrit un plan. Les modifications par les outils de fichiers de Claude sont bloquées jusqu'à la validation ; selon la documentation, les commandes shell lancées pour explorer peuvent toutefois modifier des fichiers. Accès : Shift+Tab, un prompt unique avec /plan ou claude --permission-mode plan.

3

Fournir un contrôle. Sans quelque chose que Claude peut exécuter, il s'arrête quand le travail « a l'air terminé ». Selon la doc, c'est alors vous qui servez de suite de tests. Exigez des preuves : commande exécutée et sortie.

4

L'état dans des fichiers, pas dans l'historique. Le harness d'Anthropic pour les longues exécutions d'agents utilise un fichier de progression (« a log of what agents have done », source : Anthropic Engineering) plus le log Git, que chaque nouvelle session lit en premier. PROGRESS.md en est la variante allégée (recommandation).

5

« Jamais sans validation » n'est qu'un souhait. Claude peut passer outre une phrase de la conversation, et elle peut se perdre lors de la compaction. Ce qui ne doit vraiment jamais arriver va dans des règles deny ou des hooks (voir ci-dessous).

Sources : [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [Permission modes](https://code.claude.com/docs/en/permission-modes) · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

### Éléments à créer

APP CLAUDE · PROJETS

### Projet avec instructions et connaissances

Selon Anthropic, les projets sont des espaces de travail autonomes avec leurs propres historiques de chat et bases de connaissances. Cela décrit la version classique des projets ; une nouvelle version, où un projet est une conversation continue avec des threads parallèles, est déployée progressivement en bêta selon le support (état : décembre 2026).

- Créer : « Projects » → « + New Project ». Le nom et la description, Claude ne les voit pas, ils ne servent qu'à vous.

- « Set project instructions » : règles durables pour chaque chat du projet, p. ex. rôle, ton, format de sortie, obligation de preuve.

- Connaissances du projet : téléverser des documents, des textes ou du code via « + » dans la base de connaissances.

- Gros volumes de connaissances : sur les offres payantes, Claude passe au RAG à l'approche de la limite de contexte, selon le support jusqu'à 10 fois plus de capacité.

- Offre gratuite : cinq projets maximum.

Règle empirique : Dans les instructions va ce qui vaut pour chaque question (court). Dans les connaissances va le matériel de référence (spécification, glossaire, guide de style). La tâche concrète va dans le chat.

Sources : [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) · [How can I create and manage projects?](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

CLAUDE CODE · Squelette de dépôtseulement ce dont vous avez besoin

```
mon-projet/
├── CLAUDE.md            # instructions d'équipe, chaque session
├── CLAUDE.local.md      # personnel, dans .gitignore
├── .mcp.json            # serveurs MCP pour toute l'équipe
├── SPEC.md              # objectif & acceptation (recommandation)
├── PROGRESS.md          # état du travail (recommandation)
├── docs/
│   └── architektur.md   # savoir détaillé, au besoin
├── tests/               # le contrôle pour Claude
└── .claude/
    ├── settings.json    # droits, hooks : à commiter
    ├── settings.local.json  # personnel : ne pas commiter
    ├── rules/           # règles par thème/chemin
    ├── skills/
    │   └── release/SKILL.md # processus récurrent
    └── agents/
        └── reviewer.md  # sous-agent, contexte propre
```

- /init analyse la base de code et génère un CLAUDE.md de départ avec les commandes de build et de test et les conventions. S'il en existe déjà un, il propose des améliorations au lieu de l'écraser. Ensuite, selon la doc, le travail consiste « mostly removing lines » (surtout à supprimer des lignes).

- Selon la doc, la plupart ne modifient que CLAUDE.md et settings.json. Les skills, les règles et les sous-agents sont optionnels et s'ajoutent au besoin.

- settings.local.json est écrit par Claude Code lui-même lorsque vous choisissez « Yes, and don't ask again », et il le garde hors de Git.

Sources : [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Best practices](https://code.claude.com/docs/en/best-practices) · [Settings files and precedence](https://code.claude.com/docs/en/settings)

.claude/settings.json · Droits de départà commiter

```
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask":   ["Bash(git push *)"],
    "deny":  ["Read(./.env)",
              "Read(./.env.*)",
              "Read(./secrets/**)"]
  }
}
```

Autorisations & sécurité dès le départ

- CLAUDE.md est du contexte, pas un mécanisme d'application. Ce qui doit toujours ou ne jamais se produire relève de règles deny, de hooks ou de managed settings (paramètres imposés de façon centrale par l'organisation).

- deny s'applique dans tous les modes, y compris en mode auto et en bypassPermissions. Selon la documentation, les nouvelles sessions interactives dans le terminal et dans VS Code démarrent en mode auto (à partir de Claude Code v2.1.283 ; si le mode auto n'est pas disponible, par exemple parce qu'il est désactivé par un paramètre ou non pris en charge par le modèle, la session démarre en mode manuel).

- Connaître les limites : Une règle Read ne s'applique pas lorsqu'un script ouvre le fichier. Pour une limite au niveau du système d'exploitation, activez en plus la sandbox (/sandbox) et, selon la documentation, désactivez la nouvelle tentative hors sandbox.

- L'équipe et l'individu : deny et ask du fichier commité s'appliquent immédiatement, les règles allow seulement lorsque la personne fait confiance au dossier.

- Rester concis : Anthropic conseille de garder les règles appliquées peu nombreuses. Quarante règles sont le plus souvent des préférences que Claude pourrait peser lui-même.

Sources : [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [Settings files and precedence](https://code.claude.com/docs/en/settings) · [How Claude remembers your project](https://code.claude.com/docs/en/memory)

### Structurer

MODÈLE · CLAUDE.mdObjectif : moins de 200 lignes

```
# Vue d'ensemble du projet
Outil hors ligne d'analyse de bases de données d'apps.
Détails : docs/architektur.md (à lire seulement pour les questions d'architecture)

# Commandes
- Installer : uv sync
- Tous les tests : uv run pytest
- Un test : uv run pytest tests/test_x.py
- Lint : uv run ruff check .

# Architecture (seulement le non-évident)
- src/legacy/ est encore actif, mais ne pas
  reprendre ses patterns dans le nouveau code

# Conventions
- Erreurs via src/lib/errors.py,
  ne jamais lever d'exceptions brutes

# Pièges
- Les tests d'intégration ont besoin de DB_PATH,
  voir .env.example

# Interdits (rappel, application
# par règle deny/hook)
- Aucun accès réseau dans le cœur
```

Règles pour le contenu

- Test avant chaque ligne : Claude pourrait-il trouver cela en lisant le code, et irait-il vérifier ? Si les deux sont oui : supprimer.

- Y ont leur place : les commandes exactes de test, de typecheck et de lint, les endroits trompeurs du code, les décisions qui ne figurent pas dans le dépôt, et tout ce que vous avez déjà dû corriger deux fois.

- Concret plutôt que vague : « Run npm test before committing » plutôt que « Test your changes » (exemples tirés de la doc).

- Structure : titres Markdown et puces, pas de paragraphes denses. Supprimer les contradictions, sinon Claude risque de choisir arbitrairement.

- Imports : @chemin/vers/fichier charge un fichier en plus. Les chemins relatifs partent du fichier qui importe, sur quatre niveaux au maximum. Les imports structurent, mais n'économisent aucun contexte. Un chemin entre backticks n'est pas importé.

- Vérifier : /context all montre si le fichier est chargé. /doctor prompt-audit (à partir de la version 2.1.283) trouve les instructions obsolètes ou contradictoires.

Sources : [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

Fig. · Savoir durable vs. contexte de tâche – qu'est-ce qui va où ?

Managed (organisation)

CLAUDE.md distribué par l'IT, p. ex. /etc/claude-code/CLAUDE.md (Linux). Standards à l'échelle de l'entreprise.

Utilisateur (tous les projets)

~/.claude/CLAUDE.md : vos préférences pour tous les projets, p. ex. style de réponse, format de commit.

Projet (équipe, Git)

./CLAUDE.md ou ./.claude/CLAUDE.md, plus .claude/rules/ (optionnel avec paths:, ne se charge alors que pour les fichiers correspondants).

En local (vous seul, ici)

./CLAUDE.local.md, dans .gitignore: URL de sandbox, vos propres données de test.

Auto-Memory (Claude écrit)

~/.claude/projects/<projet>/memory/. Charge les 200 premières lignes ou 25 Ko de MEMORY.md. Activée par défaut en local.

Tâche (éphémère)

SPEC.md, PROGRESS.md, prompt dans le chat. Une fois terminé, les archiver et ne pas les verser dans CLAUDE.md (recommandation).

Les fichiers ne s'écrasent pas, ils sont concaténés, de la racine du système de fichiers jusqu'au répertoire de travail. Ce qui est le plus proche du dossier de départ, Claude le lit en dernier. Selon la doc, les processus en plusieurs étapes ou le savoir ne concernant qu'une partie du code vont dans un skill ou une règle liée à un chemin plutôt que dans CLAUDE.md. S'il n'y a dans le dépôt qu'un AGENTS.md et pas de CLAUDE.md, Claude Code le lit à la place.

Sources : [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory)

Checklist de démarrage de projet

[ ] Objectif, but et critères d'acceptation vérifiables sont écrits (SPEC.md ou connaissances du projet).

[ ] Les non-objectifs et le « jamais sans validation » sont nommés.

[ ] App Claude : projet créé, instructions de projet courtes, matériel de référence téléversé comme connaissances.

[ ] Claude Code : dépôt Git avec un premier commit, /init exécuté, CLAUDE.md réduit à l'essentiel.

[ ] Les commandes exactes pour les tests, le lint et le typecheck figurent dans CLAUDE.md.

[ ] Il existe au moins un contrôle exécutable (test, script) à l'aune duquel Claude peut mesurer « terminé ».

[ ] .claude/settings.json avec deny pour les secrets et ask pour les commandes risquées, commité.

[ ] CLAUDE.local.md et autres fichiers personnels dans .gitignore.

[ ] Première tâche dans une session neuve en mode plan, plan validé seulement après vérification.

[ ] Règle pour la suite : deux fois la même correction → CLAUDE.md, processus récurrent → skill.

Checklist : compilation personnelle sur la base de [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [How can I create and manage projects?](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

06 — Skills

## Skills : un savoir spécialisé que Claude charge lui-même au besoin

Un skill est un dossier contenant un SKILL.md – des instructions, éventuellement complétées par des scripts, des références et des modèles. Au lieu d'expliquer chaque fois la même chose, vous la rédigez une seule fois. Claude reconnaît lui-même quand le skill convient.

Fig. 6.1 · Progressive disclosure – trois niveaux de chargement

NIVEAU 1

name + description

Toujours chargé. Selon la doc, environ 100 tokens par skill. Claude décide ainsi si le skill convient.

NIVEAU 2

Corps du SKILL.md

Au déclenchement. Le déroulement. Repère : moins de 500 lignes ou 5 000 tokens.

NIVEAU 3

references/ · scripts/ · assets/

Seulement si nécessaire. Le savoir détaillé est lu quand le SKILL.md y renvoie ; les scripts sont exécutés sans que leur code remplisse le contexte.

Fig. 6.2 · Structure d'un dossier de skill

```
analyse-artefacts-sqlite/
├── SKILL.md          ← obligatoire : frontmatter + déroulement
├── references/
│   ├── modeles-schema.md  ← savoir détaillé
│   └── horodatages.md
├── scripts/
│   └── extract_tables.py  ← étapes déterministes
└── assets/
    ├── modele-rapport.md  ← modèles pour la sortie
    └── exemple.md         ← exemple de sortie
```

- Renvoyer seulement à un niveau de profondeur – pas de chaînes de renvois entre fichiers de référence.

- Choisir des noms de fichiers parlants : Claude s'y repère.

- Longues références avec une table des matières au début.

SKILL.md · exemplemodèle prêt à copier

```
---
name: analyse-artefacts-sqlite
description: >-
  Analyse forensique des bases SQLite issues d'apps (tables,
  horodatages, artefacts). À utiliser quand l'utilisateur mentionne
  un fichier .db/.sqlite, des fichiers WAL ou une « base d'app ».
---

# Analyse d'artefacts SQLite

## Déroulement
Copie cette checklist et coche-la :
- [ ] 1. Calculer le hash du fichier original (travailler uniquement sur une copie)
- [ ] 2. Exécuter `python scripts/extract_tables.py <fichier>`
- [ ] 3. Convertir les horodatages selon references/horodatages.md
- [ ] 4. Rédiger le rapport selon assets/modele-rapport.md

## Règles
- Ne jamais modifier l'original – valeur probante.
- Présenter séparément constats et interprétations.
- Format d'heure inconnu : le signaler, ne pas deviner.

## Exemple
Entrée : msgstore.db → sortie : voir assets/exemple.md
```

① NOM

64 caractères max. : minuscules, chiffres, traits d'union ; sans « claude »/« anthropic ». Doit correspondre au nom du dossier.

② DESCRIPTION = DÉCLENCHEUR

Le champ le plus important. Ce que fait le skill et quand il doit s'appliquer – avec les mots que les utilisateurs emploient vraiment. À la troisième personne. 1 024 caractères max. selon le standard ; l'article d'aide de claude.ai indique 200 pour les skills téléversés. Une limite de 200 caractères garantit la compatibilité partout.

③ CHECKLIST

Les déroulements en plusieurs étapes sous forme de liste à cocher – Claude saute alors moins souvent des étapes ; ce qui est impératif est garanti par un script ou un hook.

④ SCRIPTS

Tout ce qui doit toujours se dérouler de la même façon va dans du code – pas dans de la prose.

⑤ RÈGLES MOTIVÉES

Justifier brièvement – Claude applique alors la règle intelligemment, même dans les cas limites.

### Recommandations pour la rédaction de skills

ASTUCE 01

### Formuler la description de manière affirmée

Les skills se déclenchent plutôt trop rarement que trop souvent. Nommer des déclencheurs concrets : types de fichiers, termes, situations.

ASTUCE 02

### N'écrire que ce que Claude ne sait pas

Pas de manuel sur SQLite. Uniquement vos conventions, pièges, formats internes et exigences de qualité.

ASTUCE 03

### Choisir consciemment le degré de liberté

Déroulements fragiles : commandes exactes. Tâches créatives : principes (règle empirique du chapitre 04). Chemin étroit : des garde-fous ; terrain ouvert : une direction.

ASTUCE 04

### Distiller à partir du vrai travail

D'abord résoudre une tâche avec Claude, puis : « Fais-en un skill. » Ce que vous avez dû expliquer plusieurs fois y a sa place.

ASTUCE 05

### Intégrer des boucles de feedback

« Exécuter le script de validation → corriger les erreurs → revérifier. » L'autocontrôle stabilise les résultats.

ASTUCE 06

### Un skill, un objectif

Plutôt plusieurs skills ciblés qu'un skill généraliste – Claude peut en combiner plusieurs.

ASTUCE 07

### Cas de test pour le déclenchement

5 demandes qui doivent déclencher, et 5 qui ne doivent pas déclencher. Affiner la description jusqu'à ce que les deux soient justes.

ASTUCE 08

### Tester avec une instance neuve

Une session écrit le skill, une nouvelle l'utilise. C'est le seul moyen de voir ce qui manque sans vos connaissances préalables.

ASTUCE 09

### Des termes cohérents

Un mot par concept. Si vous alternez entre « extraction », « image » et « acquisition », Claude doit deviner ce que vous entendez.

ANTI-PATTERNS

✕ Description vague comme « Aide pour les documents »

✕ TOUT EN MAJUSCULES et DOIT – paraît sur-directif

✕ Contenu daté (« à partir du mois prochain … ») dans le skill

✕ Dix options au lieu d'une recommandation claire

Sources : [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) · [Agent Skills Specification](https://agentskills.io/specification) · [Claude.ai : créer des skills](https://claude.com/docs/skills/how-to.md) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)

[← Partie 1 · Fondamentaux](https://claudebuch.pages.dev/fr/)[Suite : Partie 3 · Outils & code](https://claudebuch.pages.dev/fr/teil3)

MADE IN SWITZERLAND ClaudeBuch · Feuille 2 sur 7 [↑ Retour au début de cette partie](https://claudebuch.pages.dev/fr/teil2#s4)

Projet d'apprentissage indépendant, ni créé ni vérifié par Anthropic. Claude est une marque d'Anthropic. Rédigé avec l'aide de Claude ; responsabilité éditoriale : Jan (Agent4Forensic). Informations à jour en décembre 2026.
