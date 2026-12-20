# Rkein march convergence: work in progress (paused 2026-12-20)

Screen-grade. Nothing here is a scored number. The helper session was paused under the three-session cap and
held for the owner's word before pushing; the coordinator copied its findings from the session record so that they
are not lost. Its scripts were in that session's scratchpad and are gone; a resume rebuilds them.

## Findings (Rkein only)

- **Main cause: the U_e(x) input.** `evolution.csv` samples U_e every 1 code unit with noise of about 1.6e-3.
  Linear interpolation makes the slope noise about five times the mean slope; 43% of the 1-unit intervals have a
  favourable gradient. Marched C_f is 10–28% rms jagged and tracks the local U_e slope (correlation −0.66 to −0.76
  for S-A). Refining dx or n moves C_f at a station by up to 27%.
- **With U_e smoothed** (Gaussian σ = 4 code units, then a cubic spline), dx and n refinement converges. Largest
  difference across (n 320, dx×1), (n 640, dx×½), (n 1280, dx×¼): c1 0.43%, k-ω 0.70%, S-A 2.52% (first-order step
  error at the coarsest level; the two finest agree within 0.5%).
- **Smoothing width is an input choice, not a numerics fix.** σ 4 and σ 8 agree within about 0.7%; σ 2 leaves 2–3%
  unconverged; σ 16 starts to smooth the real β change (C_f shifts 1–2%). It must be frozen before any re-score.
- **Second cause, k-ω only:** sporadic single-grid outliers (σ 8 at n 1280: −3.3%; σ 4 at n 1920: −0.8%); the
  turbulent edge lags from X ≈ 200 while Picard is converged. Likely front propagation into near-zero free-stream k.
  Not fixed.
- **Picard cap:** S-A ends every step at its cap of 40, k-ω most steps with raw U_e. Whether a higher cap changes
  C_f is unchecked.

## Resume here

1. Put the U_e smoothing behind an option (default unchanged, bit-identical), with σ frozen in writing first.
2. Check the Picard cap (40 vs 160) on all three columns.
3. Three-level convergence for c1, k-ω and S-A; chase the k-ω edge outliers.
4. No re-scoring of R118 in this task.

## Frozen choice of U_e smoothing width (written 2026-12-20 17:46Z, before any smoothed march is run)

**sigma = 4 X-units** (Gaussian filter on the 1-unit samples of `evolution.csv` with mode "nearest", then a cubic
spline in X, over the whole table). X is in outer units; delta99 over the march is 11.7 to 32.8 X-units.

Why, from U_e alone (no C_f, no target, no solver was used). Over X = 54 to 697.875 the mean slope is
-3.4e-4. Slope scatter about its own slowly varying trend (a 40-unit Gaussian trend), and the fraction of 1-unit
intervals with a favourable slope (dU_e/dX < 0 is the APG sign here, so "wrong sign" means dU_e/dX > 0):

| sigma | slope scatter / |mean slope| | wrong-sign fraction |
|---|---|---|
| 0 (raw) | 3.9 | 0.585 favourable-looking in the sense of the WIP note (43% wrong sign in the earlier count) |
| 2 | 0.45 | 0.975 APG-signed |
| 4 | 0.10 | 1.000 |
| 8 | 0.07 | 1.000 |
| 16 | 0.06 | 1.000 |

Rule: the smallest sigma on {2, 4, 8, 16} for which slope scatter is at most 10% of the mean slope and every
interval has the APG sign, and which stays below delta99_min / 2 = 5.9 so that it cannot smooth the boundary layer's
own streamwise scale. sigma = 4 is the only value meeting both ends. Larger sigma buys nothing in U_e noise and
moves toward the real beta change (WIP finding, sigma 16). The earlier session's observation that sigma 4 and 8 agree
is not used as the reason. sigma is not varied or retuned after this commit. The sigma 2 / 8 runs, if any, are
sensitivity checks, labelled so.

## Result (2026-12-20, screen-grade numerics; no target read, nothing scored)

Option: `turbmom_d70_t2p.rkein(..., ue_sigma=None)`; `None` is the old path, untouched. Script
`validation/turbmom_rkein_conv.py`, log `validation/turbmom_rkein_conv.log` (9 min on one core). sigma = 4 as frozen above.
Levels L1 (n320, dx 1), L2 (n640, dx 1/2), L3 (n1280, dx 1/4). Grid X = 90..690 in steps of 10 (from the first station).

| column | max abs L1-L2 | max abs L2-L3 | stations L2-L3 | within 2% |
|---|---|---|---|---|
| c1 | 0.47% | 0.19% | 0.16% | yes |
| k-omega | 0.58% | 0.39% | 0.26% | yes |
| S-A | 2.14% (X 90, first-order step) | 0.45% | 0.39% | yes (L2 vs L3; L1 is just outside) |

- **Picard cap 40 vs 160** (at L2): c1 0.004%, S-A 0.000%, k-omega 0.19% (max, at X 90). The cap does not matter once
  U_e is smooth. (Raw-U_e behaviour was not re-run.)
- **Start transient, X < 90**: not converged for k-omega at any level (C_f rings, 17 to 22 e-4 at X 58-60, and moves
  with the Picard cap by up to 5%): the DNS start profile is not in equilibrium with the k-omega closure, so the
  first steps are a closure adjustment, not a discretisation error. c1 and S-A are smooth there. Excluded from the claim;
  no station lies in it (first station X = 91.1).
- **k-omega edge-lag outliers**: with sigma 4 none seen. Extra sweeps (n1920 dx 1/4, n1280 dx 1/6, n1920 dx 1/6) differ
  from L3 by at most 0.16% on X 90..690. The WIP's sporadic outliers (sigma 8 at n1280, sigma 4 at n1920 with the
  earlier code) were not reproduced; sigma 8 was not re-run. Nothing to fix in numerics; the cause stays unexplained.
- Scope: convergence with the smoothed U_e only. The raw table stays unconverged (a data-input issue); results on it
  need either this option or a statement of that scatter. Whether sigma 4 is the right input for any scored row is the
  coordinator's decision.

Proof of unchanged defaults (at 4b2f437): `tools/verify_logs.py` reproduces `turbmom_d70_t2p.log`, `turbmom_r118_apg.log`
(both call `rkein` with the default) and the new `turbmom_rkein_conv.log`: all OK. No test in `tests/` imports the touched
module, so there is no pytest to run on it. `check_repo.py` fails on 9 pre-existing `inputs` items (r105_s2, scorecard_unified,
unify_engulf logs older than commit 67c6497), none from this branch. No R118 re-score, no target comparison.
