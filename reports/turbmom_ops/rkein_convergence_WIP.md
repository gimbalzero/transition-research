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
