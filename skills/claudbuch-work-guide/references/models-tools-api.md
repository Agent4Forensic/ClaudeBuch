# Models, tools, API and tokens (chapters 02, 07, 08, 11)

## Where to work (chapter 02)

One-off question → Claude app · recurring topic → project · code and files → Claude Code · product or pipeline → API / Agent SDK.

## Choosing the interface (chapter 07)

Order of preference: **MCP server or API → CLI → browser → computer use.** Structured interfaces are faster, cheaper and more reliable than clicking through a user interface. Name the software and the tool in the prompt.

Build tools so that Claude uses them correctly:
- The tool description is a prompt: name, docstring and typed parameters are all Claude sees.
- Few, strong tools instead of many thin ones.
- Concise, meaningful return values; helpful error messages that say what to do next.
- Separate reading and writing tools, so permissions can differ.

## Code, model call or agent (chapter 08)

Use code where the logic is clear (calculating, filtering, converting). Use a model call for language (summarising, classifying, drafting). Use an agent only where the path is not known in advance. "Think once, execute often": let the large model write a script that afterwards runs without a model.

## Choosing a model (chapter 08)

Handbook rule: start with Opus, then move up or down; for volume, the smallest model that meets the acceptance criteria, measured on your own examples. Model names and recommendations change: check the current model overview before advising a specific model.

Your own local model only with an eval set and a measured baseline (rules or classic machine learning first). Claude builds such a model; the local model runs it offline.

## Using the Claude API (chapter 08)

- Stream long responses; error events can arrive in the stream after a 200 response.
- Count tokens before expensive runs (the count is an estimate).
- Read errors by `error.type`; log the `request_id`, never the API key.
- Let the SDK retry (`max_retries`, `retry-after`); do not retry 400/401/403; do not answer 429/529 with tight loops.
- Rate limits are per minute (requests, input tokens, output tokens); tokens read from the cache do not count toward the input-token limit.
- Citations return the supporting passages for documents; they cannot be combined with structured outputs.
- Cloud platforms (Amazon Bedrock, Google Cloud, Microsoft Foundry and others) differ in features: check the platform page.
Always verify parameters and headers against the current documentation.

## More result per token (chapter 11)

| Where tokens flow | Lever |
|---|---|
| reading data into the context | filter and aggregate with code, return only the result; search instead of reading whole files |
| many parallel agents | only for broad tasks; smaller models for workers; concise return formats |
| long sessions | new task, new context; state in files; condense before it gets tight |
| fixed instructions | prompt caching: stable parts first, variables at the end; rarely needed content in skills |
| tool definitions | enable only the MCP servers you need |
| output | define the format; dose thinking depth to the difficulty |

Patterns: rough pre-sort with code or a small model, fine finishing with a large one · batch for volume when results are not needed immediately · measure instead of guessing.
