# Discriminator report: R117
DISCRIMINATOR REPORT  mode=DESIGN  commit=11be09a

CLAIM: P86b″. On S:mix0.6 and S:mix0.9 the marched row's R = S_LEA/S_today, read on the FULL level B, lies in [1.614, 1.635]. The underlying assumption is A86.2″: the march reproduces the closure's similarity response, 1.6246 at r 0.6 and 1.6254 at r 0.9. The predictions are D86's; I have not replaced them.

RIVALS (why each fits what has been seen)
- A. A86.2″ holds. On today's rule, an order-1 x-extrapolation of the R106 levels B and R2x lands within 0.07% (r 0.6) and 0.03% (r 0.9) of the similarity S.
- B. x-discretisation and edge-lag bias. dx = 0.01·W, with W the defect width, so dx/x ∝ S and is about 1.6 times larger for LEA. Today, B sits 0.67% and 0.12% under the extrapolated value, about 3.3·dx/x. If LEA's deficit is k times today's, R_B drops below 1.614 (NO VERDICT, not physics) at r 0.6 once k > 1.97. The lag model gives k ≈ 1.07; strict proportionality to dx/x gives k = 1.6.
- C. Start transient or fit window. The march is not self-similar over dd ∈ [0.5, 1]·dd_end in the LEA run only. The stop test is on width, so it cancels to first order.
- D. The discrete anchor leaves the other side's 1% point. A >1% wiggle from remesh interpolation or a non-monotone step makes lobe_anchor return an interior vertex (A86.3, discrete).
- E. Implementation fault: sides swapped, or c applied twice. The unit tests cover only the start profile.
- F. The similarity model shared by D86 T2 and the referee is wrong. Checked: the march's 'stream' branch is κH, l²|S|, ν 1e-7, with no other term. Unlikely, given A's evidence.
- G. c′ = 1.236 relabelling (rival M). By construction it gives the same headline; the judge found R_M/R_L = 1.00055 and 1.00002.
- H. y-grid or remesh (×1.5 at 75%). LEA's edges sit about 10% further out, so it remeshes earlier.
- I. u-floor: ruled out by construction (umin = 0.01 < u ≥ r). Control only.
- J. Scorer reading: §12.2 does not fix which R106 levels give e_R.

DISCRIMINATING RUNS (all in sigma.march, scorecard._job 'mix', against `principle` at the same level)
- D1, a reading of levels already listed in §4: R_B; R_2x (mix_dx 0.005); R_2y (mix_n 1601); R_ext = 2R_2x − R_B.
- D2, rival M with today's anchor, const c = 1.236: Y_{hi,lo} = y_50 + 1.236(y_1%{hi,lo} − y_50), l = κ·H(y − Y_lo, Y_hi − y). Run at B and R2x on both rows (4 short marches). Metric: R_L/R_M.
- D3, from the LEA histories: n_dip, the number of stations where a_hi ≠ y_1%,lo or a_lo ≠ y_1%,hi.
- D4, from the same histories (no new run): S on the sub-windows dd ∈ [0.5, 0.75] and [0.75, 1]·dd_end. Metric: the relative drift between the two, LEA minus today.

| Rival | R_B (0.6 / 0.9) | R_ext | R_L/R_M | n_dip | D4 drift |
|---|---|---|---|---|---|
| A | 1.618-1.624 / 1.624-1.625 | 1.6246±0.002 / 1.6254±0.001 | 1.0006±0.0005 / 1.0000±0.0005 | 0 | <0.3% |
| B | <1.614 possible | as A | as A | 0 | <0.3% |
| C | either | off by >0.3% | as A | 0 | >0.3% |
| D | either | off | off by >0.1% | >0 | either |
| E | either | off | off by >0.1% | either | – |
| F | off | off from the similarity value, and so is R_M | as A | 0 | – |
| G | identical to A | identical | 1.0006 | 0 | identical |
| H | – | – | – | – | R_2y/R_B − 1 > 0.2% (A: <0.1%; today −0.02% / +0.02%) |

How the uncertainties were set: the A-row R_B range is the bracket k ∈ [1.07, 1.6]; the ±0.002 is today's extrapolation-to-similarity gap; ±0.0005 on R_L/R_M is a guess (the x-errors of L and M cancel, since their S differ by 0.06%).

What separates what:
- B from A: the gap R_ext − R_B. A predicts ≤0.4%; B predicts >0.7%.
- C from A and B: R_ext together with D4.
- D and E from A: D2 and D3, by a margin about 5 times the noise.
- G (M) is not separated by anything here (0.06%).

CONTROLS AND BASELINE
- Fresh S_today at 9d0b57b equals 0.05803137 and 0.05800136.
- Picard at-cap count is 0 in all four mix runs (today 0 in 1517 and 7192 steps).
- Remesh count inside the fit window, logged for both runs.
- Log min(u) − umin > 0.
- P86a identity rows; S-A (0.0672 / 0.0666) and k-ω (0.0458 / 0.0435) mix rows unchanged; textbook baseline 0.0844.
- Freeze e_R as the max over R2x and R2y of each run's |ΔS/S|, so it is fixed before the run.

FOLDING INTO R117 BEFORE GATE
- D1, D3 and D4 are logging and reductions only, and can go into the reservation.
- D2 is minutes of compute and can also go in.
- Freeze their predictions as readings. P86b″'s verdict rule stays unchanged.
- If R_B lands in NO VERDICT while R_ext ≈ 1.625, the write-up should name rival B (numerics), not A86.2″.

RESIDUAL AMBIGUITY
- L against M (A86.1) cannot be separated on any mixing-layer run (0.06%). Outside the mixing layers, only the sign of a sub-1% wall-jet change (P86c′) separates them.
- A test would need a start or state that carries a splitter-plate wake: Mehta r 0.7-0.9, committed in data/mixing_layer_mehta1991. There L anchors at the wake minimum and M does not. That needs a new frozen derivation and runs into the >1% jump limit (§12.1). It cannot be folded in.
- B and C partly overlap if both effects are under 0.2%.

SEEN
- Read: D86 §0-§14; R117.md; `validation/turbmom_d86_lobe_anchor.log` T1, T2, R1, R2, E4; referee `D86_check/sp.py`; `sigma.edges`, `lobe_anchor`, `march` (geometry, W/dx, remesh, umin); `scorecard` mix job; R106 verdict and R0 log (Picard counts).
- Computed: `python3 -I -c` loading `validation/turbmom_r106_{R0,R2y,R2x}.json['values']['Principle']`.
  - r 0.6: B 0.0580314, R2y 0.0580187, R2x 0.0582254; extrapolated 0.058419, 0.07% above similarity.
  - r 0.9: B 0.0580014, R2y 0.0580129, R2x 0.0580359; extrapolated 0.058070, 0.03% below similarity.
- From these, the R_B bracket and the k threshold of 1.97 above (arithmetic only). No LEA or M run was made.

NOT CHECKED
- The real dx/x of an LEA march.
- The pre-GATE tests in tests/test_d86_lobe_anchor.py.
- Whether S-A's march calls edges().
- The wall jet's P86c′ (beyond the D86 log).
- r 0.

Files: /tmp/claude-0/s/755704392552/scratchpad/r117_11be09a/reports/turbmom_results/R117.md, /tmp/claude-0/s/755704392552/scratchpad/r117_11be09a/src/turbmom/sigma.py, /tmp/claude-0/s/755704392552/scratchpad/r117_11be09a/src/turbmom/scorecard.py, /tmp/claude-0/s/755704392552/scratchpad/r117_11be09a/validation/turbmom_r106_R2x.json
