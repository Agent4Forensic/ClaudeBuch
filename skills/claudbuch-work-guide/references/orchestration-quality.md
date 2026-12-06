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

Every agent costs its own tokens; according to Anthropic's research system (June 2025), agents use about 4 times and multi-agent systems about 15 times as many tokens as a chat. Every subagent needs goal, context, boundaries and return format. A subagent gives fresh eyes, not a smarter answer.

## Claude Code workflow (chapters 09, 13, 15)

- Plan first, then implement (plan mode); read and approve the plan.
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
