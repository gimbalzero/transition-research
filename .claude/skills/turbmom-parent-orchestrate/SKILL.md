---
name: turbmom-parent-orchestrate
description: For the parent (orchestrating) session - launching research child sessions, the launch prompt template, monitoring without polling, resuming after usage limits, merging results to main, background verification, and the self-improving timing loop. Use whenever you coordinate other sessions.
---
# Parent orchestration

## Launch
- Owner setting (2026-12-10): children run on model `opus` with effort `medium` (pass both to `create_session`).
- Create the session with `create_session`: `source_url` the repo, `source_revision` main or a pushed commit,
  `outcome_branch claude/turbmom-<topic>`, tags `["turbmom","unify"]`, `permission_mode auto`.
- Prompt template, kept short; the skills carry the method:
  "You are a research session ... Load the `turbmom-run-result` skill and follow it. Read RNN.md (the files that
  matter). CONTEXT: <what the last result established, with numbers>. TASK: Result NN: <rule or idea>, <the declared
  diagnostics>, <the required held-out tests>. Report to session <parent id>."
- Concurrency follows the owner's budget: default 2 research + 1 infra; with the raised budget (2026-12-10, 5x) up to 7 children. Archive each child (archive_session) as soon as its work is merged: finished sessions wake after stalls and re-write their caches. Usage limits are shared across the account, so
  more children stall each other.
- Screen ideas yourself first (`turbmom-quick-screen`). Do not launch a session for a rule that fails a data-only
  screen.

## Monitor (no long sleeps or scheduled 30-40 min wake-ups; the owner forbids them)
- Children report at milestones: rule committed, decisive fail, blocked, final. Their messages wake you.
- For local jobs, use Bash `run_in_background` with a command that exits when the job is done, or Monitor with a
  bounded loop.
- Check children (`list_sessions children=true`; `get_session`) whenever a usage limit resets. Resume any child
  that is idle but unfinished with `send_message` ("usage limit reset: continue").

## Merge (owner policy: merge first, verify in the background)
1. First `git fetch origin main && git checkout -B main origin/main` (local main can be stale). Then `git fetch origin <branch> && git merge --no-edit FETCH_HEAD`. If the plan index conflicts, keep every line,
   sorted by result number.
2. Add the child's "Index line" to `reports/Turbulent momentum transport plan.md`.
3. Push the branch and `git push origin HEAD:main`.
4. Verify in a separate worktree, in the background:
   `git worktree add <scratch>/wtNN HEAD; (python3 tools/verify_logs.py --jobs 3 <scripts>; python3 -m pytest -q) > log`.
   Record the outcome in `reports/turbmom_ops/verification.md` (PASS/DIFF/FAIL, the ENV line verify_logs
   prints). Until it says PASS the result is PROVISIONAL: do not report it to the owner as established, and do not
   build the next rule on it. On DIFF/FAIL, mark "PROVISIONAL: verification failed" at the top of RNN.md and fix it
   (re-run, correct the log, or revert) before the next launch.
6. After every three merges, run a regression: `verify_logs` on `validation/turbmom_scorecard_unified.py` plus the
   newest scripts, recorded in verification.md.
5. Review child code changes to shared solvers (`code-review` skill, medium) when they touch `src/turbmom/`.

## Self-improving loop (after every result)
- Append the child's run report numbers to `reports/turbmom_ops/ledger.md`.
- Turn each new hiccup into a line in `reports/turbmom_ops/lessons.md`, and into a skill or brief change when it
  recurs.
- Update `reports/turbmom_ops/RESTART.md` (state of the research) and the CLAUDE.md skill table if skills change.
- Notify the owner only for a verified groundbreaking result, in 2 sentences. Be honest; never overclaim.
