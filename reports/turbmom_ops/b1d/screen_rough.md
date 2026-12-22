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
