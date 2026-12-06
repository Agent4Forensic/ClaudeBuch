<!-- Quelle: https://claudbuch.pages.dev/en/ · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

Sheet 00 · Overview · Rev. 12/2026

# Master Claude. A blueprint for real work.

Six parts, eighteen chapters: how Claude thinks, how you communicate precisely, how you write skills that trigger reliably, and how you distribute tasks across multiple agents – with principles, diagrams and copy-ready templates.

[Get started](https://claudbuch.pages.dev/en/#s1)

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

Built-in knowledge ends at the training cutoff. For the present: web search, connectors or your files.

Strengths
- Reading and condensing long documents and codebases

- Writing, restructuring and translating in a structured way

- Planning, writing, debugging and refactoring code

- Working through multi-step tasks with tools independently

Know the weaknesses
- Can sound confident and still be wrong

- Exact mental arithmetic – better to have code run it

- Unclear requests get filled in plausibly but wrongly

- Very long sessions: early details fade

What follows
- Always state the goal and success criterion explicitly

- Demand evidence and sources

- Delegate calculations and checks to tools

- A fresh, clean context per task

Sources: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

02 — The toolbox

## Where you work with Claude – and what for

Same model, three workplaces. Choose by task, not by habit.

### Claude App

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

- Hooks – automatic actions before/after tool calls

- Sandbox & Checkpoints – work autonomously and safely, roll back changes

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

03 — Communication

## How to talk to Claude so it answers precisely

Treat Claude like a brilliant new colleague on their first day: highly competent, but with no prior knowledge of you, your project or your standards. The clearer the briefing, the better the result.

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

What applies, what doesn't? Phrase positively: “Write in flowing prose” instead of “no lists”.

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

### Ten techniques that really work

T-01 · CLARITY

### Be explicit

If you want more, ask for more. “Build a complete dashboard with all sensible features” instead of “a dashboard”.

T-02 · MOTIVATION

### Explain the why

“No abbreviations, because the text will be read aloud” generalises better than “no abbreviations”.

T-03 · STRUCTURE

### XML tags

Separate instructions, data and examples with tags like <document>, <example>. Prevents data from being read as commands.

T-04 · EXAMPLES

### Show, don't describe

The docs recommend 3–5 examples, varied enough that Claude doesn't pick up unintended patterns. Ideally in <example> tags.

T-05 · THINKING

### Room to think

For complex tasks, use extended thinking or ask Claude to “think first, then answer”.

T-06 · ORDER

### Data on top, question at the bottom

Long documents first, the actual task at the end. According to Anthropic's docs, up to 30% better responses in tests, especially with multiple documents.

T-07 · QUOTES

### Evidence first, then conclusions

“First extract the relevant passages verbatim into <quotes>, then analyse.” Reduces hallucinations.

T-08 · PERMISSION

### Allow “I don't know”

Say it explicitly: naming uncertainty is better than guessing. Claude will then actually do it.

T-09 · STYLE

### Style rubs off

A prompt in prose tends to produce prose, Markdown prompts tend to produce Markdown. Write the way you want the answer.

T-10 · ITERATION

### Correct instead of restarting

Say concretely what doesn't fit (“Section 2 too technical, audience is lay people”). If stuck: a new session with a better briefing.

How Claude communicates

### What you can expect – and demand

Claude is designed to answer directly and honestly, to name uncertainty and to ask when something is genuinely ambiguous. You control tone, depth and form – permanently via preferences or memory, situationally in the prompt.

- Allow follow-up questions: “Ask me up to 3 questions first if anything is unclear.”

- Allow disagreement: “Tell me if my approach has weaknesses.”

- Finding vs. assumption: “Mark confirmed statements and assumptions separately.”

- Control length: “Answer in 3 sentences” is clearer than “be brief”.

- Set it permanently: Style wishes in preferences / project instructions.

Sources: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Long-context tips](https://platform.claude.com/docs/build-with-claude/prompt-engineering/long-context-tips)

[Next: Part 2 · Planning & Knowledge](https://claudbuch.pages.dev/en/teil2)

Independent · non-commercial · primary sources ClaudBuch · Sheet 1 of 6 [Legal & privacy](https://claudbuch.pages.dev/en/rechtliches) [Source code on GitHub](https://github.com/Agent4Forensic/ClaudBuch) [↑ Back to the start of this part](https://claudbuch.pages.dev/en/#s1)

Independent learning project, not created or reviewed by Anthropic. Claude is a trademark of Anthropic. Written with the help of Claude; editorial responsibility: Jan (Agent4Forensic). Information as of December 2026.
