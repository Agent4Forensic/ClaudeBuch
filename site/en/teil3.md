<!-- Quelle: https://claudebuch.pages.dev/en/teil3 · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-06 -->

PART 3

# Tools & Code

How Claude talks to software, when code is the better tool, which model fits – and how to have your own offline AI model built.

[07 Integration](https://claudebuch.pages.dev/en/teil3#s7)[08 Code · agent · model](https://claudebuch.pages.dev/en/teil3#s8)

07 — Integration: MCP & software

## Let Claude work with software

Claude acts through tools. The more structured the interface, the faster, cheaper and more reliable the work. The handbook recommends: choose the top rung of the ladder (① is the top) that the software offers.

Fig. 7.1 · The interface ladder – from reliable to last resort

① MCP server / APItyped · fast

Your own functions with clear parameters. First choice for databases, specialist applications, internal services.

② Command line / scriptsflexible

Claude Code runs shell commands. Any tool with a CLI is usable immediately – document commands in CLAUDE.md.

③ Browser automationfor web interfaces

Read and operate pages, e.g. via Playwright or a browser tool. For web apps without an API.

④ Computer Useslow · last option

Screenshots, clicks, keyboard. For desktop programs without any interface.

Fig. 7.2 · How MCP works

HOST

Claude App / Code

⇅

stdio · HTTP

⇅

MCP SERVER

Tools · resources · prompts

↓

Database, files, service

- Tools: functions that Claude calls (e.g. query_db).

- Resources: readable data provided by the server.

- Prompts: predefined prompt templates, also from the server.

- Locally via stdio (process on your machine) or remotely via HTTP.

server.py · minimal MCP serverPython SDK

```
from mcp.server import MCPServer
import sqlite3

mcp = MCPServer("sqlite-tools")

@mcp.tool()
def list_tables(db_path: str) -> list[str]:
    """Lists all tables of a SQLite file.
    Opens the file read-only."""
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    rows = con.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")
    return [r[0] for r in rows]

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

```
# register in Claude Code
claude mcp add sqlite-tools -- python server.py
# for the team: --scope project (writes .mcp.json into the repo)
```

### Build tools so that Claude uses them correctly

TOOL-01

### Description = prompt

Name, description (docstring) and the typed parameter schema are all Claude sees of the tool. It should explain when, what for and within which limits to use the tool – as thoroughly as for a new team member.

TOOL-02

### Few, strong tools

Prefer find_messages(chat, period) over ten low-level calls. Every tool definition costs context.

TOOL-03

### Concise, meaningful returns

Only relevant fields, paginated, readable IDs. Do not pass a 5 MB JSON response into the context.

TOOL-04

### Helpful error messages

“Date must be ISO 8601, e.g. 2026-12-06” instead of “Error 400”. Claude then corrects itself.

TOOL-05

### Separate reading and writing

Allow read-only tools freely, have writing tools approved individually.

TOOL-06

### Name the software in the prompt

“Use the query_db tool for queries, not Python.” Or in CLAUDE.md: commands, paths, conventions.

Sources: [Docs: MCP in Claude Code](https://code.claude.com/docs/en/mcp) · [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) · [MCP Python SDK: Migration Guide](https://py.sdk.modelcontextprotocol.io/migration/)

08 — Code, agent or your own model

## The right tool for every step

A language model is the most expensive and least deterministic tool at your disposal. The ground rule: Code where possible. A single model call where language understanding is needed. An agent only where steps are not predictable.

Fig. 8.1 · Decision tree per step

QUESTION 1

Can the rule be stated exactly (parsing, filtering, calculating, converting)?

yes →

Code / algorithm

Claude writes it once, it runs as often as you like.

no ↓

QUESTION 2

Does it need language understanding, but every case runs the same way (classify, extract, summarise)?

yes →

One model call per case

Small model, fixed schema, batch – embedded in code.

no ↓

QUESTION 3

Do the next steps depend on intermediate results, with tools and judgement?

yes →

Agent

Plans, uses tools, checks itself – within clear limits.

no → re-scope the task or do it manually · cross-question for the branches that use a model ↓

QUESTION 4

Must the data not leave the environment, or is the task very narrow, very frequent and measurable?

yes →

Your own local model

Claude builds, tests and packages it – operation offline.

CLAUDE.md · working rule “code first”permanent

```
## Working with data
- Process data with code (Python, DuckDB, jq),
  not by reading it into the context. Read only
  samples to understand the structure.
- Repeatable steps become scripts in
  scripts/ – with tests and short docs.
- An LLM call only for steps that need
  language understanding. Then: fixed
  JSON schema, smallest suitable model.
- An agent/subagent only if the steps
  can't be fixed in advance. Briefly justify it.
- Numbers, periods, sums: always calculate,
  never estimate.
```

PROMPT · Have an algorithm developedwith safeguards

```
Develop an algorithm for [problem].

Input: [format, size, edge cases]
Output: [format, guarantees]
Requirements: [runtime e.g. O(n log n),
  memory, deterministic, no network access]

Approach:
1. Sketch two approaches, compare complexity,
   choose one with reasons.
2. Write a simple reference implementation.
3. Tests: edge cases + randomised tests that
   check the optimised version against the reference.
4. Optimise, benchmark on [data size].
5. Document assumptions and limits.
```

### Which Claude model for which task?

Anthropic recommends starting with Opus 5.5 for most coding and knowledge tasks and moving up to Fable or down to Sonnet or Haiku depending on scope. Per the docs, tuning effort is often a better lever than switching models; they suggest Fable 5.2 when evals on Opus 5.5 still fall short at xhigh or max. For large volumes, the smallest model that reliably meets the acceptance criteria is the economical choice – tested on real examples (the handbook's recommendation). Model versions as of December 2026.

SMALL · FAST

### Haiku 5.5

- Classifying, extracting, routing

- High volume, batch

- Simple subagent tasks

BALANCED

### Sonnet 5.5

- Standard tasks with an eye on cost

- Workers in multi-agent setups

- Good quality-to-cost ratio

STARTING POINT PER ANTHROPIC

### Opus 5.5

- Most coding and knowledge tasks

- Long, autonomous agent runs

- Orchestrator, planning, review

TOP TIER

### Fable 5.2

- The hardest problems

- Also as advisor or orchestrator for smaller models

- Safeguards block most cybersecurity tasks and most research-biology tasks

Combination Haiku pre-sorts→Opus plans→Sonnet works→Opus reviews

### Building your own AI model – offline, in a VM

If data must not leave the environment or a very specific task occurs millions of times, Claude can develop your own locally running model. Important: Claude itself doesn't run locally but needs a connection to the cloud – to Anthropic or a cloud provider such as AWS, Google Cloud or Microsoft Azure. Claude builds the solution, the local model runs it without any outside connection. If the data must not leave the environment, this also applies to development: Claude then only writes the code and works with synthetic or released examples; training and evaluation on the real data run locally, without Claude reading them.

Fig. 8.2 · Pipeline from problem to integrated local model

1 · SPECIFICATION

Task, input/output, target metric

2 · EVAL SET

Labelled examples, incl. edge cases

3 · BASELINE

Rules or classic ML – is that already enough?

4 · MODEL

Choose an open model; prompting, then fine-tuning (LoRA: trains only small add-on weights) if needed

5 · EVALUATE

Measure against baseline and metric

6 · PACKAGE

VM/container image with weights, server, dependencies

7 · INTEGRATE

Local HTTP API or MCP server in the workflow

PROMPT · Build a local AI for a special taskfor Claude Code / Opus

```
<goal>
Build a locally running AI for: [task].
Operation: VM without internet, only [CPU / GPU, x GB VRAM].
Integration: as an MCP server with tool [name(params)].
</goal>

<acceptance_criteria>
- Metric [e.g. F1 ≥ 0.9] on data/eval/ (not in training)
- If a model is needed: better than the baseline
- Starts offline: all weights and packages in the image
- No outgoing connections (test included)
- README: start, update, limits of the model
</acceptance_criteria>

<approach>
1. First build and measure a baseline without an LLM.
2. Only if it isn't enough: choose the smallest open
   model, check the licence, justify the choice.
3. Prompting before fine-tuning.
4. Package, run without network at runtime (e.g. docker run --network none), test.
Ask before you change training data.
</approach>
```

Who does what?

Opus / Fable

Architecture, model choice, evaluation of results, error analysis (with confidential data only on the basis of metrics and released examples).

Sonnet

Writing training, eval and packaging code, tests, docs.

Haiku

Pre-sorting data, suggesting labels (checked by humans) – only for data that may leave the environment; otherwise a human or the local model does this.

Local model

The actual task in operation – offline, reproducible, versioned.

Human

Goal, eval labels, approval for deployment.

Warning sign: If you can't define the eval set, the problem isn't ready for your own model yet – return to Chapter 04.

### Using the Claude API directly: streaming, tokens, errors, limits

If you build Claude into your own software, you talk to the Claude API, a REST interface at api.anthropic.com. The central endpoint is POST /v1/messages; others include Message Batches, Token Counting, Models and Files. The official SDKs set authentication, anthropic-version and content-type for you and come with retries, timeouts and streaming (as of December 2026). Current SDK major versions send API version 2026-10-21; with it the API rejects temperature, top_p and top_k with a 400 error, even at the default value. Work through the migration guide when upgrading.

API-01

### Streaming

With "stream": true the response arrives as server-sent events: message_start, per content block content_block_start, content_block_delta, content_block_stop, then message_delta and message_stop, with ping in between. Errors can arrive after a 200 response as an error event in the stream.

API-02

### Count tokens first

POST /v1/messages/count_tokens takes the same inputs as a message (system prompt, tools, images, PDFs) and returns an estimate of the input tokens. Server tools (except the advisor tool), the MCP connector and images or documents referenced by a URL or file source instead of being embedded directly are rejected there.

API-03

### Reading errors

Errors are JSON with error.type, error.message and request_id. Key codes: 400 invalid request, 401 authentication, 403 permission, 413 too large, 429 limit reached, 500 internal error, 529 overloaded. Some errors also name the cause in error.details.error_code. A 429 without retry-after can mean the usage tier’s monthly spend cap is reached; retries do not help then. After a sharp rise in usage a 429 is possible even below the rate limits (ramp limits). Since October 2026, Messages and Token Counting requests may be up to 128 MB.

API-04

### Retry, but properly

By default the SDKs retry up to two times (configurable with max_retries); if the response carries an x-should-retry header they follow it, otherwise they retry on connection errors, timeouts, 408, 409, 429 and 5xx. They wait for retry-after, otherwise back off exponentially. An error in the middle of a stream is not retried.

API-05

### Rate limits

Measured in requests (RPM), input tokens (ITPM) and output tokens (OTPM) per minute, per usage tier of the organization, replenished on the token bucket principle. Tokens read from the cache do not count toward the ITPM limit; max_tokens does not count toward the OTPM limit.

API-06

### Citations

For documents (plain text, PDF, custom content) Claude can return the supporting passages: char_location, page_location or content_block_location with cited_text, which does not count as output tokens. Cannot be combined with structured outputs (error 400).

Cloud platforms: Claude is also available through Amazon Bedrock, Claude Platform on AWS, Claude Models on Google Cloud (Google managed or Anthropic managed) and Microsoft Foundry – with the cloud provider’s billing and access management, its own credentials and a feature set that varies by platform. Check the platform’s page before you rely on a feature.

PROMPT · Build a robust API integrationfor Claude Code

```
<goal>
Integrate the Claude API into [service] (official SDK, [language]).
</goal>

<acceptance_criteria>
- Responses are streamed; error events in the stream are handled
- Count tokens before large requests, keep below [n]
- Retries only via the SDK's max_retries, respect retry-after
- Do not retry 400/401/403, report them clearly
- Log the request_id of every error, never the API key
- Tests with simulated 429, 529 and stream errors
</acceptance_criteria>
Check parameters and headers against the current docs, not from memory.
```

The handbook’s recommendation: always stream long responses (the docs recommend streaming or Message Batches for long requests, especially over 10 minutes), count tokens before expensive runs, log the request_id and never answer 429/529 with your own loops that do not wait.

Sources: [Claude Fable 5.2 & Mythos 5.2 (model recommendation, safeguards)](https://www.anthropic.com/news/claude-fable-and-mythos-5-2) · [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [API overview (endpoints, headers, cloud platforms)](https://platform.claude.com/docs/en/api/overview) · [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming) · [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) · [API errors (error codes, retries)](https://platform.claude.com/docs/en/api/errors) · [Migrating to API version 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21) · [Rate limits](https://platform.claude.com/docs/en/api/rate-limits) · [Citations](https://platform.claude.com/docs/en/build-with-claude/citations)

[← Part 2 · Planning & Knowledge](https://claudebuch.pages.dev/en/teil2)[Next: Part 4 · Automation & Quality](https://claudebuch.pages.dev/en/teil4)

MADE IN SWITZERLAND ClaudeBuch · Sheet 3 of 7 [↑ Back to the start of this part](https://claudebuch.pages.dev/en/teil3#s7)

Independent learning project, not created or reviewed by Anthropic. Claude is a trademark of Anthropic. Written with the help of Claude; editorial responsibility: Jan (Agent4Forensic). Information as of December 2026.
