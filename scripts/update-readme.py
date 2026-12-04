#!/usr/bin/env python3
"""Regenerate the repository and latest-JAR sections in README.md from config/repos.json."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
config = json.loads((root / "config/repos.json").read_text(encoding="utf-8"))
repos = [r for r in config["repositories"] if r.get("enabled", True)]

rows = [
    "| Owner | JAR | Source Repo |",
    "|-------|-----|-------------|",
]
for item in sorted(repos, key=lambda x: x["owner"].lower()):
    owner, repo = item["owner"], item["repo"]
    rows.append(
        f"| {owner} | `{owner}.jar` | "
        f"[Source](https://github.com/{owner}/{repo}) |"
    )

downloads = ["### Latest JAR Direct URLs", ""]
for item in sorted(repos, key=lambda x: x["owner"].lower()):
    owner = item["owner"]
    downloads += [
        f"**{owner}.jar**",
        "```",
        f"https://github.com/Shebyyy/kotatsu-multi-parsers/releases/latest/download/{owner}.jar",
        "```",
        "",
    ]

generated = "\n".join(rows) + "\n\n" + "\n".join(downloads).rstrip() + "\n"
readme_path = root / "README.md"
readme = readme_path.read_text(encoding="utf-8")

start = "<!-- REPOSITORIES_START -->"
end = "<!-- REPOSITORIES_END -->"
if start not in readme or end not in readme:
    raise SystemExit("README.md is missing the repository marker comments.")

before, rest = readme.split(start, 1)
_, after = rest.split(end, 1)
readme_path.write_text(
    before + start + "\n" + generated + end + after,
    encoding="utf-8",
)
print("README.md updated from config/repos.json")
