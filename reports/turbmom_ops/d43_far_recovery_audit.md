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

The reservation quoted `κ = 0.410` from D42. The primary audit uses
`κ = 0.401` to match D43's script and its published 0° control. The log
also applies the reserved value as a sensitivity. It scales the ratios
by `0.401/0.410` and leaves every 6° station outcome unchanged.

## Results

Both 6° stations are **consistent** under the outcome rule in D43 §6.
All eight native points are valid. The normalized log-profile scores
span **1.56–2.74**. The raw `R_lo` values independently sit above one
at every measured height, spanning **1.36–2.25**.

| `x/H` | `R_lo` at `y/H` 0.15, 0.20, 0.30, 0.40 | Log-normalized score range | Half-power score range |
|---:|---|---:|---:|
| 20 | 2.254, 1.828, 2.153, 1.653 | 1.902–2.742 | 1.772–2.482 |
| 32 | 1.783, 1.954, 1.400, 1.358 | 1.563–2.249 | 1.456–2.095 |

A wider stencil leaves three valid heights at each 6° station. The
lowest height, `y/H = 0.15`, has only one measured point below it. Both
alternate-stencil station outcomes are consistent under either profile
normalization. The lower end of the rounding and stress-sampling
envelope is **1.194** on the native stencil and **1.119** on the wider
stencil. With `κ = 0.410` these are **1.167** and **1.094**. Neither
envelope includes systematic LDV error. These are changes to finite
differences on the measured profile, with no flow solver involved.

The 0° control reproduces D43's published scores. At x/H 20 and y/H
0.15, its **0.991** raw ratio gives a **1.205** normalized score. The
normalized criterion alone can therefore count a point below the
physical bound as consistent. In the 6° case the raw ratios support
the bound excess without relying on either profile normalization.

The 6° stations are **11.7 H** and **23.7 H** downstream of measured
reattachment, using `x_r/H = 8.30` from the [oil-flow table](../../data/backstep_driver1985_profiles/reattachment_table1.csv).
The measurements establish the excess at the sampled heights of this
experiment. Pressure-gradient effects and recovery history remain
coupled, and a wall-like layer below the lowest tested height remains
possible. Source: Driver & Seegmiller (1985), [committed LDV tables](../../data/backstep_driver1985_profiles/README.md).

The [audit script](../../validation/turbmom_d43_far_recovery_audit.py)
and [log](../../validation/turbmom_d43_far_recovery_audit.log) include the
native positions, one-sided slopes, and every scoring sensitivity.
