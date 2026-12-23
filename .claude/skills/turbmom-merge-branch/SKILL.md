---
name: turbmom-merge-branch
description: Merge a colleague's pushed branch into your own in the turbmom project, checking it first and keeping both sides of the shared registers. Use whenever a helper or lead reports finished work, and before any merge to main.
---
# Merge a colleague's branch

1. **Look before merging.** `git fetch origin <branch>`, then `git log --oneline HEAD..FETCH_HEAD` and `git diff --stat HEAD...FETCH_HEAD`. Compare the claim in
   the report with the log or file it names. Read every change in `src/` and `tools/` yourself.
2. **Merge without committing:** `git merge --no-edit --no-commit --no-ff FETCH_HEAD`.
3. **Conflicts.** `papers.md`, `nightly_drift.md`, `b1d/versions.md`, `b1d/SPEC.md`, `roster.md`: keep both sides. A generated file (`novelty.md`, `distance.md`,
   `.codex/agents/`): regenerate it. A shared solver: both option branches stay, each behind its option. The count of formulas in `versions.md`: the coordinator
   sets it. `git diff --name-only --diff-filter=U` must be empty before anything runs.
4. **Test what came in.** `python -m pytest -q tests/test_validation_imports.py tests/test_verify_logs.py` plus the tests of the changed part. A script that needs
   another branch waits for that branch.
5. **Push** with `turbmom-ship`.
6. **To `main` (coordinator only):** only the exact commit whose full CI run is green, never one near it. Push from the checkout of `main`, then watch that run to its end.
7. Tell the colleague what you merged and what you didn't. Archive the session when nothing is left to do.
