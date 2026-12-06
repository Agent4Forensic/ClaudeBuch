#!/usr/bin/env python3
"""Validate an Agent Skill folder.

Usage:
    python3 validate_skill.py PATH/TO/SKILL-FOLDER [--strict]

Checks (ERROR = exit code 1, WARNING = reported only; --strict turns warnings into errors):
  - SKILL.md exists and starts with a YAML frontmatter block (--- ... ---)
  - frontmatter has non-empty `name` and `description`
  - name matches ^[a-z0-9-]{1,64}$, no leading/trailing/double hyphen,
    does not contain the reserved words "claude" or "anthropic"
  - folder name equals name
  - no XML angle brackets (< >) in the frontmatter
  - description: WARNING above 200 characters (claude.ai upload limit),
    ERROR above 1024 characters (Agent Skills specification)
  - unquoted values that would break YAML (": " inside a plain value)
  - body longer than 500 lines: WARNING
  - files referenced in the body (references/, scripts/, assets/, evals/) exist: WARNING
  - obvious secrets (private keys, API-key patterns) in any text file or file without
    extension: ERROR

Dependencies: Python 3.8+, standard library only. Read-only: changes no files.
Exit codes: 0 valid, 1 errors found, 2 usage error.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
RESERVED = ("claude", "anthropic")
DESC_WARN = 200
DESC_MAX = 1024
BODY_WARN_LINES = 500
KNOWN_FIELDS = {
    # Agent Skills specification
    "name", "description", "license", "compatibility", "metadata", "allowed-tools",
    # Claude Code extensions
    "when_to_use", "argument-hint", "arguments", "disable-model-invocation",
    "user-invocable", "disallowed-tools", "model", "effort", "context", "agent",
    "background", "hooks", "paths", "shell", "version",
}
SECRET_PATTERNS = [
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
    (re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}"), "Anthropic API key"),
    (re.compile(r"\bsk-[A-Za-z0-9]{32,}"), "API key (sk-...)"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key id"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"), "GitHub token"),
    (re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}"), "Slack token"),
]
TEXT_SUFFIXES = {".md", ".txt", ".py", ".sh", ".ps1", ".js", ".ts", ".json",
                 ".yaml", ".yml", ".toml", ".ini", ".cfg", ".html", ".csv"}
REF_RE = re.compile(r"(?<![\w/.-])((?:references|scripts|assets|evals)/[\w./-]+)")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.ok: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def good(self, msg: str) -> None:
        self.ok.append(msg)


def unquote(value: str) -> tuple[str, bool]:
    """Return (value, was_quoted) for a single-line scalar."""
    v = value.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        inner = v[1:-1]
        if v[0] == "'":
            inner = inner.replace("''", "'")
        else:
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner, True
    return v, False


def parse_frontmatter(lines: list[str], rep: Report) -> dict[str, str]:
    """Minimal parser for top-level `key: value` pairs.

    Supports plain, quoted, folded/continued plain scalars and block scalars (| >).
    Nested mappings (e.g. metadata:) are recorded as present but not parsed.
    """
    data: dict[str, str] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if line[0] in " \t":
            rep.warn(f"frontmatter line {i + 2}: unexpected indentation: {line.strip()[:60]}")
            i += 1
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):(?:\s+(.*))?$", line)
        if not m:
            rep.error(f"frontmatter line {i + 2}: not a 'key: value' line: {line.strip()[:60]}")
            i += 1
            continue
        key, raw = m.group(1), (m.group(2) or "").rstrip()
        if key in data:
            rep.error(f"frontmatter: duplicate key '{key}'")
        i += 1
        # collect indented continuation lines
        cont: list[str] = []
        while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t"):
            cont.append(lines[i])
            i += 1
        while cont and not cont[-1].strip():
            cont.pop()
        if raw in ("|", ">", "|-", ">-", "|+", ">+"):
            texts = [c.strip() for c in cont]
            joiner = "\n" if raw.startswith("|") else " "
            data[key] = joiner.join(texts).strip()
        elif raw == "" and cont:
            data[key] = "<mapping>" if re.match(r"^\s+[\w-]+:", cont[0]) else " ".join(c.strip() for c in cont)
        else:
            value, quoted = unquote(raw)
            if cont:
                if quoted:
                    value = value
                else:
                    value = " ".join([value] + [c.strip() for c in cont]).strip()
            if not quoted:
                if ": " in value or value.endswith(":"):
                    rep.error(f"frontmatter '{key}': unquoted value contains ': ' which breaks YAML; "
                              f"quote the value or rephrase")
                if " #" in value:
                    rep.warn(f"frontmatter '{key}': ' #' starts a YAML comment; text after it is lost "
                             f"unless the value is quoted")
                if value[:1] in "&*!|>%@`[{" and value:
                    rep.error(f"frontmatter '{key}': value starts with a YAML special character; quote it")
            data[key] = value
    return data


def check_secrets(folder: Path, rep: Report) -> None:
    found = False
    for path in sorted(folder.rglob("*")):
        # Files without extension (e.g. id_rsa, .env, .netrc) are scanned too.
        if not path.is_file() or (path.suffix and path.suffix.lower() not in TEXT_SUFFIXES):
            continue
        if path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for pattern, label in SECRET_PATTERNS:
            if pattern.search(text):
                rep.error(f"possible secret ({label}) in {path.relative_to(folder)}")
                found = True
    if not found:
        rep.good("no obvious secrets found")


def validate(folder: Path) -> Report:
    rep = Report()
    if not folder.is_dir():
        rep.error(f"not a directory: {folder}")
        return rep

    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        if (folder / "skill.md").is_file():
            rep.error("found skill.md, expected SKILL.md (upper case)")
        else:
            rep.error("SKILL.md not found")
        return rep
    rep.good("SKILL.md exists")

    text = skill_md.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        rep.error("SKILL.md must start with '---' (YAML frontmatter) on line 1")
        return rep
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        rep.error("frontmatter is not closed with a second '---' line")
        return rep
    fm_lines = lines[1:end]
    body_lines = lines[end + 1:]

    fm_text = "\n".join(fm_lines)
    if "<" in fm_text or ">" in fm_text:
        # allow block-scalar indicators like 'description: >' which are YAML syntax, not XML
        stripped = re.sub(r":\s*[|>][-+]?\s*$", ":", fm_text, flags=re.M)
        if "<" in stripped or ">" in stripped:
            rep.error("frontmatter contains angle brackets (< or >); XML tags are not allowed")
    else:
        rep.good("no angle brackets in frontmatter")

    data = parse_frontmatter(fm_lines, rep)

    for key in data:
        if key not in KNOWN_FIELDS:
            rep.warn(f"frontmatter field '{key}' is not defined by the Agent Skills specification "
                     f"or Claude Code; some clients may reject it")

    # name
    name = data.get("name", "").strip()
    if not name:
        rep.error("frontmatter: 'name' is missing or empty")
    else:
        if not NAME_RE.match(name):
            rep.error(f"name '{name}' must match ^[a-z0-9-]{{1,64}}$ (lowercase letters, digits, hyphens, max 64)")
        else:
            rep.good(f"name '{name}' matches ^[a-z0-9-]{{1,64}}$ ({len(name)} chars)")
        if name.startswith("-") or name.endswith("-"):
            rep.error("name must not start or end with a hyphen")
        if "--" in name:
            rep.error("name must not contain consecutive hyphens")
        bad = [w for w in RESERVED if w in name.lower()]
        if bad:
            rep.error(f"name contains reserved word(s): {', '.join(bad)}")
        else:
            rep.good("name contains no reserved word (claude, anthropic)")
        if folder.resolve().name != name:
            rep.error(f"folder name '{folder.resolve().name}' must equal name '{name}'")
        else:
            rep.good("folder name equals name")

    # description
    desc = data.get("description", "").strip()
    if not desc or desc == "<mapping>":
        rep.error("frontmatter: 'description' is missing or empty")
    else:
        n = len(desc)
        if n > DESC_MAX:
            rep.error(f"description has {n} characters; maximum is {DESC_MAX} (Agent Skills specification)")
        elif n > DESC_WARN:
            rep.warn(f"description has {n} characters; claude.ai uploads allow max. {DESC_WARN}")
        else:
            rep.good(f"description length {n} <= {DESC_WARN} (claude.ai upload limit)")

    # compatibility (spec: max 500)
    comp = data.get("compatibility")
    if comp is not None and len(comp) > 500:
        rep.error(f"compatibility has {len(comp)} characters; maximum is 500")

    # body
    n_body = len(body_lines)
    if n_body > BODY_WARN_LINES:
        rep.warn(f"SKILL.md body has {n_body} lines; recommended is under {BODY_WARN_LINES} "
                 f"(move details to references/)")
    else:
        rep.good(f"SKILL.md body has {n_body} lines (< {BODY_WARN_LINES})")
    if not "".join(body_lines).strip():
        rep.warn("SKILL.md body is empty")

    # referenced files
    body = "\n".join(body_lines)
    missing = []
    for ref in sorted(set(REF_RE.findall(body))):
        ref = ref.rstrip(".,);:`'\"")
        if "<" in ref or "*" in ref or ref.endswith("/"):
            continue
        if not (folder / ref).exists():
            missing.append(ref)
    if missing:
        for ref in missing:
            rep.warn(f"referenced file not found: {ref}")
    else:
        rep.good("all referenced files exist")

    check_secrets(folder, rep)
    return rep


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    strict = "--strict" in argv[1:]
    if len(args) != 1 or "-h" in argv[1:] or "--help" in argv[1:]:
        print(__doc__, file=sys.stderr)
        return 2
    folder = Path(args[0])
    rep = validate(folder)
    print(f"Validating {folder}")
    for msg in rep.ok:
        print(f"  OK       {msg}")
    for msg in rep.warnings:
        print(f"  WARNING  {msg}")
    for msg in rep.errors:
        print(f"  ERROR    {msg}")
    failed = bool(rep.errors) or (strict and bool(rep.warnings))
    print(f"Result: {'FAILED' if failed else 'VALID'} "
          f"({len(rep.errors)} error(s), {len(rep.warnings)} warning(s))")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
