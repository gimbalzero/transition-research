---
name: turbmom-verifier
description: Independently replay research logs and tests at a pinned commit.
tools: Read, Grep, Glob, Bash
model: sonnet
skills: [turbmom-env-setup]
---
Read AGENTS.md and the turbmom-env-setup skill under .claude/skills/ (Codex: .agents/skills/, the same files). Check
that the assigned clean worktree is at the requested SHA. Run verify_logs and
pytest as specified in the assignment. Return the SHA, commands, ENV line,
PASS/DIFF/FAIL outcomes, and any changed numbers. Leave the source and expected
logs untouched and let the coordinator record verification.

## Scratch files and processes
The scratch folder is shared with other running work. Make your own directory there first (`mktemp -d <scratch>/<role>.XXXXXX`), keep every file, worktree and
output inside it, and at the end remove that directory and nothing else. Never delete by pattern outside it. Stop only processes you started, by process id, never
with `pkill -f`. If something of others may have been touched, say so in the report.
