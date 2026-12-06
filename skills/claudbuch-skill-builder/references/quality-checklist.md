# Quality checklist (run before delivering a generated skill)

Report each item as PASS, FIXED or OPEN. Do not deliver with OPEN items in sections 1 or 5 unless the user accepts them.

## 1. Frontmatter (hard rules)

- [ ] `name`: 1–64 chars, only `a-z`, `0-9`, `-`; no leading/trailing or double hyphen.
- [ ] `name` contains neither `claude` nor `anthropic`.
- [ ] `name` is identical to the folder name.
- [ ] `description` is non-empty, ≤1024 chars; ≤200 chars if the skill goes to claude.ai.
- [ ] No angle brackets (`<`, `>`) anywhere in the frontmatter.
- [ ] YAML parses: values containing `: ` or starting with special characters are quoted.
- [ ] `scripts/validate_skill.py` exits with code 0.

## 2. Bestseller patterns (ClaudeBuch, chapter 17)

- [ ] **M1 Focus:** one task, one unmistakable name. Unrelated jobs are split.
- [ ] **M2 Triggers:** description says what + when, third person, with phrases users really type, file types, situations; optional "Not for ...".
- [ ] **M3 Stance:** 2–3 sentences on how Claude behaves here and why.
- [ ] **M4 Gates:** fixed order, stop conditions, APPROVAL before irreversible or external actions; "stop after 3 failed attempts, report cause".
- [ ] **M5 Negative catalogue:** concrete examples of what to avoid (phrases, layouts, shortcuts), not adjectives.
- [ ] **M6 Index + details:** lean SKILL.md (well under 500 lines), knowledge in references/, references one level deep, descriptive file names, TOC in long files.
- [ ] **M7 Composition:** related skills / connectors named where the skill hands over or builds on them.
- [ ] **M8 Tested:** evals/ with 5 should-trigger, 5 should-not-trigger prompts and at least 3 test tasks with acceptance checks.

## 3. Content

- [ ] Only knowledge Claude does not already have (no textbook content).
- [ ] Goal is visible, checkable, bounded, justified, stoppable (artefact, criteria, non-goals, purpose, stop/approval rules).
- [ ] Degree of freedom matches the risk: exact steps where fragile/regulated/evidential, principles where creative.
- [ ] Every rule has a one-line reason; no all-caps MUST cascades.
- [ ] One term per concept, used consistently.
- [ ] No time-bound statements ("from next month", "currently new").
- [ ] One clear recommendation instead of many equal options.
- [ ] At least one concrete input → output example.
- [ ] If findings matter: output separates verified findings, assumptions and open questions.

## 4. Scripts

- [ ] Every deterministic step lives in `scripts/`, not in prose.
- [ ] Dependencies documented at the top; standard library preferred.
- [ ] Clear error messages; non-zero exit code on failure; no silent fallbacks.
- [ ] Originals are opened read-only; outputs go to a separate path.
- [ ] Paths referenced relative to the skill (`scripts/x.py`; in Claude Code `${CLAUDE_SKILL_DIR}/scripts/x.py`).
- [ ] Tested at least once on sample input, if code execution is available.

## 5. Security

- [ ] No secrets, tokens, passwords, internal hostnames, personal or case data in any file.
- [ ] Credentials only via environment variables or connectors, documented as such.
- [ ] Risky operations (delete, overwrite, network, elevated rights, installing packages) are flagged as APPROVAL steps and named in the delivery message.
- [ ] Untrusted input rule present if the skill reads external content.
- [ ] No downloads or remote code execution at runtime unless the user explicitly wants it.
- [ ] Delivery message recommends reviewing SKILL.md and scripts before first use.

## 6. Language and style of the generated text

- [ ] Whole skill in the chosen language; `de-ch` contains no "ß".
- [ ] No generic AI filler. Standard unslop list (examples to avoid):
  - openers like "Great question!", "Gerne!", "Bien sûr !"
  - "In today's fast-paced world ...", "In der heutigen schnelllebigen Welt ..."
  - empty superlatives: "groundbreaking", "seamless", "bahnbrechend", "nahtlos"
  - reflex lists of three, closing summaries that repeat everything
  - "It is important to note that ...", "Es ist wichtig zu beachten, dass ..."
  - hedging cascades: "could possibly", "könnte möglicherweise"
  - emojis, bold-text inflation, "significantly" without a number
  - offering follow-up questions at the end of every answer

## 7. Delivery

- [ ] File tree + all files + install guide for the user's environment.
- [ ] ZIP built with `scripts/package_skill.py` if the target is claude.ai (folder as top-level entry).
- [ ] Next steps named: fresh-session test, trigger evals, description tuning, review, version control.
