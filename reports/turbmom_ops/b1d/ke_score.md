# B1D: score of the k-epsilon yardstick (Launder-Sharma)

The text down to "Results" was committed before any value of the run was opened.

## The column as run

- Launder-Sharma (1974) low-Reynolds-number k-epsilon, a further yardstick, not one of SPEC section 7's reference models.
  Page: [baseline_ke.md](baseline_ke.md). Published constants, no Yap or other correction, nothing tuned:
  Cmu 0.09, C1 1.44, C2 1.92, sigma_k 1, sigma_eps 1.3, fmu = exp(-3.4/(1+Re_t/50)^2), f2 = 1 - 0.3 exp(-Re_t^2), with the
  D and E wall terms; k = eps = 0 at walls. Sink flow carries floors on omega and k (baseline_ke.md section 10).
- Code c75d57e371b7b2033e6b0a42253b1a25d4d8a5b4; run d8ae3b63de5f, 99 wall rows ([launch_ke.md](launch_ke.md)).
- **F4** injection/suction: "not run: not verified", so there is no F4 family score.
- **Free shear** (F7): "not run".
- **Rough-wall rows:** "cannot run", a fail: the model as published has no roughness condition.
- **Residual limit:** every accepted solve has a scaled residual of at most 1e-4. The limit and the split-march fallback
  entered the repository in one commit with their logs (6de8da5), so their order cannot be shown; genuine states measure
  at most 4e-6 and the false ones 0.57 and more.
- **Second code written from the same model page**: agreement between the codes does not test the page.
- **Not a blind or unseen calibration.** The rows were not set blind, and what the model's authors fitted it on was not
  read (calibration "unverified"): F8 and the low-Reynolds-number rows of F1 may not be unseen tests.
- **Correction to the reader's page.** Its "pass" on checks 1 and 2 of SPEC section 8 for free shear and F4 cites
  wall-flow logs and does not count: neither was run.

## Limits of the freeze (SPEC section 13, verbatim)

Every table of results on these rows repeats the ones that apply.
- 67 of the 106 bands are the chosen floor, not a measured uncertainty.
- Second edition. Annulus outer wall at radius ratio 0.111 (±4.97%) and Corenflos Poiseuille-type moving wall (±5.63%)
  catch only errors above about 5%.
- Contradictions that remain between sources: Corenflos intermediate fixed wall (4.7 limits) and Poiseuille-type fixed
  wall (1.4) against KKH, both sides scored, by a comparison that assumes a Reynolds trend; annulus inner wall at radius
  ratio 0.1 against Wang et al. (5.6% against a 1% limit; Wang is not scored). The Couette rows are recorded contradictory
  (1.11 to 1.81 limits), though one smooth curve, not listed beforehand, meets all six (0.82). The rotating-pipe source at
  N 0 is marginal (1.08) against the joint pipe law and agrees with the pipe row at the same Re_b (0.10). **A full pass
  is not claimed to be possible.**
- Limits not confirmed: curved channel convex R 3, 10, 20 and 40.5 and rotating pipe N 4 (their profiles do not close the
  momentum balance; cause not established); supersonic CH15A (an independent simulation differs by 3.1%); rough pipe r/k
  30.6 and 60 (scatter of the source's own points). Rough pipe r/k 15 is not on this list: its scatter was mostly misread
  values in our file (the farthest point is -1.8% on the scan, not -4.3%; two readings agree, `nikuradse_second_reading.md`).
- Known data errors, rows unchanged (coordinator, 2026-12-22). (a) Rough pipe r/k 15: the scan prints log Re 6.008 where
  the row uses 6.006 (Re 0.46% low, lambda unchanged). (b) Rough pipe r/k 126, **a declared exception to the selection
  rule** (the largest-Re fully rough point of each r/k): the rule picks log Re 5.987, a point missing from our file, with
  lambda 0.46% lower. The row keeps 5.970, a correct reading whose columns agree; the printed k_s+ of the 5.987 line
  contradicts its other columns. A verdict on r/k 126 that a 0.46% lower centre would flip is reported as undecided.
- Every count of passed rows published for the second edition stands beside the same count under the first edition.
- **Text at the top of every table of results on these rows** (second edition). The scorer's file is unchanged, and where
  it prints 69 of 108 floor limits and 25 centres with no second route, this text holds instead and stands directly above
  the tables:

  > Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
  > 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
  > confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
  > 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.
- Neither the rows nor the bands were set blind (section 9).
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both
  only if its fixed wall lands between 0 and +0.91%.
- Sink flow, Re_θ at K 2.5e-6 (±17.9%): catches large errors only, and the evidence for the width lies on the low side
  only. A pass there does not show accuracy.
- Sink flow, the three H rows and Re_θ at K 2.75e-6: the centres are read off small printed figures (±0.005 in H, ±4 in
  Re_θ), a third of the 1% H band.
- Superpipe 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_τ 3009 and 6010: 0.3% is probably too tight, because independent simulations of this flow at lower
  Re_τ differ from this source by 0.5 to 1.2%.
- 20 of the 106 scored centres have no second route and 13 more are checked only indirectly (section 11 item 5, which
  counts all 108 rows of `rows.json`).
- Results may be called "converged 1-D scores on the wall-bounded 1-D rows". They are not
  comparable with SU2 or v7 scores.
- **Free shear.** A pass means "inside the scatter of measured spreading rates", not accuracy and not prediction: these are
  calibration flows. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the
  jet averaging window were not set blind.
- **Transitional roughness.** The rows test the shape of the transition for a given k_s, not drag from geometry. The two
  Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The
  graphite row at Re_τ 90 also tests the smooth channel near relaminarisation. k_s/δ is 0.145 to 0.222 on three rows.
  **Limits not confirmed: all six transitional rows.** Each row's k_s is an input whose uncertainty no source states, and the limit does not contain it. For grit, one group gives about 1.0 and 0.87 S_z from the same simulations, mainly because the matching line differs. On the source's own curve that is about 0.3 to 0.45 in ΔU⁺, as large as the limit (0.3). For graphite and Barros no second value exists. A pass or a miss on these rows is quoted with this sentence, and a miss by less than 0.45 on a grit row is not evidence against a model's transition. Status and count are unchanged. This holds for every model.
- **Calibration labels** of the 108 rows and of F7 follow different standards (S-A is "source not read" on the first and
  "unverified" on the second; the 108 have no principle-c1 label). They are reconciled before any count is compared
  across families.

## Results

Opened once, 2026-12-22, with the reader and scorer of c75d57e3, all 99 run rows together with the 13 "cannot run" rows.
No held row, no fault, no repeat. The output is unchanged: [ke_run1/page.md](ke_run1/page.md) (notes per row and the
scorer's tables), [ke_run1/answers.json](ke_run1/answers.json), [ke_run1/tables_edition1.md](ke_run1/tables_edition1.md),
hashes in `ke_run1/SHA256SUMS.opened`.

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed by the scorer. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

Neither the rows nor the bands were set blind. Partial: F4 and free shear not run.

| family | passed / run, second edition | passed / run, first edition |
|---|---|---|
| F1 pressure-driven | 7 / 35 | 3 / 35 |
| F2 shear-driven | 4 / 22 | 4 / 24 |
| F3 rotation, curvature | 1 / 27 | 1 / 27 |
| F4 transpiration | not run (2 rows) | not run (2 rows) |
| F5 roughness ("cannot run") | 0 / 13 | 0 / 13 |
| F6 supersonic | 3 / 7 | 3 / 7 |
| F7 free shear | not run (5 rows) | not run (5 rows) |
| F8 accelerating layer | 1 / 6 | 1 / 6 |
| **total** | **16 / 110** | **12 / 112** |
| headline of the families run (mean of F1, F2, F3, F5, F6, F8) | 15.4% | 13.8% |

At w/2, w and 2w (second edition): 11, 16 and 22 of 110.

**Rows the model was not calibrated on.** This page cannot say which they are: no row is declared fitted, and the
calibration is unverified. F8 may not be unseen; without it the count is 15 of 104. The low-Reynolds-number rows of F1
may not be unseen either and are not separated here.

The reader's page prints "tools/b1d_ke_answers.py @ none" for its own commit; it ran from the checkout of c75d57e3.
