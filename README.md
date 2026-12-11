<p align="center">
  <img src="site/favicon.svg" width="72" height="72" alt="">
</p>

<h1 align="center">ClaudeBuch</h1>

<p align="center">
  An independent handbook on working with Claude – from prompting and context to skills and MCP, orchestration, quality assurance and security.
</p>

<p align="center">
  <a href="README.de.md">Deutsch</a> · <a href="README.de-CH.md">Deutsch (Schweiz)</a> · <strong>English</strong> · <a href="README.fr.md">Français</a>
</p>

<p align="center">
  <a href="SOURCES.md">Sources</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="SECURITY.md">Security</a> ·
  <a href="https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md">Report an error</a>
</p>

---

## About

ClaudeBuch has seven parts with 23 chapters, each available in German, German (Switzerland), English and French. Every chapter combines explanations, diagrams and copy-ready templates.

### What's inside

| Part | Chapters |
|---|---|
| 1 · Foundations | 01 Understanding the model · 02 The toolbox · 03 Communication |
| 2 · Planning & Knowledge | 04 Goals & approaches (incl. role and leadership models) · 05 Context & memory (incl. project start) · 06 Skills |
| 3 · Tools & Code | 07 Integration: MCP & software · 08 Code, agent or your own model (incl. using the Claude API) |
| 4 · Automation & Quality | 09 Orchestration & workflows (incl. workflows as skills, optimisation) · 10 Quality: unslop, review, self-improvement |
| 5 · Operations & Practice | 11 Efficiency & tokens · 12 Security & isolation (incl. manipulation techniques) · 13 Quick reference (incl. best-result playbook) · 14 Step-by-step guide (incl. specifying the form of the result) · 15 Software project with Claude Code: from repo to release |
| 6 · Cutting Edge | 16 Cutting edge · 17 The most-used skills, dissected · 18 The ClaudeBuch Skill Builder · 19 Sources & further reading |
| 7 · Technique catalogue | 20 Prompt and context techniques · 21 Building blocks of the Claude platform and API · 22 Techniques of Claude Code · 23 From problem to technique |
| Appendix · Skill catalogue | 24 The best skill collections on GitHub by area, with star counts · 25 Needs finder (e.g. command line, software development, data analysis) with an instruction for Claude Code and a terminal command · 26 Install, use automatically, remove |

### Quality standards

- **Sourced:** verifiable statements link to primary sources, above all Anthropic's documentation and engineering blog. The full list is in [SOURCES.md](SOURCES.md).
- **Marked:** verbatim quotes are in quotation marks, with the original and its source.
- **Dated:** all information reflects the state of December 2026. Skill install counts are snapshots with source and date.
- **Separated:** the handbook's own recommendations and rules of thumb are phrased as such, not presented as vendor statements.

Products around Claude change quickly. If you spot outdated or incorrect information, please [report it](https://github.com/Agent4Forensic/ClaudeBuch/issues/new?template=korrektur.md), ideally with a source.

## View locally

The site is plain static HTML: no build, no packages to install, no internet connection needed. Fonts (Space Grotesk, Inter, JetBrains Mono, SIL Open Font License) are in `site/fonts/`; the site loads nothing from outside.

### Offline edition: download, double-click, read

The easiest way: download the package for your system from the [latest release](https://github.com/Agent4Forensic/ClaudeBuch/releases/latest), extract it and double-click the starter. Nothing needs to be installed beforehand; the pages are shown locally and nothing is loaded from the internet.

| System | File | Start (double-click) | Install / remove |
|---|---|---|---|
| Windows 10/11 | `ClaudeBuch-<version>-windows.zip` | `Start ClaudeBuch.cmd` | `Install.cmd` (desktop and Start menu shortcuts) · remove via Settings › Apps or `Uninstall.cmd` |
| macOS | `ClaudeBuch-<version>-macos.zip` | `Start ClaudeBuch.command` | `Install.command` (app in `~/Applications`) · `Uninstall.command` |
| Linux | `ClaudeBuch-<version>-linux.tar.gz` | `./start-claudebuch.sh` | `./install.sh` (application menu) · `~/.local/share/claudebuch/uninstall.sh` |

Installation is for the current user only and needs no administrator rights; uninstalling removes the program folder, shortcuts and (on Windows) the entry under Settings › Apps completely. The scripts are not signed: Windows may show "Windows protected your PC" (→ "More info" › "Run anyway"), macOS may refuse the first start (macOS 14 and older: right-click › Open; macOS 15 and newer: System Settings › Privacy & Security › Open Anyway). Details are in `README.txt` in the package; checksums in `SHA256SUMS.txt`.

### From the repository

**1. Get the files** – either way:

- Without Git: on GitHub **Code → Download ZIP**, then unzip.
- With Git:
  ```sh
  git clone https://github.com/Agent4Forensic/ClaudeBuch.git
  cd ClaudeBuch
  ```

**2. Start** – in the unzipped or cloned folder:

| System | How | Requirement |
|---|---|---|
| Windows | double-click `scripts\start.bat` (or in the command prompt: `scripts\start.bat`) | none – uses Python if installed, otherwise PowerShell (`scripts\serve.ps1`) |
| macOS / Linux | in the terminal: `sh scripts/start.sh` | Python 3 (on macOS via the Xcode Command Line Tools, preinstalled on most Linux systems); without it the script opens the pages directly as files |

The browser opens **http://127.0.0.1:8080** automatically. If not, enter the address by hand (with `http://`, not `https://`). The start page redirects to the browser's language (choose without redirect: `/?wahl`); at the top right and in the footer of every page you can pick DE, DE-CH, EN or FR.

**3. Stop** – press **Ctrl+C** in the server window or close the window.

**Port taken:** `start.sh` automatically switches to the next free port and prints it. Fixed port: `scripts\start.bat 9000` or `sh scripts/start.sh 9000`, then open http://127.0.0.1:9000.

**Without a server:** double-click `site/index.html` (or `site/en/index.html`) to open it in the browser. Content, graphics and fonts work this way too.

The local server is only reachable from your own computer (bound to `127.0.0.1`), not from the network.

## Skill Builder: your own skill through an interview

The folder [`skills/claudbuch-skill-builder/`](skills/claudbuch-skill-builder/) contains an installable Agent Skill. It applies everything in ClaudeBuch and builds, through an interview, exactly the one skill you need – in German, German (Switzerland), English or French.

| Environment | Installation |
|---|---|
| claude.ai | [Download the ZIP](site/downloads/claudbuch-skill-builder.zip) → Customize › Skills → "+" → Upload a skill (code execution must be enabled) |
| Claude Code (personal) | copy the folder to `~/.claude/skills/claudbuch-skill-builder/` |
| Claude Code (project) | copy the folder to `.claude/skills/claudbuch-skill-builder/` in the project |
| skills CLI | `npx skills add Agent4Forensic/ClaudeBuch --skill claudbuch-skill-builder -a claude-code` |

The skill contains two Python helper scripts (validator, packer) as readable source code, no binaries. Read them before running them; every release also includes a SHA-256 checksum of the ZIP.

Details and sources: [`references/install.md`](skills/claudbuch-skill-builder/references/install.md) and chapter 18. To start: "Help me build a skill".

### Work guide: the handbook's rules as a skill

[`skills/claudbuch-work-guide/`](skills/claudbuch-work-guide/) bundles the rules of ClaudeBuch as concise instructions for Claude, each with a chapter reference: prompt review, the right place for context, model, tool and API choices, workflows, reviews and a safe setup. Markdown only, no scripts. Install it like the Skill Builder ([ZIP](site/downloads/claudbuch-work-guide.zip), or copy the folder to `~/.claude/skills/claudbuch-work-guide/`). To start: "Review my prompt using ClaudeBuch".

## Maintenance

ClaudeBuch is designed to be kept up to date by people and Claude Code together:

- [CLAUDE.md](CLAUDE.md) – binding rules for Claude Code (content rules, language versions, sources, fact checking).
- [MAINTENANCE.md](MAINTENANCE.md) – maintenance guide with a monthly freshness-review prompt, a checklist of time-sensitive statements and the correction workflow.
- After content changes: `python3 scripts/check_site.py --sync-de-ch`, `python3 scripts/site_meta.py`, then `python3 scripts/check_site.py` (structure, links, sources, footer, security rules).
- A [weekly workflow](.github/workflows/maintenance.yml) checks the site and all external links and reports problems in the issue "Wöchentlicher Wartungsbericht".

## Project structure

<details>
<summary>Show file tree</summary>

```
site/                     website (static HTML, output directory)
├── index.html            language selection based on the browser language
├── de/ de-ch/ en/ fr/    9 pages each (index.html, teil2.html … teil7.html, skills.html, rechtliches.html), also as .md
├── fonts/                self-hosted fonts with OFL licence texts
├── downloads/            both skills as ZIP
├── llms.txt              overview for AI assistants (llmstxt.org), llms-full.txt (full text DE/EN/FR)
├── sitemap.xml, robots.txt
├── _headers              HTTP security headers (generated)
├── og.png                link preview image (1200 × 630)
└── 404.html, favicon.svg
functions/_middleware.js  geo-restriction (test: scripts/test_middleware.mjs)
skills/                   Skill Builder (incl. validator and packer) and work guide (Agent Skills)
packaging/                build_release.py, windows/, macos/, linux/   offline packages with installer and uninstaller
scripts/                  start.sh, start.bat, serve.ps1   local web server
                          check_site.py                    consistency check (before every commit)
                          site_meta.py                     metadata, Markdown, sitemap, headers
                          test_middleware.mjs              test of the geo-restriction
                          test_skill_scripts.py            test of the Skill Builder scripts
.github/                  workflows/ci.yml           checks on push to main and on pull requests
                          workflows/maintenance.yml  weekly check (site and external links)
                          workflows/packages.yml     builds and tests the offline packages on Windows, macOS, Linux
                          workflows/release.yml      release with notes, offline packages, skill ZIP and checksums
                          workflows/pages.yml        optional GitHub Pages deployment, manual only
                          dependabot.yml             updates for GitHub Actions
                          ISSUE_TEMPLATE/            template for corrections
README.md                 English · README.de.md Deutsch · README.de-CH.md Deutsch (Schweiz) · README.fr.md Français
SECURITY.md               security policy, reporting vulnerabilities
SOURCES.md                all sources (generated from site/de)
CHANGELOG.md              change history
CLAUDE.md                 working instructions for Claude Code
MAINTENANCE.md            maintenance guide and freshness review
CITATION.cff, LICENSE     citation metadata, licence text
```

</details>

## Author, licence & legal

### Author

Idea, concept and content direction: **Jan ([@Agent4Forensic](https://github.com/Agent4Forensic))**. Built with the help of Claude (Anthropic). How to cite: [CITATION.cff](CITATION.cff).

### Licence

© 2026 Jan (Agent4Forensic). ClaudeBuch is licensed under **[Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/)**, full text in [LICENSE](LICENSE).

- **Allowed:** view, read, quote and share unchanged copies non-commercially, each with attribution ("ClaudeBuch, Jan (Agent4Forensic)" with a link) and a reference to the licence. Download and use the Skill Builder for yourself.
- **Not allowed without permission:** sharing modified or translated versions, commercial use.
- Skills you create for yourself with the Skill Builder are your own content.
- Quoted third-party content and linked sources remain subject to the rights of their owners.

### Legal

Liability notice, privacy, use of AI, licence and trademarks: page **Legal & privacy** ([`site/en/rechtliches.html`](site/en/rechtliches.html)). Please report security vulnerabilities confidentially, see [SECURITY.md](SECURITY.md).

### Notice

ClaudeBuch is an independent learning project. It was not created, reviewed or endorsed by Anthropic. Claude is a trademark of Anthropic. All information without guarantee; the current vendor documentation is authoritative.
