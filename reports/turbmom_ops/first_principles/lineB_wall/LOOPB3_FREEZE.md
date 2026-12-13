# LOOPB3: the wall-free LOOP4 state as the active part of the log layer, blind on unopened DNS (freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Committed and pushed before `fpB3_active_ratio.py` exists
and before any row of the files below is read (READMEs and header lines only were read, for the column layouts).

## Statement tested (the reading made after LOOPB1, now frozen)

Exact (LOOPB1 section 1, limit `c -> 0`): eddies larger than the wall distance add `uu` and `ww` at height `y` and no
`vv` or `-uv`. Hence the ratio `-uv/vv` at height `y` is set by the eddies of size `y` or smaller alone.
Assumption X1: those local eddies are in the wall-free LOOP4 state (coupling rate, `s = 0.45`), whose committed
ratios are `vv/q^2 = 0.182`, `-uv/q^2 = 0.127` (LOOP4, 689b8c1). Nothing is rerun; no number is fitted.

Prediction: in the log layer of every wall flow and at every Reynolds number, `-uv/vv = 0.127/0.182 = 0.698`.

## Data and scoring

Window in every file: `3 sqrt(Re_tau) < y+ < 0.15 Re_tau`; median of `|uv|/vv` over the window (`vv` wall-normal or
radial; squares taken where the file gives r.m.s. values). `Re_tau` from the file header, else the largest `y+`
(internal flows); boundary layers use `0.15 delta_99`.
Scored sets (`Re_tau >= 900`): pipe `data/pipe_dns` 1140, 2000, 3000, 6000, 12000; Couette `data/couette_dns`
coue986, Cou1000, Cou2000; channel `data/channel_dns` Hoyas-Jimenez 950, 2000 and Lozano-Duran 4200; boundary layer
`data/bl_dns` every file whose header gives `Re_tau >= 900`. Lower Reynolds numbers are printed, not scored.

- **B3-a:** every scored set within 10% of 0.698.
- **B3-b (Reynolds-number trend):** least-squares slope of the scored medians against `ln Re_tau`, times `ln 10`,
  smaller than 0.07 in magnitude (less than 10% of the value per decade).
- PASS only if both hold. A set that cannot be read as described is reported and counts as a failure of the test's
  execution, not of the model.
- Reported: `vv/q^2` and `-uv/q^2` per set against `ln Re_tau` (the reading says both fall with Reynolds number as
  the inactive `uu`, `ww` grow; printed, not scored).

## Seen and remembered

Seen: Lee-Moser channel `-uv/vv` medians 0.731 (5200, LOOPB2 log) and 0.744 from the 1000 ratios (LOOPB1 log); so
the model is known to be 5 to 6% low on that one flow, which is why the limit is 10% and not 15%. Not seen: any row
of the scored files. Memory: `vv+` of about 1.1 to 1.3 in log layers; Couette flow has constant total stress and
strong large rolls; pipes have slightly different `vv`. I do not know how the ratio differs between flows.

## Rivals

- Any model with `-uv/vv` near 0.7 passes; this number is close to the classical structure parameter. A pass says
  the wall-free state is not contradicted, not that the hand-over model is needed.
- `-uv+` in the window is below 1 at finite Reynolds number (viscous and outer corrections), and falls with height
  in channels, pipes and boundary layers but not in Couette flow; a flow-to-flow spread from this alone is expected.
