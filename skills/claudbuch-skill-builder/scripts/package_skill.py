#!/usr/bin/env python3
"""Package a skill folder as a ZIP for upload (e.g. claude.ai > Customize > Skills).

Usage:
    python3 package_skill.py PATH/TO/SKILL-FOLDER [OUTPUT.zip] [--no-validate]

The ZIP contains the skill folder itself as its top-level entry:
    <skill-name>.zip
    └── <skill-name>/
        ├── SKILL.md
        └── ...

- Default output: <skill-name>.zip in the current directory.
- Runs validate_skill.py (same folder) first and aborts on errors, unless --no-validate.
- Skips junk and sensitive files: .git, __pycache__, .DS_Store, Thumbs.db, *.pyc,
  .env*, *.pem, *.key, settings.local.json, SSH keys (id_rsa …), credentials.json,
  .netrc, .npmrc, .pypirc. Symlinks are not followed.
- Reproducible: fixed timestamps and sorted entries, so the same input gives the same ZIP.

Dependencies: Python 3.8+, standard library only. Never modifies the skill folder.
Exit codes: 0 ok, 1 validation or packaging error, 2 usage error.
"""
from __future__ import annotations

import importlib.util
import sys
import zipfile
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".venv", "venv", "node_modules", ".idea", ".vscode"}
SKIP_FILES = {".DS_Store", "Thumbs.db", "desktop.ini", "settings.local.json",
              "id_rsa", "id_dsa", "id_ecdsa", "id_ed25519", "credentials.json",
              ".netrc", ".npmrc", ".pypirc", ".git-credentials"}
SKIP_SUFFIXES = {".pyc", ".pyo", ".pem", ".key", ".p12", ".pfx", ".swp"}
FIXED_DATE = (2026, 1, 1, 0, 0, 0)


def skipped(rel: Path) -> bool:
    if any(part in SKIP_DIRS for part in rel.parts[:-1]):
        return True
    name = rel.name
    return (name in SKIP_FILES or name.startswith(".env")
            or rel.suffix.lower() in SKIP_SUFFIXES)


def run_validator(folder: Path) -> bool:
    validator = Path(__file__).with_name("validate_skill.py")
    if not validator.is_file():
        print("WARNING: validate_skill.py not found next to this script; skipping validation", file=sys.stderr)
        return True
    sys.dont_write_bytecode = True  # keep the skill folder free of __pycache__
    spec = importlib.util.spec_from_file_location("validate_skill", validator)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module.main(["validate_skill.py", str(folder)]) == 0


def package(folder: Path, output: Path) -> int:
    folder = folder.resolve()
    top = folder.name
    entries = []
    skipped_list = []
    for path in sorted(folder.rglob("*")):
        rel = path.relative_to(folder)
        if path.is_symlink():
            skipped_list.append(f"{rel} (symlink)")
            continue
        if path.is_dir():
            continue
        if skipped(rel):
            skipped_list.append(str(rel))
            continue
        entries.append((path, f"{top}/{rel.as_posix()}"))

    output = output.resolve()
    try:
        output.relative_to(folder)
        inside = True
    except ValueError:
        inside = False
    if inside:
        print("ERROR: output ZIP must not be inside the skill folder", file=sys.stderr)
        return 1
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path, arcname in entries:
            info = zipfile.ZipInfo(arcname, date_time=FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            mode = 0o755 if path.suffix in {".py", ".sh"} else 0o644
            info.external_attr = (0o100000 | mode) << 16
            zf.writestr(info, path.read_bytes())

    with zipfile.ZipFile(output) as zf:
        names = zf.namelist()
        bad = [n for n in names if not n.startswith(f"{top}/")]
        if f"{top}/SKILL.md" not in names or bad:
            print("ERROR: unexpected ZIP structure", file=sys.stderr)
            return 1

    print(f"Created {output} ({output.stat().st_size} bytes, {len(entries)} files)")
    for _, arc in entries:
        print(f"  + {arc}")
    for s in skipped_list:
        print(f"  - skipped {s}")
    return 0


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not 1 <= len(args) <= 2 or "-h" in argv[1:] or "--help" in argv[1:]:
        print(__doc__, file=sys.stderr)
        return 2
    folder = Path(args[0])
    if not (folder / "SKILL.md").is_file():
        print(f"ERROR: {folder} does not contain SKILL.md", file=sys.stderr)
        return 1
    output = Path(args[1]) if len(args) == 2 else Path.cwd() / f"{folder.resolve().name}.zip"
    if "--no-validate" not in argv[1:] and not run_validator(folder):
        print("ERROR: validation failed; fix the errors or use --no-validate", file=sys.stderr)
        return 1
    return package(folder, output)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
