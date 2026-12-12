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
