"""Every JSON and TOML file must parse, and every local link must exist."""
import json
import re
import sys
import tomllib
from pathlib import Path

root = Path(__file__).resolve().parents[2]
bad = []
for p in root.rglob("*"):
    if ".git" in p.relative_to(root).parts or not p.is_file():
        continue
    try:
        if p.suffix == ".json":
            json.loads(p.read_text(encoding="utf-8"))
        elif p.suffix == ".toml":
            tomllib.loads(p.read_text(encoding="utf-8"))
    except ValueError as e:
        bad.append(f"{p.relative_to(root)}: {e}")
    if p.suffix == ".md":
        for link in re.findall(r"\]\(([^)#\s]+)", p.read_text(encoding="utf-8")):
            if "://" not in link and not (p.parent / link).exists():
                bad.append(f"{p.relative_to(root)}: missing {link}")
print("\n".join(bad) or "all files OK")
sys.exit(bool(bad))
