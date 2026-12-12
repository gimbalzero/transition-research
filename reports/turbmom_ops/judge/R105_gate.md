# Judge report: R105 (GATE mode)

Stored verbatim. The reservation was first filed as R104 at 7ad99bc; the judge's finding 9 (label collision with the backward-step design) is why it is now R105. "R104" below means this reservation.

## Report 1 (2026-12-12, at 7ad99bc)

```
JUDGE REPORT  mode=GATE  item=R104  commit=7ad99bc
VERDICT: NOT TESTABLE (in the requested terms: NOT FROZEN)
Reason: the grid is specified two incompatible ways, the readings are neither exhaustive nor mutually exclusive, and the seen evidence makes "upheld" close to unreachable through the plain cap-1000 runs while leaving the likely outcome unread.

FINDINGS (most serious first; what I read: R104.md, R104_design.md, walljet_march_convergence.md, walljet.py:1-227, sigma.py:655-672, scorecard.py:425-447, wj_outer.log, git log/show)
 1. Grid fork. R104.md:48 says "grid ... exactly as scorecard.py:429-447". That grid is `[0] ∪ geomspace(0.2,4e6,499)` (scorecard.py:431) and has no N_out. Run A (R104.md:49) and the design (R104_design.md:19) use `geomspace(0.2,2000,274) ∪ geomspace(2000,4e6,N_out+1)[1:]`. These are different grids: cap 40 gives S 0.06708 / y_m 0.1317 on the scorecard grid and 0.06713 / 0.1356 on the gridcheck grid (wj_outer.log:6). That 3% y_m difference is larger than R6's 1% threshold. The "same-machine cap-40 value" that the sharp reading uses (R104.md:61) therefore has two candidates.
 2. Readings leave gaps:
    - de/y_1/2 in [2.0, 2.1] is neither sharp nor soft.
    - de < 2.0 with S off by more than 2% is neither.
    - B from sharp, unconverged and staying sharp: no reading.
    - The point at which "stays sharp to x=6e5" or "goes soft" is read (every record, or the last one) is not stated.
    - C(a) and C(b) converge and agree, but plain cap 1000 is not a converged run: no reading.
    - A run whose scorer monotonicity flag fails (S = NaN, scorecard.py:437-438) is logged (R104.md:57) but no reading uses it.
    - The step population behind "99% of steps" is not stated: the whole march including start-up, or only the steps after the B restart.
    - The ptol used to stop each step is not frozen next to the 1e-8 criterion.
 3. Overlapping readings with no precedence. "Refuted" via C (R104.md:63) is a subset of R3 (R104.md:66). B can satisfy refuted and R2/R5 at once. R4 can co-occur with upheld.
 4. "Upheld" is nearly unreachable as written. R104.md:69 requires the cap-1000 runs to be converged runs. R104.md:24 already reports about 9% of steps unconverged at cap 400 because the site cycles. Upheld can therefore be reached only if cap 1000 behaves unlike cap 400, while the C-scheme route has no reading (item 2). Refutation is not rigged.
 5. Run E (Principle, k-omega; R104.md:54-55) has no frozen reading at all. Yet R104.md:73 promises "per model" converged values.
 6. The claim's word "reproducible" (R104.md:28) is tested by no run: there are no repeats or perturbations.
 7. Two-way choices in the options:
    - (a) "nut <- 0.75 nut + 0.25 neq": it is not said whether this replaces or composes with the existing 0.5/0.5 (walljet.py:199).
    - The y_m parabola: in y or in ln y on a geometric grid.
    - The restart point "x = 3e5": dx is adaptive (walljet.py:179), so this needs to be stated as the first step at or past 3e5, or interpolated.
    - The frozen site (b): what happens when the held index leaves the outer region.
    - The reference for "2%".
 8. Controls (R104.md:77-79). sigma.py's march gets new options and is imported by the parallel flows. "No file they import changes behaviour" is therefore an assertion, not a check. The two 3-hour logs hold the only FULL-config default wall-jet rows, and no cheaper bit-identity check of the default scorecard wall-jet job is listed.
 9. Label collision and loss of a stored record. 7ad99bc overwrote R104_design.md, which held the verbatim D39 backward-step design (bfcf298, "intended Result 104"). derivations.md:2137 and judge/D39_derivation.md:164,205,290 still cite "R104" for the step design, which now resolves to the wall-jet design.
 10. Seen section (R104.md:21-24) is partial. It omits these numbers, all seen in the diagnosis:
    - the Principle's bimodal y_m (0.1174/0.1215) and its S range (0.0692-0.0695), both relevant to E;
    - k-omega 0.0991/0.1027;
    - the three cap-400 repeats (0.0759-0.0761).
 11. No rescoring, consistent: no default, band, bar or scorer change. R104.md:45,73 and 82 agree.

WHAT THE RESULT MAY CLAIM (once fixed): whether the r61 wall-jet march converges per step and whether its S and y_m depend on cap, scheme and restart, on the frozen grid.
WHAT IT MAY NOT CLAIM: any rescored row; blindness; anything about the Principle or k-omega beyond logged numbers, unless E gets readings; "reproducible".

WORDING GAPS TO CLOSE: one grid definition plus a baseline value; precedence among readings; a catch-all reading ("none of the above, rows stay NOT CONVERGED"); handling of the monotonicity flag and of unconverged B; the step population; the ptol value; record position for sharp/soft; the 2.0-2.1 band; readings for E; the (a), parabola, restart and site definitions; restoring the D39 design file or renumbering.

NOT CHECKED: sigma.py 860-940 in detail; run times; tests; I ran no scripts (GATE mode needs none).
```

## Report 2 (2026-12-12, revision 2 at 529542c)

```
JUDGE REPORT  mode=GATE  item=R105  commit=529542c
VERDICT: NOT FROZEN
Reason: when the reference run is C(a) or C(b), verdicts 4 and 5 call for runs that are not frozen, and B1 can only produce verdicts 3 or 5 under the plain scheme, so the ordered list cannot always be decided from the frozen runs.

FINDINGS (most serious first)
1. Runs needed by the verdicts are missing. R105.md defines S* as coming from "A cap 1000 ... otherwise C(b) ... otherwise C(a)". But C is run only on (G0, 0.005) (R105.md, run C). Verdict 4 ("reference scheme's S on (G0,0.0025) or on G(1801)"), verdict 5 (G0 at 0.0025) and the separate outer-grid report (G(226) and G(1801)) therefore have no runs when the reference is C(a) or C(b). F repeats only the A cap-1000 run, so verdict 5's check "F agree with S*" compares against a different scheme. B1 runs only the plain cap-1000 scheme. The diagnosis says about 9% of steps cycle at cap 400. If that holds, B1 will not be a converged run, and both verdict 3 and verdict 5 become unreachable whenever A fails and C(b) succeeds. Upheld is not rigged out, but it is reachable only if the plain scheme converges.
2. The order contradicts itself. Verdict 3 does not exclude a flagged B1, yet verdict 6 lists "a flagged B ... run" as UNDECIDED. Under first-match-wins, verdict 3 fires first. Verdict 1's sentence "not solved by any scheme tried" is false when the trigger is "reference run is flagged", and false when B1 or F is a converged run.
3. Verdict 4 does not require the refined-grid reference runs to be converged runs. Reading A: an unconverged cap-1000 run on a refined grid still counts. Reading B: it does not.
4. Verdict 2 is labelled R3, but A cap 1000 and C(a) share the same fixed-point equations: under-relaxation does not change the fixed point (walljet.py:199). Two converged runs that disagree are therefore two fixed points, which is R2. The order is decidable, but the label claims more than it can show. The file also does not say which verdicts refute the claim; only verdict 3 says so.
5. Verdict 5 can be reached with only one scheme converged. That is not enough for the claim's "does not depend on the iteration scheme". It also needs no outer-grid convergence, while r61_gridcheck shows 0.0586 at N_out 7201.
6. Smaller forks:
   - Option (a) does not say whether the 30-iteration initial loop (walljet.py:172) also changes.
   - The flag on B1 does not say whether records before the restart belong to its history (the flag uses M[5:]).
   - The 0.5% in verdict 5 is not tied to the 2% formula.
   - The "base commit" for the bit-identity control is unnamed.
   - The list of logs under 30 minutes is chosen after the fact.
   - R105.md says sigma.py gets "a Picard-cap option". It already has one (sigma.py:672, `picard=50, ptol=1e-8`).
7. The tested assumption is not a row in discriminator/assumptions.md, so this assumption test cites no ledger entry.

CLOSED from report 1 (verified):
- Item 1: G0 and G(N) are defined, and the baseline is a same-machine cap-40 run.
- Item 2: the 2.0-2.1 band, record position, step population, ptol, a catch-all and the flag handling are all present.
- Item 3: there is now a precedence order.
- Item 5: E has readings.
- Item 6: F is added.
- Item 7: options (b), the parabola and the restart point are defined.
- Item 8: the controls are now checks.
- Item 10: the seen section now holds the omitted numbers.
- Item 9: R104_design.md at 529542c has sha1 cf754108, identical to bfcf298. R105_design.md is the 7ad99bc text with a new heading and a note; the fenced report is unchanged.
- Items 4 and 2 are only partly closed: see findings 1 and 2.
- Verdict 3 before 4 and 5 is defensible: a converged sharp B1 on the scored grid refutes the claim at that grid, whatever happens under refinement.

(d) No change to a default, the scorer, a band or the bar. All new options sit behind defaults, and the bit-identity check is frozen.

WORDING GAPS TO CLOSE:
- Which scheme B, F and the A refinement runs use when the reference is C(a) or C(b), or what verdict follows when those runs do not exist.
- Whether verdict 3 excludes a flagged B1.
- The convergence requirement in verdict 4.
- Which verdicts refute the claim.
- The scope of option (a).
- B1's record history for the flag.
- The 0.5% formula.
- The base commit.

WHAT THE RESULT MAY CLAIM: per-step convergence and the cap, scheme and restart dependence of r61 S and y_m on G0.
WHAT IT MAY NOT CLAIM: outer-grid-converged values; rescored rows; blindness; scheme independence from one converged scheme.

NOT CHECKED: I ran no scripts. I did not check run times, the test suite, or sigma.py past the stop test.

Files: /home/user/transition-research/reports/turbmom_results/R105.md, /home/user/transition-research/src/turbmom/walljet.py, /home/user/transition-research/src/turbmom/sigma.py, /home/user/transition-research/reports/turbmom_ops/discriminator/R104_design.md
```

## Report 3 (2026-12-12, revision 3 at 20ed3aa)

```
JUDGE REPORT  mode=GATE  item=R105  commit=20ed3aa
VERDICT: NOT FROZEN (narrowly)
Reason: two flag forks are left open, and each could change the verdict after the runs are seen. Everything else is closed or is a wording limit only.

FINDINGS (most serious first)
1. B1's flag window has two readings. R105.md:83-84 says the flag is computed "from their own records after the restart only". The scorer's test skips the first five records: `ok` uses M[5:] (scorecard.py:437).
   - The march records at geomspace(x_end/200, x_end, 80) with x_end 6e5 (walljet.py:176, scorecard.py:211). That leaves about 10 records after the restart at 3e5.
   - Reading A: apply M[5:] to those 10 records. Reading B: test all of them.
   - Momentum is most likely to be non-monotone in the transient just after the restart. So the choice decides whether B1 counts as "unflagged", which is a condition of both verdict 3 (refute) and verdict 5 (uphold).
2. Verdict 4 against a flagged baseline (R105.md:102-103). The verdict compares "its S" with the cap-40 baseline's S. R105.md:59-60 reports a flagged run's S two ways, as NaN and as a raw fit.
   - Reading A: NaN, so the comparison fails and the reading falls through to verdict 5 or 6.
   - Reading B: the raw fit, so verdict 4 can fire.
   - For (G0, 0.0025) and G(1801), whether the cap-40 runs are flagged is not in any committed file. r61_gridcheck.md:76 gives S at G(1801) but no flag status.

(a) Report 2 items now closed:
- Item 1: stage 1 and stage 2, with every stage-2 run using one reference scheme (R105.md:76-87). Verdict 1 is the only route to "stage 2 not run".
- Item 2: verdict 3 excludes a flagged B1, and verdict 1's text is corrected.
- Item 3: verdict 4 requires converged runs.
- Item 4: the refuting verdicts are named (R105.md:93), and verdict 2's label is hedged.
- Item 5: verdict 5 requires two converged schemes that agree and is limited to G0.
- Item 6: option (a)'s scope, the 0.5% formula, base commit b54606b, the log list fixed at the base commit, and the sigma wording (sigma.py:672 has picard=50).
- Item 7: the ledger has row 59 (assumptions.md:82).
- Still open: only B1's record history (finding 1).

(b) Every verdict can be computed from the frozen runs, first match wins. Verdict 2 needs only stage 1, and stage 2 is skipped only when verdict 1 fires. Apart from findings 1 and 2, no choice is left after the fact.

(c) Recorded limits. These do not create a fork.
- Verdict 3 does not require the reference run to be soft. If the reference itself is sharp, the label "non-unique" overstates what is shown, although the verdict still refutes.
- Verdict 5 does not test the first part of the claim: that the cap-40 baseline is unconverged and differs from S*. That part may be reported only from the logged A runs.
- F checks only S, so "independent of rounding" does not cover y_m.
- B2 enters no verdict.
- Verdict 4 refutes a claim about G0 using refined-grid evidence.

(d) Commit 20ed3aa touches only three documents: R105.md, assumptions.md and R105_gate.md. There is no change to a default, the scorer, a band or the bar.

NOT CHECKED: I ran no scripts, and did not check run times or the test suite.
Files: /home/user/transition-research/reports/turbmom_results/R105.md, /home/user/transition-research/src/turbmom/scorecard.py, /home/user/transition-research/src/turbmom/walljet.py
```

## Report 4 (2026-12-12, revision 4 at bb84cd0)

```
JUDGE REPORT  mode=GATE  item=R105  commit=bb84cd0
VERDICT: FROZEN WITH LIMITS
Both flag forks from report 3 are closed, and no choice is left after the fact.

DIFF CHECK: git diff 20ed3aa bb84cd0 -- reports/turbmom_results/R105.md changes only the status line, the B1/B2 flag text (lines 83-85), the verdict 4 sentence (lines 104-105) and the new "Recorded limits" section (lines 116-122). Commit bb84cd0 also changes judge/R105_gate.md, which stores report 3. There is no change to code, scorer, defaults, bands or bar.

FINDINGS
1. Report-3 finding 1 is closed. R105.md:84-85 checks every post-restart record with none skipped. The stated inequality is the scorer's test (scorecard.py:437) without the [5:] offset.
2. Report-3 finding 2 is closed. R105.md:104-105 always uses the baseline's raw-fit S. The raw fit is defined at R105.md:59-60.
3. Cosmetic: R105.md:4 names only the [gate n] and [gate2 n] markers; [gate3 n] markers are now also used.

RECORDED LIMITS: R105.md:116-122, as listed in report 3.
NOT CHECKED: scripts, run times.
```
