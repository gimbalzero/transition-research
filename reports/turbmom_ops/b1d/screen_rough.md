# Screen S-ROUGH-A: at the same roughness function, can the rough-wall forms be told apart?

**Count: 20** (five forms, four cases); the register is kept by the coordinator. Screen-grade, not judged. Plan committed first: [screen_rough_plan.md](screen_rough_plan.md) (c0b6379). Script and log:
[`turbmom_rough_forms.py`](../../../validation/turbmom_rough_forms.py). Models only, no flow data, no benchmark row.

**Answer: not by friction or by the outer velocity.** Forms set to the same ΔU⁺ in a constant-stress layer, then solved in a channel
at Re_τ 395 and 1000, ΔU⁺ 2.5 to 8:

| Rival, minus this form | Centre line | Bulk | 0.2-0.3 h | Rough U⁺ at y⁺ 10 / 20 / 40 |
|---|---|---|---|---|
| slip at the wall | up to 0.04 | up to 0.25 | up to 0.15 | −1.2 to −3.1 / −0.5 to −1.4 / −0.2 to −0.6 |
| added mixing length | 0.01 | 0.08 | 0.06 | −0.5 to −0.7 / −0.2 to −0.4 / −0.1 to −0.2 |
| damping only (can't reach ΔU⁺ 8) | 0.08 | 0.12 | 0.17 | within 0.06 / −0.15 / −0.22 |
| k-ω with Wilcox's ω, k_s matched at the centre line | 0 by matching | 0.03 | 0.02 | −0.2 to +0.2 / −0.4 to −0.05 / −0.36 to −0.15 |

By the plan's reading (0.3, two rivals, two cases) M1 to M3 are not usable; the profile at y⁺ 10, 20 and 40 is.

**Two limits on that, found after the run:**
- The k-ω separations at y⁺ 20 and 40 come from its *smooth* profile. In smooth minus rough, k-ω is within 0.17 of this form at ΔU⁺ 2.5 and 5
  and 0.23 to 0.32 away at 8 (post hoc lines of the log).
- At ΔU⁺ 5 and 8 the heights y⁺ 10 to 20 lie among the elements (k_s⁺ about 30 and 130), where the form claims nothing (A135). Above
  the crests, at ΔU⁺ 2.5 and y⁺ 20, only slip is separated.

**What follows**
- The choice of form (shift, added length, Wilcox's ω) is nearly immaterial for the 1-D scores, *given* the same ΔU⁺(k_s⁺). It rests
  on derivation and simplicity, and no mean-flow result may be quoted as support for the shift.
- What a flow can test is the **law ΔU⁺(k_s⁺)** each form brings. The next screen must be placed there.
- Not covered: Re_τ below 395, pipe, annulus and Couette flow, S-A's form.

---

# Screen S-ROUGH-B: does one law in k_s⁺ carry over from sand to cubes?

**Failed, for the sand law and for all four rivals.** The line was pushed (123cde5) before the source's ΔU⁺ was opened; it is applied as committed.
Screen-grade, not judged. [Script](../../../validation/turbmom_rough_screen_b.py), [data](../../../data/rough_wall_cubes_abderrahaman2019/README.md).

Residual, predicted minus source ΔU⁺, at each law's best factor f on k_s (limit 0.3; f allowed 0.8 to 1.25):

| Law | f | C06 | C09 | C12 | C15 | C18 | C24 | Verdict |
|---|---|---|---|---|---|---|---|---|
| **sand (ours)** | 0.84 | +0.06 | **+0.60** | **+0.50** | +0.20 | **−0.34** | **−0.73** | **fails** |
| Rotta | 0.75 | −0.09 | +0.46 | +0.45 | +0.21 | −0.30 | −0.73 | fails |
| Afzal, exponent 11 | 0.71 | +0.17 | +0.69 | +0.55 | +0.19 | −0.42 | −0.94 | fails |
| Afzal, exponent 22 | 0.98 | −0.04 | +0.50 | +0.47 | +0.21 | −0.31 | −0.71 | fails |
| Colebrook | 0.35 | +0.90 | +1.14 | +0.72 | +0.13 | −0.67 | −1.44 | fails |

With f = 1 the sand law is +0.36, +1.01, +0.98, +0.72, +0.20, −0.18 off. The source prints one decimal; 0.05 of rounding changes no verdict (sand's
largest residual would still be 0.68).

**Broken assumption: A137, "every surface follows sand".**
- The residuals run from positive to negative in all five laws: the cubes go from smooth to fully rough over a narrower range of k_s⁺ than sand.
- A free f has failed, so a second *length* of the surface (a height in place of k_s, say) can't repair any of these five curves: it only moves them. What is
  missing is the **width** of the transition.
- Post hoc (log): the cubes reach 0.22 of the fully rough line at k_s⁺ 14, 0.72 at 28 and 0.86 at 36; sand's law gives 0.60, 0.83 and 0.90.
- Post hoc: at C36 the source lies on the line of intercept 8.5 (1.01), as it would if k_s had been set from that case. Not confirmed.

**What this doesn't show**
- Nothing about the definition of k_s at the fully rough end. *Corrected after the judge:* it is not true that only the input law was tested. The channel solution holds the form's own
  shortfall (−0.08 at C06 to −0.46 at C36). Without it sand still fails (0.64, judge) and so do the rivals. At C36 the formula gives 6.65, the channel about 6.2, the source 6.7: a warning
  about the form ([D90 revision 1, section 11](../../turbmom_derivations.md)).
- Nothing about irregular surfaces, which the six transitional rows are. Limiting A137 to them now would be narrowing it after a failure.
- One flow, one layout, Re_τ about 180, no stated uncertainty, k_s of unknown origin. The values were copied by a helper, not checked by me.

**Count:** 55 for the predictions (made without data; entered by the coordinator). Fitting f puts a second value of k_s on five laws and six cases:
30 more, proposed to the coordinator.
