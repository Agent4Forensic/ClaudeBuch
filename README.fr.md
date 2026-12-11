<p align="center">
  <img src="site/favicon.svg" width="72" height="72" alt="">
</p>

<h1 align="center">ClaudeBuch</h1>

<p align="center">
  Un manuel indépendant pour travailler avec Claude – du prompting et du contexte aux skills et au MCP, jusqu’à l’orchestration, l’assurance qualité et la sécurité.
</p>

<p align="center">
  <a href="README.de.md">Deutsch</a> · <a href="README.de-CH.md">Deutsch (Schweiz)</a> · <a href="README.md">English</a> · <strong>Français</strong>
</p>

<p align="center">
  <a href="SOURCES.md">Sources</a> ·
  <a href="CHANGELOG.md">Modifications</a> ·
  <a href="SECURITY.md">Sécurité</a> ·
  <a href="https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md">Signaler une erreur</a>
</p>

---

## À propos

Le ClaudeBuch comprend sept parties et 23 chapitres, chacun en allemand, allemand (Suisse), anglais et français. Chaque chapitre associe explications, diagrammes et modèles à copier.

### Contenu

| Partie | Chapitres |
|---|---|
| 1 · Fondamentaux | 01 Comprendre le modèle · 02 La boîte à outils · 03 Communication |
| 2 · Planifier & savoir | 04 Objectifs & démarches (y c. modèles de rôles et de conduite) · 05 Contexte & mémoire (y c. démarrage de projet) · 06 Skills |
| 3 · Outils & code | 07 Intégration : MCP & logiciels · 08 Code, agent ou modèle maison (y c. utiliser l’API Claude) |
| 4 · Automatiser & qualité | 09 Orchestration & workflows (y c. workflows dans un skill, optimisation) · 10 Qualité : unslop, revue, auto-amélioration |
| 5 · Exploitation & pratique | 11 Efficacité & tokens · 12 Sécurité & isolation (y c. techniques de manipulation) · 13 Aide-mémoire (y c. playbook du meilleur résultat) · 14 Guide pas à pas (y c. définir la forme du résultat) · 15 Projet logiciel avec Claude Code : du dépôt à la release |
| 6 · Cutting edge | 16 Cutting edge · 17 Les skills les plus utilisés, disséqués · 18 Le Skill-Builder ClaudeBuch · 19 Sources & lectures complémentaires |
| 7 · Catalogue des techniques | 20 Techniques de prompt et de contexte · 21 Briques de la plateforme Claude et de l’API · 22 Techniques de Claude Code · 23 Du problème à la technique |
| Annexe · Catalogue de skills | 24 Les meilleures collections de skills sur GitHub par domaine, avec le nombre d’étoiles · 25 Outil de choix (p. ex. ligne de commande, développement logiciel, analyse de données) avec instruction pour Claude Code et commande de terminal · 26 Installer, utiliser automatiquement, désinstaller |

### Exigences de qualité

- **Sourcé :** les affirmations vérifiables renvoient à des sources primaires, surtout la documentation et le blog d’ingénierie d’Anthropic. La liste complète figure dans [SOURCES.md](SOURCES.md).
- **Signalé :** les citations littérales sont entre guillemets, avec l’original et la source.
- **Daté :** toutes les informations sont à jour en décembre 2026. Les nombres d’installations de skills sont des instantanés avec source et date.
- **Distingué :** les recommandations et règles empiriques du manuel sont formulées comme telles et ne sont pas présentées comme des indications du fabricant.

Les produits autour de Claude évoluent vite. Si tu remarques une information obsolète ou erronée, [signale-la](https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md), idéalement avec une source.

## Consulter en local

Le site est du HTML statique : pas de build, aucun paquet à installer, aucune connexion Internet nécessaire. Les polices (Space Grotesk, Inter, JetBrains Mono, SIL Open Font License) se trouvent dans `site/fonts/` ; le site ne charge rien de l’extérieur.

### Édition hors ligne : télécharger, double-cliquer, lire

Le plus simple : télécharger le paquet pour ton système dans la [dernière version publiée](https://github.com/Agent4Forensic/ClaudeBuch/releases/latest), le décompresser et double-cliquer sur le lanceur. Rien n'est à installer au préalable ; les pages s'affichent en local et rien n'est chargé depuis Internet.

| Système | Fichier | Démarrer (double-clic) | Installer / désinstaller |
|---|---|---|---|
| Windows 10/11 | `ClaudeBuch-<version>-windows.zip` | `Start ClaudeBuch.cmd` | `Install.cmd` (raccourcis sur le bureau et dans le menu Démarrer) · désinstaller via Paramètres › Applications ou `Uninstall.cmd` |
| macOS | `ClaudeBuch-<version>-macos.zip` | `Start ClaudeBuch.command` | `Install.command` (app dans `~/Applications`) · `Uninstall.command` |
| Linux | `ClaudeBuch-<version>-linux.tar.gz` | `./start-claudebuch.sh` | `./install.sh` (menu des applications) · `~/.local/share/claudebuch/uninstall.sh` |

L'installation concerne uniquement l'utilisateur courant et ne demande pas de droits d'administrateur ; la désinstallation supprime entièrement le dossier du programme, les raccourcis et (sous Windows) l'entrée dans Paramètres › Applications. Les scripts ne sont pas signés : Windows peut afficher « Windows a protégé votre ordinateur » (→ « Informations complémentaires » › « Exécuter quand même »), macOS peut refuser le premier démarrage (macOS 14 et antérieur : clic droit › Ouvrir ; à partir de macOS 15 : Réglages Système › Confidentialité et sécurité › Ouvrir quand même). Détails dans `README.txt` du paquet (anglais ; `LIESMICH.txt` en allemand), sommes de contrôle dans `SHA256SUMS.txt`.

### Depuis le dépôt

**1. Récupérer les fichiers** – au choix :

- Sans Git : sur GitHub **Code → Download ZIP**, puis décompresser.
- Avec Git :
  ```sh
  git clone https://github.com/Agent4Forensic/ClaudeBuch.git
  cd ClaudeBuch
  ```

**2. Démarrer** – dans le dossier décompressé ou cloné :

| Système | Comment | Prérequis |
|---|---|---|
| Windows | double-clic sur `scripts\start.bat` (ou dans l’invite de commandes : `scripts\start.bat`) | aucun – utilise Python s’il est installé, sinon PowerShell (`scripts\serve.ps1`) |
| macOS / Linux | dans le terminal : `sh scripts/start.sh` | Python 3 (sous macOS via les Xcode Command Line Tools, préinstallé sur la plupart des systèmes Linux) ; sans Python, le script ouvre directement les pages comme fichiers |

Le navigateur ouvre automatiquement **http://127.0.0.1:8080**. Sinon, saisir l’adresse à la main (avec `http://`, pas `https://`). La page d’accueil redirige vers la langue du navigateur (choix sans redirection : `/?wahl`) ; en haut à droite et dans le pied de chaque page, on peut choisir DE, DE-CH, EN ou FR.

**3. Arrêter** – appuyer sur **Ctrl+C** dans la fenêtre du serveur ou fermer la fenêtre.

**Port occupé :** `start.sh` passe automatiquement au port libre suivant et l’indique. Port fixe : `scripts\start.bat 9000` ou `sh scripts/start.sh 9000`, puis ouvrir http://127.0.0.1:9000.

**Sans serveur :** double-cliquer sur `site/index.html` (ou `site/fr/index.html`). Contenus, graphiques et polices fonctionnent aussi ainsi.

Le serveur local n’est accessible que depuis ton propre ordinateur (lié à `127.0.0.1`), pas depuis le réseau.

## Skill Builder : ton propre skill par entretien

Le dossier [`skills/claudbuch-skill-builder/`](skills/claudbuch-skill-builder/) contient un Agent Skill installable. Il applique tout le contenu du ClaudeBuch et construit, par un entretien, exactement le skill dont tu as besoin – en allemand, allemand (Suisse), anglais ou français.

| Environnement | Installation |
|---|---|
| claude.ai | [Télécharger le ZIP](site/downloads/claudbuch-skill-builder.zip) → Customize › Skills → « + » → Upload a skill (l’exécution de code doit être activée) |
| Claude Code (personnel) | copier le dossier dans `~/.claude/skills/claudbuch-skill-builder/` |
| Claude Code (projet) | copier le dossier dans `.claude/skills/claudbuch-skill-builder/` du projet |
| skills CLI | `npx skills add Agent4Forensic/ClaudeBuch --skill claudbuch-skill-builder -a claude-code` |

Le skill contient deux scripts Python d’aide (validateur, empaqueteur) sous forme de code source lisible, sans fichiers binaires. Lis-les avant de les exécuter ; chaque release contient en plus une somme de contrôle SHA-256 du ZIP.

Détails et sources : [`references/install.md`](skills/claudbuch-skill-builder/references/install.md) et chapitre 18. Pour commencer : « Aide-moi à créer un skill ».

### Guide de travail : les règles du manuel sous forme de skill

[`skills/claudbuch-work-guide/`](skills/claudbuch-work-guide/) regroupe les règles du ClaudeBuch sous forme d’instructions concises pour Claude, chacune avec un renvoi au chapitre : vérifier un prompt, le bon emplacement pour le contexte, le choix du modèle, des outils et de l’API, les workflows, les revues et une configuration sûre. Uniquement du Markdown, aucun script. Installation comme pour le Skill Builder ([ZIP](site/downloads/claudbuch-work-guide.zip) ou copier le dossier dans `~/.claude/skills/claudbuch-work-guide/`). Pour commencer : « Vérifie mon prompt selon le ClaudeBuch ».

## Maintenance

Le ClaudeBuch est conçu pour être tenu à jour conjointement par des personnes et par Claude Code :

- [CLAUDE.md](CLAUDE.md) – règles contraignantes pour Claude Code (règles de contenu, versions linguistiques, sources, vérification des faits).
- [MAINTENANCE.md](MAINTENANCE.md) – guide de maintenance avec prompt mensuel de vérification, liste des informations sensibles au temps et procédure de correction.
- Après une modification du contenu : `python3 scripts/check_site.py --sync-de-ch`, `python3 scripts/site_meta.py`, puis `python3 scripts/check_site.py` (structure, liens, sources, pied de page, règles de sécurité).
- Un [workflow hebdomadaire](.github/workflows/maintenance.yml) contrôle le site et tous les liens externes et signale les problèmes dans l’issue « Wöchentlicher Wartungsbericht ».

## Structure du projet

<details>
<summary>Afficher l’arborescence</summary>

```
site/                     site web (HTML statique, répertoire de sortie)
├── index.html            choix de la langue selon le navigateur
├── de/ de-ch/ en/ fr/    9 pages chacun (index.html, teil2.html … teil7.html, skills.html, rechtliches.html), aussi en .md
├── fonts/                polices hébergées sur le site avec textes de licence OFL
├── downloads/            les deux skills en ZIP
├── llms.txt              aperçu pour assistants IA (llmstxt.org), llms-full.txt (texte intégral DE/EN/FR)
├── sitemap.xml, robots.txt
├── _headers              en-têtes HTTP de sécurité (générés)
├── og.png                image d’aperçu des liens (1200 × 630)
└── 404.html, favicon.svg
functions/_middleware.js  restriction géographique (test : scripts/test_middleware.mjs)
skills/                   Skill Builder (avec validateur et empaqueteur) et guide de travail (Agent Skills)
packaging/                build_release.py, windows/, macos/, linux/   paquets hors ligne avec installation et désinstallation
scripts/                  start.sh, start.bat, serve.ps1   serveur web local
                          check_site.py                    contrôle de cohérence (avant chaque commit)
                          site_meta.py                     métadonnées, Markdown, sitemap, en-têtes
                          test_middleware.mjs              test de la restriction géographique
                          test_skill_scripts.py            test des scripts du Skill Builder
.github/                  workflows/ci.yml           contrôles lors d’un push sur main et des pull requests
                          workflows/maintenance.yml  contrôle hebdomadaire (site et liens externes)
                          workflows/packages.yml     construit et teste les paquets hors ligne sous Windows, macOS, Linux
                          workflows/release.yml      release avec notes, paquets hors ligne, ZIP du skill et sommes de contrôle
                          workflows/pages.yml        déploiement GitHub Pages optionnel, manuel uniquement
                          dependabot.yml             mises à jour des GitHub Actions
                          ISSUE_TEMPLATE/            modèle pour les corrections
README.md                 English · README.de.md Deutsch · README.de-CH.md Deutsch (Schweiz) · README.fr.md Français
SECURITY.md               politique de sécurité, signalement de vulnérabilités
SOURCES.md                toutes les sources (générées depuis site/de)
CHANGELOG.md              historique des modifications
CLAUDE.md                 instructions de travail pour Claude Code
MAINTENANCE.md            guide de maintenance et vérification de l’actualité
CITATION.cff, LICENSE     métadonnées de citation, texte de licence
```

</details>

## Auteur, licence et mentions légales

### Auteur

Idée, concept et orientation du contenu : **Jan ([@Agent4Forensic](https://github.com/Agent4Forensic))**. Réalisé avec l’aide de Claude (Anthropic). Pour citer : [CITATION.cff](CITATION.cff).

### Licence

© 2026 Jan (Agent4Forensic). Le ClaudeBuch est placé sous licence **[Creative Commons Attribution – Pas d’Utilisation Commerciale – Pas de Modification 4.0 International (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.fr)**, texte intégral dans [LICENSE](LICENSE).

- **Autorisé :** consulter, lire, citer et partager des copies non modifiées à des fins non commerciales, avec attribution (« ClaudeBuch, Jan (Agent4Forensic) » et lien) et mention de la licence. Télécharger et utiliser le Skill Builder pour soi.
- **Interdit sans accord :** diffuser des versions modifiées ou traduites, utilisation commerciale.
- Les skills que tu crées pour toi avec le Skill Builder sont ton propre contenu.
- Les contenus tiers cités et les sources liées restent soumis aux droits de leurs titulaires.

### Mentions légales

Responsabilité, protection des données, usage de l’IA, licence et marques : page **Juridique & confidentialité** ([`site/fr/rechtliches.html`](site/fr/rechtliches.html)). Signale les vulnérabilités de manière confidentielle, voir [SECURITY.md](SECURITY.md).

### Avertissement

Le ClaudeBuch est un projet d’apprentissage indépendant. Il n’a pas été créé, vérifié ni approuvé par Anthropic. Claude est une marque d’Anthropic. Toutes les informations sont fournies sans garantie ; seule la documentation actuelle du fabricant fait foi.
