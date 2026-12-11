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

The first pass found that one Bobke profile did not reach `0.995 U_e`.
The published-edge and common `0.990 U_e` comparisons retain all 25
stations. The three-threshold sensitivity uses the same stations at every
threshold and on both samples, with the missing crossing reported.

## Findings

The published D41 log replayed. Recomputing the 99% edge from the supplied
edge velocities recovered the published thicknesses to **0.01%** in the
25 [Bobke LES stations](../../data/apg_bl_dns/README_source.txt), about
**0.1%** in the 10 [Schlatter–Örlü ZPG DNS profiles](../../data/bl_dns/README.md),
and **1%** in the three
[Kitsios β 1 DNS stations](../../data/apg_kitsios2017/README.md). The edge
rule is consistent at these stations to the stated precision. The archive
velocities `U_e` are still independent inputs from each source.

| Edge rule | Bobke stations | A26 at η 0.5, Bobke | A26 at η 0.5, Kitsios β 1 | A28 at η 0.7, Bobke |
|---|---:|---:|---:|---:|
| Published archive | 25 | 0.892 | 0.907 | 1.313 |
| First 99.0% crossing, full set | 25 | 0.893 | 0.902 | 1.314 |
| First 98.5% crossing | 24 | 0.911 | 0.919 | 1.324 |
| First 99.0% crossing | 24 | 0.894 | 0.902 | 1.329 |
| First 99.5% crossing | 24 | 0.879 | 0.875 | 1.320 |

Entries are median model/data eddy-viscosity ratios after matching the ZPG
reference by `Reτ`. Every station falls in the sampled ZPG `Reτ` interval.
At `x = 2295`, Bobke `m18n` reaches `0.994760 U_e`. The 24-station rows
keep the same stations across all three alternative edges. Thinning changes
a group median by at most **0.71%** across both sets, all edge definitions
and all three forms. Differences between edge rules exceed that numerical
sensitivity.

**The signed discrepancies survive.** At η 0.5, A26 underpredicts the
Bobke median by **9–12%** across the three edges and the Kitsios median by
**8–13%**. At η 0.7, the geometric A28 form overpredicts the Bobke median
by **32–33%**. With the common 99% edge, A26 is low at 24 of 25 Bobke
stations and all three Kitsios stations at η 0.5. This supports D41's
fixed-profile negative for the tested forms under these edge conventions.

**The ranking is more sensitive.** On the 24 common Bobke stations at the
98.5% edge, raw median `|log(model/data)|` favours A26 over A27
(**0.086 vs 0.090**). At the common 99% edge it favours A27
(**0.079 vs 0.102**), and at 99.5% the difference widens
(**0.070 vs 0.128**). After Reynolds matching, A27 wins on the pooled
stations at each threshold. When individual Bobke histories are omitted,
A26 can win at the 98.5% and 99% thresholds. The 99% full-set ranking
survives every single-history omission. These comparisons support quoting
the signed offsets and the scoring convention alongside any model ranking.

The [audit script](../../validation/turbmom_d41_edge_audit.py) and
[log](../../validation/turbmom_d41_edge_audit.log) record all three heights,
raw and Reynolds-matched comparisons, and the case-omission checks.
