# Judge report (verbatim): constants registry, re-audit at 4aff178

Stored as returned by the judge on 2026-12-16. The first audit is [error_size_and_registry_audit.md](error_size_and_registry_audit.md).

JUDGE REPORT  mode=AUDIT (re-audit of an instrument)  item=constants registry (principle)  commit=4aff1786d9152a9b5d2746e18111031300e0ce2d
VERDICT: UPHELD WITH LIMITS
The registry now catches each of my earlier counter-examples. It still does not cover the code that actually produced the bar's Principle numbers, and the static guard can be bypassed. So goal.md's "covers every function on the rule's scored path ... registers each number by its place" says more than the tool checks.

What I ran: `constants.py --check` passes. pytest tests/test_constants_registry.py: 17 passed. `--sites` lists 123 sites with no errors. I did all edits in a scratch clone under /tmp, which I have since removed.

EARLIER COUNTER-EXAMPLES, RE-RUN
- A second `0.5 * second` in sigma.length is caught.
- kappa 0.41 in principle.py is caught: CONST value mismatch plus site errors. q 0.36 is caught too.
- A literal in a new sigma helper called from length is caught.
- A derived entry with the root commit and README.md as judge report is rejected.

FINDINGS (most serious first)
1. **Recorder exclusions are active in the runs that produced the bar.** Exclusions 5, 23, 38 and 39 (`lr is not None`) and not_scanned numerics._Loop give the reason "never active in a scored run". That is false. validation/turbmom_r106_common.py:171 calls `NUM.reset(... record=True ...)`, and that is the path the Principle's R106/R109/R113 values came from. I inserted `nut = 0.5 * nut` under `if lr is not None:` in sigma.march (after line 981), and the check still passed. The recorder's at_cap and spread output also feeds R106's CONVERGED labels, which decide whether a cell counts on the bar.
2. **The static call check has holes.** `_resolve_call` reads only module-level relative imports. A function-local `from .walljet import ym_interp` followed by a call inside sigma.length passed the check; the same call through a module-level import was caught. sigma.march already uses a function-local import at line 1022. Calls through globals()/getattr also pass. A new function called from the harness also passes: I added `SG.post(...)` in scorecard._job (parallel branch) with `0.7 * x` inside it. The static check does not start from the harness, and the trace is re-run only by hand.
3. **The trace is stale and not the path the bar ran.**
   - principle_path.json was traced at 5dfa0e7 with sigma sha ce66823e…. sigma.py at HEAD is 7005da5c… (037ffb1 changed sigma.length after the trace). The check stores the sha but never compares it.
   - The trace runs FAST cfg on src/turbmom only. It does not run the FULL cfg, record=True, the cap multipliers, or the validation/ post-processing (R106/R113 Vf combination, e.g. value = R2y + R2x − B; the 2% and 0.1% thresholds) that decide the Principle's cells.
   - Neither the registry nor constants.md says that the separated family has no Principle solver (those rows count as failed).
4. **Harness numbers that change the score are outside the registry, and the stated reason for leaving them out is false.**
   - The free-shear rows run with `umin_rel=1e-2`, set in scorecard._job (not scanned). The registry entry records 1e-6. R113.md:390 shows the floor moves the Principle's mix0 from 0.0769 to 0.0577.
   - The reason "the same code and numbers for every model" is false. The wall-jet inflow differs between path r52 and sigma (scorecard.py:507 vs 518). KKH k-ω uses iters=40000, tol=1e-9. S-A runs through _job_ext.
5. **Numbers can be built without any literal.** `/(1 + 1)`, `float("0.5")`, `np.log(np.e)/np.sqrt(np.pi)` and `k.get("x", 1)` each passed the check. Exempting 0 and 1 is disclosed. "Every number ... by place" is not true.
6. **The derived check can still be satisfied by a fitted constant.** I relabelled kappa as derived with: condition_commit = root commit; value_commit = a0da5ba (the commit that added the fitted 0.401); judge_report = judge/D42_derivation.md (a different derivation that merely mentions "kappa"); prediction result = README.md. check_entry returned []. The entry-name match is a substring test, and condition_commit has no lower bound. The verdict is not read; that part is disclosed.
7. **The "numerical" evidence is contradicted on one row.** The entries "discretisation coefficients" and "grid size and step defaults" cite R106 as showing the effect "vanishes with refinement". R113 touched Principle|S:mix0 has B 0.058, R2x 0.209, R2y 0.064, tags GRID-x/GRID-y/FLOOR. The row fails in any case, so no pass depends on it.

Exclusions sampled: I ran line coverage of sigma.py over 13 FAST jobs (excluding zpghi and open channel) and intersected it with all 43 exclusions. No excluded body executed in those runs; only the two verbose `if` lines ran, and their tests short-circuit. Separately I read 0, 7, 8, 13, 14, 22, 25, 28, 37, 41 and 42 in the source and found them sound. Finding 1 is the exception: dead in FAST runs, live in the scored runs.

Classifications sampled (20): the 6 fitted entries; edge 1%, 50% reference, l²|S|, frictionless 1e-9, L, xe0, initial N, tolerances, umin_rel, remesh; the 4 exact entries; bisection (38 halvings < 80, checked); relaxation; recording-only (d99 not read by the scorer); other-closure parameters (coverage confirms they are inert). I found no "chosen" entry with evidence of tuning, and no "exact" entry that is really a choice. "Fitted 6" holds as a lower bound.

WHAT THE REGISTRY MAY CLAIM: every numeric literal other than 0 and 1 in the 26 scanned units is registered by location, and edits there fail the check. CONST values are checked against the registered values. Counts: fitted 6, chosen 25, exact 4, numerical 8, derived 0, as labelled.
WHAT IT MAY NOT CLAIM: that it covers every function or number on the scored path (the harness, the validation post-processing, recorder branches, local imports); that the trace is current; that a "derived" label is verified; that every "numerical" entry is shown negligible.

REQUIRED FIXES
1. Remove or correct the "never active in a scored run" exclusions and the _Loop reason, or scan those branches.
2. Make the check compare the trace's source hashes with HEAD, and fail when they differ.
3. Resolve function-local imports, and flag calls the check cannot resolve.
4. Register the harness values that reach the Principle (umin_rel 1e-2, remesh=True, stop/window rules), or correct the "same for every model" reason; state the validation/ post-processing and the separated family's status.
5. Correct goal.md:25-27 and constants.md ("every number", "every function") to what the tool checks.
6. Make the derived check require an exact entry/derivation identifier, not a substring, or state that limit.
7. Qualify the "numerical" reasons for the mix0 row.

NOT CHECKED: a re-run of tools/constants_trace.py (about 10 min, and I covered it with my own coverage run); zpghi and open-channel coverage; FULL-cfg coverage; tuning history of every "chosen" entry beyond grep; the wip/ scope notes (deleted in b268dd7, absent at this commit); verify_logs (the registry has no log).
