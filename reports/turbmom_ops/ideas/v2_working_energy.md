# How much of the eddies' energy does the work (screen-grade, asked by the owner, 2026-12-24)

Script and log `validation/turbmom_v2_working_energy.*`; derivation, assumptions and line are in its header, written before the run. **Exploration, never evidence.** Its author closes the form only (rule 6).

**Idea.** The wall lets waves much longer than y carry no v and so no stress (exact in that limit): they slide. The working energy is that of waves up to a size in proportion to y. With Kolmogorov's range:
**k_a = (0.4 ε y)^(2/3)/0.3, never more than k.** The 0.4 and 0.3 are published log-layer values; nothing was fitted. k_a replaces k in [the streak length](v2_streak_length.md); the rest is unchanged.

**On paper: passes.** In a log layer k_a = 3.33 τ whether the full energy is 4 or 9; at the wall k_a = k and the exact balance is kept; never above k. (The first run printed one paper line without dividing by ε; corrected, no other number changed.)

**Against simulations** (line 15% at y⁺ 5 to 30): **fails, largest miss 86%.**

| <vv>, form over simulation | y⁺ 5 | 10 | 20 | 30 | 50 | 80 | speed effect at 10 (simulation −0.49) |
|---|---|---|---|---|---|---|---|
| 182 | 1.54 | 1.86 | 1.39 | 1.10 | 1.02 | 1.13 | −0.26 |
| 547 | 1.28 | 1.56 | 1.20 | 0.98 | 0.85 | 0.85 | |
| 934 | 1.24 | 1.51 | 1.19 | 0.98 | 0.85 | 0.84 | |
| 2004 | 1.20 | 1.47 | 1.17 | 0.98 | 0.87 | 0.87 | |

- **Better:** the level no longer drifts with Re_τ from y⁺ 30 out (within 16% to y⁺ 80; with all of k it fell to half). The speed effect has the right sign, about half its size.
- **Worse:** the excess near y⁺ 10 is back (supply 2.6 to 3.5 times too large).
- **What broke:** Kolmogorov's range near the wall. At Re_τ 182, y⁺ 10 the cut removes 43% of k, where little room for sliding eddies exists; that energy is the streaks themselves, and it has to count in their length.
- **Warning:** this is the fourth form in one night, each built after seeing the last one miss on the same four channels. Another patch on them would be fitting by hand. The next step should derive the split from the viscous equations at y⁺ 5 to 20, and a form that passes has to be tested on flows not used here.

ε, k, <−uv>, τ are read from the simulation, so none of these forms is a closed rule yet. No novelty claimed (Townsend's inactive motion); not searched. Count: 1 form on 4 channels, 4.
