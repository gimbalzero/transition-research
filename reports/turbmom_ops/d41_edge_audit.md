# D41 audit of the outer-edge convention

Queue item 7, based on `5805694`. D41's committed output, its revised
derivation, and the judge's notes were already seen. This audit checks the
existing fixed-profile comparisons for assumptions 26–28 in the
[ledger](discriminator/assumptions.md).

## Checks fixed before evaluation

- Replay the published D41 script. Then keep its profile selection,
  viscosity diagnostic, wall-normal comparison heights, and Reθ 2001
  calibration case. Change the edge convention for both calibration and
  comparison profiles to the first upward crossing of `U/U_e = 0.99`.
  Use each archive's edge velocity as supplied to D41. Repeat at 0.985
  and 0.995 as a symmetric threshold sensitivity. Keep the near-separation
  Kitsios β 39 cases outside these comparisons, as in D41's verdict.
- Report the edge displacement from the published convention and the
  signed model/data ratios at η = 0.3, 0.5 and 0.7. Compare medians raw
  and after D41's matched-Reτ normalisation. Count any Reτ outside the
  ZPG reference range so extrapolated or endpoint comparisons are visible.
- Compare median absolute log error for the three forms across the 25
  Bobke stations and three heights. Drop each of the five Bobke cases in
  turn to check whether one flow history sets the ranking. Report the
  Kitsios β 1 DNS separately.
- Repeat on every second native wall-normal sample, retaining both
  endpoints. Use the relative change in median ratios to assess numerical
  sensitivity. The edge-threshold spread and the grid sensitivity have
  different meanings. The archived flows provide no LES/DNS measurement
  uncertainty estimate, and D41's illustrative 5% yardstick was post hoc.
