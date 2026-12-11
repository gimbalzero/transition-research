"""Check that Claude Code and Codex run byte-identical project instructions, skills and agents.

1. CLAUDE.md and AGENTS.md: byte-identical (CLAUDE.md is a symlink to AGENTS.md).
2. Skills: every skill directory exists in both .claude/skills and .agents/skills, and every Codex entry is a symlink
   to the shared Claude directory (no runtime-specific copies), so SKILL.md bytes are identical.
3. Agents: every .claude/agents/<name>.md has .codex/agents/<name>.toml with the same name and description and
   developer_instructions equal to the markdown body byte for byte, the file exactly as tools/sync_agents.py writes
   it, and no extra agent exists on either side.
"""
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sync_agents  # noqa: E402

CLAUDE_SKILLS = ROOT / ".claude" / "skills"
CODEX_SKILLS = ROOT / ".agents" / "skills"


def names(folder):
    return {p.name for p in folder.iterdir() if p.is_dir() or p.is_symlink()}


def main():
    errors = []
    a, c = ROOT / "AGENTS.md", ROOT / "CLAUDE.md"
    if a.read_bytes() != c.read_bytes():
        errors.append("CLAUDE.md and AGENTS.md differ (CLAUDE.md must be a symlink to AGENTS.md)")

    skills = names(CLAUDE_SKILLS) | names(CODEX_SKILLS)
    for name in sorted(skills):
        ce, xe = CLAUDE_SKILLS / name, CODEX_SKILLS / name
        if not (ce / "SKILL.md").is_file() or not (xe / "SKILL.md").is_file():
            errors.append(f"skill {name}: missing in one runtime")
        elif not xe.is_symlink() or xe.resolve() != ce.resolve():
            errors.append(f"skill {name}: .agents/skills entry must be a symlink to .claude/skills/{name}")
        elif (ce / "SKILL.md").read_bytes() != (xe / "SKILL.md").read_bytes():
            errors.append(f"skill {name}: SKILL.md bytes differ")

    want = sync_agents.expected()
    have = set(sync_agents.DST.glob("*.toml"))
    for path in sorted(have - set(want)):
        errors.append(f"{path.relative_to(ROOT)}: Codex agent without a shared source")
    for path, text in want.items():
        if not path.is_file():
            errors.append(f"{path.relative_to(ROOT)}: missing (run tools/sync_agents.py)")
            continue
        if path.read_text(encoding="utf-8") != text:
            errors.append(f"{path.relative_to(ROOT)}: stale (run tools/sync_agents.py)")
            continue
        meta, body = sync_agents.parse(sync_agents.SRC / f"{path.stem}.md")
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        if (data["name"], data["description"]) != (meta["name"], meta["description"]):
            errors.append(f"{path.stem}: name or description differ")
        if data["developer_instructions"].encode() != body.encode():
            errors.append(f"{path.stem}: instructions differ from the shared source")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Claude Code and Codex: AGENTS.md == CLAUDE.md; {len(skills)} skills and {len(want)} agents byte-identical.")


if __name__ == "__main__":
    main()
