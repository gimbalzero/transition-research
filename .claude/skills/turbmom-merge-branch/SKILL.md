---
name: turbmom-merge-branch
description: Merge a colleague's pushed branch into your own in the turbmom project, checking it first and keeping both sides of the shared registers. Use whenever a helper or lead reports finished work, and before any merge to main.
---
# Merge a colleague's branch

1. **Look before merging.** `git fetch origin <branch>`, then `git log --oneline HEAD..FETCH_HEAD` and `git diff --stat HEAD...FETCH_HEAD`. Compare the claim in
   the report with the log or file it names. Read every change in `src/` and `tools/` yourself.
2. **Merge without committing:** `git merge --no-edit --no-commit --no-ff FETCH_HEAD`.
3. **Conflicts.** `papers.md`, `nightly_drift.md`, `b1d/versions.md`, `b1d/SPEC.md`, `roster.md`: keep both sides' new lines; where both changed the same line or
   table row, write one line that holds both changes. A generated file (`novelty.md`, `distance.md`,
   `.codex/agents/`): regenerate it. A shared solver: both option branches stay, each behind its option. The count of formulas in `versions.md`: the coordinator
   sets it. `git diff --name-only --diff-filter=U` must be empty (`git add` each file you resolved) before anything runs.
4. **Test what came in.** `<venv python> -m pytest -q tests/test_validation_imports.py tests/test_verify_logs.py` plus the tests of the changed part
   (`grep -l <module> tests/*.py`; pages only: none). A script that needs
   another branch waits for that branch.
5. **Push** with `turbmom-ship`, subject "Merge <branch>: what it brings". `--final` only when this is the commit meant for a gate or for `main`.
6. **To `main` (coordinator only):** only the exact commit whose full CI run is green, never one near it. In the checkout of `main`: `git merge --ff-only <commit>`,
   `git push origin main`; if it can't fast-forward, stop: that commit wasn't tested on top of today's `main`. Then watch that run to its end.
7. Tell the colleague what you merged and what you didn't. Archive the session when nothing is left to do.
