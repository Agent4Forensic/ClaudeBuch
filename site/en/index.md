<!-- Quelle: https://claudebuch.pages.dev/en/ · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

In development

# Working with Claude – from your first prompt to a team of agents.

A handbook in seven parts and twenty-three chapters: how Claude handles context, how to phrase requests clearly, build skills and split tasks across several agents. With diagrams, copy-ready templates, a technique catalogue for reference and primary sources.

[Start with Part 1](https://claudebuch.pages.dev/en/#grundgesetz) [Technique catalogue](https://claudebuch.pages.dev/en/teil7)

GROUND RULE

Claude only knows what is in its context. Every good technique on this page is a variation of this: the right context, at the right time, in the right amount – provide it.

01 — Understanding the model

## What happens inside Claude

Claude is a language model with limited working memory – the context window. Everything that influences an answer has to go in there: system instructions, your prompt, files, tool results, conversation history.

Fig. 1.1 · Anatomy of the context window← limited · everything competes for space →

System

Memory · CLAUDE.md

Skill metadata

History · your prompts

Files · tool results

free for thinking + answer

CONSEQUENCE 1

What is not in the context does not exist. Claude only knows your project, your conventions and your goal if you provide them.

CONSEQUENCE 2

More is not better. Irrelevant content dilutes attention – long sessions become less accurate.

CONSEQUENCE 3

Every new session starts empty. Recurring knowledge belongs in memory, CLAUDE.md, projects or skills.

CONSEQUENCE 4

Built-in knowledge ends at the training-data cutoff. For the present: web search, connectors or your files.

Strengths
- Reading and condensing long documents and codebases

- Writing, restructuring and translating in a structured way

- Planning, writing, debugging and refactoring code

- Working through multi-step tasks with tools independently

Know the weaknesses (the handbook's assessment)
- Can sound confident and still be wrong

- Exact arithmetic without tools – delegate it to code

- Unclear requests get filled in plausibly but wrongly

- Very long sessions: early details fade

What follows
- Always state the goal and success criterion explicitly

- Require evidence and sources

- Delegate calculations and checks to tools

- A fresh, clean context per task

Sources: [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) · [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)

02 — The toolbox

## Where you work with Claude – and what for

Same model, three workplaces. Choose by task, not by habit.

### Claude app

WEB · DESKTOP · MOBILE

For thinking, writing, research and finished results.

- Projects – fixed files + instructions per topic

- Memory – preferences across sessions

- Artifacts – documents, pages, designs to share

- Connectors – mail, calendar, Drive, Notion …

- Skills – reusable specialist knowledge

### Claude Code

TERMINAL · IDE · WEB

Agentic work directly in your repository.

- CLAUDE.md – project memory, loaded automatically

- Subagents – specialised helpers with their own context

- Plan mode – plan first, then changes

- Hooks – automatic actions at lifecycle events, e.g. before/after tool calls or at session start

- Sandbox & Checkpoints – limit the risk of autonomous work, roll back changes

- Plugins – share skills, agents, hooks, MCP as a bundle

### API & Agent SDK

YOUR OWN APPLICATIONS

Build Claude into your own software and pipelines.

- Tool Use – Claude calls your functions

- Prompt Caching – long fixed prefixes at low cost

- Batch – many requests asynchronously

- Structured Output – reliable JSON

- Agent SDK – the Claude Code loop as a toolkit

Rule of thumb one-off question → app· recurring topic → project· code & files → Claude Code· product / pipeline → API

Sources: [Extend Claude Code](https://code.claude.com/docs/en/features-overview) · [Checkpointing](https://code.claude.com/docs/en/checkpointing) · [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) · [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)

03 — Communication

## How to talk to Claude so it answers precisely

Brief Claude as you would brief a highly qualified new colleague: competent, but without prior knowledge of you, your project or your standards. The clearer the briefing, the better the result.

Fig. 3.1 · Anatomy of a strong prompt

01

### Role & audience

Who writes for whom? “For investigators without an IT background”.

02

### Context & why

Background and purpose. The why lets Claude make good decisions on its own.

03

### Task

One clear verb, one clear result. For several steps: number them.

04

### Boundaries

What applies, what doesn't? Prefer positive phrasing: “Write in flowing prose” instead of “no lists”.

05

### Format

Length, structure, output form – ideally with a sample.

06

### Examples & criteria

3–5 varied examples and how “good” is measured.

BEFOREvague · Claude has to guess

```
Summarise the report.
```

- For whom? How long? What focus?

- What counts as success?

- Result: generic and medium length

AFTERprecise · verifiable

```
<context>
The attached report goes to the head of department,
who decides on the budget for phase 2 tomorrow.
</context>

<task>
Summarise the report in max. 200 words.
1. One sentence with the key message
2. Three findings with page references
3. Open risks, clearly separated from findings
</task>

If a piece of information is missing, write [MISSING]
instead of estimating.
```

### Ten proven techniques

T-01 · CLARITY

### Be explicit

If you want more, ask for more. “Build a complete dashboard with all sensible features” instead of “a dashboard”.

T-02 · MOTIVATION

### Explain the why

“No abbreviations, because the text will be read aloud” generalises better than “no abbreviations”.

T-03 · STRUCTURE

### XML tags

Separate instructions, data and examples with tags like <document>, <example>. Reduces the chance that Claude confuses instructions and data – but on its own it is no protection against manipulation (Chapter 12).

T-04 · EXAMPLES

### Show, don't describe

The docs recommend 3–5 examples, varied enough that Claude doesn't pick up unintended patterns. Ideally in <example> tags.

T-05 · THINKING

### Room to think

For complex tasks, use adaptive thinking (Claude decides itself how long to reason before answering) or a higher effort (the setting for thoroughness, see Part 7) or ask Claude to “think first, then answer”.

T-06 · ORDER

### Data on top, question at the bottom

Long documents first, the actual task at the end. According to Anthropic's docs, up to 30% better responses in tests (as of December 2026), especially with multiple documents.

T-07 · QUOTES

### Evidence first, then conclusions

“First extract the relevant passages verbatim into <quotes>, then analyse.” Reduces hallucinations with long documents.

T-08 · PERMISSION

### Allow “I don't know”

Say it explicitly: naming uncertainty is better than guessing. According to Anthropic's docs this reduces hallucinations.

T-09 · STYLE

### Style carries over

A prompt in prose tends to produce prose, Markdown prompts tend to produce Markdown. Write the way you want the answer.

T-10 · ITERATION

### Correct precisely instead of restarting

Say concretely what doesn't fit (“Section 2 too technical, audience is lay people”). If that does not help: a new session with a better briefing.

How Claude communicates

### What you can expect and request

Claude is designed to answer directly and honestly, to name uncertainty and to ask when something is genuinely ambiguous. You control tone, depth and form – permanently via preferences or memory, situationally in the prompt.

- Allow follow-up questions: “Ask me up to 3 questions first if anything is unclear.”

- Allow disagreement: “Tell me if my approach has weaknesses.”

- Finding vs. assumption: “Mark confirmed statements and assumptions separately.”

- Control length: “Answer in 3 sentences” is clearer than “be brief”.

- Set it permanently: Style requirements in preferences / project instructions.

Sources: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) · [Claude's constitution](https://www.anthropic.com/constitution)

[Next: Part 2 · Planning & Knowledge](https://claudebuch.pages.dev/en/teil2)

MADE IN SWITZERLAND ClaudeBuch · Sheet 1 of 7 [↑ Back to the start of this part](https://claudebuch.pages.dev/en/#s1)

Independent learning project, not created or reviewed by Anthropic. Claude is a trademark of Anthropic. Written with the help of Claude; editorial responsibility: Jan (Agent4Forensic). Information as of December 2026.
