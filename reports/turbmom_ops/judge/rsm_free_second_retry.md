JUDGE REPORT  mode=GATE  item=rsm_free_second second retry  commit=9d24c29 (branch claude/b1d-rsm-free-second-log; it has the retry, b1d-baseline-rsm does not)

VERDICT: FROZEN WITH LIMITS. Log by (D), a general form of (A), under ruling 3.
Reason: the new failures change the path, not the solution. Naming solves one at a time would need another ruling each time.

**RULINGS**

1. **The reading stands** (decides).
   - On your reported figures, every converged 25600 solve gives -4.174e-04. The committed log has start 2 reaching it unperturbed.
   - Limits: the starts already agree within 2.7e-10 on 12800 cells. Their agreement on 25600 shows repeatability from nearly the same state, not independent uniqueness. First-attempt failure is common here, not a rarity of start 1.

2. **Logging** (decides).
   - **(A)** is honest, but fails again at the next flow or grid.
   - **(B)** is honest, but discards a solution that exists.
   - **(C)** is rejected. Emulated AVX2 converged start 1 unperturbed from an AVX-512 12800 state, and now fails from its own. A class does not fix the path.
   - **(D)** is accepted:
     - One unconditional line covers every grid-sequence solve: a first attempt may fail from round-off, seeds 1 to 3 are then used, and the committed values files record what happened in the committed runs.
     - No retry prints its own line.
     - A computed yes/NO line per case states whether the two starts agree within the limits below, so a replay flags a NO.
     - "FAILED" still prints if all seeds fail.

3. **Merge without another ruling, for any flow, start or grid in `grid_sequence`, plane wake included, if all hold** (decides):
   - Equations, stopping test, seeds, perturbation size and grids are unchanged.
   - Both starts reach the same finest grid. Their largest node difference is at most 1e-8, the solver's own step test (`step < tol*10`). This replaces "the 1e-9 level".
   - S of the two starts agrees within 1e-8 at every common grid, and between the two classes.
   - For each retried flow and grid, at least one committed run converged unperturbed to that same S.
   - Statuses, orders and S changes match the committed log, except start 1's known "(grid solve failed)" and the lines that follow from it.
   - Values are kept for both classes under separate names, and the note lists every retry beside its result.
   - The final script replays on GitHub's runner.

   **It comes back if** any condition fails, all seeds fail, a status changes, or a solve outside `grid_sequence` (cold start, level, domain, ambient sweep, start comparison) fails or gets a retry.

4. **Runs now going** (decides).
   - They may be used as evidence and as the per-class values, if the later diff touches only printing and the note names their commit.
   - The log may not be rebuilt from the values files. These lack the residuals, positivity, cold-solve and level lines.
   - One fresh full run of the final script must make the log. The GitHub replay is the second full run; no third is needed.

**OTHER FINDINGS**
- limits: `OUT` has no class in its name, so a second class overwrites the first. `verify_logs` also restores the file after a replay. "What happened on this machine is in the values file" is therefore false on a replay.
- limits: `verify_logs` ignores differences below 0.1, so it cannot check S changes or node differences. Hence the computed line.
- limits: a retry newly appearing on a coarse grid will no longer fail a replay. The values files must be read at merge.
- minor: a solve record says "converged" even if the ambient sweep after it fails.
- minor: in the committed values, S of the two starts agrees within 1.4e-15 at every common grid in all four cases (my computation).

**MAY CLAIM:** the 25600 mixing-layer solution is reached repeatedly on both classes; the path depends on round-off; the mixing layer is unconverged.
**MAY NOT CLAIM:** grid convergence, a success rate, independent uniqueness, or a verified solver. "Free shear: not run, solver not verified" stands.

**NOT CHECKED:** the new runs (your figures, no committed log); the plane wake now running; GitHub's processor class; any solve or replay of my own. I read code, the page and committed logs only.
