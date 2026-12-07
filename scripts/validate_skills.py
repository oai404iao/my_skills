#!/usr/bin/env python3
"""Validate skill frontmatter, relative Markdown links, and README index consistency."""

from __future__ import annotations

import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FENCE_RE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
README_SKILL_RE = re.compile(r"\[([^\]]+)\]\(([a-z0-9-]+)/SKILL\.md\)")
LOCAL_HOME_RE = re.compile(r"(/home/[a-zA-Z0-9._-]+|/Users/[a-zA-Z0-9._-]+)")
EM_DASH = "\u2014"


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("\"'")
    return fields


def iter_relative_links(markdown_text: str) -> list[str]:
    stripped = FENCE_RE.sub("", markdown_text)
    links: list[str] = []
    for raw_target in LINK_RE.findall(stripped):
        if raw_target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if "{{" in raw_target or "<" in raw_target:
            continue
        target_path = raw_target.split("#", 1)[0]
        if target_path:
            links.append(target_path)
    return links


def validate_repo(root: Path) -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(
        p for p in root.iterdir() if p.is_dir() and not p.name.startswith(".") and (p / "SKILL.md").is_file()
    )

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        fields = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if not fields:
            errors.append(f"{skill_md.relative_to(root)}: missing YAML frontmatter")
            continue
        name = fields.get("name", "")
        description = fields.get("description", "")
        if not name:
            errors.append(f"{skill_md.relative_to(root)}: frontmatter missing 'name'")
        elif name != skill_dir.name:
            errors.append(f"{skill_md.relative_to(root)}: frontmatter name '{name}' != directory '{skill_dir.name}'")
        if not description:
            errors.append(f"{skill_md.relative_to(root)}: frontmatter missing 'description'")

    md_files = [p for p in [root / "README.md", root / "AGENTS.md"] if p.is_file()]
    for skill_dir in skill_dirs:
        md_files.append(skill_dir / "SKILL.md")
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            md_files.extend(sorted(refs_dir.rglob("*.md")))

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        for rel_target in iter_relative_links(text):
            resolved = (md_file.parent / rel_target).resolve()
            if not resolved.exists():
                errors.append(f"{md_file.relative_to(root)}: broken link '{rel_target}'")

    for skill_dir in skill_dirs:
        skill_files = [skill_dir / "SKILL.md"]
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            skill_files.extend(sorted(refs_dir.rglob("*.md")))
        for skill_file in skill_files:
            stripped = FENCE_RE.sub("", skill_file.read_text(encoding="utf-8"))
            if LOCAL_HOME_RE.search(stripped):
                errors.append(f"{skill_file.relative_to(root)}: hardcoded local home path")
            if skill_file.name == "SKILL.md" and EM_DASH in stripped:
                errors.append(f"{skill_file.relative_to(root)}: contains em dash '{EM_DASH}'")

    readme = root / "README.md"
    if readme.is_file():
        readme_text = readme.read_text(encoding="utf-8")
        indexed = {m.group(2) for m in README_SKILL_RE.finditer(readme_text)}
        actual = {d.name for d in skill_dirs}
        for missing in sorted(actual - indexed):
            errors.append(f"README.md: missing skill entry for '{missing}/SKILL.md'")
        for extra in sorted(indexed - actual):
            errors.append(f"README.md: stale skill entry '{extra}/SKILL.md' has no directory")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errors = validate_repo(root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: all skills, frontmatter, links, and README entries are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
