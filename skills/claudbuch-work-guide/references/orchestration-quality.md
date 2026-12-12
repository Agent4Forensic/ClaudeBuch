# Orchestration, workflows and quality (chapters 09, 10, 15)

## Patterns for multi-agent work (chapter 09)

Always start with the simplest pattern that works.

| Pattern | When |
|---|---|
| A · Chaining (fixed sequence with checkable gates) | clearly decomposable tasks |
| B · Routing (classification picks a specialised workflow) | very different request types |
| C · Parallelisation (independent parts, or the same task several times and vote) | breadth, speed, second opinion |
| D · Orchestrator–workers (lead agent plans at runtime) | subtasks not known in advance |
| E · Generator–evaluator (create, evaluate against criteria, repeat) | measurable quality criteria exist |

Workflow blueprint (Fig. 9.2): trigger → validated input → code steps → model steps → gates (checks, human approvals) → output and log.

Every agent costs its own tokens; according to Anthropic's research system (June 2025), agents use about 4 times and multi-agent systems about 15 times as many tokens as a chat. Every subagent needs goal, context, boundaries and return format. A subagent gives fresh eyes, not a smarter answer.

## Mapping a complex workflow into a skill (chapter 09)

- Clear, sequential steps; for complex workflows a checklist Claude copies and checks off (Anthropic skill docs).
- Match specificity to fragility: label steps FIXED (exact), FREE (principles only) or APPROVAL (stop and wait) – the labels are the handbook's convention.
- Plan → validate → execute: write a plan file (e.g. `changes.json`), check it with a script, then apply and verify. Use for bulk, destructive or high-stakes steps.
- Feedback loop: validator → fix → repeat; scripts give specific error messages.
- Branches: name decision points explicitly; long sub-procedures in reference files, one level deep.
- Subagents in Claude Code: `context: fork` with `agent` runs a skill in a subagent without conversation history (instructions must stand alone); a subagent's `skills` field preloads skills.
- Split into several skills only if the parts should trigger on their own; keep intermediate state in files.

## Measuring and optimising a workflow (chapter 09)

Anthropic: add complexity only when it demonstrably improves outcomes.
1. Baseline: run a few realistic tasks in fresh sessions with and without the skill or workflow; write evaluations before long instructions.
2. Measure per step: criteria met, corrections needed, tokens and duration where logged.
3. Change one lever at the most expensive or error-prone step: model step → script, smaller model, drop steps, move verbose steps into a subagent.
4. Observe how Claude uses the skill (reading order, missed references, unused files).
5. Adopt only changes that beat the baseline without regressions; version them.

## Claude Code workflow (chapters 09, 13, 15)

- Plan first, then implement (plan mode); read and approve the plan. Plan mode blocks edits through the file tools, but shell commands run while exploring can still change files.
- Keep a visible task list for long work.
- Give Claude a check: test, build exit code, linter, screenshot. Demand evidence: command plus output.
- Hooks as guardrails for what must always happen; headless runs (`claude -p`) for CI and schedules, tested on a few files before scaling.
- Steer early: stop, correct precisely; after two failed attempts start again with a better prompt.

## Quality (chapter 10)

- **Unslop:** a style guide against generic AI text, e.g. no "Great question!", no "In today's fast-paced world", no empty superlatives, no reflexive lists of three, no summary that repeats everything.
- **Review against a rubric** by a fresh instance without prior knowledge of the draft.
- **Demand sources** for factual claims; separate findings from interpretation.
- **Calculate instead of estimating:** numbers come from code, not from the model's head.
- **Self-improvement** of answers or workflows only with an eval set, a round limit and human approval.

## Capture

What had to be corrected twice goes into project instructions, CLAUDE.md or a skill, so the next run is shorter.
