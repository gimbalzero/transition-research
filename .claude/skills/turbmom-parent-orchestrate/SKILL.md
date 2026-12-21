---
name: turbmom-parent-orchestrate
description: For the parent (orchestrating) session in either runtime (Claude Code or Codex) - launching research child sessions or subagents, the launch prompt template, monitoring without polling, resuming after usage limits, merging results to main, background verification, and the self-improving timing loop. Use whenever you coordinate other sessions.
---
# Parent orchestration (shared by Claude Code and Codex; one file, byte-identical in both runtimes)

The policy is in `reports/turbmom_ops/orchestration.md` (sync, assignment, discriminator → freeze → judge gate →
run → judge audit, integration, replay). This skill holds the runtime-specific steps. Use the section for the
runtime you are in; do not delete the other.

## You are the coordinator (lines adopted 2026-12-11; helper sessions and the test ladder 2026-12-16)

Read `reports/turbmom_ops/lines.md` first. You own `main`, CI, the benchmark, the vaults, verification, the judge
and the scoreboard. Since 2026-12-16 you may propose physics yourself, through helper sessions (one job each) and
never as your own judge: every derivation, gate and audit goes to `turbmom-judge`. Each rule has a constants registry
(`reports/turbmom_ops/constants/<rule>.json`, `python tools/constants.py --write`) and climbs the test ladder in
`lines.md` against its textbook baseline. If a standing line is re-opened, its lead is a rotated session that follows
`turbmom-line-lead`. Your recurring duties: merge shared facts from every line the day they are reported; record each
judged attempt in `reports/turbmom_ops/lines.json` and regenerate the scoreboard (`python tools/lines.py --write`); run the novelty loop (a `turbmom-prior-art` rating before an idea is worked on and after a
conclusion; `reports/turbmom_ops/novelty.json`, then `python tools/novelty.py --write`);
run `turbmom-prior-art` before a derivation or audition and `turbmom-scout` when a new foundation is wanted;
run `turbmom-inventor` on a named blocker, and `turbmom-referee` after every big judge call (bar move, derivation pass
before a freeze, PASS row, a line killed) before acting on it;
write the strategy review at every second heartbeat and tell the owner when nothing has moved for two reviews. The
steps are in `reports/turbmom_ops/orchestration.md` under "Lines, scout and strategy review".

Owner decisions of 2026-12-18: the goal is one small set of constants fitted once on declared calibration flows,
then frozen and checked continuously (`reports/turbmom_ops/goal.md`); (Owner, 2026-12-21: one dimension at a time. The 1-D set is scored with the verified 1-D solver, and SU2 scores rows from the 2-D stage on; see `benchmark_1d_design.md` section 20.) SU2 is the solver of record for every row and
the in-house solvers are screens and cross-checks; every rule and row runs in 1-D, 2-D and 3-D with the
dimension-consistency check (requirement R11; orchestration.md, "Solver of record and dimensions"); the
different-model-family second opinion is removed (an N3/N4 novelty item needs a second, independent prior-art run).

When the architecture changes (a rule, lane, role, exam, scoring convention, a line's status, the bar), update every
document that describes it in the same change: the checklist is in
`reports/turbmom_ops/orchestration.md` under "When the architecture changes" (owner setting, 2026-12-13).

## Project agents (both runtimes)
The same agents exist in both runtimes, generated from one source: `.claude/agents/<name>.md` (Claude Code) and
`.codex/agents/<name>.toml` (Codex; written by `python tools/sync_agents.py`, never edited by hand). Their
instructions are byte-identical. Agents: `turbmom-discriminator` (DESIGN/HUNT), `turbmom-judge` (GATE/AUDIT),
`turbmom-researcher` (one assigned result), `turbmom-screener` (read-only screen), `turbmom-verifier`
(independent replay). After editing any agent or skill, run `python tools/sync_agents.py` and
`python tools/check_agent_setup.py`; CI fails on any difference.

## Claude Code runtime
Read `reports/turbmom_ops/orchestration.md` for the shared assignment, handoff, integration and replay workflow.

## Launch
- Models: follow "Models" in `AGENTS.md`. Pass the exact current Sonnet ID to `create_session`, and after the first
  turn check `last_served_model` with `get_session`. The project agents carry their family in their front matter (judge
  and referee `opus`, the rest `sonnet`); do not override it without the owner's yes.
- At most three helper sessions run at once (owner, 2026-12-20). A paused session counts.
- Fetch and check for overlapping assignments using the shared runbook. Publish the reservation before launch.
  With `create_session`, set `source_url` to the repo and `source_revision` to the pushed assignment SHA. Set
  `outcome_branch` to the assigned branch (`research/turbmom-rNN` for a new numbered result),
  tags `["turbmom","unify"]`, and `permission_mode auto`.
- Prompt template, kept short; the skills carry the method:
  "You are a research session ... Load the `turbmom-run-result` skill and follow it. Read RNN.md (the files that
  matter). CONTEXT: <what the last result established, with numbers>. TASK: Result NN: <rule or idea>, <the declared
  diagnostics>, <the required held-out tests>. Report to session <parent id>."
- Archive each child (`archive_session`) as soon as its work is merged or its branch holds everything: finished
  sessions wake after stalls and re-write their caches. Usage limits are shared across the account, so more children
  stall each other.
- Give the whole task in the launch prompt: goal, governing files, what is frozen, what is out of scope, the compute
  budget, and when to report. A helper cannot take a new task by message; that needs a new session.
- Screen ideas yourself first (`turbmom-quick-screen`). Do not launch a session for a rule that fails a data-only
  screen.

## Monitor (no long sleeps or scheduled 30-40 min wake-ups; the owner forbids them)
- Children report at milestones: rule committed, decisive fail, blocked, final. Their messages wake you.
- Session rotation (owner setting, 2026-12-13; `reports/turbmom_ops/lines.md`): check each lead's context with
  `get_session` at every heartbeat; rotate it (HANDOVER SHA, archive, fresh session on the same branch) above about
  150k tokens, after every third outcome, or when the owner asks. Archive a benched line's session. Keep `RESTART.md`
  good enough that the owner can start a fresh coordinator from it.
- Message economy (owner setting, 2026-12-13; `reports/turbmom_ops/lines.md`): message a lead or child only with a
  ruling or a fact it needs now, in at most about 120 words; long conditions go in a file on main and the message
  points to it. Do not acknowledge reports that need no decision. Tell the owner only what the heartbeat rule lists.
- For local jobs, use Bash `run_in_background` with a command that exits when the job is done, or Monitor with a
  bounded loop.
- Check children (`list_sessions children=true`; `get_session`) whenever a usage limit resets. Resume any child
  that is idle but unfinished with `send_message` ("refresh remote, confirm the assigned branch, then continue").

## Integrate

Use the shared runbook's integration steps. Review child changes to shared
solvers with the available code-review skill. Archive finished child sessions
after their branches have been integrated and record their timing in the ledger.

## Codex runtime
Read `reports/turbmom_ops/orchestration.md` and follow the shared workflow.
The terminal, app and hosted Codex can expose different agent controls.
Use the controls available in the current session.

- Run or delegate a cheap screen before assigning full solves. Where custom
  project agents are supported, use `turbmom_screener` for a read-only screen,
  `turbmom_researcher` for a result, and `turbmom_verifier` for independent
  replay. On a surface with built-in subagents, give them the same roles and
  the relevant skill paths. With a single agent, run the same steps serially.
- Fetch and check for overlapping assignments using the shared runbook. Publish the reservation to
  `research/turbmom-rNN` for a new numbered result before starting a worker.
- Create a separate worktree for each writing worker in a shared checkout.
  Pass its absolute path explicitly. A child starts from the same workspace
  unless the runtime gives it a different checkout. Put verification in
  another clean worktree pinned to the commit being verified.
- Give the worker its result ID, base SHA, branch, worktree, relevant result
  files, proposed rule, decisive criterion, held-out data and CPU budget.
  Ask for rule-commit, blocker, decisive-failure and final status updates.
  Wait for completion using the session’s agent tools. Resume interrupted
  work from the latest checkpoint after refreshing remote state and confirming the assignment.
- Long runs (over about 15 min) are started and restarted only through `tools/run_resumable.sh`; the brief tells the
  owning session to call it from a watch loop and on every wake (orchestration.md, "Long runs resume"; owner decision
  2026-12-15).
- Use a separately assigned Cloud task for work that needs an independent
  checkout or a lifecycle separate from the parent thread. Start it from the
  pushed revision containing the instructions and give it the same handoff
  fields. Use GitHub to exchange results with Claude across environments.
  Follow the shared runbook for integration and replay.
