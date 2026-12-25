---
name: turbmom-troubleshooting
description: Known errors and their fixes in this project (environment, solvers, git merges, sessions, verification, data access). Read before debugging anything that fails.
---
# Known problems and fixes

**A solver gives a wrong, odd or patchy answer and the cause is not in the table:** use the two-code sweep in
`reports/turbmom_ops/lessons.md`, "Finding solver bugs". Compare laminar or turbulent state first, then numbers.

| Symptom | Cause | Fix |
|---|---|---|
| A call was refused: `Closed file: ... (group "...")` | a project hook keeps scores, sealed files and held-back data from sessions that aren't cleared | don't work around it. A broad search: narrow the path, or list file names only (`grep -rl`, Grep without content). Task needs the file: ask your lead or the coordinator, who decides on a clearance (`.claude/hooks/README.md`); never write your own |
| A push was refused: `Not pushed: tools/check_repo.py fails` | a hook runs `tools/check_repo.py` before `git push` | fix what the message names (all of it: `python tools/check_repo.py`), commit, then push again as its own command |
| `check_repo` fails on "inputs" for old logs in a fresh session | the clone is shallow, so commit order can't be read | `git fetch --unshallow origin`, then run it again (found by Birgit and Dragan) |
| A hook warns that it broke, or that a push went on unchecked | hooks let the call through when they fail or run out of time | the check did not happen: do it by hand (`python tools/check_repo.py`; keep to the closed list in `.claude/hooks/closed_files.json`) and send the warning, word for word, to the lead of tools. A hook that wrongly stops work: `touch .claude/hooks.off`, tell your lead, delete it afterwards |
| `ModuleNotFoundError: scipy` after a restart | container restart dropped packages | `turbmom-env-setup` step 1 |
| Tests or solves very slow | multithreaded BLAS on small matrices | `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` |
| A long run is gone after a restart or an idle spell | container restart kills processes (files survive) | `tools/run_resumable.sh` with the same arguments: it resumes exactly from the checkpoint (orchestration.md, "Long runs resume") |
| Cloud container restarts about 5 min after each turn ends, killing a long run | an idle session's container is reclaimed | keep a harness-tracked background command running (Bash `run_in_background`, e.g. `while pgrep -f <driver> >/dev/null; do sleep 60; done`, timeout up to 2 h; re-arm when it exits), and checkpoint on a wall-clock timer (e.g. 120 s) so a restart loses little |
| Launcher says `alive` but nothing progresses | the pid is a zombie, or the run hung after a worker was OOM-killed | the launcher treats zombies as dead; for a hang, kill the run's process group (`kill -- -PID`) and call the launcher again; lower NWORK |
| verify_logs DIFF on a wall-jet number (e.g. edge/y1/2 1.33 vs 1.75) | march not step-converged, so the number depends on the machine (Result 53) | report two step sizes; do not count unconverged rows |
| verify_logs DIFF, same numbers but different line count | log format changed, not the science | regenerate the log and say so in the commit |
| Merge conflict in `src/turbmom/sigma.py` or another shared solver | two results added option branches | keep both branches (each behind its own option); test the import and run pytest |
| Round jet does not converge (alternates) | production site jumps between two peaks of tau dU/dr | take tau_o at max of r tau dU/dr (Result 60) |
| Mixing-layer rate drifts with the grid | the eddy length goes to zero at the fronts | grid-converge (n 1201 vs 2401); Result 52's r = 0.6 row was 0.051, not in range |
| Scorecard value differs from a published result | different machine or step size | rerun with the published cfg; flag it as machine-dependent |
| Started verification in a conflicted tree | merge markers left in the tree | `git diff --name-only --diff-filter=U` must be empty before running anything |
| Fetched PDF arrives as raw bytes | the web-fetch agent cannot decode PDFs | save the file, then run `pdftotext -layout` locally in an isolated directory |
| numpy bools saved as 0.0/1.0 in json | `json.dump(default=float)` | cast flags with `bool()` before dumping |
| Every child "failed" at once | the shared 5-hour usage limit (the error says "resets HH:MM") | resume each one that stopped mid-task after the reset |
| Picard similarity solve cycles near a range edge | an iterate oscillates between two states | log the bounds of the cycle; try relax 0.2 inside the main pool |
| Uncommitted edits in validation/ vanished | verify_logs runs `git checkout -- validation/` to restore the files scripts rewrite | commit before verifying, or verify in a separate worktree |
| Numbers drift after a fresh container install | unpinned packages | install from requirements-turbmom.txt; compare with the ENV line in verification.md |
| CI `gate` red, a test fails only in CI with a last-digit difference | an exact `==` against a constant frozen on another CPU | compare across machines with relative 1e-12; exact only within one process (reports/turbmom_ops/ci.md) |
| CI `integrity` fails | a hard rule (missing .log, data README, model id, ledger name) or a stale derived file | run `python tools/check_repo.py` locally; regenerate with `tools/progress.py --write` / `tools/blame.py --write` |
| CI run on your branch shows only `plan` and `gate` | the commit is already on main, or the push changed docs only | expected (reports/turbmom_ops/ci.md) |
| `Factor is exactly singular` from the fast linear solver, or a NaN or absurd ν̃ state from the default one | the outer iteration diverged (SA cb2 source at a large momentum CFL, on some rounding paths), not a singular matrix | use `solve(guard=...)` (on by default with `rans2d_fast.install`); it resets to the best iterate or raises. See reports/turbmom_ops/rans2d.md, Robustness |
| A 2-D channel (rans2d / rans2d_curv, k-omega or SA) reaches the iteration cap with a wrong C_f on another machine, while the committed log converged | Anderson mixing started at iteration 0 from a uniform state: its extrapolation proposes negative k / omega, `set_state` clips them, and convergence then depends on the rounding path | start Anderson after the transient (`anderson_start=400` in the channel scripts); check with `TURBMOM_PERTURB_SEED=1..5`. See reports/turbmom_ops/infra_rans2d_channel_ci.md |
