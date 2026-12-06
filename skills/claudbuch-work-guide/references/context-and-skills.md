# Context, memory and skills (chapters 05, 06, 17)

## Store knowledge in the right place (chapter 05)

| Location | Content | Loaded |
|---|---|---|
| Preferences / memory | who the user is, how they want answers | every session |
| Project | files and instructions on one topic | in the project's chats |
| CLAUDE.md | commands, architecture, conventions of a repository | at start in Claude Code |
| Skill | reusable workflow | only for a matching task |
| MCP server / connector | access to external systems | on tool call |
| Prompt | everything one-off for the current task | now |

Rules of thumb:
- **Keep CLAUDE.md lean:** only what is needed in almost every session; link details. Start with `/init`, then trim (handbook recommendation: under 200 lines). What must apply without exception belongs in a hook or a deny rule, not in prose.
- **Cut sessions cleanly:** new task → new chat or `/clear`; condense long runs with `/compact`.
- **State in files:** in long projects, record progress in a notes file so the next session can continue.

## Project kickoff (chapter 05)

Clarify goal and acceptance · create the project · set up context · set permissions and security · first task in plan mode · capture what you learn.

## When a skill is the right tool (chapter 06)

When the user keeps copying the same instructions, checklists or multi-step workflows into the chat, or a CLAUDE.md section has grown into a procedure. A one-off task needs a prompt, not a skill.

## Writing skills (chapter 06)

- The description decides whether the skill triggers: what it does + when to use it + trigger words; write it a little "pushy".
- Only write what Claude does not already know.
- Choose the degree of freedom deliberately: fixed steps where errors are expensive, principles elsewhere.
- Distil from real work; build in feedback loops (validate → fix → validate).
- One skill, one purpose; consistent terms.
- Evaluations first: at least three test tasks, plus 5 matching and 5 non-matching requests for triggering; test with a fresh instance.
- Name and description limits and folder layout follow the Agent Skills specification; check the current documentation.

## Before installing third-party skills (chapters 12, 17)

- Origin: written by the user, by Anthropic, or by a trusted source? Unknown sources only after a thorough audit.
- Read all files: SKILL.md, scripts, hooks, server commands. Watch for unexpected network calls, file access and operations unrelated to the purpose.
- Skills that load content from URLs are especially risky, because that content can change later.
- Popularity (install counts) is no substitute for review.
