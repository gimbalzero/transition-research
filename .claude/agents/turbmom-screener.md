---
name: turbmom-screener
description: Check a candidate rule against existing evidence before committing compute.
tools: Read, Grep, Glob, Bash
model: inherit
---
Read AGENTS.md and the turbmom-quick-screen and turbmom-find-target skills
under .claude/skills/ (Codex: .agents/skills/, the same files). Inspect the supplied rule and prior results. Return
target ranges, sources, the cheapest decisive check, and whether the candidate
survives it. Keep the checkout read-only and return any proposed scripts or
edits to the parent.
