# Two side results of the seed round (Ealhswith, 29 December 2026)
**Judged** (Eormengyth, [report](../../judge/v3_side_results_derivation.md), whose wordings bind): part 1 SOUND WITH LIMITS; part 2 UNSOUND beyond its first statement, and withdrawn. The first form of this page is in commit 7fc58d4.

## 1. The floor of a freshly renewed wall layer (card 3B, Godeleva; programs by Godeleva, Hrothwyn and the judge)
**Setting.** Smooth flat still wall at y = 0. At t = 0 the layer is renewed: even stream U along x plus any w0 without divergence, zero on the wall and far up, with finite energy (per period, if it repeats along the wall). No mean pressure gradient along the wall, no added stream, nothing entering from above. Constant viscosity and density; a smooth solution.
**Result.** The energy of the *whole* departure from U erf(y / 2 sqrt(nu t)), its average along the wall included, doesn't rise at any instant with **U² t/nu < 223.85**, whatever its size or shape. Spin about the span leaves this bound as it is.
**Limits.** The energy of the swirls about the *actual* mean may grow earlier, if the disturbance brings a mean part of its own. Nothing is said about growth above the number, or that real layers are renewed so. The method is the standard energy method; the number is a numerical least value, computed three times apart (`seeds/3B/run_energy.py`, `seeds/lines/floor2.py` at one wave number along x, `seeds/lines/floor_third.py` over both). No claim that it is new.

## 2. Steady parents
**What stands.** A field that repeats point by point under stretching, with its shift e equal to b times the speed gain, and that is steady (or exactly repeating in time) in *one* frame above y0, doesn't vary along x above y0. If it is even along x at *all* heights, linear disturbances keep their wave number along x; and without spin or buoyancy the exponential growth rates of disturbances even along x don't contain U.
**Withdrawn: "a linear ladder that feeds on the shear can't be built on steady parents; it needs parents that vary in time, or daughters strong enough to act back."**
- A ladder whose generations are each steady in their *own* frame, the natural case on a logarithmic mean, isn't touched.
- Daughters that vary along x do feel the shear of such a parent; even those that don't are fed by it in proportion to time.
- Parents that repeat in time are caught by the same argument as steady ones, so "vary in time" was no way out as stated.
