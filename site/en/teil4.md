<!-- Quelle: https://claudebuch.pages.dev/en/teil4 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PART 4

# Automation & Quality

Distribute tasks across multiple agents, build repeatable workflows and secure quality with rubrics and self-improvement.

[09 Orchestration](https://claudebuch.pages.dev/en/teil4#s9)[10 Quality](https://claudebuch.pages.dev/en/teil4#s10)

09 — Orchestration & workflows

## Distribute tasks deliberately: patterns for multi-agent work

Orchestration means: Claude breaks a large task down and distributes parts to specialised runs or subagents, each with its own clean context. Always start with the simplest pattern that works.

### A · Chaining

PROMPT CHAINING

Outline→Check→Draft→Copy-edit

Fixed sequence, each step uses the result of the previous one. Checkable gates between the steps. When: clearly decomposable tasks.

### B · Routing

ROUTING

Input⇉

Code specialistText specialistData specialist

A classification decides which specialised workflow takes over. When: very different request types.

### C · Parallelisation

FAN-OUT / FAN-IN

Task⇉

Part 1Part 2Part 3

⇉Merge

Independent parts simultaneously. Or the same task several times, then vote. When: Breadth, speed, second opinion.

### D · Orchestrator–workers

DYNAMIC

Orchestrator⇄

Worker · researchWorker · codeWorker · test

A lead agent plans at runtime, assigns subtasks, collects and evaluates results. When: subtasks are not known in advance.

### E · Generator–evaluator

EVALUATOR-OPTIMIZER

Generator→ draft →Evaluator↺ Feedback

One creates, another evaluates against clear criteria until the criteria are met. When: measurable quality criteria exist.

### Decision aid

COST / BENEFIT

- Every agent costs its own tokens: according to Anthropic, agents use about 4 times and multi-agent systems about 15 times as many tokens as a chat (measured in Anthropic's own research system, June 2025).

- Worth it for broad, parallelisable tasks, hardly for tightly interlinked ones.

- The handbook's assessment: a well-written single prompt achieves more than a poorly briefed group of agents. Anthropic reports from several enterprise deployments that a single agent with skills often outperformed subagent designs on quality, frequently at lower cost and latency (October 2026).

Fig. 9.1 · A good subtask – what every worker needs to receive

Subagents start without your conversation history. They only know what is in the brief. That's why every subtask needs the same care as your own prompt.

GOAL

What exactly should come out?

CONTEXT

Paths, sources, prior knowledge, purpose.

BOUNDARIES

What not to touch? Where to stop?

TOOLS

Only the necessary permissions.

RETURN

Fixed format: finding, evidence, open points.

LEVER 01

### Plan first

Plan mode or “plan first, then wait for approval”. Mistakes in the plan are cheap, mistakes in the code expensive.

LEVER 02

### Visible task list

A to-do list keeps long runs on track and shows you the progress. On newer models Claude Code keeps the list only after opt-in (CLAUDE_CODE_ENABLE_TODO_TOOLS=1); it is on by default only up to Opus 4.7, Sonnet 4.6 and Haiku 4.5.

LEVER 03

### Hooks as guardrails

Formatter after every change, blocking of dangerous commands – with command hooks deterministic instead of by prompt (hook types: Chapter 16).

LEVER 04

### Non-interactive & scheduled

claude -p "…" (non-interactive mode, formerly “headless”) in scripts/CI or scheduled tasks for recurring runs.

PROMPT · Start an orchestration

```
Goal: check the codebase for security risks.

Approach:
1. First create a plan and a task list.
2. Start three subagents in parallel:
   - A: input validation in src/api/
   - B: handling of secrets and configuration
   - C: dependencies and known vulnerabilities
   Each gets goal, paths, boundaries (read only)
   and returns: finding | evidence (file:line) | risk.
3. Merge the results, remove duplicates,
   mark contradictions.
4. Have an independent review agent verify the three
   most important findings against the code.
5. Change nothing in the code until I approve the report.
```

.claude/agents/code-reviewer.mdClaude Code

```
---
name: code-reviewer
description: Reviews code changes for correctness,
  security and readability. Use proactively after every
  major change.
tools: Read, Grep, Glob, Bash
model: sonnet
---
You are an experienced reviewer.
Find the changed files with git diff
and review only those.
For every finding, state:
- file and line
- severity (high / medium / low)
- a concrete suggestion for improvement
Don't invent problems; if everything is fine, say so.
```

### From a single run to a repeatable workflow

A workflow is a recorded procedure that runs equally well without a new briefing. Build it from a successful session and define which steps are code, which are model and where humans decide.

Fig. 9.2 · Blueprint of a workflow

TRIGGER

Command, schedule, incoming file, hook

INPUT

What exactly comes in, validated

CODE STEPS

Parsing, filtering, calculating – deterministic

MODEL STEPS

Understanding, assessing, phrasing

GATES

Checks and human approvals

OUTPUT + LOG

Result, log, metrics

Where a workflow lives Skillslash command (now a skill)SubagentHookscheduled taskclaude -p in a script / CI

### Mapping complex workflows into a skill

A skill can carry a whole procedure, not just rules. For complex tasks the docs recommend breaking the procedure into clear, sequential steps and, for particularly complex workflows, providing a checklist that Claude copies and checks off. The building blocks below come from the skill and subagent docs; the labels FIXED / FREE / APPROVAL are a convention of this handbook (Chapter 18).

WF-01

### Steps and checklist

Numbered steps in a fixed order; as a checklist, Claude skips them less often.

WF-02

### Degree of freedom per step

According to the docs, how specific an instruction is depends on how fragile and variable the step is. This handbook labels it as follows: prescribe fragile steps exactly (FIXED), give open ones only principles (FREE), make approvals explicit (APPROVAL).

WF-03

### Plan, validate, execute

For bulk, destructive or high-stakes steps: first create a plan file (e.g. changes.json), validate it with a script, then execute and verify the result.

WF-04

### Feedback loop

Run the validator → fix errors → run again. Scripts with specific error messages help Claude correct the problem itself.

WF-05

### Branches

Name decision points explicitly (“Creating new? → workflow A. Editing? → workflow B”). Put long sub-procedures into separate reference files, referenced only one level deep.

WF-06

### Bringing in subagents

In Claude Code, context: fork (with agent) runs a skill in a subagent – without the conversation history, so the instructions must stand on their own. Conversely, a subagent’s skills field preloads skills as domain knowledge.

Split it or not? The docs recommend subagents for steps with verbose output, with their own tool permissions or for self-contained work that returns a summary; the main conversation for frequent back-and-forth and phases that share a lot of context. The handbook’s recommendation: one skill per purpose, intermediate state in files (Chapter 05), and split into several skills only if the parts should also trigger on their own.

SKILL.md · skeleton for a multi-step procedureexample

```
---
name: quarterly-report
description: Creates the quarterly report from the CSV export and
  ticket data. Use for quarterly report or Q report.
---
# Quarterly report

## Procedure (copy this checklist and check it off)
- [ ] 1. FIXED: python scripts/load.py data/ (writes out/data.json)
- [ ] 2. FIXED: python scripts/check.py out/data.json
        Errors? Fix them, check again.
- [ ] 3. FREE: interpret anomalies, cite evidence from data.json
- [ ] 4. Plan in out/plan.md: sections, metrics, sources
- [ ] 5. APPROVAL: show the plan, wait for approval
- [ ] 6. Write the report following assets/template.md
- [ ] 7. FIXED: python scripts/verify.py out/report.md
        (all figures against data.json)

## Branches
- Ticket data missing: create part A only, state the gap in the report.
- More than 5 teams: one subagent per team,
  return: metrics | evidence | open points.

## State
Progress in out/status.md; on restart, continue from there.
```

### Measuring and optimising workflows

Anthropic recommends starting with the simplest solution and adding complexity only when it demonstrably improves the result (“you should consider adding complexity only when it demonstrably improves outcomes”). Optimising therefore means: measure, change one thing, measure again.

OPT-01

### Baseline and eval set

Run a few realistic tasks, each in a fresh session, with and without the skill or workflow, and compare. According to the docs, create evaluations first, then write the instructions.

OPT-02

### Measure per step

The handbook’s recommendation: for each step, record whether the result meets the criteria, which corrections were needed and – where logged – tokens and duration (Chapter 11).

OPT-03

### Change one lever

Start with the most expensive or error-prone step: replace a model step with a script, use a smaller model, drop unnecessary steps, move steps with verbose output into a subagent.

OPT-04

### Observe the usage

The docs advise watching how Claude actually uses the skill: unexpected reading order, missed references, files never read – and restructuring based on that, not on assumptions.

OPT-05

### Adopt only improvements

Measure against the baseline again; adopt if it is better and nothing existing breaks. Version changes; self-improvement only with a round limit and approval (Chapter 10).

PROMPT · Workflow review after a runfor Claude Code

```
Analyse the last run of [workflow/skill] using out/ and logs/.
Create a table per step:
Step | criteria met? | corrections | tokens/duration
(if logged) | suspected cause

Then propose at most three changes, each with expected effect,
how we measure it and the risk to quality.
Preferred: replace a model step with a script, a smaller
model, drop steps. More agents only with a reason.
Apply a change only after my approval, then run evals/
and compare with the baseline.
```

The handbook’s rule of thumb: a workflow rarely gets better through more agents, more often through fewer model steps, sharper criteria and a check in the right place.

Sources: [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) · [Docs: subagents](https://code.claude.com/docs/en/sub-agents) · [Docs: hooks](https://code.claude.com/docs/en/hooks) · [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) · [Skills docs (context: fork, evaluation)](https://code.claude.com/docs/en/skills) · [When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)

10 — Quality: unslop, review, self-improvement

## Ensure good results – and improve them systematically

Quality comes from three building blocks: clear style rules against generic AI text, testable rubrics and loops in which answers and workflows improve against these rubrics. The judgement stays with you.

### Unslop: avoid generic AI text

Typical slop patterns

✕ “Great question!”, “Happy to help!”

✕ “In today's fast-paced world …”

✕ empty superlatives: “groundbreaking”, “seamless”

✕ lists of three out of reflex

✕ a summary that repeats everything

✕ “It's important to note that …”

✕ hedging cascades: “could possibly”

✕ emojis, bold-text inflation

✕ “significantly”, “considerably” without a number

✕ offers of more help at the end of every answer

TEMPLATE · Style guidein preferences or skill

```
<style>
Write like an experienced technical author for colleagues.
- First sentence = key message. No introductory filler.
- Concrete: numbers, names, examples instead of adjectives.
- Active voice, short sentences, one idea per paragraph.
- Name uncertainty once, clearly, don't scatter it.
- Lists only for genuine enumerations.
- No closing summary, no emojis.
Before output: delete every sentence that can go
without loss of information.
</style>
```

### Checks and reviews against a rubric

Fig. 10.1 · The review process

1 · GENERATE

Result with evidence

→

2 · EXECUTE

Run tests, code, calculations

→

3 · CROSS-CHECK

fresh instance against a rubric

→

4 · DECIDE

A human approves

TEMPLATE · Review rubricfor a review agent

```
You are reviewing a result. You don't know how it
was produced – assess only what is in front of you.

<criteria>
C1 Correctness  – are facts/code right? (evidence!)
C2 Complete     – all acceptance criteria met?
C3 Evidence     – every statement verifiable?
C4 Separation   – finding vs. assumption marked?
C5 Style        – style guide followed?
</criteria>

Output as JSON per criterion:
"score": 1–5 (5 = fully met), "evidence": "file:line / quote",
"defect": "...", "fix": "concrete suggestion"
Don't invent defects. Score 5 only with evidence.
```

### Require sources

A file, page or URL for every statement. Unsupported statements become visible.

### Finding ≠ interpretation

Separate sections for confirmed facts, assumptions and open questions.

### Reviewer without prior knowledge

A new instance with brief, criteria, style guide and result – without the previous history. Otherwise the work is assessing itself.

### Calculate instead of estimating

Check numbers with code – reproducible and traceable.

### Self-improvement: answers and workflows

Fig. 10.2 · An answer improves itself

① DRAFT

according to goal and style

② CRITIQUE

against the rubric, with evidence

④ STOP

all scores ≥ 4 or max. 3 rounds

③ REVISE

only the defects, the rest stays

```
Create a draft. Then rate it strictly
against <criteria>. Revise only the defects.
Repeat until all scores ≥ 4, at most 3 times.
Output the final version and the last rating.
(Quick variant; supply <criteria>. Important work is also
checked by a reviewer without prior knowledge, see above.)
```

Fig. 10.3 · A workflow improves itself

1 · Run

Execute the workflow/skill normally

2 · Log

Note corrections, questions, errors

3 · Proposal

Claude proposes changes to SKILL.md / CLAUDE.md as a diff

4 · Approval & eval

Apply after your approval, run test cases: better and nothing broken?

5 · Adoption

Better: version in Git. Otherwise discard.

```
At the end of the task: what did I have to correct
or ask about? Propose minimal changes for that
to .claude/skills/x/SKILL.md as a diff. Apply it only
after my approval, then run evals/.
```

GUARDRAILS

Self-improvement needs a fixed eval set, a round limit and human approval. Without these three, the system optimises for the wrong goal, keeps getting longer or accumulates unnoticed errors.

Sources: [Harness design for long-running apps (separate evaluator)](https://www.anthropic.com/research/harness-design-long-running-apps) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

[← Part 3 · Tools & Code](https://claudebuch.pages.dev/en/teil3)[Next: Part 5 · Operations & Practice](https://claudebuch.pages.dev/en/teil5)

MADE IN SWITZERLAND ClaudeBuch · Sheet 4 of 7 [↑ Back to the start of this part](https://claudebuch.pages.dev/en/teil4#s9)

Independent learning project, not created or reviewed by Anthropic. Claude is a trademark of Anthropic. Written with the help of Claude; editorial responsibility: Jan (Agent4Forensic). Information as of December 2026.
