---
name: turbmom-run-result
description: The end-to-end workflow for a turbmom research session producing Result NN (rule commit before solving, held-out tests, convergence, scorecard, verification, write-up, run report, report to parent). Use whenever your task is to test a rule or idea and write RNN.md.
---
# Producing Result NN

Run `date -u` at every phase boundary and keep the times for the run report.

0. **Orient (aim for 15 min or less).** Run the remote sync and assignment check in
   `reports/turbmom_ops/orchestration.md`. Confirm your reservation and assigned base. Read AGENTS.md, `reports/turbmom_session_brief.md`,
   `reports/turbmom_ops/lessons.md`, the result files your task names, and only the code they cite. Load
   `turbmom-env-setup`.
0b. **Paper first.** Find out what kind of run this is (see `orchestration.md#paper-first-the-research-loop`):
   - A **law test** must cite a derivation entry (DNN) that the judge rated SOUND. The frozen prediction is that
     entry's number and uncertainty. Do not re-tune it.
   - An **assumption test** names its ledger assumption. Report whether that assumption holds where tested, and do
     not claim anything about a law.

   On a failure, end the write-up with "Assumption that broke:" and the evidence. Never end with a new constant.
1. **Screen first** (`turbmom-quick-screen`) if the rule is new. A rule that fails a data-only or fast-mode screen
   can be reported in an hour instead of four.
2. **Rule commit (before any held-out solve).** In RNN.md write:
   - the rule;
   - each constant, and the designated case that fixes it;
   - the pass criteria;
   - the expected outcome per row, with reasoning;
   - which rows are not blind;
   - the held-out targets, with sources.

   Commit, check the remote, and push to your assigned branch if available. Then send the parent one message: "rule committed: <one line> <hash>".
3. **Code.** Add new ingredients as options; defaults stay unchanged. Add a test that the option-off path is
   bit-identical. Reuse `src/turbmom/{unify,sigma,bl,walljet,scorecard}.py`.
4. **Solve.** Write the validation script as `validation/turbmom_<topic>.py` writing a `.log`. Run independent
   pieces as parallel background jobs. Watch them with your runtime’s job controls and wait for their exit status.
   Every rate is solved at two resolutions and counts only if the two agree within 2%. Mixing layers: n 2401/4801
   plus Richardson extrapolation, never n 1201 alone. Log min/max of the last iterates for any solve that
   does not converge. Use at most 4 processes per session, within the CPU budget set by the parent. While
   jobs run, draft the RNN.md skeleton.
   Commit the logs as soon as they exist and push if available.
5. **Stop at the decisive answer (hard rule).** Declare one decisive criterion in the rule commit. Once it is
   answered:
   - **If it fails:** message the parent ("decisive fail: ..."). Let jobs that are already running finish,
     start NO new runs (no extra held-out tests, no scorecard, no diagnostics), write up and stop.
   - **If it passes:** run the full scorecard and the held-out set.
   The shared usage limit is the project's scarcest resource, so spend it only on open questions.
   **Accuracy guard:** the decisive number must itself be converged (two resolutions agreeing within 2%, or a
   stated bound that already settles the verdict) before you stop. A "screened negative" needs at least one solved
   confirmation of the screen. A screen alone is a prediction, not a result.
6. **Standard held-out set (after a decisive pass).** `from turbmom import heldout; out = heldout.run(model, row_cache=False)`
   (path `r52` models directly; other paths pass `solve_sym`/`solve_ml`). Print `out["lines"]` into your log; do not
   copy the definitions. On 4 cores this takes about 25 minutes, mostly in the round-jet g2 solve. It covers:
   - the round wake (`unify.symmetric(kind="round_wake")`, target S 0.27-0.68, round/plane wake 2.6-9.4);
   - the HCG round-jet profiles (`data/round_jet_hcg1994`);
   - the MRE wake stress shape (`data/plane_wake_moser1998`);
   - the Rogers & Moser mixing-layer growth (`data/mixing_layer_rogers_moser1994`).
7. **Scorecard (after a decisive pass).** `src/turbmom/scorecard.py`, `score(model, mode)`: add your model and run full mode if
   feasible, fast mode otherwise, and say which. For screening, `row_cache=True` re-solves only rows your new
   options act on (e.g. an option acting only on axisymmetric flows re-runs one job); the published table comes
   from a fresh run (no cache; verify_logs sets `UNIFY_FRESH=1`, which bypasses it). Also run
   `mode="full_mlconv"` for the grid-converged mixing-layer rows and print `SC.unconverged(res)`. Usage:
   `reports/turbmom_results/scorecard.md`.
8. **Accuracy and reproducibility (never traded for speed).**
   - Published numbers (RNN.md tables, scorecard.md) come from fresh runs. Row caches are for screening only.
   - Install from `requirements-turbmom.txt`. A change of pin is its own commit, with re-verification.
   - Targets come from the data READMEs (the source of truth). Do not copy a number from a skill or a prompt without
     checking the README.
   - Every validation script writes everything it reports to its `.log`. No number goes in RNN.md that is not in a log.
9. **Verify.** `python3 tools/verify_logs.py --jobs 3 validation/<your scripts>` (parallel, each script in its own temporary worktree; keep `--jobs 1` for scorecard scripts that already use every CPU) and, started at the same time in the background, `python3 -m pytest -q` must both
   pass.
10. **Write-up.** RNN.md: Question, Data, Rule (as committed), Results, Diagnosis, Verdict (met/missed per
   criterion). Put `Index line: ...` and, if the synthesis changes, `Findings bullet: ...` at the top. Do not edit the
   plan index or the findings file; the parent adds both at merge. End with "## Run report" from `reports/turbmom_ops/run_report_template.md`
   (measured minutes per phase, hiccups and their cost, speed-ups).
11. **Report.** Push to your branch, never main. If push is unavailable in a shared checkout, give the parent the local
    branch and commit SHA to publish. Report the verdict, key numbers, verification status, commit SHA and a
    three-line timing summary through your runtime’s parent messaging or final result.

Message the parent only at these milestones: rule committed, decisive fail, blocked (needs data or a decision),
final.
