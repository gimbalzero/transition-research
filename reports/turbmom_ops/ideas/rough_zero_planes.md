# Which plane do the sources of the seven fully rough rows use?

Reading only, for assumption Ap of D90 revision 2. Set-up descriptions of both sources were read by keyword; no friction or velocity result was opened and no row was solved. Numbers:
[`turbmom_rough_planes.py`](../../../validation/turbmom_rough_planes.py) (`.log`). Formula estimates, not solutions.

| | Nikuradse 1933 (5 pipe rows), NACA TM 1292 | Yang et al. 2022 (2 channel rows), arXiv:2106.08160 |
|---|---|---|
| **Stated plane for the wall stress** | pipe diameter from the weight of water the closed pipe holds, and its length (section 2.1) | mean ("melt-down") height k_md = 0.061 H above the deepest trough; τ_w = −P_x (H − k_md), Re_τ = u_τ (H − k_md)/ν |
| **Is it the exact plane for τ_w?** | yes, *if* weighed after coating. **The text doesn't say when** | yes |
| **Stated origin of the log law** | "distance from the wall"; which wall plane is not said | d = 0.092 H, the centroid of the drag (after Jackson 1981) |
| **Origin above the mean height** | not stated. Geometry gives at most 0.25 k_s (dense packing) to about 0.5 k_s (mean height at half a grain) | **0.031 H = 0.30 k_s** |

**Before or after coating? Inferred: after.** Table 1 gives nominal bores of 25, 50 and 100 mm. The headings of the later tables give diameters that shrink as the grains grow, mostly by 0.4 to 1.1 of twice
the added grain size, where a mean plane would give about 0.5 to 0.8. A bare bore wouldn't depend on the grain. The bare pipes' own differences are unknown, one point is far off (2.0), and the figures come from the scan's
text layer. If the diameter had been taken before coating, λ at R/k 15 would be off by 17 to 25%, and by 1.0 to 1.5% at 252.

## What it does

**Pipes.** Effect on λ if the log law starts e above the plane of the diameter:

| R/k_s | e = 0.1 k_s | 0.25 k_s | 0.5 k_s |
|---|---|---|---|
| 15 | +1.0% | +2.5% | +4.9% |
| 30.6 | +0.6% | +1.5% | +3.0% |
| 60 | +0.3% | +0.9% | +1.7% |
| 126 | +0.2% | +0.5% | +0.9% |
| 252 | +0.1% | +0.2% | +0.5% |

B_s = 8.5 was read from these same pipes with Nikuradse's own plane, so part of this is already inside B_s. That part is not the same at every R/k_s, so it can't cancel in all five rows.

**Channel.** Effect on ΔU⁺ over 0.2 to 0.3 H:

| Question | Effect |
|---|---|
| d known to 5%, as the source states | 0.05 |
| heights from the mean height instead of d | 0.31. **Not the case for the rows:** SPEC measures from d |
| one plane in the model, two in the source (0.30 k_s apart) | the stress at d is 3.3% below τ_w, u_τ 1.7%: up to **0.18** |

The value of d is the source's at Re_τ 500; both rows use it at 750 and 1000.

## What follows for D90 revision 2

- **Ap is false for the only surface where both planes are stated:** they lie 0.30 k_s apart. Revision 2 puts both at d, as SPEC does.
- That distance is about three times δ (0.09 k_s at k_s⁺ 100), so **these rows can't choose between revision 1 and revision 2.**
- To carry as input uncertainty: up to 0.18 in ΔU⁺ for the channel rows; for the pipes up to about 5% in λ at R/k_s 15, falling to 0.5% at 252. These are bounds from geometry, not 95% intervals, and no limit of
  SPEC is changed or proposed here.

**Not checked:** the printed scan by eye (it shows results beside the headings); the German original; Jackson 1981 at first hand.
