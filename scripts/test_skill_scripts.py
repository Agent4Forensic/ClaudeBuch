#!/usr/bin/env python3
"""Kleiner Test für validate_skill.py und package_skill.py des Skill-Builders.

Aufruf: python3 scripts/test_skill_scripts.py   (Exit-Code 0 = alles OK)
"""
import importlib.util
import sys
import tempfile
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPTS = Path(__file__).resolve().parent.parent / "skills" / "claudbuch-skill-builder" / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


val, pack = load("validate_skill"), load("package_skill")
KEY = "sk-ant-api03-" + "a" * 30

with tempfile.TemporaryDirectory() as tmp:
    skill = Path(tmp) / "demo-skill"
    skill.mkdir()
    (skill / "SKILL.md").write_text("---\nname: demo-skill\ndescription: Does x. Use when y.\n---\nBody\n", encoding="utf-8")
    assert not val.validate(skill).errors, "sauberer Skill muss gültig sein"

    (skill / "logo.bin").write_bytes(b"\0\x01" + KEY.encode())
    assert not val.validate(skill).errors, "Binärdateien werden nicht durchsucht"

    (skill / "config").write_text(f'token = "{KEY}"\n', encoding="utf-8")
    assert any("config" in e for e in val.validate(skill).errors), "Secret in Datei ohne Endung muss auffallen"
    (skill / "config").unlink()

    (skill / ".env").write_text("X=1\n", encoding="utf-8")
    out = Path(tmp) / "demo-skill.zip"
    assert pack.package(skill, out) == 0
    names = zipfile.ZipFile(out).namelist()
    assert "demo-skill/SKILL.md" in names and "demo-skill/.env" not in names, names

print("test_skill_scripts: OK")
