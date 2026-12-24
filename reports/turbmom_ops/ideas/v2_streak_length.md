# What sets the length of the streaks (screen-grade, asked by the owner: nothing fitted, nothing tuned; 2026-12-24)

Script and log `validation/turbmom_v2_streak_length.*`; derivation, choices and lines are in its header, written before the run. **Exploration, never evidence.** Its author closes the form only (rule 6).

**Length.** Shear tilts a wave at the rate S k_x (exact). It keeps its shape for a life T only if S k_x T ≤ k_c. With T = k/ε: **length over width = S k/ε.** The factor 1 and T = k/ε are choices, made once.
**Supply.** u gives up −2<p ∂u/∂x> (exact), taken as proportional to k_x. With the supply of [carriage](v2_supply_carriage.md): M = (2/3) ε (<−uv>/k)/0.3 × b/b_log. Shear drops out.

1. **On paper: passes** (log layer, endless streak gives nothing, wall balance kept, bounded). It says nothing on the split between v and w.
2. **Length: right trend, fails the line** (25%; 3 of 7 planes below y⁺ 60 inside). In the log layer the measured k_x/k_z of u is 0.261 on average over 12 planes, S k/ε gives 0.257, without a constant; that absolute agreement was not predicted.
   Nearer the wall both fall, r too fast: at y⁺ 14 to 20 it is 28 to 48% too small, at y⁺ 42 at Re_τ 180 48% too large.
3. **<vv>: fails** (line 15%, largest miss 60%).

| <vv>, form over simulation | y⁺ 5 | 10 | 20 | 30 | 50 | speed effect at 10 (simulation −0.49) |
|---|---|---|---|---|---|---|
| 182 | 0.72 | 0.84 | 0.95 | 0.94 | 0.98 | +0.13 |
| 547 | 0.52 | 0.62 | 0.68 | 0.68 | 0.70 | |
| 2004 | 0.40 | 0.45 | 0.48 | 0.48 | 0.49 | |

- **Better:** the excess near y⁺ 10, common to the forms before, is gone; the profile has nearly the right shape from y⁺ 8 to 50 at each Re_τ.
- **Worse:** the level falls with Re_τ, where the simulation's rises. The speed effect has the wrong sign.
- **Which assumption broke, as far as this shows:** that all of k takes part. <−uv>/k at one y⁺ falls with Re_τ, because large eddies add to uu and ww there and carry almost no stress (Townsend's inactive motion). The energy that counts is a part of k. Not tested.

Read from the simulation: ε, k, <−uv>, τ. Relative: Lee, Kim & Moin 1990 tie streaks to a high S k/ε; no novelty claimed, not searched further. Count: 1 form on 4 channels and 7 length readings, 11.
