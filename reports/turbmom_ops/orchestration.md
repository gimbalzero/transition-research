# Turbulent momentum research orchestration

This is the shared workflow for Claude Code and Codex. Use the parent skill
for the runtime you are in. The experiment protocol is the same in both.

## Start a batch

1. Read [RESTART.md](RESTART.md), [lessons.md](lessons.md) and the
   [standing brief](../turbmom_session_brief.md). Screen the proposed rule
   with `turbmom-quick-screen` before assigning a full solve.
2. Check recent GitHub branches and the ledger for ongoing work. Agree on one
   integrating parent for the batch, even when researchers use both runtimes.
   That parent assigns the result ID, base SHA, branch, expected artifacts,
   decisive test, and compute budget. Record active assignments in
   [ledger.md](ledger.md) so another parent can resume or avoid duplicating them.
3. Give each writing researcher its own branch and checkout (a worktree or
   an isolated remote checkout). Use `claude/turbmom-<topic>` or
   `codex/turbmom-<topic>` for push CI. Read-only screeners may share a checkout.
   Scope edits to the assigned result and coordinate any shared solver edits.
   Cap concurrent solves to the CPUs and memory available across the batch.

## Run and hand off

Both runtimes use `turbmom-run-result`. Commit the rule, calibration, and pass
criteria before the first held-out solve. Commit the validation script, logs,
and the write-up to the assigned branch. Stop at a converged decisive failure.
On a pass, complete the held-out set and scorecard.

Tell the parent at rule commit, decisive failure, blocker, and completion.
The durable handoff is the branch and exact commit SHA, plus the result file,
verdict, headline numbers, verification status, and timing summary. A parent
on the other runtime can fetch that SHA and continue from the files and commits.
If a child shares the parent’s machine and cannot push, the parent can publish
the child’s local branch. A task in a separate checkout or machine must push
the branch or hand back its changes through that runtime’s normal review flow.

## Integrate and verify

1. The integrating parent fetches current `origin/main` and the result branch
   into a clean integration checkout. Review solver changes and preserve all
   result index entries when resolving conflicts. Add the index and findings
   entries from the result write-up, update the ledger and restart notes, and
   integrate by the repository’s allowed GitHub path. Use a normal push and
   re-fetch if main advanced. Leave another parent’s work intact.
2. The repository’s merge-first policy treats a merged result as **provisional**
   until the parent records verification PASS. In a clean worktree pinned to
   the integrated commit, run `python tools/verify_logs.py` on the affected
   scripts and `python -m pytest -q`, using the pinned environment and the
   parallelism guidance in `turbmom-run-result`. Record the exact verified SHA,
   PASS/DIFF/FAIL and the verifier’s ENV line in [verification.md](verification.md).
   Fix or revert a failed verification before using the result as evidence.
3. After every three merges, also re-run the unified scorecard verifier.
   Capture recurring process issues in [lessons.md](lessons.md).
   Notify the owner only for a verified groundbreaking result, in two sentences.
