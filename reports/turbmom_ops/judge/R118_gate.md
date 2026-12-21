# Judge GATE: R118

JUDGE REPORT  mode=GATE  item=R118  commit=bcdedff879dc1c50f16c7999ecc6411a3bc3a2a5
VERDICT: NOT FROZEN (NOT TESTABLE as written)
The rows, constants and band rule are mostly fixed. Four things stop it being frozen. The SEEN record is wrong for both reference columns, and its "blind" claims are false. The CPQS target is not the zero-friction value its band claims to cover. The convergence test cannot be applied as written to most solvers. The k-ω ZPG start and the long-run handling are forks that could give two implementers different verdicts.

FINDINGS (most serious first)
1. **SEEN list incomplete; "blind" claims false.** R118.md:155-166 and inventory:63,65,69 are wrong on these points:
   - validation/turbmom_d70_t2p.log:47-53 records k-ω 2006 outcomes on all 7 Eitel-Amor stations. R118 lists only c1 and S-A there, and R118.md:165 calls Eitel-Amor "blind" for k-ω.
   - turbmom_r77_compare.log has full S-A rows: Superpipe 12/12 within 2% (−1.81% to +0.68%) and HRTF 0/14 (+5.7% to +42%). R118 lists HRTF as "c1, kω" only. R118.md:134-135 says S-A "shares the drift", expects 0-2/12, and cites "R77 text". The committed log says the opposite.
   - turbmom_couette_poiseuille.log (R32) has k-ω 2006 on CPQS (−7.0% to −9.6%), plus S-A. R118.md:140 says "kω: no prior number", and :166 calls CPQS blind for k-ω.
   - Other committed c1 outcomes are not listed: turbmom_apg_outer_r84.log (HRTF), turbmom_unify_r61/r63.log (round wake, S 0.052/0.109), turbmom_d72_t72.log and turbmom_d73_phaseA.log (Rkein, including X = 54).
   - Rows with no committed outcome for their column (my count): c1 5 of 57 (Sillero only), k-ω 9 of 44 (Sillero and Cheng), S-A 5 of 53 (Sillero only). "Partly blind" (:165-166) is not a category.
   - The v7 never-seen labels (constants and governing choices) do hold for each column as stated. I found no clause-a or clause-b breach beyond CPQS for c1.
2. **CPQS target (R118.md:97-100).** "Mean over the codes" averages paired runs at different P whose APG-wall stress brackets zero (Re 6000) or does not reach it (Re 12000: +6.5e-3 and +1.6e-3). It is not a spread between codes.
   - The committed convention (turbmom_couette_poiseuille.py:35-38) interpolates or extrapolates to zero stress. At Re 12000 that gives P = 0.00350, which is 3.8% above R118's target and outside its own ±3% band.
   - The definition was changed with R32's c1 and k-ω outcomes visible. It decides the 3 k-ω headline rows.
3. **Convergence criterion is undefined (R118.md:113-116).** "The solver's own convergence flags" exist only in sigma.similarity (`converged`). sa.solve, komega.solve, SG.parallel, parallel_komega, SG.march and bl.march return `iters` and no flag. Reading A: the test is vacuous. Reading B: a run that hits max iters fails. The R113 `sim_stop="stall"` option is not stated either way.
4. **k-ω ZPG start is a fork (R118.md:51).** "Same with closure komega" after a call carrying `**_sig_kw, **_inflow_kw` can be read two ways:
   - Reading A passes sig0. sigma.march then sets the initial k to sig0/0.3, and `_inflow_kw(MODELS["komega"])` does return sig0, because the closure defaults to "sigma".
   - Reading B passes no sig0. This is what the scorer's `_job_ext` (zpghi) and D70's `run()` do.
   - The two readings start from different k fields. (The APG section, :76-80, is unambiguous because it points at D70's run().)
5. **Long runs.** Fine ZPG marches run up to 3 h (R118.md:117-118). The hard rule (orchestration.md:113-121) requires runs over about 15 min to be checkpointed with tools/run_resumable.sh, and only with a solver whose resume is shown bit-identical. sigma.march and bl.march are not among the checked solvers. A container restart before 3 h is not covered: rerun, or "not converged"? That leaves a post-hoc choice.
6. **"Before any outcome" is inaccurate (R118.md:187).** The X = 54 inflow station was chosen with D70's segment outcomes from X 91 and 179 and D72/D73's c1 readings at X 54 committed and cited. The round-wake similarity-only path was chosen with R62 known; every column fails there either way. Both are undeclared peeking.
7. **R11 (R118.md:177-178).** The owner's interim allowance covers the bar only. Requirements R11's staged clause ("must be met before ... tier 1, not before it is tested at all") lets in-house rows stand only as a labelled interim reading, not of record. RESTART.md:11 records S-A and k-ω 2006 working in SU2 (TMR flat plate). R118 does not say so, or why the references are not run there. c1 has no SU2 path. In-house may stand if labelled "interim, not solver of record, no 2-D/3-D".
8. **Drift and sensitivity omitted (R118.md:179).** goal.md:37-42 says these are "computed and logged" and that "each score is reported with" sensitivity. The deviation is disclosed, but the c1 count cannot be presented as goal.md's forward test.
9. **Bands.**
   - These follow the README or the benchmark rule: Sillero ±3% (DNS rule), Eitel-Amor ±5%, HRTF ±3%, Nagib ±1.5% (README primary), Superpipe ±2%, Rkein ±3%, Cheng ±3/±5% (Re_τ, as for the bar's KKH rows), round wake 0.27-0.68.
   - Not stated: the HRTF README caveat that u_τ is probably fitted to the log law (README:22-27).
   - CPQS (P, roughly ∝ u_τ²) does not follow the KKH convention (Re_τ) and the reservation does not say why.
10. **Ingredients.** No new constant and no change to c1. New numerical choices: END, YMAX, grids, the X = 54 station, the 3 h limit, the Sillero 2/U⁺max² target, CPQS averaging, and the brentq brackets.

**Required changes**
1. Correct the SEEN list and the "blind" statements per column and per data set, using the logs named in finding 1, and fix the expectations at R118.md:134-135 and :140.
2. Define the CPQS target as P at zero APG-wall stress, with its interpolation or extrapolation and a band based on that, or justify the mean and disclose the change from the R32 convention.
3. Define convergence for each solver path, and say whether `sim_stop` is used.
4. State exactly which keyword arguments the k-ω ZPG march receives.
5. Freeze checkpoint/resume or restart handling for runs over 15 min that complies with the hard rule, or declare the deviation and its consequence.
6. Declare the X = 54 and round-wake path choices as made with outcomes in view.
7. Label the reading "in-house interim, not solver of record" and state that SU2 S-A and k-ω exist and were not used.

WHAT THE RESULT MAY CLAIM (once fixed): per-column pass counts on these rows under the v7 never-seen standard, in-house and labelled interim. Rows with a committed outcome count as never-seen, not blind.
WHAT IT MAY NOT CLAIM: blind evidence beyond Sillero (and Cheng for k-ω); goal.md's drift and sensitivity checks; any bar or tier change; SU2 or 2-D/3-D results; anything about separated flows.
NOT CHECKED:
- No scripts exist yet, so nothing was replayed.
- Clause-b evidence beyond the commits I inspected. Note: the sigma two-wall split (6d42496) was written 2 h after R43's committed c1 Cheng outcome, but that commit does not show it.
- The k-ω/S-A calibration JSONs, row by row.
- The scorecard_k.log values.
