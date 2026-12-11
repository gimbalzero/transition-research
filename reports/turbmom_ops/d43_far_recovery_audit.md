# D43 audit of far-recovery mixing length

Queue item 7 at `6285ebb`. Replay D43 and evaluate its section 6
expectation for [assumption 45](discriminator/assumptions.md) on the
Driver–Seegmiller 6° profiles. The earlier D42 audit covered x/H 9.1 and
10 in the same dataset. The x/H 20 and 32 rows targeted here have yet to
be evaluated in this audit. This is a fixed-data check of D43's scoring
and its interpretation.

## Checks fixed before evaluating the far-recovery rows

- At x/H 20 and 32, select the native points nearest y/H 0.15, 0.2, 0.3
  and 0.4. Use the adjacent one-sided slopes, exclude a nonpositive
  slope and report any difference between the requested and sampled
  height. Compute D43's conservative ratio `R_lo = l/(κy)` using the
  larger of the two slopes, and `R_rel = R_lo/R_log` using the exact log
  profile sampled at the same three heights. Use `κ = 0.41`.
- Use D43's unchanged decision rule. A station is consistent if at least
  three values of `R_rel` are at least 1.15 and contrary if at least
  three are no greater than 1.05. Otherwise the station is mixed. An
  overall conclusion requires the same decisive outcome at both stations.
  Reproduce the available 0° station controls before interpreting the 6°
  result.
- Check the interpretation in physical units by reporting `R_lo` beside
  `R_rel`. Compare `R_lo` with the geometric bound of one. As a separate
  sensitivity, replace the log-profile correction by an exact half-power
  profile on the same three heights, as considered by D43. Apply the
  same thresholds to that sensitivity. Repeat with a second neighbour
  where the native archive brackets a wider stencil, marking equivalent
  checks that cannot be made at the lowest sample.
- Show a separate stress-sampling and velocity-rounding envelope for
  `R_lo`. Use D42's ±2σ covariance perturbation and the source table's
  0.001 `U_ref` rounding increment. The envelope leaves systematic LDV
  errors and shot-to-shot variability unquantified.
