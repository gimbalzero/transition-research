---
name: turbmom-parent-orchestrate
description: Coordinate turbulent momentum research in Codex using scoped subagents, isolated worktrees, cross-runtime handoffs, integration and replay verification.
---
# Codex parent orchestration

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
- Use a separately assigned Cloud task for work that needs an independent
  checkout or a lifecycle separate from the parent thread. Start it from the
  pushed revision containing the instructions and give it the same handoff
  fields. Use GitHub to exchange results with Claude across environments.
  Follow the shared runbook for integration and replay.
