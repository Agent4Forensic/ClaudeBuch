# Install guide per environment

Verified against the sources listed at the end (as of December 2026). Product details change; if a step does not match what the user sees, point them to the source page instead of guessing. Replace `<skill-name>` with the generated skill's name.

Important: custom skills do **not** sync between claude.ai and the API. A skill uploaded to claude.ai is not available in the API, and vice versa. Claude Code (v2.1.273 or later, signed in with the same Claude account) downloads the skills enabled in claude.ai into `~/.claude/skills/synced/` (one-way; not with API-key sign-in or cloud providers such as Amazon Bedrock). Skills you create in Claude Code's file system are never uploaded. Install it on each surface where it is needed.

## 1. Claude app (claude.ai, desktop)

Requirements:
- Plans: the Help Center lists skills for Free, Pro, Max, Ultra, Team and Enterprise; the platform documentation lists custom skills for Pro, Max, Ultra, Team and Enterprise. If upload is not offered, check plan and settings.
- Code execution must be enabled. Individual plans: **Settings > Capabilities**, turn on code execution and file creation ("Create and edit files"). Team: on by default. Enterprise: an owner enables code execution, file creation and Skills in the organization settings. Team/Enterprise owners can turn off user-created skills.
- Frontmatter for upload: `name` max. 64 characters. `description`: the Help Center says max. **200** characters, the claude.com/docs guide says 1,024 (both as of December 2026) (as in the Agent Skills specification). Stay at or below 200 to be safe.

Steps:
1. Package the folder: `python3 scripts/package_skill.py path/to/<skill-name>` → `<skill-name>.zip`. The ZIP must contain the folder `<skill-name>/` as its top level (not the files directly); the folder name must match `name`.
2. Open **Customize > Skills**, click **+**, choose **Create skill**, then **Upload a skill**, select the ZIP.
3. Turn the skill on in the list.
4. Test with a should-trigger prompt from `evals/evals.json`; check in Claude's reasoning that the skill was loaded. Adjust the description if it does not trigger.

Typical causes of failed uploads (own experience, not an official list): folder name differs from `name`, `SKILL.md` missing or not inside the top-level folder, invalid characters in name or description.

## 2. Claude Code, personal (all your projects on this machine)

```bash
mkdir -p ~/.claude/skills
cp -r path/to/<skill-name> ~/.claude/skills/
# result: ~/.claude/skills/<skill-name>/SKILL.md
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse path\to\<skill-name> "$HOME\.claude\skills\"
```

Personal skills are not available in Cowork or cloud sessions.

## 3. Claude Code, project (shared with the team via the repository)

```bash
mkdir -p .claude/skills
cp -r path/to/<skill-name> .claude/skills/
git add .claude/skills/<skill-name>
```

Commit it so the team gets it too. Review scripts before committing.

Claude Code notes:
- Changes under `~/.claude/skills/` and the project `.claude/skills/` are picked up within the running session; if a new skill does not appear, run `/reload-skills`.
- Claude uses the skill when it matches, or you start it directly with `/<skill-name>`.
- In SKILL.md, reference bundled scripts as `${CLAUDE_SKILL_DIR}/scripts/...`.
- The combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing; put the key use case first.
- Running a script is a Bash tool call; whether Claude Code asks for permission depends on the permission mode and your allow/deny rules.

## 4. Skills CLI (`npx skills`, from a Git repository)

The open-source `skills` CLI by Vercel Labs installs skills from a GitHub repository, a URL to a subfolder, or a local path, and supports Claude Code (agent id `claude-code`; project `.claude/skills/`, global `~/.claude/skills/`). It searches `skills/<name>/SKILL.md` among other locations.

```bash
# from a repo that contains skills/<skill-name>/SKILL.md
npx skills add <owner>/<repo> --skill <skill-name> -a claude-code
# or directly the subfolder
npx skills add https://github.com/<owner>/<repo>/tree/main/skills/<skill-name>
# global instead of project: add -g ; list without installing: --list
```

Requires Node.js. The CLI is third-party software (not from Anthropic): check the repository before use. skills.sh ranks skills from anonymous CLI install telemetry.

## 5. Claude API

Custom skills are supported in the Claude API and require the code execution tool; skills are referenced via `container.skills`. Follow the current platform documentation for uploading and versioning.

## 6. Offline / air-gapped targets

Claude itself needs a connection to Anthropic or a cloud provider. In an air-gapped environment only the skill's scripts (and local models) run. Keep scripts dependency-free or vendor the dependencies, and transfer the skill folder by your approved media process.

## Sources (as of December 2026)

- Use skills in Claude (Help Center, incl. one-way sync of claude.ai skills to Claude Code): https://support.claude.com/en/articles/12512180-using-skills-in-claude
- How to create custom skills (Help Center, 200-character description limit; differs from claude.com/docs): https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- Create custom skills (packaging, ZIP structure, Claude Code test path, 1,024-character description limit): https://claude.com/docs/skills/how-to
- Agent Skills overview (field rules, availability; still says skills do not sync across surfaces, which is outdated for Claude Code): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Agent Skills specification: https://agentskills.io/specification
- Extend Claude with skills (Claude Code, incl. synced skills): https://code.claude.com/docs/en/skills
- vercel-labs/skills README: https://github.com/vercel-labs/skills
- skills CLI commands: https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- skills CLI supported agents: https://github.com/vercel-labs/skills/blob/main/docs/agents.md
- skills CLI discovery rules: https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md
- skills.sh docs: https://skills.sh/docs
