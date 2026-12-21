# Standing brief for turbulent-momentum research sessions

Every session that works on the turbulent-momentum project follows this brief, in addition to its own task.

How to work, what to stop for and what a report must contain are in `AGENTS.md`, "How to work".

## Goal (the owner's conviction, which governs the work)

One fundamental principle predicts momentum transport in wall flows, jets and wakes: one law with one small set of constants, fitted once on calibration flows declared before the fit and then frozen, one code path applied identically to every flow (owner decision 2026-12-18, replacing the zero-constant goal of 2026-12-16; see [goal.md](turbmom_ops/goal.md)). A derived number is still preferred to a fitted one. No flow-class switches, no per-class options, no validity windows. We are looking for a principle, not another turbulence model: keep every rule as short as possible. A failing row is evidence about missing physics, not a boundary to draw.

## Lines (adopted 2026-12-11)

The project runs several research lines on different foundations (`reports/turbmom_ops/lines.md`). The goal above is
unchanged; what counts as done and as impossible is in `reports/turbmom_ops/goal.md`. Check every idea against
`reports/turbmom_ops/requirements.md` before spending time on it. Exploration belongs in your line's sketch lane
(screen-grade numbers, never evidence); everything below applies in the claim lane.

## Read first

- `reports/Turbulent momentum transport findings.md` (the short synthesis).
- `reports/Turbulent momentum transport plan.md` (current state, framing, data, and the index of results).
- The result files your task names, in `reports/turbmom_results/RNN.md`, and the code and scripts they cite.
- Set up `.venv` if it is missing: `python -m venv .venv && .venv/bin/pip install -r requirements-turbmom.txt` (pinned versions; published numbers come from these).

## Method

- Write the rule, its constants, its designated calibration case and the pass criteria into your result file, and commit it, BEFORE solving any held-out case. A later change is an amendment: disclosed, made before the runs it affects, and judged before their numbers count.
- At most the new constants your task allows, each fixed on one designated case declared in advance.
- (Owner, 2026-12-21: one dimension at a time. The 1-D set is scored with the verified 1-D solver, and SU2 scores rows from the 2-D stage on; see `benchmark_1d_design.md` section 20.) Solver of record and dimensions (owner, 2026-12-18): SU2 scores every row; the in-house solvers and the shared scorecard below are screens and cross-checks. A claimed rule is written once as a tensor closure and run in 1-D, 2-D and 3-D; a multi-D run of a flow that is 1-D on average must reproduce the 1-D answer (requirement R11). Until the rows are re-set in SU2, the bar is the in-house reading and is labelled so.
- Bar convention for boundary layers (benchmark v6): the APG inflow clip (scorecard option `apg_clip`, Result 115) is on for every column that has an APG solver. It is off by default, so a candidate scored for the bar names it.
- New ingredients go behind options; defaults stay unchanged. Reuse the shared solvers and their numerical fixes (Results 50, 52, 53: `src/turbmom/sigma.py`, `unify.py`, the shelf-free wall-jet march).
- Check grid and step convergence of every number you report, including numbers taken from the shared scorecard: its `full` settings are not a convergence guarantee (the adverse-gradient march needs dx 0.0025, the mixing layers n 2401/4801).
- Score every unification rule with the shared harness `src/turbmom/scorecard.py` (74 rows; `score(model, mode)`; a model is a name or a dict of `sigma.py` options). Use `mode="fast"` for screening ideas in minutes and `mode="full"` for the published table. Usage and the current table: `reports/turbmom_results/scorecard.md`.
- Screen a candidate rule cheaply before committing it where you can (closed-form similarity solutions, data-only checks as in Results 56, 58, 60), and report the screen.
- Honest reporting: negative and mixed results are written up as such.

## Deliverables

- `validation/turbmom_<topic>.py` with its `.log` (and `.json` if useful).
- Your result as a NEW file `reports/turbmom_results/RNN.md` (heading `# Result NN: ...`; sections Data / Rule fixed before solving / results table / Verdict). Include an index line and, when relevant, a findings bullet in the result file. The parent updates the plan and findings at integration.
- Before reporting: run `python tools/verify_logs.py --jobs 3 validation/turbmom_<topic>*.py` and, at the same time in the background, `python -m pytest -q`; both must pass.
- Parent-side policy (owner instruction): the parent merges a finished result to main at once and re-runs verify_logs in the background; if a re-check fails, the result is fixed afterwards. Sessions still run verify_logs on their own scripts before reporting.
- Include the commit trailer lines supplied by the task, if any. No model identifiers in files or commits.
- Push only to the branch your task names, never to main.
- Report the rule, verdict, headline numbers, verification status and commit SHA to your parent using the runtime’s messaging or final result. Leave the branch and latest commit in the handoff if a usage limit interrupts the work.

## Run report and process rules (self-improving loop; required from Result 62)
- Record `date -u` at each phase boundary. End RNN.md with a "## Run report" section filled from
  reports/turbmom_ops/run_report_template.md: measured minutes per phase, compute minutes per script, waiting and
  rework time, each hiccup with its cost and how to prevent it, and concrete speed-ups for the next session. Include a
  three-line timing summary in the report to the parent.
- Read reports/turbmom_ops/lessons.md during orientation and follow it. The parent updates it after every run.
- Commit each phase (rule, scripts, logs, write-up) and push to the assigned branch when available, so the work can be resumed from a known commit.
- Wait for background jobs to finish and collect their exit status before ending the turn.
- Do not edit the plan index (reports/Turbulent momentum transport plan.md). Put your one-line index entry at the
  top of RNN.md as "Index line: ..."; the parent adds it at merge.
- Report every rate at two resolutions; a row counts only if they agree within 2%.
- Score the standard held-out set (round wake, HCG round-jet profiles, MRE wake stress shape, Rogers & Moser
  mixing-layer growth) after the decisive criterion passes, using `src/turbmom/heldout.py`.

## Message economy (owner setting, 2026-12-13)

Message the parent, a lead or the owner only when the receiver must act or decide; one message per event, at most about
120 words (commit SHA, verdict line, the ask). Everything else goes in files on your branch. Full text:
`reports/turbmom_ops/lines.md`.
