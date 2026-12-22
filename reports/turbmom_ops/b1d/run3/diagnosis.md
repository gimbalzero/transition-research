# Version 1: which assumption broke, group by group (step 2 of the loop)

Written 2026-12-22 by the coordinator from the published, audited [run 3](README.md) and the [form](../version1_statement.md). **A reading, not a result: not judged.** The errors
below say which physics is missing; they never set a constant. 81 of the 110 rows miss.

| Group | Rows missed | What the errors look like | Assumption that broke | Shown or guessed |
|---|---|---|---|---|
| Rotation | 17 of 17 | +4% to +379%, growing with rotation; the rule gives one answer for all rates | the eddy viscosity depends on the mean shear alone. No rotation in the rule | shown: the equations hold no rotation rate |
| Curvature | 10 of 10 | convex wall 20 to 41% high, concave 4 to 17% low, opposite signs on the two walls | the same: the length doesn't know which way the wall bends | shown for the sign; its size is open |
| Rough walls | 13 of 13 | no answer | wall distance and wall condition are those of a smooth wall | shown |
| Annuli, thin core | 6 of 12 (radius ratio to 0.111) | core wall from 18% low to 2% high as it gets thicker, outer wall 8 to 13% high | each wall owns its side of the zero-stress point, and the two sides don't exchange anything | guessed |
| Annuli, nearly plane | 6 of 12 (0.2 to 0.99) | both walls 4 to 6% high | **low Reynolds number**, not the ring. At 0.99 the ring is a plane channel with Re_τ about 160 from the target itself | partly shown, see below |
| Supersonic | 5 of 7 | channel at Mach 1.5: +7.9, +1.3, +0.4% as Re rises 6000, 15000, 34000; pipe +12.5, -0.5, -3.4% | the channel's trend is again low Reynolds number; the pipe's changes sign, so something else is in it | guessed |
| Moving walls, one-signed stress | 6 Couette, plus Cheng and most CPQS | Couette friction 2 to 6% low; the others 0.5 to 1.5% low | the length stops at mid-gap although stress and eddies cross it | guessed; the Couette lines tried so far failed their screens |
| Moving walls, stress near zero | KKH CP2 and CP3, Corenflos, CPQS C12000a | +11 and +55% on the weakly stressed wall; two cases with no solution | no turbulence where the local stress vanishes, and a switch of ownership there | shown for the two without a solution |
| Sink flow | 5 of 6 | shape factor 7% high, momentum thickness 4 to 9% low | the length follows the local stress at once: no memory along the stream | guessed |
| Open channel | 2 of 6 | 0.5 and 1.5% low | the free surface has no effect on the length | guessed |

## Three things this says

1. **Local algebra is the common root.** Six of the groups need something the point itself doesn't carry: the rate of rotation, the other wall's eddies, the stream's past.
   That agrees with the class limit already on file, and is no proof that a transport equation passes.
2. **Low Reynolds number is a miss of its own, new on this list.** The nearly plane annuli and the slowest supersonic case are too high by amounts that shrink
   as Re grows. The channel row at Re_τ 186 passes, but only just: bulk velocity 0.8% low, which is friction 1.6% high; at Re_τ 160 the friction is 4% high. The damping form was fitted to
   rows above 186. **Tested the same evening, off the rows** (line first: more than 2% high at Re_τ 150, more at 109; [script](../screens/low_re_channel.py), simulations of Iwamoto, Suzuki & Kasagi 2002): friction +2.9% at 150 and
   +8.3% at 109. The reading stands for the plane channel. It explains only part of the annulus at 0.99 (4% high at Re_τ about 160), and nothing is shown for the supersonic rows.
3. **No single repair can reach every row.** At least roughness, the low-Re damping and a carrier of non-local effects are separate pieces. They are derived separately and join in
   one version.

## Not to be used

The size of any error above in the choice of a constant or a form; and nothing here is a prediction. The final check's flow was not looked at. The helpers who may not see the direction of misses
on scored rows are not given this page until the last standard model is scored.
