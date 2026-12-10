"""Check that Codex and Claude discover the same project skills."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLAUDE_SKILLS = ROOT / ".claude" / "skills"
CODEX_SKILLS = ROOT / ".agents" / "skills"
RUNTIME_ADAPTERS = {"turbmom-parent-orchestrate"}


def skill_names(folder):
    return {path.name for path in folder.iterdir() if path.is_dir() or path.is_symlink()}


def main():
    claude_names = skill_names(CLAUDE_SKILLS)
    codex_names = skill_names(CODEX_SKILLS)
    errors = []
    for name in sorted(claude_names | codex_names | RUNTIME_ADAPTERS):
        claude_entry = CLAUDE_SKILLS / name
        codex_entry = CODEX_SKILLS / name
        claude_skill = claude_entry / "SKILL.md"
        codex_skill = codex_entry / "SKILL.md"
        missing = [entry for entry in (claude_skill, codex_skill) if not entry.is_file()]
        if missing:
            errors.extend(f"{entry.relative_to(ROOT)}: missing skill file" for entry in missing)
            continue
        if name in RUNTIME_ADAPTERS:
            if claude_skill.resolve() == codex_skill.resolve():
                errors.append(f"{name}: expected separate runtime adapters")
        elif not codex_entry.is_symlink() or codex_entry.resolve() != claude_entry.resolve():
            errors.append(f"{name}: Codex entry must link to the shared Claude skill directory")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Claude and Codex expose the same {len(claude_names)} project skills.")


if __name__ == "__main__":
    main()
