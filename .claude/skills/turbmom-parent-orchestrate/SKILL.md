---
name: turbmom-parent-orchestrate
description: For the coordinator session of the turbmom project - launching and briefing helper sessions, watching them without polling, calling the judge and the other agents, merging to main, and what to tell the owner. Use whenever you coordinate other sessions.
---
# Coordinating

You own `main`, CI, the benchmark, the sealed sets, verification and the scoreboard. You may propose physics, but you
never judge it. Procedures are in `reports/turbmom_ops/orchestration.md`, roles in `reports/turbmom_ops/lines.md`,
models and limits in `AGENTS.md`, the whole process as a picture in `reports/turbmom_ops/process/README.md` (check it daily: skill `turbmom-process-map`). This skill covers only running the sessions.

## Do it yourself or hand it off
Do it here when the inputs are already committed and the work is a short script or a check. Use a subagent for
independent reading or judging. For new ideas run an idea round (`turbmom-idea-round`): never brief one agent to make ideas and kill them. Use a helper session for long solves or a separable build. Screen an idea
(`turbmom-quick-screen`) before giving it a session.

## Launch a helper
- Introduce a colleague, don't issue an order: name, field, character, why the problem matters, whom to work with (`reports/turbmom_ops/roster.md`). Choose a field
  that fits the problem, and for a hard one add a second colleague from a different field. Ask what they think, answer objections, and name them when you use their work.
- `create_session` with `source_url`, `source_revision` (a pushed commit), `outcome_branch`, `permission_mode: auto` and
  the exact model ID (current Sonnet, or current Opus for a hard problem in layer 2). After its first turn, check `last_served_model`.
- Put the whole task in the prompt: the goal and why it matters, the files that govern it, what is frozen, what is out of
  scope, the CPU budget, what "done" looks like, and when to report. Say what is known, with numbers. Leave the method
  to the helper unless a method is frozen.
- Say in the prompt that the coordinator decides for it (`AGENTS.md`, Working rules) and which `claude/` branches it may create and push to, so
  that nobody has to approve them later. New work on a new branch goes to a new session with that `outcome_branch`: a running session may
  accept no other branch than its own, and a relayed approval may not count there.
- State its layer (2) and whether the job may be split into sessions of its own (`AGENTS.md`, Nested sessions).
- For long runs, tell it to use `tools/run_resumable.sh` and to keep a background watch: an idle session loses its
  processes.

## While it runs
- Helpers message you at a milestone, when blocked, and when done. Do not poll or sleep; the heartbeat catches stalls.
- Message a helper only with a decision or a fact it needs now. Long conditions go in a committed file.
- Before saying a run is alive, check its last push or its process.
- A usage limit is shared by all sessions. After it resets, resume whoever stopped mid-task.
- Archive a session once its work is merged, its machine holds nothing unpushed (archiving wipes it) and its line is in the ledger (`tried/ideas.jsonl`).

## Merge
Follow "Integrate and verify" in `orchestration.md`. Read solver changes yourself before merging. After a helper reports
success, check the claim against its log or commit before repeating it to the owner.

## Tell the owner
A verified result that moves a score, a blocked state, a decision only they can make, or a recommended change of
direction. Say it plainly and give a recommendation. Keep `reports/turbmom_ops/RESTART.md` good enough for a fresh
coordinator to start from: current state, work in flight, what is owed. Move old entries to `RESTART_history.md`.
