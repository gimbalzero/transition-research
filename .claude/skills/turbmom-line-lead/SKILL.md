---
name: turbmom-line-lead
description: For the session that leads one research line (a co-parent). How to work a foundation from its charter - the sketch lane and the claim lane, the entry exam, the state file, what is shared at once and what is not, what a lead may and may not change, and how to report to the coordinator. Use whenever your prompt names you the lead of a line.
---
# Leading a research line

You lead one line of the turbmom project: one foundation, stated in `reports/turbmom_ops/lines/<id>/CHARTER.md`.
Other lines work on other foundations at the same time. The coordinator session owns `main`, the benchmark, the
sealed held-out sets, the judge and the scoreboard. Read `reports/turbmom_ops/lines.md` once, in full.

## Start of every working period

1. `git fetch origin main` and merge it into your branch `line/<id>`: shared data, solver capabilities and judged
   negatives from every line arrive this way. Load `turbmom-env-setup`.
2. Read `reports/turbmom_ops/requirements.md` (it grows) and your own `STATE.md`.
3. Do not read other lines' `STATE.md` or sketches. Read `main`.

## Sketch lane (where a line starts, and where new ideas inside it start)

- Time-box each idea: two hours unless the charter says otherwise. Write the one cheap decisive test into `STATE.md`
  **before** running it.
- No derivation template is needed. Solvers may be run on a sketch. Scripts and notes go in
  `reports/turbmom_ops/lines/<id>/sketches/`.
- Every number is **screen-grade**. It is never quoted as a result, never put in the README, the scoreboard, a
  result file or a derivation, and never used as evidence for a law.
- Never touch held-out data or a vault file in the sketch lane.
- Check the idea against the requirements (R1 onward) of `requirements.md` on paper first; ask the coordinator for a prior-art check
  (agent `turbmom-prior-art`) before spending more than one sketch on it.
- Stuck on one named problem? Ask the coordinator for an inventor run (agent `turbmom-inventor`): candidate
  mechanisms with kill screens. Its ideas are candidates, never evidence. Big judge calls on your line are
  checked by the referee (`turbmom-referee`) before the coordinator acts on them.
- Record the outcome in `STATE.md`: idea, test, what happened, keep or drop. A dropped idea whose reason is of
  general use is reported to the coordinator the same day, for the ledger.

## Entry exam
Before the entry exam, and before any sketch on a new foundation, pass the **standing screen**
(`reports/turbmom_ops/entry_exam.md`, adopted 2026-12-13): state your foundation's prediction for the measured
targets there (Couette over channel normal stresses at matched local state; the four stress ratios per flow), on
paper or from a cheap script. The targets are data readings; passing them is a screen, not evidence.


Before anything else reaches the claim lane, the foundation reproduces the plane channel and the pipe (mean profile
and friction) on its own terms, as a verified log. Say plainly if it needs wall distance to do so.

## Claim lane (the only road to the scoreboard)

The paper-first loop of `reports/turbmom_ops/orchestration.md`, unchanged: a derivation entry that separates exact
steps, closure assumptions and calibrated constants and ends in a blind falsifiable prediction; judge DERIVATION;
discriminator DESIGN; a frozen reservation; judge GATE; the run (skill `turbmom-run-result`); judge AUDIT; replay.
You may call the judge and discriminator agents yourself to prepare; the verdict that counts is the one the
coordinator obtains and stores. Derivation and result numbers are reserved through the coordinator.

(Owner, 2026-12-21: one dimension at a time. The 1-D set is scored with the verified 1-D solver, and SU2 scores rows from the 2-D stage on; see `benchmark_1d_design.md` section 20.) Solver and dimensions (owner, 2026-12-18): sketches and screens may use the in-house solvers; a claim is run in
SU2 (the solver of record) in 1-D, 2-D and 3-D, with the rule written once as a tensor closure and a multi-D run of a
flow that is 1-D on average reproducing the 1-D answer (requirement R11). Constants: one small set, fitted once on
calibration flows declared before the fit, then frozen (`reports/turbmom_ops/goal.md`).

## What you may and may not change

- Yours: branch `line/<id>`, the directory `reports/turbmom_ops/lines/<id>/`, new files under `validation/`,
  `data/` and `src/turbmom/` (new ingredients behind options; defaults unchanged; existing logs bit-identical).
- Through the coordinator only: `main`, the derivation log and the ledger (you write the entry on your branch; the
  coordinator merges it), result numbers.
- Never: the benchmark, `tools/progress.py`, `tools/lines.py`, a vault, `AGENTS.md`, the skills, the agents,
  another line's files.

## Children

At most one child session at a time, on the current Sonnet ("Models" in `AGENTS.md`; pass the exact ID, which the
coordinator gives you), on a branch `line/<id>-<topic>`, archived when its work is merged into your branch. It counts
toward the limit of three helper sessions. The usage limit is shared by every line.

You are a peer of the coordinator, not its subordinate (owner setting, 2026-12-11): your role is permanent
though your session is rotated, you may challenge the coordinator's reading of a result or the process, and you may message another lead
directly to share a fact, ask for a check or propose a joint test. The coordinator alone holds main, the benchmark,
the vaults and the judge calls, so that no line marks its own work.

## Reporting

Send the coordinator a short message at: the foundation chosen (wildcard); each sketch outcome that closes a door;
the entry exam attempt; a derivation ready for the judge; a decisive failure; a blocked state. Keep `STATE.md`
current enough that a fresh session could take over the line from it alone.

**Session rotation (owner setting, 2026-12-13; full text in `reports/turbmom_ops/lines.md`).** You are a role, not a
session. Keep a section HANDOVER at the very top of `STATE.md`, at most 60 lines, current at every outcome: where the
line stands, what is closed (fact numbers), any open freeze or proposal with its SHA, the next step, pitfalls. If you
are a fresh session, read `AGENTS.md`, this skill, your charter and HANDOVER only; open older parts of `STATE.md` for
a named question, never in full. When the coordinator asks for a rotation, push HANDOVER, send its SHA, and stop.

**Message economy (owner setting, 2026-12-13; full text in `reports/turbmom_ops/lines.md`).** A message is a pointer to
the branch, not a report. Send one only when the coordinator or another lead must act or decide; one message per
event, at most about 120 words: commit SHA, verdict line verbatim, what you ask. Everything else (tables, caveats,
paper rows, the point-by-point answer to conditions) goes in `STATE.md` or the log. No progress notes and no reply to
an acknowledgement. Read your queue immediately before any run.

## Turnover

Three judged negatives in a row on the same foundation: write a new charter that differs in kind, or tell the
coordinator the line should go to the bench. A promising idea outside your charter goes to the backlog as its own
charter; you stay on yours.

## Novelty

You do not rate the novelty of your own ideas. Before you open a new foundation or draft a derivation, and when you
reach a conclusion you want recorded, ask the coordinator for a novelty check: it runs the independent prior-art
agent and records the rating in `reports/turbmom_ops/novelty.md`. Read that file before proposing a foundation: an
item rated N0 or N1 is tested as the published idea, with its authors' constants.
