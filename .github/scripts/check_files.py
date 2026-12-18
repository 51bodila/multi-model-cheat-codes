"""Checks this repo's ready files. Standard library only, Python 3.11 or later.

Run from anywhere: python3 .github/scripts/check_files.py

- Every JSON and TOML file parses.
- Claude Code settings files set a model.
- Codex agent files have the three keys OpenAI's docs require, their name matches the file name, and the first line
  links OpenAI's docs.
- Gemini samples link Google's docs and are valid code (not run: they need an API key).
- The JSON, TOML and rules blocks in SETUP.md parse and match the ready files.
- Every local link in a Markdown file points to a file that exists, and web links use https.
"""

import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
problems = []


def rel(path):
    return path.relative_to(ROOT).as_posix()


def repo_files(suffix):
    return sorted(
        p for p in ROOT.rglob(f"*{suffix}")
        if p.is_file() and ".git" not in p.relative_to(ROOT).parts
    )


def read(path):
    return path.read_text(encoding="utf-8")


settings = []
for p in repo_files(".json"):
    try:
        data = json.loads(read(p))
    except ValueError as e:
        problems.append(f"{rel(p)}: {e}")
        continue
    if rel(p).startswith("claude-code/"):
        if not isinstance(data.get("model"), str):
            problems.append(f"{rel(p)}: needs a model")
        settings.append(data)

agents = {}
for p in repo_files(".toml"):
    text = read(p)
    try:
        data = tomllib.loads(text)
    except ValueError as e:
        problems.append(f"{rel(p)}: {e}")
        continue
    if not rel(p).startswith("codex/"):
        continue
    if not text.startswith("# From OpenAI's Codex docs"):
        problems.append(f"{rel(p)}: the first line must link OpenAI's docs")
    if p.name == "config.toml":
        continue
    for key in ("name", "description", "developer_instructions"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            problems.append(f"{rel(p)}: missing {key}")
    if data.get("name") != p.stem.replace("-", "_"):
        problems.append(f"{rel(p)}: name doesn't match the file name")
    agents[data.get("name")] = data

for p in repo_files(".py"):
    try:
        compile(read(p), str(p), "exec")
    except SyntaxError as e:
        problems.append(f"{rel(p)}: {e}")

for suffix, cmd in ((".mjs", ["node", "--check"]), (".sh", ["bash", "-n"])):
    for p in repo_files(suffix):
        if shutil.which(cmd[0]):
            run = subprocess.run([*cmd, str(p)], capture_output=True, text=True)
            if run.returncode:
                problems.append(f"{rel(p)}: {run.stderr.strip()}")

for p in sorted((ROOT / "gemini-api").rglob("*")):
    if p.suffix in (".py", ".mjs", ".sh") and "aistudio.google.com/docs/choosing-a-model" not in read(p)[:300]:
        problems.append(f"{rel(p)}: the top must link Google's docs")

setup = read(ROOT / "SETUP.md")
for lang, block in re.findall(r"```(json|toml|markdown)\n(.*?)```", setup, re.S):
    if lang == "markdown":
        if block.strip() != read(ROOT / "rules" / "AGENTS.md").strip():
            problems.append("SETUP.md: the rules block differs from rules/AGENTS.md")
        continue
    try:
        data = json.loads(block) if lang == "json" else tomllib.loads(block)
    except ValueError as e:
        problems.append(f"SETUP.md: a {lang} block doesn't parse: {e}")
        continue
    if lang == "json" and data not in settings:
        problems.append(f"SETUP.md: {data} isn't one of the files in claude-code/")
    if lang == "toml" and data != agents.get(data.get("name")):
        problems.append(f"SETUP.md: the {data.get('name')} block differs from its file in codex/")

for p in repo_files(".md"):
    for link in re.findall(r"\]\(([^)\s]+)\)", read(p)):
        if link.startswith("https://"):
            continue
        if link.startswith("http://"):
            problems.append(f"{rel(p)}: use https: {link}")
            continue
        target = link.split("#")[0]
        if target and not (p.parent / target).exists():
            problems.append(f"{rel(p)}: missing {link}")

print("\n".join(problems) if problems else "all files OK")
sys.exit(1 if problems else 0)
