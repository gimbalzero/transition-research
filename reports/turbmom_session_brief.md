# Standing brief for turbulent-momentum research sessions

Every session that works on the turbulent-momentum project follows this brief, in addition to its own task.

## Goal (the owner's conviction, which governs the work)

One fundamental principle predicts momentum transport in wall flows, jets and wakes: one law, one constant set, one code path applied identically to every flow. No flow-class switches, no per-class options, no validity windows. We are looking for a principle, not another turbulence model: keep every rule as short as possible. A failing row is evidence about missing physics, not a boundary to draw.

## Read first

- `reports/Turbulent momentum transport findings.md` (the short synthesis).
- `reports/Turbulent momentum transport plan.md` (current state, framing, data, and the index of results).
- The result files your task names, in `reports/turbmom_results/RNN.md`, and the code and scripts they cite.
- Set up `.venv` if it is missing: `python -m venv .venv && .venv/bin/pip install numpy scipy sympy matplotlib pytest`.

## Method

- Write the rule, its constants, its designated calibration case and the pass criteria into your result file, and commit it, BEFORE solving any held-out case. Later changes are disclosed amendments.
- At most the new constants your task allows, each fixed on one designated case declared in advance.
- New ingredients go behind options; defaults stay unchanged. Reuse the shared solvers and their numerical fixes (Results 50, 52, 53: `src/turbmom/sigma.py`, `unify.py`, the shelf-free wall-jet march).
- Check grid and step convergence of every number you report.
- Score every unification rule with the shared harness `src/turbmom/scorecard.py` (74 rows; `score(model, mode)`; a model is a name or a dict of `sigma.py` options). Use `mode="fast"` for screening ideas in minutes and `mode="full"` for the published table. Usage and the current table: `reports/turbmom_results/scorecard.md`.
- Screen a candidate rule cheaply before committing it where you can (closed-form similarity solutions, data-only checks as in Results 56, 58, 60), and report the screen.
- Honest reporting: negative and mixed results are written up as such.

## Deliverables

- `validation/turbmom_<topic>.py` with its `.log` (and `.json` if useful).
- Your result as a NEW file `reports/turbmom_results/RNN.md` (heading `# Result NN: ...`; sections Data / Rule fixed before solving / results table / Verdict). Do not append results to the plan file; add one index line to the plan's "Results" list and, if the verdict changes the synthesis, one bullet to the findings file.
- Before reporting: run `python tools/verify_logs.py validation/turbmom_<topic>.py` and `python -m pytest -q`; both must pass.
- Parent-side policy (owner instruction): the parent merges a finished result to main at once and re-runs verify_logs in the background; if a re-check fails, the result is fixed afterwards. Sessions still run verify_logs on their own scripts before reporting.
- Commit messages end with exactly the trailer lines your task gives. No model identifiers in files or commits.
- Push only to the branch your task names, never to main.
- When finished, send a short summary (rule, verdict, headline numbers, commit hashes) to your parent session with `send_message` (session_id "@parent"). If you hit a usage limit, resume when it resets and finish.
