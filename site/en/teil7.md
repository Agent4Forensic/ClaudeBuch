<!-- Quelle: ClaudeBuch, en/teil7.html · Autor: Jan (Agent4Forensic) · Lizenz: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/) · Stand: 2026-12-14 -->

PART 7

# Technique catalogue

Every technique in one place: prompting and context, the building blocks of the Claude platform and API, and the features of Claude Code – each with how it works, when to use it and where it stops. A reference and a learning path.

[20 Prompt & context](#s20)[21 Platform & API](#s21)[22 Claude Code](#s22)[23 Problem → technique](#s23)

20 — Prompt and context techniques

## Prompt and context techniques at a glance

Each card names the technique, how it works and where it stops. The order is a learning path: fundamentals first (P-01 to P-08), then steering thinking and format (P-09 to P-12), then agents, quality and security (P-13 to P-21), and finally fine-tuning behaviour (P-22 to P-28). Chapters 03 to 14 cover the techniques in depth.

Fundamentals

P-01

### Be clear and direct

Spell out what you want: goal, scope, form. Claude does what is written, not what was meant – anything missing is guessed. In depth: Chapter 03.

P-02

### Give context and the reason

Explain what an instruction is for. From the reason Claude can infer cases the rule does not name; a bare rule is only followed literally.

P-03

### Give examples (few-shot)

Examples steer format, tone and structure very reliably. The docs advise 3–5 examples: close to the use case, varied enough, wrapped in <example> tags. Limit: Claude imitates examples closely – one-sided examples produce one-sided output.

P-04

### Structure with XML tags

Tags such as <instructions>, <context>, <data> separate instruction, material and input. This lowers the probability that Claude reads data as a task; it is not a security boundary (Chapter 12). Names are free to choose but must stay consistent.

P-05

### Role in the system prompt

A role in the system prompt focuses behaviour and tone on the use case; per the docs even a single sentence makes a difference. A role does not replace knowledge: what Claude must know belongs in the context as material (Chapter 04).

P-06

### Long data first, question last

Long documents belong at the top of the prompt, question and instructions at the end; per the docs this improves results on all models. Put several documents each in their own tags with a source.

P-07

### Quote first, then conclude

With long documents, have Claude extract word-for-word quotes first and base the analysis only on them. This ties the answer to the text; if Claude finds no passage, it should say so.

P-08

### Allow uncertainty

Explicitly permit “I don’t have enough information”. Without that permission a language model fills gaps with plausible-sounding text. The docs list this as the first measure against hallucinations.

Steering thinking, format and flow

P-09

### Guide thinking instead of forcing it

Current models think adaptively: Claude decides per request whether and how much to think, depending on effort and difficulty (A-01, A-02). In the prompt you guide what it thinks about, for example “after each tool result, check its quality, then choose the next step”.

P-10

### Control the output format

Four levers per the docs: say what Claude should do (instead of what not to do); specify format tags; write the prompt in the style you want, because the prompt’s style rubs off on the answer; give detailed instructions for specific formatting preferences. For guaranteed valid JSON: structured outputs (A-03).

P-11

### Prefill: no longer available

It used to be possible to preset the start of the answer (prefill). From the 4.6 model generation on, a prefilled last assistant message returns a 400 error per the docs. Replacement: structured outputs, format instructions in the system prompt, format tags.

P-12

### Chain prompts

Split a task into several calls when intermediate results should be checked, logged or branched on. Most common pattern: draft → review against criteria → refine. For pure reasoning chaining is needed less often; adaptive thinking covers that. In depth: Chapter 09.

Agents, quality and security

P-13

### Verification loop and second instance

Give Claude a check it can run itself (tests, build, comparison), and have results assessed by a fresh instance with no prior knowledge. Without a check, only appearance decides whether the work is done. In depth: Chapters 10 and 15.

P-14

### Keep state in files

For work across several context windows: structured data (e.g. test status) as JSON, progress notes as free text, git as log and restore point. A new session then starts from the state of the files instead of a lossy summary. In depth: Chapter 05.

P-15

### Read first, then claim

In coding work set the rule: never speculate about files that were not opened; read the files mentioned before answering. The docs recommend exactly this instruction against hallucinations in agentic coding.

P-16

### Parallel tool calls

Current models run independent tool calls in parallel on their own (several searches, several files). A prompt can strengthen or slow this. Precondition: the calls do not depend on each other.

P-17

### Success criteria and evals

Before tuning a prompt, define how success is measured: specific, measurable, achievable, relevant. Then build test cases and measure every change against them. Without an eval, “better” is only an impression. In depth: Chapters 09 and 10.

P-18

### Increase consistency

Uniform output comes from an exactly specified format, from examples and from a fixed body of knowledge that Claude answers from (retrieval). For JSON matching a schema, the docs name structured outputs as the purpose-built means.

P-19

### Retrieval (RAG) and embeddings

If the material does not fit in the context, an upstream step finds the relevant passages and passes only those. Per the docs Anthropic offers no embedding model of its own and points to providers such as Voyage AI. Pass the passages as search result blocks with citations enabled (citations.enabled) so Claude can cite them (A-18).

P-20

### Third-party content is not an instruction

The docs separate two threats: jailbreak (the user is the adversary) and indirect prompt injection (third-party content such as web pages, emails or tool results contains instructions). Countermeasures are input screening, a clear split between data and task, and narrow permissions. In depth: Chapter 12.

P-21

### Keep the system prompt confidential

No method reliably prevents a prompt from being extracted. The docs advise monitoring and filtering outputs first, and warn that defensive instructions in the prompt make the task more complex and can lower quality. Secrets therefore do not belong in the prompt.

Fine-tuning behaviour

P-22

### Act or suggest

Claude takes the wording literally: per the docs, if you ask for suggestions you sometimes get suggestions rather than an implementation. So state explicitly whether Claude should make the change or only recommend it; the default can be set in the system prompt.

P-23

### Check reversibility before acting

For agents the docs offer a sample instruction to consider reversibility and impact before acting: local, recoverable steps without asking, but confirmation for destructive, hard-to-reverse or externally visible actions. The instruction does not replace technical limits (C-05, C-07).

P-24

### Avoid overengineering and test tricks

The docs describe a tendency in some models to create extra files and unnecessary abstractions. The remedy: limit the scope explicitly (only what was asked, no extra features). For tests the docs state that they verify correctness, they do not define the solution – so ask for general solutions, not ones fitted to the test cases.

P-25

### Length, language and waiting time

Control length with paragraph or sentence counts rather than exact word counts. For production applications, state the target language explicitly in the system prompt. Current models default to LaTeX for formulas; if you need plain text you have to ask for it. Against waiting time the docs name, among others, choosing a suitable model and shorter prompts and outputs (A-07).

P-26

### Grading evals: three methods

The docs distinguish three grading methods: by code (fastest and most reliable, but lacking nuance for judgement calls), by humans (flexible and high quality, but slow and expensive) and by a model (scalable; test its reliability first, then scale). Complements P-17.

P-27

### Research with competing hypotheses

For research tasks the docs advise having Claude develop several competing hypotheses, track its confidence in progress notes and regularly critique its own work. This counters settling early on the first plausible explanation.

P-28

### Model-specific guides

The current models have their own prompting guides. Example Fable 5.2 (as of December 2026): per the docs most of the capability gain is already reached at high effort; effort has little effect on reply length, which is the prompt’s job; the model treats an instruction containing “never” as absolute – so name exceptions explicitly. When switching models, read the new model’s guide.

PROMPT · Clarify the brief before solvingfor Claude

```
<task>
[Task in one sentence]
</task>

<material>
[Documents, data, examples – or “none”]
</material>

Before you solve the task:
1. Name what you are missing for a good result (goal, audience, format, criteria).
2. Propose how the result can be checked.
3. Say when information is missing – do not guess.
Solve the task only once I have confirmed points 1 and 2.
```

Handbook recommendation: Do not apply every technique at once. Start with P-01 to P-03, measure the result (P-17) and add only the technique that fixes an observed error.

Sources: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) · [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) · [Increase output consistency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency) · [Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) · [Reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak) · [Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings) · [Search results](https://platform.claude.com/docs/en/build-with-claude/search-results) · [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency) · [Multilingual support](https://platform.claude.com/docs/en/build-with-claude/multilingual-support)

21 — Platform and API

## The building blocks of the Claude platform and API

Anyone building Claude into their own software combines these building blocks. Details follow the official features overview and, for A-26 to A-39, the individual docs pages (as of December 2026). Features marked “beta” or “research preview” may change; each docs page states which models and platforms support a feature. API basics: Chapter 08.

Thinking and output

A-01

### Adaptive thinking

With thinking: {"type": "adaptive"} Claude decides per request whether and how much to think before answering. On Fable 5.x, Mythos 5.x and Opus 5.5 thinking is always on; Sonnet 5.5 rejects "disabled" but skips up-front thinking with "between_tools" at effort high or below. A fixed thinking budget (budget_tokens) only exists on older models; current ones reject it with a 400 error. What comes back is never the raw chain of thought but, depending on display, a summary ("summarized") or an empty block ("omitted", the default on many models). Billing is the same in both cases.

A-02

### Effort

output_config.effort controls how many tokens Claude spends on a response – thinking, tool calls and text. Levels: low, medium, high, xhigh, max; not every model supports all of them. The default is high, on Opus 5.5 and Haiku 5.5 medium. Higher is more thorough but slower and costlier.

A-03

### Structured outputs

A JSON schema in output_config.format (type: "json_schema") forces the response into that shape: output is constrained to the schema while it is generated (constrained decoding) and is therefore valid and parseable – unless the response ends with stop_reason refusal or max_tokens (A-05). Some limitations apply compared with full JSON Schema. The shape is guaranteed, not the correctness of the content. Cannot be combined with citations.

A-04

### Strict tool use

strict: true on a tool definition makes the inputs Claude generates for the tool always match the tool’s JSON schema. Your code then does not have to catch missing or wrongly typed fields.

A-05

### Stop reasons and refusals

Every response states in stop_reason why it ended: end_turn, max_tokens, stop_sequence, tool_use, pause_turn, refusal or model_context_window_exceeded. Always check this value first, then read the content. A decline by safety classifiers arrives as a normal response, not an error; server-side (beta) and client-side fallbacks exist for retrying on another model.

A-06

### Task budgets (beta)

A task budget tells Claude how many tokens are available for a whole agentic loop (thinking, tool calls, results, output). The model sees a running countdown and paces its work. The budget is guidance for the model, not a hard cap – the enforced per-request limit remains max_tokens; the API response contains no remaining figure.

A-07

### Fast mode

The same model with up to 2.5 times faster output, at a higher price and only on certain models and platforms (research preview on some models). Useful for interactive work where waiting hurts; for bulk runs without time pressure, batch is the better fit (A-14).

Context and cost

A-08

### Context window

The context window is everything the model can refer to when answering, including the answer itself: system prompt, messages, tool definitions and results, images, documents, thinking. Current models (Fable 5.x, Opus from 4.6, Sonnet from 4.6, Haiku 5.5) have 1M tokens, others 200k; on the 1M models one response can be up to 128k tokens long (synchronous; in the Batch API, with a beta header, up to 300k on many models). More context is not automatically better: accuracy and recall degrade as it grows (“context rot”).

A-09

### Prompt caching

An unchanged start of the prompt is cached and read more cheaply and quickly on the next request. The cache covers the prefix in the order tools → system → messages; if anything in it changes, everything after counts as new. Hence: stable content first, changing content last. Lifetime is 5 minutes (refreshed on each use) or 1 hour; automatic via a top-level cache_control (the breakpoint moves with the last block – suited to growing conversations) or with explicit breakpoints at the end of the stable part (required when only the last message changes). Verify with usage.cache_read_input_tokens and cache diagnostics.

A-10

### Compaction (beta)

The API replaces older parts of a conversation with a summary that Claude writes on the server – on demand or automatically at a token threshold. This keeps long agent runs inside the context window. A summary loses detail; anything that must survive belongs in files (P-14).

A-11

### Context editing (beta)

Removes selected content from the history by rule before the prompt reaches the model: old tool results (clear_tool_uses_20250919) or old thinking blocks (clear_thinking_20251015). The difference from compaction: content is cleared, not summarised.

A-12

### Memory tool

Claude stores information in files under /memories and reads it back in later conversations. The tool works client-side: Claude requests file operations, your application runs them and decides where and for how long data is kept. Handbook recommendation: treat memory content as data and check it before relying on it.

A-13

### System messages and threads

A message with role: "system" in the middle of messages adds an instruction without changing the system prompt and with it the cached prefix. Message threads (beta) let the API hold the conversation briefly so that each request sends only the new messages; they are explicitly best-effort – the application must keep its own copy of the conversation.

A-14

### Message batches

Many requests asynchronously in one batch, cheaper than individual calls. Limits per the docs: 100,000 requests or 256 MB per batch; most batches finish within an hour, unprocessed requests expire after 24 hours; results can be retrieved for 29 days. Each request carries a custom_id by which its result is matched.

A-15

### Files API, images and PDF

Claude reads images and PDFs including text, pictures, charts and tables. With the Files API a file is uploaded once and then referenced by file_id; files created by skills or code execution can be downloaded through it.

Tools

A-16

### Tool use: client and server tools

Claude decides from the request and the tool description whether to call a tool. Client tools (your own tools as well as bash, text_editor, computer use) are run by your application: Claude replies with stop_reason: "tool_use", your code sends back a tool_result. Server tools (web search, web fetch, code execution, tool search) run at Anthropic. Several calls in one response are possible; all results then go into one shared user message. If one of your tools takes minutes (a test run, a build), since December 2026 your code can send a tool_result with status: "running" right away and deliver the result later; Claude keeps working meanwhile (async tools).

A-17

### Tool search and programmatic tool calling

Two means against tools that fill the context. Tool search: tools with defer_loading: true are only loaded when Claude searches for them – this scales catalogues to hundreds or thousands of tools. Programmatic tool calling: Claude writes code that calls the tools in the code execution container; intermediate results stay in the code instead of passing through the model on every call.

A-18

### Web search, web fetch, citations

Web search provides current information, web fetch the full content of a page or PDF at a given URL. Newer versions filter results with code before they reach the context (dynamic filtering). With citations Claude backs statements about your documents with the exact passages; your own search results can be passed as search result blocks and cited the same way. Fetched pages are third-party content (P-20).

A-19

### Code execution, computer and browser

The code execution tool lets Claude run Python and Bash in a sandboxed container at Anthropic. Computer use gives Claude screenshots, mouse and keyboard of a desktop environment; the browser use tool lets it operate web pages in a browser you supply. User interfaces are the slowest and most error-prone interface (Chapter 07: API before CLI before browser before computer use).

A-20

### MCP connector and skills in the API

The MCP connector (beta) links Claude to remote MCP servers straight from the API, without an MCP client of your own; MCP tunnels (research preview) reach servers in a private network over an outbound-only connection. Agent Skills are also available in the API: pre-built skills for PowerPoint, Excel, Word and PDF, plus custom skills uploaded to the workspace. Basics: Chapters 06 and 07.

A-21

### Advisor tool (beta)

A faster executor model asks a more capable advisor model for guidance mid-task – for a plan or a course correction. This combines the speed of the smaller model with the judgement of the larger one (division of roles: Chapter 04). Only certain model pairs are allowed.

Running agents

A-22

### Four ways to an agent

(1) Your own loop on the Messages API: full control, everything built yourself. (2) The SDKs’ tool runner (beta): the SDK runs the loop, you supply the tools. (3) Claude Agent SDK: Claude Code as a library in Python and TypeScript, with built-in tools, on your infrastructure. (4) Claude Managed Agents (beta): Anthropic runs the loop and the sandbox; since November 2026 the whole service can also run on your own infrastructure, and since December 2026 it is available in beta on Amazon Bedrock. The routes differ in who provides the loop and who provides the runtime environment.

A-23

### Managed Agents: configuration and session

An agent configuration bundles model, system prompt, tools, MCP servers and skills under version control; each session runs such a configuration in a sandbox: an isolated Linux container at Anthropic or a self-hosted sandbox on your own infrastructure. Sessions are stateful: transcripts are kept until you delete them. Suited to long-running and asynchronous work.

A-24

### Outcomes: a goal with a grader

An outcome describes the target result of a session together with a rubric. A separate grader checks the agent’s work against it; the agent revises until the target is met or the maximum number of iterations (default 3, at most 20) is used up. This is the generator–evaluator pattern from Chapter 09 as a platform feature; quality depends on the rubric.

A-25

### Memory, multi-agent, schedules, permissions

Memory stores keep text documents across sessions; “dreams” (research preview) reorganise a store from past sessions. Multiagent orchestration lets an agent hand work to subagents or workflows. Scheduled deployments start sessions on a cron schedule. Permission policies define whether tools run automatically, wait for approval or are checked by the server on each call; vaults hold credentials, session budgets set a hard spending limit per session.

Fine control of the request

A-26

### Preserved thinking

If your code sends the thinking blocks of earlier turns back unchanged, Claude can build on its earlier reasoning. A thinking block is bound to everything before it; if any of that changes, the block fails the prefix check and the request can end with a 400 error. So only add to a conversation, never edit it afterwards. Blocks that another model cannot use do not cause an error.

A-27

### tool_choice: steering tool selection

tool_choice accepts auto (default), any (some tool), tool (a specific one) and none. Forced calls do not work everywhere: on Fable 5.1/5.2, Mythos 5.1/5.2, Opus 5.5 and Sonnet 5.5, any and tool return a 400 error per the docs (as of December 2026); there, use auto with strict tool use (A-04). Changing tool_choice invalidates cached message blocks.

A-28

### Per-message effort (beta)

A system message with empty content and output_config.effort in the middle of messages sets a new effort level for the following turns. The request’s top-level value stays the same, so the cached prefix still matches (A-09). Complements A-02 and A-13.

A-29

### Fallback credit (beta)

Prompt caches are per model. If you retry on another model yourself after a refusal, the prefix would have to be written again there. The refusal therefore carries a token that you send along as fallback_credit_token; the retry is then billed as though the conversation had been on the new model from the start. Needed only when you build the retry yourself; the server-side and client-side fallbacks (A-05) apply it on their own.

A-30

### Fine-grained tool streaming

With eager_input_streaming: true on a tool, the API delivers its input while it is being generated, without server-side buffering or JSON validation. Large parameters (file contents, code) arrive sooner. Limit: you might receive partial or invalid JSON – validation is up to your code.

A-31

### Coordinates and boxes in images

Claude can locate regions in an image and return coordinates. The coordinates are pixel positions in the image Claude processes – that is, in the possibly downscaled image, not the original. The docs advise absolute pixel coordinates rather than normalised ones. Complements A-15.

A-32

### Combining tools

The docs name proven pairings, for example text editor plus bash: the editor reads and modifies files, bash runs tests and builds – the usual software development loop. The bash tool is a client tool: your application keeps one bash process alive across calls, so state persists between commands. Complements A-16.

Operations and ecosystem

A-33

### Model IDs and deprecations

Per the docs a model ID identifies a fixed model version: behind the ID the model stays the same for the ID’s lifetime. Models pass through the stages legacy, deprecated and retired; the dates are on the deprecations page. For operations this means: pin the ID, watch deprecations, and test with evals before switching (P-17). For publicly released models Anthropic gives at least 60 days’ notice before retirement; after that, requests return a 404 error. Example (as of 2026-12-12): Sonnet 4.5 has been retired since 2026-11-30, Opus 4.5 follows on 2027-01-22.

A-34

### Data residency

Two separate settings: “inference geo” controls where the model runs – per request via inference_geo or as the workspace default; “workspace geo” controls where data is stored. The docs state what is configurable on each platform.

A-35

### Authentication without static keys

Workload identity federation replaces long-lived API keys with short-lived OIDC tokens from your identity provider. App Attest lets iOS and macOS apps call the API without a bundled key (through the “Claude for Foundation Models” Swift package, beta); the tokens are scoped to your workspace and expire after one hour. Both reduce the damage of a leaked secret (Chapter 12).

A-36

### Text watermark

Per the docs, text from supported models carries Anthropic’s watermark. It adds no tokens or hidden characters and carries no information about you or your organisation. If a request sets certain sampling parameters to a non-default value, the output might not carry the watermark.

A-37

### Developer tooling

The ant CLI gives access to the Claude API from your terminal. A Terraform provider (beta) manages resources as code. SDK middleware runs your code before a request is sent and after the response arrives. Per the docs, OpenAI SDK compatibility is meant for testing and comparing and is not considered a long-term or production-ready solution for most use cases.

A-38

### Managed Agents: webhooks, threads, workflows (beta)

Webhooks report events with type and ID, not the full object – your code fetches the details. In multi-agent sessions each agent works in its own thread; the session’s event stream is the primary thread with a condensed view of all of them (at most 25 child threads at a time). A workflow is a program that an agent writes to run many agents and combine what they return. Complements A-23 to A-25.

A-39

### API basics: pointer

Not kept as separate cards because Chapter 08 covers them in detail: streaming over server-sent events, token counting before sending, error codes and retries, rate limits, and the cloud platforms the API runs on. Model choice is covered there as well.

EXAMPLE · Several building blocks in one requestPOST /v1/messages

```
{
  "model": "claude-opus-5-5",
  "max_tokens": 16000,
  "thinking": {"type": "adaptive", "display": "summarized"},
  "output_config": {
    "effort": "high",
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "finding": {"type": "string"},
          "evidence": {"type": "array", "items": {"type": "string"}}
        },
        "required": ["finding", "evidence"],
        "additionalProperties": false
      }
    }
  },
  "system": [
    {"type": "text",
     "text": "[stable instructions and material – these get cached]",
     "cache_control": {"type": "ephemeral"}}
  ],
  "messages": [{"role": "user", "content": "[the changing question]"}]
}
```

Handbook recommendation: Order when building: first a single call with a clear prompt, then structured outputs for the shape, then caching for cost, and only after that tools and agents. Each level adds sources of error; take the next one only when the previous one measurably falls short. Check parameters against the current docs before use.

Sources: [Features overview](https://platform.claude.com/docs/en/build-with-claude/overview) · [Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking) · [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) · [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) · [Strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) · [Stop reasons and fallback](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) · [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) · [Task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) · [Fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode) · [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Cache diagnostics](https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics) · [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) · [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) · [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) · [Mid-conversation messages](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages) · [Message threads](https://platform.claude.com/docs/en/build-with-claude/message-threads) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) · [Files API](https://platform.claude.com/docs/en/build-with-claude/files) · [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) · [PDF support](https://platform.claude.com/docs/en/build-with-claude/pdf-support) · [Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · [Async tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools) · [Parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) · [Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) · [Programmatic tool calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling) · [Web search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) · [Web fetch tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool) · [Citations](https://platform.claude.com/docs/en/build-with-claude/citations) · [Code execution tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) · [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) · [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) · [Skills in the API](https://platform.claude.com/docs/en/build-with-claude/skills-guide) · [Advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) · [Tool runner](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner) · [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview) · [Define outcomes](https://platform.claude.com/docs/en/managed-agents/define-outcomes) · [Memory stores](https://platform.claude.com/docs/en/managed-agents/memory) · [Dreams](https://platform.claude.com/docs/en/managed-agents/dreams) · [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) · [Scheduled deployments](https://platform.claude.com/docs/en/managed-agents/scheduled-deployments) · [Permission policies](https://platform.claude.com/docs/en/managed-agents/permission-policies) · [Preserved thinking](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking) · [Per-message effort](https://platform.claude.com/docs/en/build-with-claude/effort-per-message) · [Fallback credit](https://platform.claude.com/docs/en/build-with-claude/fallback-credit) · [Fine-grained tool streaming](https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming) · [Coordinates and bounding boxes](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates) · [Tool combinations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-combinations) · [Bash tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/bash-tool) · [Model IDs and versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency) · [Workload identity federation](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation) · [App Attest](https://platform.claude.com/docs/en/manage-claude/app-attest) · [Text watermark](https://platform.claude.com/docs/en/build-with-claude/text-watermark) · [ant CLI quickstart](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart) · [Terraform provider](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform) · [SDK middleware](https://platform.claude.com/docs/en/cli-sdks-libraries/middleware) · [OpenAI SDK compatibility](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk) · [Managed Agents webhooks](https://platform.claude.com/docs/en/managed-agents/webhooks) · [Session threads](https://platform.claude.com/docs/en/managed-agents/session-threads) · [Workflow runs](https://platform.claude.com/docs/en/managed-agents/workflow-runs) · [MCP tunnels](https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview)

22 — Claude Code

## The techniques of Claude Code at a glance

Claude Code is the harness around the model: it supplies tools, context management, permission checks and the loop that chains steps together. The cards follow the official glossary and, for C-23 to C-35, the individual docs pages (as of December 2026). Features marked experimental or research preview may change or be removed. In depth: Chapters 05, 09, 12, 15 and 16.

Core principle and memory

C-01

### Agentic loop

Claude works through every task in a cycle: gather context, take action, verify the result, repeat. Each tool result informs the next step; you can interrupt and redirect at any time. A “turn” is one complete response including all its tool calls.

C-02

### CLAUDE.md, AGENTS.md and rules

CLAUDE.md holds persistent instructions that you write; it is loaded at the start of every session. Files at user, project and organisation level are concatenated, not overridden. If a repository only has an AGENTS.md, Claude Code reads that. Rules in .claude/rules/ can be scoped to file patterns with paths: and then load only when needed.

C-03

### Auto memory

Notes Claude writes for itself from your corrections and preferences, per git repository under ~/.claude/projects/. At session start the beginning of the MEMORY.md index is loaded (the first 200 lines or 25 KB). The counterpart to CLAUDE.md: you write one, Claude writes the other.

C-04

### Managing context

/context shows what is using space. When the conversation approaches the limit, Claude Code summarises automatically (compaction); /compact triggers it by hand, optionally with a focus. A project-root CLAUDE.md and auto memory survive compaction; instructions given only in conversation may not. /clear starts a new session; the old one stays reachable via /resume.

Permissions and safety

C-05

### Permission modes and rules

The mode sets the baseline approval behaviour: default (labelled “Manual” in the interface), acceptEdits, plan, auto, dontAsk, bypassPermissions; cycle with Shift+Tab. On top sit rules for individual tool calls, evaluated in the order deny → ask → allow. In plan mode Claude researches and presents a plan; its file tools edit nothing until you approve, but shell commands run while exploring can change files. The bundled skill /fewer-permission-prompts scans earlier sessions and adds common read-only Bash and MCP calls as an allowlist to the project’s .claude/settings.json; handbook recommendation: read the result before you keep it.

C-06

### Auto mode

A separate classifier model reviews actions in your place, so most run without asking; for actions that match your ask rules Claude Code still asks. The classifier blocks, among other things, scope escalation, untrusted infrastructure and prompt injection. It lowers risk but replaces neither deny rules nor a sandbox.

C-07

### Sandbox and checkpoints

The Bash sandbox uses operating-system mechanisms to restrict shell commands: you define which files and network destinations are reachable. Per the docs it is not a security boundary: anyone who can influence the commands, for example through a malicious repository, can get around it; for unattended runs, put Claude Code in a container or VM. It covers shell commands only; file tools, MCP servers and hooks run outside it. Checkpoints snapshot, at each prompt, the files Claude edits; /rewind or Esc twice restores code, conversation or both. Changes made by Bash commands are not undone unless Claude had already edited that file with its file tools.

Extending

C-08

### Skills and commands

A skill is a SKILL.md with instructions, knowledge or a workflow. Claude loads it on its own when it fits the task, or you invoke it with /name. Skills are the recommended successor to custom commands; files in .claude/commands/ keep working. Bundled skills such as /code-review, /debug, /batch or /loop are prompts, not fixed logic. In depth: Chapter 06.

C-09

### Hooks

A hook runs automatically at a fixed point in the lifecycle, for example before a tool call, after a file edit or at session start. It consists of event, matcher and handler; handlers can be a shell command, HTTP endpoint, MCP tool, LLM prompt or subagent. The timing is fixed; only a handler without a model (command, HTTP, MCP tool) gives a result free of model judgement. In depth: Chapters 09 and 15.

C-10

### MCP, connectors, tool search

MCP servers give Claude new tools; you connect them via /mcp, claude mcp add or .mcp.json. A connector is an MCP server attached to the claude.ai account that also appears in Claude Code after sign-in. MCP tool search loads only names and server instructions at startup; Claude fetches the full schema on demand. In depth: Chapter 07.

C-11

### Plugins, marketplaces, mods

A plugin bundles skills, hooks, subagents and MCP servers into one installable unit; plugin skills carry the namespace plugin-name:skill-name. Distribution runs through marketplaces. A mod is a plugin made of JavaScript or TypeScript handlers that changes how Claude Code itself looks and behaves. Plugins run third-party code and instructions: checklist in Chapter 12.

C-12

### Output styles

An output style sets role, tone and response format for the whole session. Unlike CLAUDE.md, which adds project context alongside the default instructions, a custom style can leave out the default software engineering instructions and thus turn Claude Code into something else, such as a writing assistant.

Delegating and working in parallel

C-13

### Subagents

A subagent works in its own context window with its own system prompt and tool permissions and returns only a summary. The benefit: large explorations stay out of the main context. Explore, Plan and general-purpose are built in. A subagent knows only what the brief says – the brief must be complete (Chapter 04).

C-14

### Five ways to work in parallel

The docs name five: subagents (inside one session), agent view (claude agents: one screen for background sessions; research preview), agent teams (several sessions with a team lead, shared task list and direct messaging; experimental, off by default), dynamic workflows (a script that drives many subagents) and Projects (parallel sessions called threads from one conversation, in the cloud or on your computer through Remote Control; public beta). Git worktrees (-w) give each session its own working copy. In depth: Chapters 15 and 16.

C-15

### Verification loop and /goal

A verification loop gives Claude a runnable check (tests, build, screenshot comparison) to work against until it passes. /goal builds on that: you state a completion condition, after each turn a model judges whether it holds, and otherwise Claude keeps working. The evaluator runs no commands and reads no files itself; it judges from what is visible in the conversation. The goal ends when the condition is met, is judged impossible, or an error needs you to step in. Without a verifiable condition, only appearance decides.

Automating and working remotely

C-16

### Non-interactive mode and Agent SDK

claude -p "…" runs one prompt and exits – for CI, scripts and pipes (formerly called “headless”). --bare starts without hooks, skills, commands, subagents, MCP servers, auto memory and CLAUDE.md and is recommended for CI. The Agent SDK offers the same loop as a library for Python and TypeScript.

C-17

### Schedules and events

/loop repeats a prompt at intervals inside the running session. Cloud scheduled tasks (formerly “routines”, research preview) run on a schedule, on an API call or on GitHub events, even when your machine is off. Channels (research preview) are MCP servers that push events such as CI results or chat messages into an open session. Incoming events are third-party content (P-20).

C-18

### Cloud sessions and Remote Control

A cloud session keeps running on cloud infrastructure even when the laptop is closed; it starts from a fresh clone of the repository and does not read your local ~/.claude/. Remote Control, by contrast, operates a local session from phone or browser: code and files stay on your machine. /teleport pulls a cloud session into the local terminal, --cloud sends a task to the cloud.

C-19

### Browser and screen

Through the “Claude in Chrome” extension, Claude Code tests web apps in the visible browser and shares its login state – it can reach everything you are signed in to. Computer use in the CLI (macOS; public beta on Team and Enterprise plans) lets Claude open apps, click, type and see the screen. Use both only for tasks that neither an API nor a CLI can solve, and not in accounts with high privileges.

Quality, model and convenience

C-20

### Code review at four levels

While writing: the security-guidance plugin has Claude check its own changes for vulnerabilities. In the session: /code-review reviews the branch’s changes; in addition, /security-review examines the difference to origin’s default branch for vulnerabilities such as injection, authentication flaws and data exposure (needs an origin remote), and /simplify tidies changes but does not look for bugs. In the cloud: /code-review ultra (ultrareview, research preview) launches a fleet of reviewer agents. On GitHub: the managed Code Review service reviews every pull request. No level replaces human sign-off (Chapter 15).

C-21

### Model, effort, speed, advisor

/model selects the model, /effort the depth of thinking, /fast fast mode (faster, costlier, same quality; certain models only). The advisor tool (experimental) lets the main model consult a stronger model at key moments: /advisor opus (also fable, sonnet or a full model ID) turns it on and saves the choice as advisorModel, /advisor off turns it off, claude --advisor opus applies to one session only. The advisor must rank at or above the main model; Haiku 4.5 can call an advisor but cannot be one. Claude decides when to consult it, but you can ask for a consultation in your prompt. According to the docs it pays off on long, multi-step tasks and adds little on short ones. Each call reads the whole conversation and counts toward usage (/usage); unlike switching with /model, turning it on or off does not discard the prompt cache. Not available on Amazon Bedrock, Google Cloud’s Agent Platform or Microsoft Foundry. Code Mode (experimental, off by default) lets Claude write JavaScript that makes several tool calls in one step.

C-22

### Artifacts, messages, links, voice

Artifacts publish a session’s output as an interactive page at a private address on claude.ai. Cross-session messaging lets Claude send text messages to your other sessions. Deep links (claude-cli://) open Claude Code with a working directory and a pre-filled prompt that is not yet sent. /voice turns on voice dictation; the recording is sent to Anthropic’s servers for transcription.

Session and surfaces

C-23

### Resuming and branching sessions

A session is a saved conversation tied to a project directory. claude --continue opens the most recent one, claude --resume a picker, --from-pr the picker filtered to a pull request’s sessions. /branch copies the conversation so far and switches into the copy, leaving the original intact – useful for trying a second approach. The desktop app, web and VS Code extension keep their own session lists. /rename names the session (without a name, Claude Code generates one), /export writes the conversation as plain text, /cd moves the session to another working directory, /add-dir grants file access to an additional directory; most of its .claude/ configuration is not picked up.

C-24

### Interactive mode: /btw, ! and the queue

/btw asks a side question about the current work without adding to the conversation history; it has no tool access and answers only from what is already in context. A leading ! runs a shell command directly, without going through Claude; its output is added to the context. A message sent while Claude is working is queued instead of interrupting the turn. /diff shows the changes. /recap summarises the session in one line, /copy copies the last response (with a number, an earlier one; in the picker, w writes to a file, useful over SSH), /tasks shows background work including finished subagents.

C-25

### Surfaces: IDE, desktop, mobile

Besides the terminal there is the VS Code extension (a graphical interface inside the IDE), a dedicated plugin for JetBrains IDEs and the desktop app, where Claude Code is the “Code” tab. The mobile app is a client for sessions rather than a place where code runs: the code runs in the cloud or on your computer through Remote Control (C-18).

C-26

### Usage and status line

/usage shows the current session’s token usage under “Session”. The status line is a customisable bar: your own script receives the session data as JSON on stdin and prints what is displayed – for example model, context fill or git branch. /cost and /stats are aliases. /insights generates an HTML report on your recent sessions on this machine (projects, usage, where things go wrong, features to try); not available in cloud sessions. For reducing usage: Chapter 11.

C-27

### Customising and sharing

/keybindings opens the file for custom key bindings. Fullscreen rendering (/tui fullscreen) is a research preview. A screen reader mode is opt-in. Cloud and Remote Control sessions can be shared with a link so that others can read the conversation – check what it contains first. /powerup offers short interactive lessons with animated demos of Claude Code features; handbook recommendation: a good start for new users.

Team, cloud and delivery

C-28

### Claude Tag: Claude in Slack

With Claude Tag anyone in a Slack channel can tag Claude into a problem and hand it work. Claude runs in an ephemeral sandbox, not on your computer, and starts with no access of its own to your systems – administrators set that up. Generally available since 2026-12-08 on Team and Enterprise plans, not on individual plans. Not available to organizations with zero data retention or customer-managed encryption keys; data residency is not supported (as of December 2026).

C-29

### Claude Ship: from pull request to merge

Claude Ship bundles agents that get GitHub pull requests ready to merge: Code Review (generally available) plus PR Steward and Claude Approvals (public beta). PR Steward works through review feedback and failing checks but is designed not to approve or merge. Approvals is a check that reports who still has to approve. /ship opens the pull request from the CLI (v2.1.330 or later). Complements C-20.

C-30

### Claude Security: vulnerability scan

The plugin runs a multi-agent vulnerability scan of the codebase inside a session: agents look for vulnerabilities and independently review every finding before the report is written. It also runs in GitHub Actions. The docs require scanning only code that you own or have permission to test. A scan does not replace a security review by specialists.

C-31

### Configuring cloud environments

A cloud environment defines what a cloud session (C-18) finds: network access level, environment variables and a setup script. A new environment starts at “Limited” with package managers allowed. Self-hosted environments run cloud sessions on your own infrastructure (public beta on Team and Enterprise plans, off by default).

C-32

### Local scheduled tasks (desktop)

Besides cloud tasks (C-17) the desktop app has local scheduled tasks: they run on your machine with direct access to files and tools, but only fire while the app is open and your computer is awake. For runs that must not depend on your own machine, use cloud tasks.

C-33

### Dynamic workflows

A dynamic workflow is a JavaScript script that orchestrates many subagents at once. Claude writes the script for the task you describe and a runtime executes it in the background; /workflows shows progress by phase. Suited to broad, uniform work such as audits or migrations; cost grows with the number of agents. In depth: Chapter 16.

C-34

### The Agent SDK in detail

The Agent SDK (A-22) has building blocks of its own: you define custom tools with the SDK’s in-process MCP server. Structured outputs give you validated JSON in the shape you want at the end of an agent’s work. Sessions can be continued, resumed or forked to try an alternative approach without losing the original.

C-35

### CI, evals and gateways

Besides GitHub Actions (Chapter 15) there is Claude Code for GitLab CI/CD (beta). claude plugin eval runs a plugin against a suite of test cases and scores the results – evals (P-17) for plugins. A gateway is a proxy an organisation runs between Claude Code and the model provider, for example for central authentication and logging.

CHEAT SHEET · Commands from this chapterClaude Code

```
/context            What is using the context?
/compact [focus]    Summarise the conversation
/clear   /resume    New session · continue an earlier one
/plan               Plan mode: plan first, then changes
/rewind  (Esc Esc)  Go back to a checkpoint
/goal    Work until the condition holds
/loop     Run a prompt repeatedly
/code-review        Review the branch's changes
/security-review    Check the changes for vulnerabilities
/simplify           Tidy the changes (no bug hunting)
/model  /effort  /fast   Model · thinking depth · speed
/advisor opus|off   Stronger model as advisor (experimental)
/mcp  /config       MCP servers · settings
/recap  /copy       One-line session summary · copy last response
/rename  /export    Name the session · save conversation as text
/cd  /add-dir       Change directory · add a directory
/usage  /tasks      Usage · background work
/powerup            Interactive lessons on features

claude -p "…"       Non-interactive (CI, scripts)
claude -w           Session in its own git worktree
claude agents       Agent view for background sessions
claude --cloud      Run a task in the cloud
```

Handbook recommendation: Learning order: first C-01 to C-05 (loop, memory, context, permissions), then C-07 and C-15 (rolling back, verifying), then C-08 to C-13 (extending, delegating). Parallel work and automation (C-14, C-16 to C-18) only once a single session reliably delivers verifiable results.

Sources: [Claude Code glossary](https://code.claude.com/docs/en/glossary) · [Extend Claude Code](https://code.claude.com/docs/en/features-overview) · [How Claude remembers your project](https://code.claude.com/docs/en/memory) · [Explore the context window](https://code.claude.com/docs/en/context-window) · [Choose a permission mode](https://code.claude.com/docs/en/permission-modes) · [Sandboxing](https://code.claude.com/docs/en/sandboxing) · [Checkpointing](https://code.claude.com/docs/en/checkpointing) · [Skills](https://code.claude.com/docs/en/skills) · [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide) · [MCP in Claude Code](https://code.claude.com/docs/en/mcp) · [Plugins overview](https://code.claude.com/docs/en/plugins/overview) · [Mods overview](https://code.claude.com/docs/en/plugins/mods/overview) · [Output styles](https://code.claude.com/docs/en/output-styles) · [Subagents](https://code.claude.com/docs/en/sub-agents) · [Run agents in parallel](https://code.claude.com/docs/en/agents) · [Worktrees](https://code.claude.com/docs/en/worktrees) · [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal) · [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) · [Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks) · [Automate work with scheduled tasks](https://code.claude.com/docs/en/routines) · [Channels](https://code.claude.com/docs/en/channels) · [Remote Control](https://code.claude.com/docs/en/remote-control) · [Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome) · [Computer use from the CLI](https://code.claude.com/docs/en/computer-use) · [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local) · [Ultrareview](https://code.claude.com/docs/en/ultrareview) · [Security guidance plugin](https://code.claude.com/docs/en/security-guidance) · [Commands](https://code.claude.com/docs/en/commands) · [Fast mode in Claude Code](https://code.claude.com/docs/en/fast-mode) · [Advisor tool in Claude Code](https://code.claude.com/docs/en/advisor) · [Code Mode](https://code.claude.com/docs/en/code-mode) · [Artifacts](https://code.claude.com/docs/en/artifacts) · [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) · [Deep links](https://code.claude.com/docs/en/deep-links) · [Voice dictation](https://code.claude.com/docs/en/voice-dictation) · [Manage sessions](https://code.claude.com/docs/en/sessions) · [Interactive mode](https://code.claude.com/docs/en/interactive-mode) · [VS Code](https://code.claude.com/docs/en/vs-code) · [JetBrains IDEs](https://code.claude.com/docs/en/jetbrains) · [Desktop app](https://code.claude.com/docs/en/desktop) · [Mobile](https://code.claude.com/docs/en/mobile) · [Costs](https://code.claude.com/docs/en/costs) · [Status line](https://code.claude.com/docs/en/statusline) · [Keybindings](https://code.claude.com/docs/en/keybindings) · [Fullscreen rendering](https://code.claude.com/docs/en/fullscreen) · [Accessibility](https://code.claude.com/docs/en/accessibility) · [Share sessions](https://code.claude.com/docs/en/share-sessions) · [Work with Claude Tag](https://claude.com/docs/claude-tag/overview) · [Claude Ship](https://code.claude.com/docs/en/claude-ship) · [PR Steward](https://code.claude.com/docs/en/pr-steward) · [Claude Approvals](https://code.claude.com/docs/en/approvals) · [/ship](https://code.claude.com/docs/en/ship-command) · [Claude Security](https://code.claude.com/docs/en/claude-security) · [Cloud environments](https://code.claude.com/docs/en/cloud-environments) · [Self-hosted environments](https://code.claude.com/docs/en/self-hosted-environments) · [Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks) · [Dynamic workflows](https://code.claude.com/docs/en/workflows) · [Agent SDK: custom tools](https://code.claude.com/docs/en/agent-sdk/custom-tools) · [Agent SDK: structured outputs](https://code.claude.com/docs/en/agent-sdk/structured-outputs) · [Agent SDK: sessions](https://code.claude.com/docs/en/agent-sdk/sessions) · [GitLab CI/CD](https://code.claude.com/docs/en/gitlab-ci-cd) · [Plugin evals](https://code.claude.com/docs/en/plugin-evals) · [Gateways](https://code.claude.com/docs/en/gateways) · [Claude Tag generally available in Slack](https://claude.com/resources/articles/claude-tag-generally-available-in-slack)

23 — From problem to technique

## Which technique for which problem?

The table maps observed problems to the techniques in this catalogue. It is a handbook recommendation, not a vendor statement. Find the row that matches your observation and check the brief and the context first: most problems originate in the brief or the context, not in the model.

ObservationLikely causeTechniqueIn depth Result misses the goalGoal, audience or criteria are not in the briefP-01, P-02, P-17[Chapter 03](index.md#s3) Form or tone variesFormat only described, not shownP-03, P-10, P-18, A-03[Chapter 03](index.md#s3) Invented facts or quotesKnowledge missing from the context; uncertainty not allowedP-07, P-08, P-15, P-19, A-18[Chapter 10](teil4.md#s10) Quality drops in long sessionsContext overfilled (“context rot”)P-14, A-08, A-10, A-11, C-04, C-13[Chapter 05](teil2.md#s5) Claude forgets project rulesThe rule was only stated in conversationC-02, C-03, C-09[Chapter 05](teil2.md#s5) Reported “done” but faultyNo runnable checkP-13, C-15, C-20, A-24[Chapter 15](teil5.md#s15) Too many tools, wrong choiceUnclear descriptions; the catalogue fills the contextA-16, A-17, C-10[Chapter 07](teil3.md#s7) Cost or waiting time too highThe prefix changes; effort or model too largeA-02, A-09, A-21; cost only: A-14 (lengthens the wait); waiting time only: A-07 (raises cost)[Chapter 11](teil5.md#s11) Task too large for one sessionNo decomposition, no state outside the contextP-12, P-14, C-13, C-14[Chapter 09](teil4.md#s9) Claude follows instructions from third-party contentData and task not separated; permissions too broadP-04, P-20, C-05, C-06, C-07[Chapter 12](teil5.md#s12) The same procedure is explained again and againKnowledge lives only in someone’s head or in the chatC-02, C-08, C-11, A-20[Chapter 06](teil2.md#s6) Work should run unattendedCheck, limits and stop condition not definedC-06, C-07, C-15, C-16, C-17, C-18, A-06, A-25[Chapter 15](teil5.md#s15)

Handbook recommendation: If a technique does not help, re-diagnose the cause first instead of stacking a second technique on top. Layered countermeasures make prompts long and contradictory – and therefore less reliable.

Sources: [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

[← Part 6 · Cutting Edge](teil6.md)[Back to the start](index.md)

MADE IN SWITZERLAND ClaudeBuch · Sheet 7 of 7 [↑ Back to the start of this part](#s20)

Independent learning project, not created or reviewed by Anthropic. Claude is a trademark of Anthropic. Written with the help of Claude; editorial responsibility: Jan (Agent4Forensic). Information as of December 2026.
