<!-- Quelle: https://claudebuch.pages.dev/en/teil6 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PART 6

# Cutting Edge

The current state of the art, the most-used skills in detail, this handbook's Skill Builder – and the primary sources for further reading.

[16 Cutting Edge](https://claudebuch.pages.dev/en/teil6#s16)[17 Skills dissected](https://claudebuch.pages.dev/en/teil6#s17)[18 Skill Builder](https://claudebuch.pages.dev/en/teil6#s18)[19 Sources](https://claudebuch.pages.dev/en/teil6#s19)

16 — Cutting Edge

## What leading projects do differently today

Checked against Anthropic's documentation and engineering blog (as of December 2026). Key developments that make the difference between “works” and “works reliably and cheaply for hours”.

Radar 1 · Context engineering, not just prompting

Anthropic describes context as a finite “attention budget”: as the token count grows, the ability to recall information precisely declines (Context Rot). The goal is the smallest set of highly relevant tokens – not the biggest window.

- Just-in-time: keep paths and queries in context, load content via tools only when needed.

- Structured notes: Progress in files (to-do list, PROGRESS.md – Chapter 05) outside the window.

- Subagents: search and detailed work in isolation, only the condensed result comes back.

Source: [Anthropic Engineering – Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

API BUILDING BLOCKS

Server-side compaction

Summarises long histories – per the docs, the primary strategy for long conversations.

Context Editing

Automatically removes old tool results (replaced with placeholder text) and, if configured, old thinking blocks. Beta.

Memory Tool

File-based memory on your own infrastructure. Combined with context editing, 39% better performance than baseline in Anthropic's internal evaluation for agentic search.

Sources: [Anthropic – Managing context](https://claude.com/blog/context-management) · [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)

Radar 2 · Advanced Tool Use

Many tools without flooding the context – three building blocks of the Claude API:

Tool Search

Mark tools with defer_loading ; Claude only searches for them when needed. Useful with many tools or large definitions.

Programmatic Tool Calling

Claude writes code that calls tools in a container and processes intermediate results there – fewer round trips and tokens.

Tool Use Examples

Example calls attached directly to the tool definition show correct parameters.

Source: [Anthropic Engineering – Introducing advanced tool use](https://www.anthropic.com/research/advanced-tool-use)

Radar 3 · Code execution with MCP

MCP servers are presented to the agent as a code API instead of direct tool calls. It loads only the definitions it needs and filters data in the execution environment.

direct: 150,000 tokens

as code: 2,000 tokens

Example from Anthropic's article (−98.7%). The price: agent code needs a secure sandbox with limits and monitoring (Chapter 12).

Source: [Anthropic Engineering – Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)

Radar 4 · Harnesses for long runs

Every new session starts without memory, and compaction alone is not enough – in the original: “compaction isn’t sufficient”. Anthropic's approach is a framework of roles and artefacts:

INITIALISER

First session only: creates init.sh, the progress file claude-progress.txt, a feature list as JSON (everything initially “failing”) and an initial Git commit.

WORKER

Reads the Git log and progress, picks the most important open feature – always just one –, tests end to end and finishes with a commit and a progress note.

EVALUATOR

From the follow-up article: a separate evaluator tuned to be sceptical, with concrete criteria, is easier to calibrate than a self-critical generator.

HANDOFF

Structured artefacts (JSON status, Git log, notes) carry the context into the next session.

Further development: planner → generator → evaluator produced complete full-stack applications at Anthropic in autonomous runs lasting several hours. Rule of thumb: a scaffold encodes assumptions about what the model can't do on its own – re-test those assumptions with every model generation.

Sources: [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) · [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) · [Harnessing Claude’s intelligence](https://claude.com/resources/articles/harnessing-claudes-intelligence)

Radar 5 · Autonomy with a sandbox

Claude Code includes a built-in Bash sandbox with file and network isolation at operating-system level: Seatbelt on macOS, bubblewrap (+ socat) on Linux and WSL2. Command: /sandbox.

- By default, writes only in the working directory, a dedicated temp directory and explicitly added directories; new domains only after approval.

- According to Anthropic, around 84% fewer permission prompts in internal use.

- File and network isolation belong together: without network isolation, data exfiltration; without file isolation, escape. Per the docs the Bash sandbox is still not a security boundary; use a container or VM for that.

- From v2.1.341 the sandbox hides common credential locations (e.g. ~/.ssh, ~/.aws) from shell commands; from v2.1.345 sandbox.autoAllowBashIfSandboxed no longer approves commands in auto mode.

- Claude Code enforces permissions, not the model – instructions in CLAUDE.md don't grant any permissions.

Sources: [Docs: sandboxing](https://code.claude.com/docs/en/sandboxing) · [Docs: sandbox reference](https://code.claude.com/docs/en/sandbox-reference) · [Anthropic – Claude Code sandboxing](https://www.anthropic.com/research/claude-code-sandboxing) · [Docs: permissions](https://code.claude.com/docs/en/permissions)

Radar 6 · Sharing and standardising
- Agent Skills as an open standard (agentskills.io): the same format works across tools. On 22 October 2026 Anthropic donated the standard to the Agentic AI Foundation (AAIF) under the Linux Foundation; according to Anthropic, more than 70 agent platforms have integrated it.

- Plugins bundle skills, subagents, hooks, MCP and LSP servers; install via marketplaces with /plugin. Read the source first – plugins bring executable code.

- Hooks are no longer just shell commands: also HTTP endpoints, MCP tool calls, LLM prompts or subagents.

- Subagents can be equipped with their own prompts, tool restrictions, permission modes, hooks and skills.

- Model-specific prompting guides: every model generation has its own guidance (e.g. effort calibration) – read it before new projects.

Sources: [Agent Skills Specification](https://agentskills.io/specification) · [Anthropic – Donating Agent Skills to the AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) · [Docs: plugins](https://code.claude.com/docs/en/plugins/manifest-reference) · [Docs: hooks](https://code.claude.com/docs/en/hooks) · [Docs: subagents](https://code.claude.com/docs/en/sub-agents) · [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### New in the second half of 2026

Checked against the Claude Code docs and changelog, the Platform release notes and the engineering blog (as of 12 December 2026). Many of these features are research preview, beta or experimental – check the linked docs before use.

Radar 7 · Handoff – four meanings, one goal

In Claude Code, “handoff” is not a built-in command – the official command reference has no /handoff. The term appears with four documented meanings. What they all have in common: work changes location, and memory only comes along as far as you pass it on.

A · HANDING OVER A SESSION

The same session changes surface. The changelog explicitly calls moving it to the background a “hand-off”.

- Terminal → background: ← on an empty prompt or /background (/bg); /fork copies into a new background session. Overview: claude agents.

- Cloud → terminal: claude --teleport or /teleport (/tp), from a checkout of the same repo.

- Terminal → cloud: only as a new session with claude --cloud "task". According to the docs, the handover in the CLI is “one-way”. In the desktop app: session menu “Continue in cloud”.

- Terminal → desktop: /desktop (alias /app).

- Keep running locally, control from mobile: /remote-control (/rc). Code and files stay on your machine.

B · HANDOVER DOCUMENT

A fresh agent takes over via a file. Anthropic describes this for long runs as a “structured handoff”: state and next steps in one artefact (see Radar 4).

Ready-packaged in the skill handoff by Matt Pocock (repo mattpocock/skills). According to SKILL.md, it:

- writes to the temp folder ($TMPDIR, /tmp, %TEMP%), not into the project,

- starts with date and time and warns that information may be outdated,

- suggests skills for the next session, refers to specs, issues and commits instead of copying them,

- redacts keys, passwords and personal data.

Can only be invoked manually (disable-model-invocation: true): /handoff purpose of the next session. We have not checked whether the command carries a plugin prefix after a plugin installation.

C · HANDING OVER A FINDING

Cross-session messaging: Claude finds your other sessions (ListAgents) and sends them text (SendMessage). The docs name “Hand over a finding” as a use case.

- Only text is transferred, never history or files.

- An incoming message cannot approve anything; commands in it do not run.

- Check with /list-agents; from v2.1.224 (macOS/Linux) or v2.1.234 (Windows).

D · MODEL HANDS OVER (API)

If a model refuses a request, a fallback model can take over. A fallback block in the response marks, according to the docs, “the handoff”; the field model names the model that answered. Details in Radar 12.

WHAT GETS LOST IN THE HANDOVER

- Background: Shell commands, background subagents and /loop tasks keep running. Claude has to restart dynamic workflows there, and monitors end.

- Teleport: Whatever has already been compacted in the cloud arrives only as a summary. The terminal works on its own copy.

- Continue in cloud: The conversation comes along as a summary. The dialog shows whether the files move as well.

- Prerequisites: Teleport, cloud and Remote Control require a claude.ai login. Remote Control does not work with API keys.

RULES OF THUMB OF THIS HANDBOOK

- Context almost full, task not finished: have a handover document written, check it, then /clear. That way you decide for yourself what survives. With /compact the summary decides.

- Long run, terminal should be freed up: /background. Machine stays on, you want to intervene from mobile: /remote-control.

- Court-proof work: do not leave the handover document only in the temp folder; version it with a timestamp in the case file and check its information against the actual state before continuing work.

- With sensitive data, avoid cloud sessions (--cloud, “Continue in cloud”): by default they run on infrastructure managed by Anthropic, and the repo is cloned or uploaded there. Teleport only brings such a session back.

claude plugin install mattpocock-skills@claude-plugins-official # or via the Skills CLI: npx skills@latest add mattpocock/skills

Sources: [Commands](https://code.claude.com/docs/en/commands) · [Agent view](https://code.claude.com/docs/en/agent-view) · [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web) · [Desktop application](https://code.claude.com/docs/en/desktop) · [Remote Control](https://code.claude.com/docs/en/remote-control) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) · [Claude Code CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps) · [mattpocock/skills: handoff](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/handoff/SKILL.md) · [mattpocock/skills README](https://raw.githubusercontent.com/mattpocock/skills/main/README.md) · [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)

Radar 8 · Dynamic Workflows

Claude writes a JavaScript script that orchestrates many subagents. The runtime executes it in the background, and your session stays usable. The difference from subagents: the script holds the plan, not Claude step by step. Intermediate results live in variables instead of in the context window.

- When: repo-wide audits, migrations across hundreds of files, research with cross-checked sources, plans from several perspectives.

- Starting: ultracode in the prompt, or “use a workflow”. /effort ultracode lets Claude decide for itself on every larger task.

- Included by default: /deep-research <question> – cross-check sources, reconcile, report with evidence.

- Monitoring: /workflows (pause p, stop x, save s to .claude/workflows/ in the project or ~/.claude/workflows/ for yourself only).

- Limits: by default up to 16 agents at once (fewer with few CPUs), 1,000 agent() calls per run, no questions in the middle of a run. The “Large workflow” warning appears with more than 25 agents in total or more than 1.5 million estimated tokens (not with ultracode active); it does not slow the run down.

Recommendation: test on a small slice first (one folder instead of the repo). Save good runs – then the orchestration is readable, versionable and repeatable. To switch off: "disableWorkflows": true.

Sources: [Dynamic workflows](https://code.claude.com/docs/en/workflows) · [Commands](https://code.claude.com/docs/en/commands)

Radar 9 · Working in parallel in Claude Code

The patterns from Chapter 09 now have concrete tools. The docs name five ways to work on several tasks at the same time:

Subagents

Side task in its own context; a summary comes back.

Agent View

claude agents, claude --bg "task". Background sessions keep running even if you close the terminal. Before the first edit, the session moves into its own worktree under .claude/worktrees/. Research preview.

Agent Teams

A lead with teammates, a shared task list and direct messages. Experimental, enable with CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1. No worktree isolation – split up the files.

Workflows

A script holds the plan (Radar 8).

Projects

An ongoing conversation on claude.ai/code or in the desktop app. Claude starts a thread per task, which runs in the cloud or, if you wish, on your machine via Remote Control. Public beta (Pro, Max, Ultra, Team, Enterprise).

According to the docs: start teams with 3–5 teammates, ideally first for research and review rather than parallel implementation. Every parallel session consumes its own tokens.

Sources: [Run agents in parallel](https://code.claude.com/docs/en/agents) · [Agent view](https://code.claude.com/docs/en/agent-view) · [Agent teams](https://code.claude.com/docs/en/agent-teams) · [Projects](https://code.claude.com/docs/en/claude-projects)

Radar 10 · Skills: new paths and tools

- Skills via MCP (beta since 24 November 2026): MCP servers ship their own skills. Since the same day the MCP features Tasks (longer-running work) and Elicitation (the server asking the user for input) are generally available in Claude. In Claude and in Claude Code from v2.1.331. On by default for Pro, Max and Ultra; for Team and Enterprise only after approval by an owner. Fields such as allowed-tools, hooks or paths are ignored by Claude Code here; ! commands do not run.

- Cleaning up with /skill-doctor: shows the context cost and usage of each skill. Every listed skill costs context in every turn, even when unused.

- Skills in the background: With context: fork a skill runs as a subagent, by default in the background. background: false waits for the result. Since v2.1.337, a running skill can be moved to the background afterwards in desktop, cloud and Remote Control sessions.

- Stacking: /skill-a /skill-b text loads up to six skills at once (only at the terminal prompt).

- API: Agent Skills and Skills API (/v1/skills) have been usable without a beta header since 19 August 2026.

Recommendation: treat skills from third-party MCP servers like plugins – read them before the first approval. In auto mode, a classifier decides without reading the skill. In manual and acceptEdits mode, Claude Code asks; “Allow this version” applies until the server changes the skill's files. If you want to be asked every time, set an ask rule such as Skill(mcp__docs__*).

Sources: [MCP servers now deliver skills](https://claude.com/changelog/mcp-servers-now-deliver-skills) · [Extend Claude with skills](https://code.claude.com/docs/en/skills) · [Claude Code: MCP](https://code.claude.com/docs/en/mcp) · [Commands](https://code.claude.com/docs/en/commands) · [Claude Code changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · [Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) · [Skills over MCP, Tasks and more](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)

Radar 11 · Layered memory, dreaming

An Anthropic article from 6 November 2026 arranges agent memory between sessions into a hierarchy of four components:

Injected context – small, loads into every session

Representations – structured, e.g. a linked wiki

Notes – what Claude records during the work

Transcripts – searchable log of all steps

- Dreaming: Claude reflects on the logs in the background, checks notes against the original transcripts, corrects errors and can reorganise notes or promote them to the injected layer. In Claude Managed Agents as a research preview since May 2026.

- According to the article: tell current models what the memory is for, not how. With the fixed rule “only record failures”, Opus 5 and Opus 4.7 lost a large part of the advantage that memory gave them.

- According to the article, the injected layer must stay small: it costs tokens, and a wrong note travels into every session.

Applied to Claude Code (recommendation): CLAUDE.md and MEMORY.md are the injected layer. Regularly check them with /memory against the actual state (see Chapter 12).

Sources: [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) · [New in Claude Managed Agents](https://claude.com/blog/new-in-claude-managed-agents)

Radar 12 · Claude API & Platform: what has changed for your own pipelines

FALLBACK ON REFUSAL

If a model stops with stop_reason: "refusal" (categories include cyber, bio), a configured fallback model can answer. Server-side (beta): fallbacks="default" or a list of up to three models, header server-side-fallback-2026-07-01. Client-side via SDK middleware. Not in the Batch API, no server-side fallback for Haiku 5.5.

COMPACTION ON DEMAND

Since 14 September 2026, server-side summarisation can be triggered on purpose (compaction parameter, beta header compact-2026-09-04). Complements Radar 1.

OUT OF BETA

On 19 August 2026: Files API, Agent Skills and Skills API, computer use tool. Newly added: a browser use tool (browser_toolset_20260801).

MODELS & SDKS

Opus 5.5 (22 Sep), Sonnet 5.5 (28 Sep), Haiku 5.5 with 1 million tokens of context (7 Oct), Fable/Mythos 5.2 (9 Nov). On 21 October 2026 came API version 2026-10-21 and new major versions of the SDKs (e.g. Python 2.0.0, TypeScript 1.0.0).

Recommendation for forensics and security work: according to the docs, the category cyber can also hit harmless security work (“Benign cybersecurity work can also trigger this category.”, source: Refusals and fallback). Instead of catching refusals by hand, configure a fallback to a model that handles the task – and record in the log which model produced each response (field model). Test your own scripts before switching to the new SDK majors. In Claude Code you turn on the advisor approach (Chapter 04) with /advisor fable|opus|sonnet , and turn it off again with /advisor off .

Sources: [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) · [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) · [Claude Code commands](https://code.claude.com/docs/en/commands)

17 — The most-used skills, dissected

## What the most-installed skills do differently

We examined frequently installed skills from the open skills.sh registry and a widely used skill plugin for Claude Code. The figures come from different directories and dates (stated in each case). They show orders of magnitude, not a ranking. In Skillselion's ranking (as of 11 Dec. 2026, retrieved on 12 Dec. 2026), find-skills was in first place, grill-me in sixth and frontend-design in thirteenth. Skillselion is a third-party ranking and therefore a secondary source. All figures are dated snapshots and change constantly.

SKILL

BY

PURPOSE

INSTALLS

•

find-skills

Vercel Labs

Finds, vets and installs other skills

4,785,234 (skills.sh, 12 Dec. 2026)

•

grill-me

Matt Pocock

Questions you about a plan or design until everything is clear

1,705,808 (skills.sh, 12 Dec. 2026)

•

frontend-design

Anthropic

Distinctive UI design instead of the generic AI look

1,244,853 (skills.sh, 12 Dec. 2026)

•

vercel-react-best-practices

Vercel

Prioritised rule set for React and Next.js

983,724 (skills.sh, 12 Dec. 2026)

•

skill-creator

Anthropic

Design, test and improve skills

460,125 (skills.sh, 12 Dec. 2026)

•

Superpowers

Jesse Vincent (obra)

Plugin with methodology skills: TDD, debugging, brainstorming, plans

1,009,371 plugin installs (claude.com, Dec. 2026)

•

stop-slop

Hardik Pandya

Removes typical AI filler phrases from texts

22,344 (skills.sh, 12 Dec. 2026)

Notable: in Skillselion's ranking of 11 Dec. 2026, the ten most-installed skills came from just three publishers – HeyGen (4), Matt Pocock (4) and Vercel Labs (2). A possible explanation (the handbook's assessment): well-known publishers and collection repositories. stop-slop is not among the most-installed skills; it is included for its technique. Popularity is still no substitute for review: read the SKILL.md and scripts before installing.

### Dissected: which technique is behind it?

### find-skills

Meta-Skill

Instead of improvising, the skill routes every “how do I do X?” question through a fixed procedure: clarify the need → check the leaderboard → search via CLI → check quality → present options → install only after approval.

- Explicit thresholds: install count, official publishers, GitHub stars.

- A human decides before every install.

Adopt: Give the agent a decision procedure with measurable criteria instead of a vague “pick the best”.

### grill-me

Stance

The skill reverses the direction – you don't question the AI, it questions you until you share the same understanding. It works through the decision tree branch by branch.

- Questions in rounds: all questions whose prerequisites are settled, numbered and with a recommended answer (earlier version: one question at a time).

- Look first: the agent finds facts about the environment itself, in the current version through a subagent; decisions stay with the user.

- Trigger: grill-me is invoked only by hand and calls the “grilling” skill.

Note (as of 6 Dec. 2026): grill-me now consists only of the call to “grilling” by the same author. According to the repository’s CHANGELOG, “grilling” was reworked from one question at a time to rounds of questions.

Adopt: In the handbook's assessment, a skill may change behaviour rather than deliver knowledge – a clear stance matters more than length.

### frontend-design

Anti-Defaults

Names the clichés that give away generated interfaces and calls for deliberate, bold decisions. The version shipped with Claude works in two passes: create a plan → check it against the brief and the cliché list → only then build.

- Negative catalogue of typical default looks.

- Self-critique before and after building.

Adopt: Write down which default solution you do not want – in the handbook's assessment this complements the positive instruction effectively but does not replace it.

### vercel-react-best-practices

Rule catalogue

70 rules in eight categories (according to SKILL.md, as of December 2026), sorted by impact from CRITICAL to LOW, with prefixes such as async- or bundle-. Each rule lives in its own file with an incorrect and a correct code example.

- SKILL.md as an index, details only when needed.

- Explicit priority: important things first.

Adopt: Specialist knowledge as prioritised individual rules with before/after examples – well suited to your team's conventions.

### skill-creator

Skills as software

Guides you through interview, draft, test requests and evaluation. Measures whether the skill actually improves results and optimises the description so it triggers at the right moment.

- Evals instead of intuition.

- Trigger optimisation as a step of its own.

Adopt: Treat skills like code – with test cases, measurement and versions.

### Superpowers

Hard gates

A whole working methodology as chained skills: brainstorming → write plan → execute plan, plus TDD and systematic debugging. The skills enforce rules that cannot be rationalised away.

- Gates: watch the test fail first; root cause first, then the fix; after three failed attempts, question the architecture; human approval before implementation.

- Rule against rationalisation, quote from the TDD skill: “Violating the letter of the rules is violating the spirit of the rules.”

- Mandatory skills: an entry skill requires checking for matching skills before every answer.

Adopt: Where discipline matters, phrase gates as a non-negotiable order – with reasons.

### stop-slop

Ban list

A ban list of typical AI phrases – according to the README including filler openers, emphasis crutches, business jargon, vague declaratives and meta-commentary – moved out into references/phrases.md.

- Concrete, not abstract: real phrases, no style description.

- Reference file keeps the SKILL.md lean.

Adopt: For style questions, concrete examples work better than adjectives like “natural” or “concise”.

### What none of the most-installed skills do

The handbook's assessment: all of them have a narrowly defined purpose and a description with concrete triggers. They rarely repeat general knowledge Claude already has. The larger ones move extensive detail into separate files instead of packing it into SKILL.md.

Sources of the analysis: [vercel-labs/skills](https://github.com/vercel-labs/skills) · [mattpocock/skills](https://github.com/mattpocock/skills) · [anthropics/skills](https://github.com/anthropics/skills) · [vercel-react-best-practices (skills.sh)](https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices) · [obra/superpowers](https://github.com/obra/superpowers) · [claude.com/plugins/superpowers](https://claude.com/plugins/superpowers) · [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) · [Skillselion leaderboard](https://skillselion.com/leaderboard)

Fig. 17.1 · Eight patterns that recur in the most-installed skills

M1 · FOCUS

One task, one unmistakable name.

M2 · TRIGGER

“Use when …” with phrases users actually say.

M3 · STANCE

Change behaviour instead of supplying a lexicon.

M4 · GATES

Fixed order, stop conditions, approvals.

M5 · NEGATIVE CATALOGUE

Name concretely what should be avoided.

M6 · INDEX + DETAILS

Lean SKILL.md, knowledge in rule and reference files.

M7 · COMPOSITION

Skills chain together or find other skills.

M8 · TESTED

Trigger tests, evals, pressure tests with subagents.

TEMPLATE · Blueprint for your own skillsall eight patterns

```
---
name: [activity-in-two-words]
description: [What the skill does, one sentence]. Use when
  [real user phrases, file types, situations]. Not for
  [boundary].
---

# [Name]

## Stance
[2–3 sentences: how Claude behaves here and why.]

## Workflow (order is mandatory)
1. [Step] – gate: [condition without which it doesn't continue]
2. [Step] – if unclear: one question, then wait
3. [Check step, e.g. run scripts/validate.py]
Stop after 3 failed attempts: report the cause, don't keep guessing.

## Avoid
See references/anti-patterns.md (concrete examples).

## Rules by priority
CRITICAL: references/rules/critical-*.md
HIGH:     references/rules/high-*.md

## Related skills
Usually next: [other-skill]

## Tests
evals/: 5 requests that should trigger, 5 that should not.
```

18 — The ClaudeBuch Skill Builder

## Your skill, built in an interview: the Skill Builder

Everything from this handbook in one installable skill: claudbuch-skill-builder guides you through a short interview and builds the specific skill you need – with triggers, workflow, gates, scripts, test cases and installation instructions. Or it points out when a skill is not the right tool.

Fig. 18.1 · The phases of the Skill Builder

0 · IS A SKILL THE RIGHT FIT?

Or rather a prompt, preferences, CLAUDE.md, MCP server, subagent, hook, script?

1 · EXPLORE

First read files, code, history and existing skills, then ask.

2 · INTERVIEW

Max. 3 questions per round, 2–4 answer options each, usually 3–5 rounds.

3 · SKILL BRIEF · GATE

Profile for confirmation. Nothing is built without your confirmation.

4 · GENERATE

SKILL.md, references/, scripts/, evals/ following the blueprint from Chapter 17.

5 · CHECK · GATE

Validation script and quality checklist must pass.

6 · DELIVER

Files, ZIP, installation instructions for your environment.

Question blocks A Problem & goalB TriggersC Workflow & degree of freedomD Knowledge & materialE Tools, code, modelF Quality & styleG Security & limitsH Environment

Every step in the generated workflow gets a label: FIXED (runs exactly like this, e.g. where evidential value is at stake), FREE (principles only, Claude chooses the path) or APPROVAL (stop and wait for your approval). This implements the rule of thumb from Chapter 04: prescribe the path where it is fragile; otherwise principles.

Four languages

DE · GermanDE-CH · Swiss Standard GermanEN · EnglishFR · Français

The skill detects your language and uses it for the interview and the generated skill. For Swiss Standard German it consistently writes “ss” instead of “ß”. If the language is unclear, it asks once. The questions are available in references/questions.md in German, English and French.

Download

[Download claudbuch-skill-builder.zip](https://claudebuch.pages.dev/downloads/claudbuch-skill-builder.zip) [View source folder on GitHub →](https://github.com/Agent4Forensic/ClaudeBuch/tree/main/skills/claudbuch-skill-builder)

ZIP with the folder claudbuch-skill-builder/ as the top level – the way claude.ai expects it for upload. Read SKILL.md and the two Python scripts before installing; both use only the standard library and don't modify the folder they check.

### Install

According to Anthropic, your own skills do not sync between claude.ai and the API. Claude Code (from v2.1.273, signed in with the same Claude account) does, however, automatically download the skills enabled in claude.ai to ~/.claude/skills/synced/ – only in this direction, not with API key sign-in or cloud providers such as Amazon Bedrock. Where this synchronisation does not apply – for example on the API – install the skill where you use it.

A · claude.ai / desktop appUpload ZIP

- Prerequisite: code execution enabled. On individual plans under Settings > Capabilities (“Create and edit files”); on by default for Team, for Enterprise an owner must enable both code execution and file creation as well as skills in the organisation settings.

- Step 1: Download the ZIP above (don't unzip it).

- Step 2: Customize > Skills : open it, click + , choose Create skill and then Upload a skill , select the ZIP.

- Step 3: Enable the skill in the list and test it with a starter sentence from below.

Plans: the Help Center names Free, Pro, Max, Ultra, Team and Enterprise; the platform docs name Pro, Max, Ultra, Team and Enterprise for custom skills. For Team and Enterprise, owners can switch off custom skills. For uploads the Help Center gives a description max. of 200 characters, the newer guide on claude.com/docs 1,024 characters (like the Agent Skills specification). The skill builder sticks to 200 to be safe.

B · Claude Code, personalall your projects

```
# Linux / macOS – in the folder containing the ZIP
mkdir -p ~/.claude/skills
unzip claudbuch-skill-builder.zip -d ~/.claude/skills/
# Result: ~/.claude/skills/claudbuch-skill-builder/SKILL.md

# Windows (PowerShell)
Expand-Archive claudbuch-skill-builder.zip `
  -DestinationPath "$HOME\.claude\skills"
```

Claude Code detects new skills in the running session; if it does not appear, run /reload-skills. Start with /claudbuch-skill-builder or with a sentence like “I want to build a skill”. Personal skills don't apply in Cowork and cloud sessions.

C · Claude Code, in the projectfor the whole team

```
# in the root folder of your repository
mkdir -p .claude/skills
unzip claudbuch-skill-builder.zip -d .claude/skills/
git add .claude/skills/claudbuch-skill-builder
git commit -m "Add skill claudbuch-skill-builder"
```

The skill then lives under .claude/skills/claudbuch-skill-builder/ and applies to all sessions in this repository – anyone who clones it gets it too.

D · Skills CLI directly from GitHubnpx skills

```
# into the current project (.claude/skills/)
npx skills add Agent4Forensic/ClaudeBuch \
  --skill claudbuch-skill-builder -a claude-code

# global (~/.claude/skills/): add -g
# alternatively, specify the subfolder directly:
npx skills add https://github.com/Agent4Forensic/ClaudeBuch/tree/main/skills/claudbuch-skill-builder
```

The Vercel Labs CLI requires Node.js, looks for skills in places including skills/<name>/SKILL.md and knows Claude Code as a target. It is third-party software, not from Anthropic – check it beforehand like any installation source.

Sources: [Use skills in Claude (Help Center)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [How to create custom skills (Help Center)](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Create custom skills](https://claude.com/docs/skills/how-to) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills) · [skills CLI: Commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) · [skills CLI: Supported agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · [skills CLI: Creating skills](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md)

### How to use it

One sentence about the problem is enough. Ideally right after a session in which you solved the task with Claude – then the Skill Builder distills the skill from the real run (tip 04 from Chapter 06). Provide files, templates and example results right away: whatever it can look up itself, it doesn't ask about.

STARTER SENTENCES · in four languages

```
DE     Ich will einen Skill bauen, der meine SQLite-Auswertungen
       aus App-Extraktionen immer im gleichen Berichtsformat
       dokumentiert. Vorlage und Beispielbericht hängen an.

DE-CH  Ich möchte einen Skill erstellen, der unsere Pendenzenliste
       jeden Montag zusammenfasst. Bitte in Schweizer Hochdeutsch,
       also mit ss statt scharfem s.

EN     Help me build a skill for our code review checklist.
       Here is the checklist and two reviews I liked.

FR     Aide-moi à créer un skill qui rédige nos rapports
       d'intervention selon notre modèle (ci-joint).

Claude Code, directly:   /claudbuch-skill-builder
```

### What you get

Result of the interview

- Open-ended pre-check: recommendation for a prompt, preferences, CLAUDE.md, MCP server, subagent, hook or script, if that fits better.

- Skill brief for confirmation: purpose, non-goals, triggers, steps with FIXED / FREE / APPROVAL, acceptance criteria, limits, assumptions.

- Finished skill folder: SKILL.md with compliant frontmatter, references/, scripts/ for deterministic steps.

- evals/evals.json: 5 requests that should trigger, 5 near misses that shouldn't, and at least 3 test tasks with acceptance checks.

- Check report from the validation script and quality checklist (M1–M8, security, Unslop).

- Installation instructions for your environment, for claude.ai including the ZIP.

Included in the skill folder

```
claudbuch-skill-builder/
├── LICENSE.txt              ← licence (CC BY-NC-ND 4.0)
├── SKILL.md                 ← stance, workflow, gates
├── references/
│   ├── questions.md         ← question bank A–H, DE/EN/FR
│   ├── quality-checklist.md ← checklist before output
│   ├── skill-template.md    ← skill blueprint
│   └── install.md           ← installation per environment
├── scripts/
│   ├── validate_skill.py    ← checks frontmatter & rules
│   └── package_skill.py     ← builds the upload ZIP
└── evals/
    └── evals.json           ← its own trigger tests
```

Recommendation: Test the generated skill in a fresh session that doesn't know the interview (tip 08 from Chapter 06), and version it like code.

Rules for name and description in the validation script: [Agent Skills Specification](https://agentskills.io/specification) · [Agent Skills overview (reserved words, no XML tags)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [How to create custom skills (Help Center: 200 characters for uploads)](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Create custom skills (claude.com/docs: 1,024 characters)](https://claude.com/docs/skills/how-to). Interview flow, question bank and checklist are recommendations of this handbook.

### Second skill: the ClaudeBuch work guide

The Skill Builder builds new skills. For everyday work there is a second, lean skill: claudbuch-work-guide bundles the rules of this handbook as concise instructions for Claude, each with a reference to its chapter. It reviews and improves prompts, suggests the right place for context, helps with model, tool and API questions, with workflows, reviews and a safe setup. It contains no scripts, only Markdown.

[Download claudbuch-work-guide.zip](https://claudebuch.pages.dev/downloads/claudbuch-work-guide.zip)
- claude.ai: upload the ZIP as described above for the Skill Builder.

- Claude Code: copy the folder to ~/.claude/skills/claudbuch-work-guide/ (personal) or .claude/skills/claudbuch-work-guide/ (project).

- Start: “Review my prompt using ClaudeBuch” or “How do I best set up this workflow?”

All rules in the skill are recommendations of the handbook, not statements by Anthropic. The evidence is in the respective chapters.

```
claudbuch-work-guide/
├── LICENSE.txt                  ← licence (CC BY-NC-ND 4.0)
├── SKILL.md                     ← workflow, 16 core rules
├── references/
│   ├── prompting.md             ← chapters 01, 03, 04, 13, 14
│   ├── context-and-skills.md    ← chapters 05, 06, 17
│   ├── models-tools-api.md      ← chapters 02, 07, 08, 11
│   ├── orchestration-quality.md ← chapters 09, 10, 15
│   └── security.md              ← chapter 12
└── evals/
    └── evals.json               ← trigger and test tasks
```

19 — Sources & further reading

## Primary sources for going deeper

Products change quickly. Check details in the current documentation before using them.

### Prompting & context

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

- [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

- [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)

### Skills & tools

- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

- [Agent Skills Specification](https://agentskills.io/specification)

- [Advanced tool use](https://www.anthropic.com/research/advanced-tool-use)

- [Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp)

### Agents & Claude Code

- [Harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

- [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps)

- [Subagents](https://code.claude.com/docs/en/sub-agents) · [Hooks](https://code.claude.com/docs/en/hooks)

- [Sandboxing](https://code.claude.com/docs/en/sandboxing)

### Patterns, models & tools

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (orchestration patterns)

- [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

- [Claude Fable 5.2 & Mythos 5.2](https://www.anthropic.com/news/claude-fable-and-mythos-5-2)

- [Docs: MCP in Claude Code](https://code.claude.com/docs/en/mcp)

- [Docs: permissions](https://code.claude.com/docs/en/permissions)

- [Claude Code plugins](https://claude.com/blog/claude-code-plugins)

### Skill ecosystem

- [skills.sh – registry & leaderboard](https://skills.sh)

- [anthropics/skills](https://github.com/anthropics/skills)

- [obra/superpowers](https://github.com/obra/superpowers)

- [mattpocock/skills](https://github.com/mattpocock/skills)

- [vercel-react-best-practices (skills.sh)](https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices)

[← Part 5 · Operations & Practice](https://claudebuch.pages.dev/en/teil5)[Next: Part 7 · Technique catalogue](https://claudebuch.pages.dev/en/teil7)

MADE IN SWITZERLAND ClaudeBuch · Sheet 6 of 7 [↑ Back to the start of this part](https://claudebuch.pages.dev/en/teil6#s16)

Independent learning project, not created or reviewed by Anthropic. Claude is a trademark of Anthropic. Written with the help of Claude; editorial responsibility: Jan (Agent4Forensic). Information as of December 2026.
