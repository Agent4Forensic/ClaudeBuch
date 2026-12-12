<!-- Quelle: https://claudebuch.pages.dev/en/teil2 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PART 2

# Planning & Knowledge

Before Claude starts work: a clear goal, the right context and skills that bundle recurring knowledge.

[04 Goals](https://claudebuch.pages.dev/en/teil2#s4)[05 Context](https://claudebuch.pages.dev/en/teil2#s5)[06 Skills](https://claudebuch.pages.dev/en/teil2#s6)

04 — Goals & approaches

## Specify the what and the how separately

Weak results are usually caused less by poor wording than by an unclear goal. First describe how to recognise a finished result – then decide deliberately how much of the approach you prescribe.

Fig. 4.1 · Goal × path – four working modes

PATH PRESCRIBED

PATH OPEN

GOAL CLEAR

### Execute

Checklist, script, skill. Claude follows exactly.

### Delegate

The agent chooses the path, acceptance criteria secure the result.

GOAL UNCLEAR

### Explore methodically

Fixed exploration steps, e.g. interview, data review.

### Clarify first

Questions, prototype, options – no implementation yet.

A good goal is …

S

Specific: a concrete artefact – file, report, function, table.

T

Testable: criteria that can be answered with yes/no or a test.

B

Bounded: name non-goals – what explicitly does not belong.

J

Justified: what the result is needed for – this steers every detailed decision.

S

Stoppable: when to stop, when to ask, what never happens without approval.

TEMPLATE · Goal & acceptancethe what

```
<goal>
Result: [concrete artefact, location, format]
Purpose: [who uses it for what]
</goal>

<acceptance_criteria>
- [ ] [testable criterion, e.g. “all tests green”]
- [ ] [“every statement with source file:line”]
- [ ] [“max. 2 pages, audience lay people”]
</acceptance_criteria>

<non_goals>
- [what will explicitly not be done]
</non_goals>

<stop>
Ask if [condition]. Never without approval:
[delete / push / send / change original].
</stop>
```

TEMPLATE · Approachthe how

```
<approach mode="prescribed">
1. [Step with tool, e.g. “compute hash”]
2. [Method, e.g. “DuckDB instead of pandas”]
3. [Check step, e.g. “validation script”]
Deviations only after asking.
</approach>

<!-- or -->

<approach mode="open">
Choose the path yourself. Principles:
- simplest solution that meets all criteria
- code for data processing, not manual work
- prefer existing libraries in the repo
Justify your approach in 3 sentences before you start.
</approach>
```

Rule of thumb fragile · regulated · court-proof → prescribe the path· creative · exploratory → prescribe principles· always prescribe criteria

### Role and leadership models: how you delegate

Two questions determine how well delegation to Claude works: which role do you give Claude – and which role do you take yourself? The more responsibility Claude takes on, the fewer step-by-step instructions you need, but the more important the goal, acceptance criteria and checkpoints become.

Fig. 4.2 · The delegation staircase – from tool to CEO mode (this handbook's model)

LEVEL 1

### Tool

You give exact instructions, Claude executes.

LEVEL 2

### Junior

Narrow task, prescribed steps, frequent checks.

LEVEL 3

### Senior / domain expert

Goal and criteria, path open, disagreement welcome.

LEVEL 4

### Team lead

Claude breaks the work down, distributes it to subagents, checks and merges.

LEVEL 5

### CEO mode

You set vision, budget, guardrails and acceptance. Claude plans and steers a team of agents over a longer period.

← more step-by-step instructions from youmore autonomy, more acceptance criteria, more isolation →

### Giving Claude a role – what it does and doesn't do

- Anthropic: a role in the system prompt focuses behaviour and tone on your use case; even a single sentence makes a difference.

- Research: a study with 162 roles and 2,410 factual questions (EMNLP 2024) found that personas in the system prompt do not improve accuracy on objective questions on average; the effect of individual roles was largely random.

- What follows: use roles for perspective, terminology, standards and tone – accuracy comes from context, material, examples and checks, not from the title “expert”.

Sources: [Prompting best practices (Give Claude a role)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Zheng et al., Findings of EMNLP 2024](https://aclanthology.org/2024.findings-emnlp.888/)

TEMPLATE · Role briefingchoose a level, the rest stays the same

```
<role>
You work as [senior forensic analyst / junior analyst /
lead of an agent team] for [audience].
</role>

<mandate>
[Keep only ONE level, delete the others]
Level 2 · Junior:  Follow exactly these steps: [...]
                   Report briefly after each step.
Level 3 · Senior:  Goal and criteria below. Choose the path,
                   push back if my approach is weak.
Level 4 · Lead:    Break down, distribute to subagents, check
                   every partial result against the criteria.
</mandate>

<boundaries>
Budget: [time / tokens]. Never without approval: [...].
If unsure: ask one question, then wait.
</boundaries>
```

### Combining a large and a small model

Often called “big fish, small fish”. A Google method under this name could not be found in any primary source. Three patterns of dividing the work, with different leadership roles, are documented:

Fig. 4.3 · Who leads? Three patterns for large and small

ORCHESTRATOR · LARGE LEADS

large model↓ ↓ ↓

smallsmallsmall

A central model breaks the work down and distributes it; other models carry out the individual steps. The source names no model sizes – a large model with smaller workers is a common line-up. Best for: broad tasks whose sub-steps are unclear in advance.

ADVISOR · SMALL LEADS

small model⇅ on hard decisionslarge model advises

The small model does the task itself and only seeks advice on difficult decisions. According to Anthropic, close to the large model's intelligence at close to the small model's cost (as of April 2026). Best for: long agent runs with few hard spots.

CASCADE · SMALL FIRST

small model↓ only hard caseslarge model

The small model answers easy cases, a rule passes hard ones to the large model – researched by Google Research, among others. Best for: high volume, mostly easy cases.

Sources: [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [The advisor strategy](https://claude.com/resources/articles/the-advisor-strategy) · [Google Research: Speculative cascades](https://research.google/blog/speculative-cascades-a-hybrid-approach-for-smarter-faster-llm-inference/)

WHICH APPROACH WHEN – RULES OF THUMB FROM THIS HANDBOOK

APPROACH

FITS WHEN …

CAUTION WHEN …

Tool / junior

the path is fixed, regulations apply or evidential value matters

you don't know the best path yourself

Senior / domain expert

the goal is clear, the path is open and you want counter-arguments

no testable criteria exist

Sparring / interview

the goal itself is still unclear

a result is needed quickly

Team lead

the task is broad and parallelisable

parts are tightly interlinked – token costs rise sharply

CEO mode

a large project runs for hours, with evals, sandbox and clear acceptance

acceptance criteria or isolation are missing

Large + small

cost matters and difficulty varies widely

every decision is hard – then use the large model from the outset

Role-based agent “companies” have been studied in research – with roles such as CEO, CTO, programmer and tester (ChatDev) or product manager, architect, engineer and QA (MetaGPT). MetaGPT defines workflows (SOPs) between the roles and reports more coherent solutions than earlier chat-based multi-agent systems. The handbook's assessment: the titles are not the lever, clear handovers and checks are.

Sources: [ChatDev (Qian et al.)](https://arxiv.org/abs/2307.07924) · [MetaGPT (Hong et al., ICLR 2024)](https://arxiv.org/abs/2308.00352) · [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps)

05 — Context & memory

## Store knowledge in the right place

Context engineering is the continuation of prompting: which information lives where, when is it loaded – and what stays out?

LOCATION

CONTENT

LOADED

EXAMPLE

Preferences / memory

Who you are, how you want answers

every session

“Answer in English, technically, with code examples”

Project

Files + instructions on one topic

in the project's chats

Study materials, style guide

CLAUDE.md

Commands, architecture, conventions of a repo

on start in Claude Code

“Tests with cargo test, no unwrap()”

Skill → Chapter 06

Reusable workflow

name and description always, content only for a matching task

Report template, analysis workflow

MCP / Connector → Chapter 07

Access to external systems

tool names at session start, schemas and results on call

Notion, Drive, database, ticket system

Prompt

Everything one-off for the current task

now

Goal, data, format of this request

### Keep CLAUDE.md lean

Only what is needed in almost every session. Move details into separate files and link them.

### Cut sessions cleanly

New task → new chat or /clear. Condense long runs with /compact .

### State in files

For long projects, have progress recorded in a notes file – the next session picks up from there.

Sources: [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

### Project kickoff: what you tell Claude at the start, what you set up and how you structure it

The first hour of a project determines how often you'll have to explain the same thing later. Goal of the start: Claude knows the goal and acceptance criteria, has a fixed place for lasting knowledge (project instructions or CLAUDE.md), clear limits through permissions, and a check against which it can measure its work. This applies to projects in the Claude App just as much as to repos with Claude Code.

Fig. · Project kickoff in six steps (recommendation)

01

### Clarify goal & acceptance

Have Claude interview you, record the result as SPEC.md.

02

### Create the project

Claude App: project. Claude Code: Git repo with a first commit.

03

### Set up context

Project instructions + knowledge, or /init → trim CLAUDE.md.

04

### Permissions & security

deny rules for secrets, ask for risky commands.

05

### First task in plan mode

Fresh session, SPEC.md as the basis, approve the plan, then build.

06

### Capture what you learn

Corrected twice → CLAUDE.md. Workflows → skills.

→ Step 06 is not an ending but a loop: the setup grows with every correction, not in advance.

Sources: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Permission modes](https://code.claude.com/docs/en/permission-modes)

### What you say at the start

TEMPLATE · Kickoff promptfirst message

```
<project>
Name: [project name]
Goal: [what exists at the end: artefact, storage location, format]
Purpose & audience: [who uses it for what]
</project>

<acceptance_criteria>
- [ ] [testable, e.g. “all tests in tests/ green”]
- [ ] [“runs offline on Windows 11”]
- [ ] [“every statement with source file:line”]
</acceptance_criteria>

<framework>
Tech: [language, frameworks, versions]
Limits: [e.g. no cloud services, no new
  dependencies without asking]
Non-goals: [what is explicitly out of scope]
</framework>

<way_of_working>
1. Don't build anything yet. Ask me questions
   (multiple choice is fine) until you could
   write a specification.
   Write it, together with this way of working
   (points 2–5) and <done_when>, to SPEC.md and stop;
   I start the plan and the build in a fresh session
   based on SPEC.md.
2. Then: a plan with steps, affected
   files and risks. Wait for approval.
3. Small steps. After each step
   run tests/checks and show the command
   plus output as evidence.
4. Keep the status in PROGRESS.md:
   done / open / decisions.
5. Never without approval: [delete, push, …]
</way_of_working>

<done_when>
All acceptance criteria met and evidenced,
PROGRESS.md up to date, open items listed.
</done_when>
```

Why these building blocks

1

Have it interview you first. Anthropic recommends that, when the goal is unclear, you ask Claude to interview you until a specification is in place, and to write it to SPEC.md. Then build in a fresh session so that the context is clean and a written definition of “done” exists.

2

Plan before code. In plan mode, Claude reads files, explores and writes a plan. Edits through Claude's file tools are blocked until you approve; per the docs, shell commands run while exploring can still change files. Ways in: Shift+Tab, a single prompt with /plan or claude --permission-mode plan.

3

Provide a check. Without something Claude can run, it stops when the work “looks done”. According to the docs, you then become the test suite yourself. Require evidence: the command that was run and its output.

4

Status in files, not in the conversation history. Anthropic's harness for long agent runs uses a progress file (“a log of what agents have done”, source: Anthropic Engineering) plus the Git log, which every new session reads first. PROGRESS.md is the lightweight version of this (recommendation).

5

“Never without approval” is only a request. Claude can pass over a sentence in the conversation, and it can get lost during compaction. Whatever must truly never happen belongs in deny rules or hooks (see below).

Sources: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [Permission modes](https://code.claude.com/docs/en/permission-modes) · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

### What you set up

CLAUDE APP · PROJECTS

### Project with instructions and knowledge

According to Anthropic, projects are self-contained workspaces with their own chat histories and knowledge bases. This describes the classic version of projects; a new version, in which a project is one ongoing conversation with parallel threads, is rolling out in stages as a beta according to Support (as of December 2026).

- Create: “Projects” → “+ New Project”. Claude does not see the name and description; they are only for you.

- “Set project instructions”: lasting rules for every chat in the project, e.g. role, tone, output format, evidence requirement.

- Project knowledge: upload documents, text or code via “+” in the knowledge base.

- Large knowledge: On paid plans, Claude switches to RAG as the context limit approaches; according to Support, up to 10 times the capacity.

- Free plan: a maximum of five projects.

Rule of thumb: The instructions hold what applies to every question (short). The knowledge holds reference material (specification, glossary, style guide). The concrete task belongs in the chat.

Sources: [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) · [How can I create and manage projects?](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

CLAUDE CODE · Repo scaffoldonly what you need

```
my-project/
├── CLAUDE.md            # team instructions, every session
├── CLAUDE.local.md      # personal, in .gitignore
├── .mcp.json            # MCP servers for the whole team
├── SPEC.md              # goal & acceptance (recommendation)
├── PROGRESS.md          # work status (recommendation)
├── docs/
│   └── architektur.md   # detailed knowledge, on demand
├── tests/               # the check for Claude
└── .claude/
    ├── settings.json    # permissions, hooks: commit
    ├── settings.local.json  # personal: do not commit
    ├── rules/           # rules per topic/path
    ├── skills/
    │   └── release/SKILL.md # recurring workflow
    └── agents/
        └── reviewer.md  # subagent, own context
```

- /init analyses the codebase and generates a starter CLAUDE.md with build and test commands and conventions. If one already exists, it suggests improvements instead of overwriting it. According to the docs, the work after that is “mostly removing lines”.

- According to the docs, most people only edit CLAUDE.md and settings.json. Skills, rules and subagents are optional and get added when needed.

- settings.local.json is written by Claude Code itself when you choose “Yes, and don't ask again”, and it keeps the file out of Git.

Sources: [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Best practices](https://code.claude.com/docs/en/best-practices) · [Settings files and precedence](https://code.claude.com/docs/en/settings)

.claude/settings.json · Starting permissionscommit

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

Permissions & security from the start

- CLAUDE.md is context, not enforcement. Whatever must always or never happen belongs in deny rules, hooks or managed settings (settings prescribed centrally by the organisation).

- deny applies in every mode, including auto mode and bypassPermissions. According to the docs, new interactive terminal and VS Code sessions start in auto mode (from Claude Code v2.1.283; if auto mode is not available, for example because it is switched off in the settings or not supported by the model, the session starts in manual mode).

- Know the limits: A Read rule does not apply when a script opens the file. For a boundary at the operating-system level, also enable the sandbox (/sandbox) and, per the docs, turn off the unsandboxed retry.

- Team vs. you: deny and ask from the committed file take effect immediately, allow rules only once the person trusts the folder.

- Keep it small: Anthropic advises keeping the enforced rules few. Forty rules are mostly preferences that Claude could weigh up on its own.

Sources: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [Settings files and precedence](https://code.claude.com/docs/en/settings) · [How Claude remembers your project](https://code.claude.com/docs/en/memory)

### How you structure it

TEMPLATE · CLAUDE.mdGoal: under 200 lines

```
# Project overview
Offline tool for analysing app databases.
Details: docs/architektur.md (read only for architecture questions)

# Commands
- Install: uv sync
- All tests: uv run pytest
- One test: uv run pytest tests/test_x.py
- Lint: uv run ruff check .

# Architecture (non-obvious only)
- src/legacy/ is still active, but don't
  carry its patterns into new code

# Conventions
- Errors via src/lib/errors.py,
  never raise bare exceptions

# Gotchas
- Integration tests need DB_PATH,
  see .env.example

# Prohibitions (reminder, enforced
# via deny rule/hook)
- No network access in the core
```

Rules for the content

- Test before every line: Could Claude find this by reading the code, and would it look? If both are yes: leave it out.

- What belongs in: exact test, typecheck and lint commands, misleading spots in the code, decisions that aren't recorded in the repo, and everything you have already corrected twice.

- Concrete, not vague: “Run npm test before committing” instead of “Test your changes” (examples from the docs).

- Structure: Markdown headings and bullet points, no dense paragraphs. Remove contradictions, otherwise Claude may pick one arbitrarily.

- Imports: @path/to/file pulls in a file as well. Relative paths resolve from the importing file, at most four levels deep. Imports organise, but save no context. A path in backticks is not imported.

- Check: /context all shows whether the file is loaded. /doctor prompt-audit (from version 2.1.283) finds outdated or contradictory instructions.

Sources: [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

Fig. · Lasting knowledge vs. task context – what goes where?

Managed (organisation)

CLAUDE.md distributed by IT, e.g. /etc/claude-code/CLAUDE.md (Linux). Company-wide standards.

User (all projects)

~/.claude/CLAUDE.md: your preferences everywhere, e.g. response style, commit format.

Project (team, Git)

./CLAUDE.md or ./.claude/CLAUDE.md, plus .claude/rules/ (optionally with paths:, then loads only for matching files).

Locally (only you, here)

./CLAUDE.local.md, in .gitignore: sandbox URLs, your own test data.

Auto memory (Claude writes)

~/.claude/projects/<project>/memory/. Loads the first 200 lines or 25 KB of MEMORY.md. On by default locally.

Task (ephemeral)

SPEC.md, PROGRESS.md, prompt in the chat. Archive after completion; do not move it into CLAUDE.md (recommendation).

The files don't override each other; they are concatenated, from the filesystem root down to the working directory. Whatever is closer to the starting folder, Claude reads last. According to the docs, multi-step workflows or knowledge for only part of the code belong in a skill or a path-scoped rule rather than in CLAUDE.md. If the repo contains only an AGENTS.md and no CLAUDE.md, Claude Code reads that instead.

Sources: [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory)

Project kickoff checklist

[ ] Goal, purpose and verifiable acceptance criteria are written down (SPEC.md or project knowledge).

[ ] Non-goals and “never without approval” are named.

[ ] Claude App: project created, project instructions short, reference material uploaded as knowledge.

[ ] Claude Code: Git repo with a first commit, /init run, CLAUDE.md trimmed to the essentials.

[ ] Exact commands for tests, lint and typecheck are in CLAUDE.md.

[ ] There is at least one executable check (test, script) against which Claude can measure “done”.

[ ] .claude/settings.json with deny for secrets and ask for risky commands, committed.

[ ] CLAUDE.local.md and other personal files in .gitignore.

[ ] First task in a fresh session in plan mode, plan approved only after review.

[ ] Rule for later: same correction twice → CLAUDE.md, recurring workflow → skill.

Checklist: own compilation based on [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [How can I create and manage projects?](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

06 — Skills

## Skills: specialist knowledge Claude loads on demand by itself

A skill is a folder with a SKILL.md – instructions, optionally supplemented by scripts, references and templates. Instead of explaining the same thing every time, you write it once. Claude recognises by itself when the skill fits.

Fig. 6.1 · Progressive disclosure – three loading levels

LEVEL 1

name + description

Always loaded. According to the docs, about 100 tokens per skill. From this, Claude decides whether the skill fits.

LEVEL 2

Body of the SKILL.md

When triggered. The workflow. Guideline: under 500 lines or 5,000 tokens.

LEVEL 3

references/ · scripts/ · assets/

Only when needed. Detailed knowledge is read when the SKILL.md points to it; scripts are executed without their code filling the context.

Fig. 6.2 · Structure of a skill folder

```
sqlite-artifact-analysis/
├── SKILL.md          ← required: frontmatter + workflow
├── references/
│   ├── schema-patterns.md ← detailed knowledge
│   └── timestamps.md
├── scripts/
│   └── extract_tables.py  ← deterministic steps
└── assets/
    ├── report-template.md ← templates for the output
    └── example.md         ← sample output
```

- Reference only one level deep – no chains of references between reference files.

- Choose descriptive file names: Claude navigates by them.

- Long references with a table of contents at the top.

SKILL.md · examplecopy-ready template

```
---
name: sqlite-artifact-analysis
description: >-
  Forensically analyses SQLite databases from app extractions
  (tables, timestamps, artefacts). Use when the user mentions a
  .db/.sqlite file, WAL files or an “app database”.
---

# SQLite artefact analysis

## Workflow
Copy this checklist and tick it off:
- [ ] 1. Compute hash of the original file (work on a copy only)
- [ ] 2. Run `python scripts/extract_tables.py <file>`
- [ ] 3. Convert timestamps per references/timestamps.md
- [ ] 4. Create report per assets/report-template.md

## Rules
- Never modify the original – evidential value.
- Report findings and interpretations separately.
- Unknown time format: report it, don't guess.

## Example
Input: msgstore.db → output: see assets/example.md
```

① NAME

Max. 64 characters: lowercase letters, digits, hyphens; no “claude”/“anthropic”. Must match the folder name.

② DESCRIPTION = TRIGGER

The most important field. What the skill does and when it should apply – using the words users actually use. In the third person. Max. 1,024 characters per the standard; the claude.ai help article states 200 for uploaded skills. With at most 200 characters you are safe everywhere.

③ CHECKLIST

Multi-step workflows as a tickable list – so that Claude skips steps less often; whatever is mandatory is secured by a script or hook.

④ SCRIPTS

Anything that must always run the same way belongs in code – not in prose.

⑤ RULES WITH REASONS

Give a short reason – then Claude applies the rule sensibly in edge cases too.

### Guidelines for writing skills

TIP 01

### Write the description a little “pushy”

Skills tend to trigger too rarely rather than too often. Name concrete triggers: file types, terms, situations.

TIP 02

### Only write what Claude doesn't know

No textbook on SQLite. Only your conventions, pitfalls, internal formats and quality standards.

TIP 03

### Choose the degree of freedom deliberately

Fragile processes: exact commands. Creative tasks: principles (rule of thumb from Chapter 04). Narrow bridge – railings; open field – direction.

TIP 04

### Distil from real work

First solve a task with Claude, then: “Turn this into a skill.” Whatever you had to explain repeatedly belongs in it.

TIP 05

### Build in feedback loops

“Run validation script → fix errors → check again.” Self-checking makes results more reliable.

TIP 06

### One skill, one purpose

Several focused skills rather than one all-rounder – Claude can combine several.

TIP 07

### Test cases for triggering

5 requests each that should trigger, and 5 that should not trigger. Sharpen the description until both are right.

TIP 08

### Test with a fresh instance

One session writes the skill, a new one uses it. Only then do you see what's missing without your prior knowledge.

TIP 09

### Consistent terms

One word per concept. If you switch between “extraction”, “image” and “acquisition”, Claude has to guess what is meant.

ANTI-PATTERNS

✕ Vague description like “Helps with documents”

✕ EVERYTHING IN CAPITALS and MUST – comes across as over-steering

✕ Time-dependent content (“from next month …”) in the skill

✕ Ten options instead of one clear recommendation

Sources: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) · [Agent Skills Specification](https://agentskills.io/specification) · [Claude.ai: creating skills](https://claude.com/docs/skills/how-to.md) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)

[← Part 1 · Foundations](https://claudebuch.pages.dev/en/)[Next: Part 3 · Tools & Code](https://claudebuch.pages.dev/en/teil3)

MADE IN SWITZERLAND ClaudeBuch · Sheet 2 of 7 [↑ Back to the start of this part](https://claudebuch.pages.dev/en/teil2#s4)

Independent learning project, not created or reviewed by Anthropic. Claude is a trademark of Anthropic. Written with the help of Claude; editorial responsibility: Jan (Agent4Forensic). Information as of December 2026.
