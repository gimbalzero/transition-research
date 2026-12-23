---
name: turbmom-ship
description: Check, commit and push work in the turbmom repository in one step. Use every time you are about to commit or push to your own branch, at least every 30 minutes while you work.
---
# Check, commit, push

From the checkout with your changes:

```
TURBMOM_PYTHON=<venv python> TURBMOM_SESSION_URL=<this session's link> \
  <repo>/.claude/skills/turbmom-ship/ship.sh <your branch> "What changed, in plain words"
```

It stages everything, runs `tools/check_repo.py`, commits, pushes, and prints the commit. If the check fails nothing is committed
and the files stay staged. If your branch is older than the script, call the copy in a checkout that has it: it works on the directory you are in.

- **Unfinished work:** as above. The title gets `[skip ci]`.
- **The last push before a merge or a gate:** add `--final`. That starts the full CI run and cancels an older run on the same branch, so first look whether one
  you still need is going (`turbmom-ci-triage`). Put it on your last real change: with nothing new it refuses, because the last commit says `[skip ci]`. Never make an empty commit to
  start CI.
- **Files you may not expect** (a merge, a script that writes): run it with `--look` first. It stages, lists and checks, and commits nothing.
- `check_repo.py` doesn't run the tests. After a change to a script, a log or a file a test reads, first run
  `python -m pytest -q tests/test_validation_imports.py tests/test_verify_logs.py` and the tests of that part.
- No score, no model name or version, nobody's name or address in a title or a file.
- Only to `claude/...` branches (the script refuses all others). Never by force. A push the server refuses isn't tried again: fetch and merge first, or report it.
