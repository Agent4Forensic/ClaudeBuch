# Prompting and briefs (chapters 01, 03, 04, 13, 14)

## Six building blocks of a brief (chapter 03)

| Block | Question it answers |
|---|---|
| Role & audience | Who is answering, for whom? |
| Context & why | What is the background, why does it matter? |
| Task | One clear verb plus the result; steps numbered |
| Boundaries | What must not happen, what is out of scope? |
| Format | Length, structure, output form |
| Examples & criteria | What does a good result look like, how is it tested? |

## Ten techniques (chapter 03)

1. **Be explicit.** If you want more, ask for more.
2. **Explain the why.** "No abbreviations, because the text will be read aloud" generalises better than "no abbreviations".
3. **XML tags** separate instructions, data and examples (`<document>`, `<example>`). On its own this is no protection against manipulation.
4. **Show, don't describe.** Anthropic's docs recommend 3–5 varied examples, ideally in `<example>` tags.
5. **Room to think** for complex tasks: adaptive thinking, higher effort, or "think first, then answer".
6. **Data on top, question at the bottom** for long documents.
7. **Evidence first:** extract the relevant passages verbatim into `<quotes>`, then analyse.
8. **Allow "I don't know".** Naming uncertainty is better than guessing.
9. **Style rubs off:** write the way you want the answer.
10. **Correct precisely instead of restarting;** if stuck, a new session with a better briefing.

## What vs. how (chapter 04)

Specify the goal (what) separately from the approach (how). Four approaches: **execute** (path given), **delegate** (goal and criteria given, path open), **explore methodically**, **clarify first** (Claude interviews the user). Prescribe the path where mistakes are expensive or the order matters; otherwise give principles and criteria.

## Eight simple steps (chapter 14)

Say in one sentence what the problem is · describe how you recognise a good result · provide material and background · classify the kind of task · decide whether to prescribe the path · set boundaries · have it checked before you adopt it · record what worked.

## Specify the form of the result (chapter 14)

Name the deliverable, or let Claude choose and justify it (decision tree, chapter 08):
- **Code / algorithm** – the rule can be stated exactly: code, tests with edge cases, input validation, usage notes.
- **Model call in code** – language understanding, same procedure per case: prompt, fixed output schema, model choice, batch.
- **Agent specification (subagent)** – intermediate results decide the path: `.claude/agents/[name].md` with `name`, `description` (when to delegate), optional `tools`, `model`; body with role, goal, boundaries, return format.
- **Skill** – the task recurs: SKILL.md (description = what + when), procedure as checklist, `scripts/` for fixed steps, evals.
Ask for the plan and file list first; create files after approval.

## Universal template (chapter 13)

```
<role>You are [EXPERTISE] and write for [AUDIENCE].</role>
<context>[Background, purpose, why it matters]</context>
<material>[Documents, data, code]</material>
<task>[One clear verb + result; steps numbered]</task>
<acceptance_criteria>
- [ ] [testable criterion]
</acceptance_criteria>
<requirements>
- Format: [length, structure, output form]
- Mark unclear points instead of guessing; cite sources
</requirements>
Ask me questions first if anything essential is missing.
```

## Typical gaps to look for

- No testable acceptance criterion ("good", "professional" without a measure).
- Task buried in the middle of a long document.
- Rules without reasons; negative wording only ("don't …") where a positive target would help.
- No permission to say "unknown" when facts are involved.
- Several unrelated tasks in one prompt.
