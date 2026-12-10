---
name: turbmom-parent-orchestrate
description: For the parent (orchestrating) session - launching research child sessions, the launch prompt template, monitoring without polling, resuming after usage limits, merging results to main, background verification, and the self-improving timing loop. Use whenever you coordinate other sessions.
---
# Claude parent orchestration

Read `reports/turbmom_ops/orchestration.md` for the shared assignment, handoff, integration and replay workflow.

## Launch
- Owner setting (2026-12-10): children run on model `opus` with effort `medium` (pass both to `create_session`).
- Fetch and check for overlapping assignments using the shared runbook. Publish the reservation before launch.
  With `create_session`, set `source_url` to the repo and `source_revision` to the pushed assignment SHA. Set
  `outcome_branch` to the assigned branch (`research/turbmom-rNN` for a new numbered result),
  tags `["turbmom","unify"]`, and `permission_mode auto`.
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
  that is idle but unfinished with `send_message` ("refresh remote, confirm the assigned branch, then continue").

## Integrate

Use the shared runbook's integration steps. Review child changes to shared
solvers with the available code-review skill. Archive finished child sessions
after their branches have been integrated and record their timing in the ledger.
