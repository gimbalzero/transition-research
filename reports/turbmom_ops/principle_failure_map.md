# Principle failure map under the current bar reading (benchmark v6, Result 116 lower end)

**Diagnostic, screen-grade, not evidence for any law.** It reads committed JSONs only. No solver was run. It changes no
band, scorer or benchmark file. Written 2026-12-18 on main 86b8b45.

## Reading chain and reproduction

The rows and families come from `reports/turbmom_ops/progress_benchmark.json`: wall 26, bl 34, free 11 and sep 5, so 76
rows. The values follow the chain in `validation/turbmom_r116_candidates.py`, applied to every cell and not only to
candidates:

1. `turbmom_r106_verdict.json` `cells[col][key]`: Vf, label and tags. A cell passes iff it is CONVERGED and `new_pass`
   (the R109 S reading).
2. `turbmom_r113_rescore.json` `moved`: the new value and mark replace these (for the Principle, S:mix0 by F7 and
   apg:m16n/m18n by F1).
3. `turbmom_r115_rescore.json` `cells[col|key].on`: all 25 APG cells, F8 on. Vf, tags and `r115_pass` replace these.
4. `turbmom_r116_rescore.json` `cells`: the 133 band-edge candidates. DECIDED IN passes. DECIDED OUT, UNDECIDED and NOT
   TESTED fail at the lower end, and a kept tag fails at both ends.
5. Rows outside the R106 verdict count as failed, as in R109 rule 3 (`turbmom_r109_rescore.json` `rule3`). These are
   the wall jet S and y_m/y_½ (values from `turbmom_scorecard_k.log`) and the 5 separated rows (no solver).

The rebuild matches every count:

| Column | before R116 (R113/R115) | R116 lower end | R116 `columns` | match |
|---|---|---|---|---|
| Principle | wall 20, bl 23, free 2, sep 0 | wall 20, bl 21, free 2, sep 0 | lo 20/21/2/0, hi bl 25 | yes |
| k-ω 2006 | 18 / 5 / 7 / 0 | 18 / 6 / 7 / 0 | lo 18/6/7/0 | yes |
| S-A | 10 / 10 / 4 / 0 | 10 / 16 / 4 / 0 | lo 10/16/4/0 | yes |

The Principle passes 43 of 76 rows at the lower end. It fails 29 rows and has 4 UNDECIDED. The upper end (UNDECIDED counted
as passed) is 47 of 76.

## 1. Rows the Principle does not pass

How to read the table:
- Values are the signed error in % for wall and bl rows. For free rows they are the value against its band.
- "Beyond edge" is in percentage points for error rows, and relative to the nearest edge for free rows.
- V* is R116's extrapolated value.
- The source is the JSON that sets the mark. The base value comes from R106 unless the source says otherwise.

### 1a. FAILED (29)

| Fam | Row key | Flow, condition | Band | Principle | Beyond edge | Why | Source |
|---|---|---|---|---|---|---|---|
| wall | par:couette170 | plane Couette, Re_τ 170 | ±3 | −3.50 (V* −3.50) | 0.50 pt under | DECIDED OUT (u ≈ 0) | r116 |
| wall | par:couette258 | plane Couette, Re_τ 258 | ±3 | −3.90 (V* −3.90) | 0.90 pt under | DECIDED OUT | r116 |
| wall | par:couette509 | plane Couette, Re_τ 509 | ±3 | −6.95 | 3.95 pt under | outside, CONVERGED | r106 (R109) |
| wall | par:couette989 | plane Couette, Re_τ 989 | ±3 | −6.25 | 3.25 pt under | outside, CONVERGED | r106 (R109) |
| wall | par:couette1033 | plane Couette, Re_τ 1033 | ±3 | −5.46 | 2.46 pt under | outside, CONVERGED | r106 (R109) |
| wall | par:open_channel181 | open channel, Re_τ 181 | ±3 | +3.50 (V* +3.50) | 0.50 pt over | DECIDED OUT | r116 |
| bl | apg:b1n:600 | APG (Bobke b1n), x = 600 | ±5 | −15.09 | 10.09 pt under | outside, F8 on | r115 |
| bl | apg:b2n:600 | APG b2n, x = 600 | ±5 | −17.61 | 12.61 pt under | outside, F8 on | r115 |
| bl | apg:m13n:600 | APG m13n, x = 600 | ±5 | −16.89 | 11.89 pt under | outside, F8 on | r115 |
| bl | apg:m16n:600 | APG m16n, x = 600 | ±5 | −19.04 | 14.04 pt under | outside, F8 on | r115 |
| bl | apg:m18n:600 | APG m18n, x = 600 | ±5 | −18.80 | 13.80 pt under | outside, F8 on | r115 |
| bl | apg:b1n:1500 | APG b1n, x = 1500 | ±5 | −6.13 (V* −6.18) | 1.18 pt under | DECIDED OUT (u 1.2%) | r116 |
| bl | zpg:1007 | ZPG (Schlatter & Örlü), Re_θ 1007 | ±3 | −6.26 | 3.26 pt under | outside, CONVERGED | r106 (R109) |
| bl | zpg:1421 | ZPG, Re_θ 1421 | ±3 | −5.27 | 2.27 pt under | outside, CONVERGED | r106 (R109) |
| bl | zpg:2001 | ZPG, Re_θ 2001 | ±3 | −3.36 (V* −3.39) | 0.39 pt under | DECIDED OUT (u 0.3%) | r116 |
| free | S:plane_jet | plane jet, self-similar | 0.100–0.110 | 0.1814 | +65% over | outside, CONVERGED | r106 (R109) |
| free | S:round_jet | round jet, self-similar | 0.086–0.102 | 0.1239 | +21% over | outside, CONVERGED | r106 (R109) |
| free | ratio:wake_jet | S_wake / S_plane jet | 0.55–1.05 | 0.383 | −30% under | outside (follows the jet) | r106 (R109) |
| free | ratio:round_plane | S_round / S_plane | 0.82–1.00 | 0.683 | −17% under | outside (follows the jets) | r106 (R109) |
| free | S:mix0.6 | mixing layer r = 0.6, marched | 0.06–0.11 | 0.0582 | −3.0% under | outside, CONVERGED | r106 (R109) |
| free | S:mix0.9 | mixing layer r = 0.9, marched | 0.06–0.11 | 0.0580 | −3.3% under | outside, CONVERGED | r106 (R109) |
| free | S:mix0 | mixing layer r = 0, marched | 0.06–0.11 | 0.204 (B 0.0577; R106 Vf 0.122) | — | NOT CONVERGED: FLOOR, GRID-x, GRID-y (R113 F7) | r113 moved |
| free | S:wall_jet | wall jet, marched, S | 0.073–0.081 | 0.0694 | −4.9% under | outside; not in the R106 audit (rule 3) | r109 rule3; scorecard_k.log |
| free | ym:wall_jet | wall jet, y_m/y_½ | 0.13–0.17 | 0.117† | −10% under | outside, † (two grids differ by more than 2%); rule 3 | r109 rule3; scorecard_k.log |
| sep | backward-facing step x_r | Driver & Seegmiller | 6.0–6.6 | — | — | no solver | benchmark JSON; r109 rule3 |
| sep | periodic hill x_reat | Re_H 10595 | 4.4–4.8 | — | — | no solver | same |
| sep | NASA hump bubble length | Greenblatt et al. | 0.40–0.49 | — | — | no solver | same |
| sep | NACA 4412 x_sep | α 13.87°, Re 1.52e6 | 0.78–0.87 | — | — | no solver | same |
| sep | cylinder L_r | Re_D 3900 | 1.3–1.6 | — | — | no solver | same |

### 1b. UNDECIDED (4; failed at the lower end, passed at the upper end)

| Fam | Row key | Flow | Band | V (R115) | V* (R116) | U | Why |
|---|---|---|---|---|---|---|---|
| bl | apg:b1n:1800 | APG b1n, x = 1800 | ±5 | −4.58 | −4.60 | 1.52% | the y knob oscillates; U above the margin 0.42% |
| bl | apg:b1n:2100 | APG b1n, x = 2100 | ±5 | −3.97 | −3.97 | 1.78% | the same; margin 1.08% |
| bl | apg:b2n:1500 | APG b2n, x = 1500 | ±5 | −4.15 | −4.19 | 1.90% | the same; margin 0.85% |
| bl | apg:m13n:1500 | APG m13n, x = 1500 | ±5 | −5.22 | −5.25 | 1.53% | the same; margin 0.27% (outside at V*) |

Count of rows not passed: wall 6, bl 13 (9 failed and 4 undecided), free 9 and sep 5. That is 33, which equals 76 − 43.

## 2. Failure groups and how the two reference models do on the same rows

P is pass and F is fail, at the R116 lower end. "–" means no solver. Every reference mark below is from the same rebuilt
chain.

| Group | Rows | Principle sign | k-ω 2006 | S-A |
|---|---|---|---|---|
| G1. APG at x = 600 (the early ramp, about 250 units after the inflow at x ≈ 347) | 5 | all under: −15 to −19% | 0/5 (−10.5 to −13.8) | 0/5 (−15.9 to −21.9) |
| G2. Mild APG at the first stations, x 1500–2100 (b1n, b2n, m13n) | 1 F and 4 U | all under: −4.0 to −6.2 | 2/5. Passes b1n:1500 (+2.1) and m13n:1500 (R116 IN). Fails b1n:1800/2100 and b2n:1500 (+6.7 to +8.9, over) | 4/5. Fails only b1n:2100 (CAP) |
| G3. Plane Couette, Re_τ 170–1033 (1975 passes at −2.67) | 5 | all under: −3.5 to −7.0. Worst at 509, then recovers | 0/5 (−9.8 to −13.3) | 0/5 (−14.4 to −16.8) |
| G4. ZPG at low Re_θ, the stations nearest the start (Re_θ 677) | 3 | all under: −6.3, −5.3, −3.4. Drifts toward 0 with Re_θ | 3/3 | 1/3 (fails 1007 and 1421, passes 2001) |
| G5. Jets too fast while the wake passes, and the two ratios | 4 | plane jet +65% and round jet +21% over; ratios under as a consequence | 4/4 | 1/4 (wake/jet only; the round-jet cells carry CAP, GRID-y, CYCLE, BRANCH) |
| G6. Mixing layers | 3 | r 0.6 and 0.9 just under (−3%); r 0 not converged (FLOOR, GRID) | 3/3 (R113 F3) | 3/3 (R113 F3) |
| G7. Wall jet, S and y_m/y_½ | 2 | both under | 0/2 (0.0991 over; 0.103† under) | – (no solver) |
| G8. Open channel, Re_τ 181 (low-Re wall) | 1 | over, +3.5 | F (+8.6) | P (−1.5) |
| G9. Separated rows | 5 | no solver | – | – |

The Principle under-predicts C_f or drag on every failing wall-bounded row except open channel 181 (G1–G4). In free
shear it is too fast in the jets and slightly too slow in the mixing layers and the wall jet.

Groups G1 and G3 fail in all three models. On them the Principle is the closest to the band, but no model passes. Groups
G4, G5 and G6 (10 rows) are passed by k-ω 2006 and failed by the Principle. They are the rows where a standard fitted
model already does what the Principle does not.

Of the Principle's 33 rows not passed, k-ω 2006 passes 12 and S-A passes 10.

The three largest groups by row count:
- G1 + G2, APG: 10 rows, all under-predicted. 4 of them are undecided and only the 5 at x = 600 are far outside.
- G5 + G6 + G7, free shear: 9 rows.
- G3 + G8, Couette and low-Re wall: 6 rows.

For comparison, `reports/turbmom_ops/error_size.md` gives the size of each miss (z) under the earlier R113 reading.

## 3. What the pattern suggests (hypotheses, not evidence)

Each item is an assumption that could be tested, with what the derivation log has already tested. Items already ruled
out (requirements.md, "What the negatives ledger already rules out") are not proposed again.

- **G1, x = 600.** The cause is common to the one-point closures: their near-wall state adapts too fast to the local
  pressure gradient after the ramp starts.
  - D69 refuted inflow development (ledger #85): the deficit appears within 75 units of any start, and from an inflow
    whose C_f matches the LES to 0.1%. The deficit grows with the local β.
  - D68 refuted inflow or edge bias for the Principle. F8 is already on.
  - D70 tested a second quantity Z (history, local or target) on the Principle: NEGATIVE as frozen.
  - Already ruled out: a streamline lag of the stress, and a streamline relaxation of the length.
  - Still open as an assumption: the missing piece is a near-wall response to the pressure gradient within one or two
    δ, in the inner or buffer length. D72's √τ̂ inner branch passed its a-priori test (P72a 12/15, P72b 13/15, mostly
    on one DNS). D73 then showed that the same branch adds 9–13 points to the whole-layer frozen-stress excess. An
    inner fix alone is therefore expected to move the error elsewhere.
- **G2, mild APG at the first stations.** All misses are under-predictions and close to the edge. 4 of the 5 are within
  discretisation uncertainty.
  - D65 (revision 1) found the Principle's inner and middle length 10–29% below its ZPG value on the measured state,
    falling further as β grows, and its outer length 13–14% too long at m18n.
  - D67: the needed length factor rises monotonically with a pressure-gradient history descriptor.
  - Already ruled out: a geometric outer length in pressure gradient (D40, D41), the D38 APG change to the wall region,
    and D76's Φ_W outer factor (not separable from a constant 0.80).
  - D74 and D75 left open whether the outer excess is "outer length too long" (R1) or "wrong outer reference for the
    frozen stress" (R4). D75 found this not testable with the available data (ledger #94 OPEN).
  - Untested assumption: G2 is the decaying tail of G1, with one cause. A test: do the G2 errors fall with x at the
    rate the G1 deficit relaxes in D69's marches?
- **G3, Couette.** Already established: no outer cap where the stress does not fall, and energy transport into a core
  of uniform stress (D34, D36: about 12 of 15 points are the dissipation length; D37 OPEN).
  - Already ruled out: an outer cap of the tested forms shared with the channel.
  - D80: no k-ω-class closure gives both the channel core and Couette. D81 (RDT anisotropy for the rolls) is parked
    (K2c and K2d gave NO VERDICT; screen-grade on a fitted host).
  - The non-monotone Re trend (worst at Re_τ 509, passing at 1975) is unexplained. It could be tested against the
    roll-scale share of transport across Re_τ.
- **G4, ZPG at low Re_θ, and G8, open channel at Re_τ 181.** These are low-Reynolds-number effects of the wall layer
  and the development after the start.
  - D24 and Result 94: the boundary-layer C_f error drifts about 8 points over Re_θ 1000–4000, and "that drift was the
    wall layer" (Result 95 at high Re passes).
  - Testable: is the G4 error a function of Re_τ alone, shared with the duct rows at the same Re_τ? Channel 186 passes
    at +1.7 and open channel 181 fails at +3.5, which is the opposite sign. Or does the start at Re_θ 677 carry a
    development deficit, as in D69's #85 for APG? k-ω 2006 passes all of G4, so the cause is not one shared by all
    one-point closures.
- **G5, jets against the wake.** Established in the D55–D61 synthesis: the miss lies in the step from time to space.
  - The Principle's plane-jet length is long because its edge reference (1.118 × the 1% point) reaches into the jet's
    tail. The needed length factors are plane jet 0.74–0.78 and round jet 0.83–0.91, with the wake at 0.93–1.23.
  - Already ruled out:
    - a local algebraic eddy-viscosity shape law (Results 54–68; class bounds D45, D48, D51);
    - Pope's invariant as a pair fix (D58);
    - the interface (γ = 0.5) edge with one constant (D64).
  - D63: in k-ω the edge is the lever, through suppression of free-stream sensitivity, which is not cross-diffusion as
    such.
  - Untested assumption: the Principle's edge reference, not its length scale, carries the jet excess. A test: re-read
    the edge with a definition free of free-stream sensitivity, keeping the parallel rows bit-identical (D62 condition).
- **G6, mixing layers.** r 0.6 and 0.9 sit 3% under the lower edge, the opposite sign to the jets. D55 gives a needed
  factor of 1.02–1.38 at r 0.6. S:mix0 is a numerics item first (FLOOR, GRID), not a physics one.
  - Testable: does one edge change that shortens the jets lengthen the mixing layer? D64 says that for the interface
    edge, no single c serves both.
- **G7, wall jet.** S and y_m are both low. The y_m cell is not grid-converged (†). D44 found that wall-jet S decides
  R61's one-β negative. Nothing has been tested on the Principle itself. A first step is a numerics check of y_m.
- **G9, separated rows.** No solver exists for any column. D39, D42, D43 and D53 rule out wall ownership of the
  separated shear layer and a wall-distance length there. This is a missing-capability item, not a closure diagnosis.
