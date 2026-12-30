"""Checks links, leftover markers and code fences across the book."""
import glob, os, re
from pathlib import Path
from urllib.parse import unquote

os.chdir(Path(__file__).resolve().parents[2])
problems = []
for f in glob.glob("*/*.md") + ["README.md"]:
    if f.startswith("_"):
        continue
    t = open(f, encoding="utf-8").read()
    broken = [u for u in re.findall(r"\]\(([^)]+)\)", t)
              if not u.startswith("http") and not os.path.exists(os.path.join(os.path.dirname(f), unquote(u)))]
    if broken or t.count("```") % 2 or "{{" in t:
        problems.append((f, broken))
print("problems:", problems or "none")
