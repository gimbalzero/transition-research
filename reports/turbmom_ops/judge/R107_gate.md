JUDGE REPORT  mode=GATE  item=R107  commit=c22f63f
VERDICT: NOT TESTABLE (FAIL). Every item on the fix list below can be fixed inside R107.md.

As written, two careful implementers could reach different verdicts on the same cells. The seen/blind split is wrong. And the deliverable cannot reach the bar without edits the file does not permit.

FINDINGS (most serious first)

1. The seen list is incomplete, and the "blind" claim is false.
   - R107.md says "The k-ω values on the step, hill and hump are not in any committed log; they are blind."
   - `reports/turbmom_ops/scorecard_sep.md` was committed at 8239eeb, which is an ancestor of c22f63f. It gives:
     - k-ω step levels 4 and 3: 5.633 and 6.284 (level 3 is inside the band);
     - k-ω hill on 96x64: 7.527;
     - CFL3D Wilcox2006 step: 6.815, also in `data/tmr_backstep/README.md`.
   - The k-ω run settings (start from the SA solution, CFL 1 and 50, TMR free-stream values) were developed while these numbers were visible.
   - Also left out:
     - S-A hump on 409x109: 0.6615 to 1.2680, so L_b is 0.6065 (`validation/turbmom_rans2d_curv_hump.log`; scorecard_sep.md);
     - S-A NACA 4412 x_sep 0.5653 and 0.5665 on 113x33 (`reports/turbmom_ops/rans2d_curv.md:226`);
     - the CFL3D SA references for step, hump and 4412.
   - Under the rules, peeking that is not declared is a failure.

2. The S-A step "pass" rests on a solver that is not verified.
   - The seen list calls 6.111 (level 2) "committed, verified". It comes from `turbmom_rans2d_backstep_l2.log`, which uses rans2d_fast.
   - verification.md:92 says "PASS (local), FAIL on CI runner … no result may rest on the fast solver until this is explained."
   - Verified default-solver logs exist only for levels 4 and 3 (verification.md:81: "step level 2 not run").
   - Fork: reading A scores level 3 against level 2 with rans2d_fast (6.111, 1.3%). Reading B scores level 4 against level 3 with the default solver (6.193, 1.77%). Reading C runs level 2 with the default solver (more than 5 hours per scorecard_sep.md, against an 8-hour box).
   - R107 does not say which solver is allowed.

3. The numerics are not frozen, so the k-ω cells can fork.
   - scorecard_sep.md records the k-ω hump diverging with every setting tried, and the k-ω step at level 2 hitting its 4000-iteration cap. It lists the remedies (omega positivity, a full source linearisation, time-accurate settling) as "numerics change that needs approval".
   - R107 names no start state, CFL values, iteration caps, k-ω free-stream or inflow values (k-ω is known to be free-stream sensitive), and no list of allowed or forbidden solver changes.
   - Fork: implementer A uses only the recipe in the unfinished script, so the hump gets no value (✗). Implementer B adds time-accurate settling and gets a value, which may land in band.

4. The grid selection allows shopping.
   - R107 says: "one further refinement level is run where the two grids differ by more than 2% … The finest converged pair is the one scored."
   - "Converged" is undefined: it could mean within 2%, or meeting the stop test. If it means within 2%, a coarser agreeing pair can be scored when the finest pair fails.
   - scorecard_k uses a fixed primary and coarse pair (`validation/turbmom_scorecard_k.py:43-54`) and gets no extra refinement. This is a privilege the other families do not get.
   - R107 also says the stop test must hold "on both grids", but scorecard_k marks `*` from the primary run only. That is stricter than scorecard_k, so "applied unchanged" is not literally true. The ratio convention (fine/coarse − 1) is not stated.

5. The zero-crossing definitions are not frozen. "As the existing logs do" points at different windows in each case:
   - step: last negative-to-positive crossing in 0 < x/H < 30 (`turbmom_rans2d_backstep.py:60`);
   - hump: first and last zero in 0.3 < x/c < 1.6, with no check of crossing direction (`hump_common.py:101`);
   - hill: last zero in 2 < x/h < 8.5 (`hill_common.py:119`).
   - The hump L_b is ill-defined if k-ω produces more than two crossings. S-A C_f at x/c = 0 is already 5e-6 to 8e-5, and CFL3D's is −1.4e-4. If a crossing appears near x/c = 0, the windowed reading gives about 0.61 and the all-zeros reading gives about 1.27.
   - On the hill, if reattachment falls past x/h 8.5 the windowed reading gives no value.

6. The progress change is not limited to file matching.
   - The machinery already exists: progress.py reads `extra_logs` (lines 104-108), so no code change is needed. But the entries have to go into progress_benchmark.json, whose note says "Changing this file starts a new version".
   - `read_rows` exits with an error unless the log has exactly five sep rows (progress.py:93-95), so the 4412 and cylinder rows must appear as "–".
   - Column headers must be exactly "S-A" and "k-w 2006".
   - `tests/test_progress.py:21` asserts that the sep score is 0 for every rule, so it fails as soon as S-A passes a row.
   - The README text in `render()` ("Rows no solver can run yet (separated flows) count as failed", progress.py:190) would become false.
   - None of these edits is permitted by R107. The exact JSON diff and the version bump need their own gated decision.

7. The case mismatches are not declared. Rows (1) and (2) of the benchmark are otherwise matched.
   - Step: Re_H 36000, the TMR Driver & Seegmiller geometry. But the data README asks for the "inflow boundary layer matched to the measured C_f near x/H = -4". rans2d's C_f(−4) is 0.00331-0.00346 against the measured 0.00288 (+15 to +20%), or +3 to +7% when referred to the local centre velocity.
   - Hump: the TMR no-plenum geometry, while the experiment had a plenum and end plates. The contoured top wall is modelled.
   - Hill: Re_H 10595 with the ERCOFTAC contour, on our own algebraic grid; the final U_b is 0.99995.

8. The column is not consistent. The bar's "k-w 2006" column takes its wall rows from komega.py, which has no stress limiter. Its free-shear rows (sigma.py) and the 2-D KOmega2006 have the limiter on. Adding the sep rows extends a column made of mixed variants, and R107 does not say so.

9. R107 claims rans2d_airfoil is "verified". There is no PASS row for it; verification.md:100 says the 4412 log was withdrawn. Making the 4412 scope conditional ("unless … within the time box") leaves the case list open until run time.

Ingredient count: no new constants. The new choices are the per-case crossing windows, the k-ω free-stream values, the iteration recipe and the grid ladder, and none of them is frozen.

FIXES REQUIRED BEFORE LAUNCH
a. Rewrite the seen list with every value in finding 1, and drop "blind".
b. Name the solver per case, including whether rans2d_fast is allowed, and the levels scored.
c. Freeze the k-ω start state, CFL values, caps, free-stream values, and the allowed numerics changes (or "none").
d. Score the finest pair run, whatever it shows. State the ratio convention and the stop-test rule (primary only, or both grids).
e. Freeze the crossing windows, the crossing direction and the rule for more than two crossings, for each case.
f. Give the exact progress_benchmark.json diff, the version bump, the test_progress.py and render() text changes, and the five-row log format.
g. Declare the mismatches in finding 7 and the k-ω variant mix in finding 8.
h. Fix the 4412 scope now, either in or "cannot run".

WHAT THE RESULT MAY CLAIM: only reference-model numbers in a table. The headline bar cannot change, because reference rules are excluded from "best" (progress.py:151).
WHAT IT MAY NOT CLAIM: blindness, anything about physics or which closure is right, or any S-A step pass that rests on rans2d_fast.
NOT CHECKED: no verify_logs replay (the hump and hill runs take hours); the 1-D k-ω free-stream settings; the progress_benchmark rule labels beyond those read.

Files: /home/user/transition-research/reports/turbmom_results/R107.md, /home/user/transition-research/reports/turbmom_ops/scorecard_sep.md, /home/user/transition-research/tools/progress.py, /home/user/transition-research/tests/test_progress.py, /home/user/transition-research/reports/turbmom_ops/verification.md
