# Judge report: Result 114 (GATE mode), commit 098a7bc3

Stored verbatim (2026-12-15).

```
JUDGE REPORT  mode=GATE  item=R114  commit=098a7bc3 (origin/claude/sep-yardstick)
VERDICT: PASS WITH CONDITIONS. The file can be tested as written only once C1-C6 below are committed into R114.md before any cell runs. Without them: FAIL.
Reason: the rows, bands, solvers, recipes, caps, launch order and marks are pinned to committed sources. But the S-A reproduction gate has a tolerance too loose to catch a band flip. The file says nothing about whether the bar can read the output (it cannot as things stand). The faithful-copy evidence is not cited per solver/model pair.

What I ran: git fetch; git show/diff bf6f354..098a7bc3 (only R114.md is added); read progress_benchmark.json, tools/progress.py, scorecard_sep.md, tools/unfinished/scorecard_sep_unfinished.py, verification.md, rans2d.md, data/tmr_backstep/README.md, turbmom_rans2d_backstep(.log), _fast_l3ref, verify_logs.py, r109_rescore.json, judge/R113_gate_2.md. Nothing to replay yet: no sep script exists.

FINDINGS
1. Reproduction gate is toothless. Outcome 4 (R114.md "fails to reproduce ... outside verify_logs' tolerance") uses tools/verify_logs.py:29 RTOL 1e-2, ATOL 0.1, applied as a max. For hump L_b/c ≈ 0.607 that lets the value move by 0.1, more than the whole band (0.40-0.49). For the step (≈6.1) it allows 1.6%. The same tolerance governs later replays, so a change that flips ✓/✗ on the hump would still replay "OK". C1: give a numeric reproduction tolerance per cell (for example relative 1e-4 on the logged value) for outcome 4. State that verify_logs cannot certify hump cells against the band.
2. The bar cannot read the output without changing the benchmark. Two things stand in the way:
   - Reading the log needs a new `extra_logs` entry in progress_benchmark.json (progress.py:110-113). By that file's own note ("Changing this file starts a new version") this is a benchmark change.
   - Under the active R109 audited reading (verification.md:30 PASS; no current_reading on origin/main afc282), audited_view (progress.py:146-150) compares each column's per-family counts with r109_rescore.json, where S-A and k-w 2006 have sep committed = 0. Any sep ✓ therefore makes progress.py exit "audited reading is stale".
   R114 is also wrong that this "is the coordinator's decision, not part of this result". C2: state both points. Also state that the reference columns never enter the headline bar (progress.py: best is taken over non-reference rules only), so the "quarter of the bar ... scores 0" motivation applies to the reference lines only.
3. Faithful-copy evidence is not cited per pair. What exists:
   - S-A hump: CFL3D +0.09%/+0.10% (verification.md:89).
   - S-A step: +0.7% at L2 (fast solver), +2.1% at L3 (backstep.log). The default-solver L2 has no comparison.
   - S-A hill: no code reference. verification.md:89 calls it "capability only (separation not grid-converged)".
   - k-ω 2006: no 2-D comparison at all. Only the curvilinear-vs-Cartesian channel identity and the 1-D/flat-plate checks exist.
   The one 2-D reference, CFL3D Wilcox2006-klim-m 6.815, was run time-accurately because it "did not converge readily" (data/tmr_backstep/README.md:18-21). It lies outside the band, while our development value at L3 was 6.284 (−7.8%). That the "klim-m" variant is the same model as KOmega2006 has not been shown. The step k-ω ✓/✗ can therefore flip on implementation fidelity alone. C3: cite each pair's evidence in the file, and label the k-ω cells "this code's k-ω 2006, no 2-D reference verification". The notes print the gap to CFL3D, and the gap does not change the mark.
4. The S-A step ✓ rests on the 2% rule against contrary three-grid evidence. backstep.log gives an observed order of 0.44, Richardson x_r/H 5.880 (outside 6.0-6.6) and GCI 4.7%. This is not a fork; the project rule is the 2% rule. It must be declared (C3) and limits what the result may claim.
5. Known k-ω first-cell sensitivity (rans2d.md:114-118: compare at y1+ ≤ 0.05). R114 does not report y1+. C4: print y1+ per grid in the notes, with no change to the marks.
6. Forks and uncovered outcomes. C5: close each one in the text.
   (a) The band test uses either the 3-decimal display or the unrounded value. The copied script uses the unrounded value; the file text is ambiguous.
   (b) The Flag column's content is not defined. The script prints "TMR-verified" per row, which overstates the k-ω column.
   (c) No outcome is given for a failed resume check (no cell runs: say so).
   (d) The S-A step L2 is a new default-path value. If it meets its stop test but differs from 6.1107 by more than 2%, nothing is said, and nothing says whether k-ω L2 runs from a starred S-A start.
   (e) Outcome 1's "a/5, b/5" sentence omits the † and * counts when they are mixed with outcome 3.
7. Replay cost. A per-cell replay recomputes its dependencies, so step kw L2 means S-A L2 plus kw L2 (≈ 8-9 h). C6: say how verification.md will record these cells (which replays, on what machine), because the ten-minute replay is impossible.
8. Peeking (declared, a limitation). The k-ω recipe (S-A start, CFL 1, relaxation 0.3) was chosen after seeing development failures (scorecard_sep.md "k-omega on the hump"). Every S-A value is known. The no-retry clause (R114.md "Changing the recipe ... would need its own approval") closes the tuning route after freeze. I found no setting that can be chosen after a cell is seen.
9. Conventions differ from R113. Only the two-grid 2% test and the stop test apply: no R106 R2y/R2x/R2xy refinement, CAP/CYCLE/STALL. Sep reference cells are therefore not labelled like the other families' reference cells under R113.

WHAT THE RESULT MAY CLAIM: what this code's S-A and k-ω 2006 give on three rows under this frozen recipe, with marks.
WHAT IT MAY NOT CLAIM: published-model scores; a grid-converged S-A step pass; any k-ω fidelity to CFL3D; any bar movement; anything about a law.

NOT CHECKED: the resume mechanism and its check (not written yet); the gitignore entry for ckpt; R113's sep handling beyond the printed columns; data README spreads behind the bands (the bands were taken as frozen in benchmark v4).
```
