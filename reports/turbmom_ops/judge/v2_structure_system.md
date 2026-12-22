JUDGE REPORT  mode=DERIVATION  item=V2 structure system  commit=5aa32308
OVERALL: SOUND WITH LIMITS. All three logs reproduce. The stable-wall claim in item 4 is not earned.

**1. Rapid-pressure page: my points are met.**
- *1.11 against 0.9:* **the author is right; I was wrong.** The definition is the same, pressure over source = 1 + (u_theta u_z/u_r u_z)/(T(2 Omega + A)). For long eddies that ratio is +0.40, giving 1.11. I assumed the opposite sign.
- S-V2-1's 0.77 and 0.58 stay right: the sign is negative there (I recomputed it).
- The stress model's 20% is right.

**2. Structure system**
- *Counts 27/18 and 15/10:* **sound.**
- *"No small exact system":* sound for flows with rotation (N1). For plain shear it is plausible but not shown. "The smallest closed one" is also not proven; it is *a* closed one.
- *"Nothing for the three misses":* this is **"not found", no more.** The page's limits say so; its answer 2 does not. For swirl, "the exact equations give no form" is wrong: they give the form of the rapid part, which is not closed in tensors.
- **limits.** "Energy 20% high" hides the response. From N = 0 to 1 the model's energy grows 1.56 times, the simulation's 1.18, so the growth is 32% too large.

**3. Figure 7: fair for u_r u_z and energy, with limits.**
- "The ratio of the wall stresses" is inexact, because viscous stress is left out. In the simulation the wall-stress ratio is **0.69**, not 0.65. With the simulation's viscous part added, the experiment gives about 0.34. So "71% of the friction" is nearer 66%. The outlier remains.
- The Reynolds numbers are close enough, and Ashton supports the simulation on u_r u_z.
- **Not for everything:** in swirl, model and experiment miss the simulation equally (+0.08, -0.08). In u_r u_z/q^2 the model (0.056) is nearer the experiment (0.048) than the simulation (0.077).

**4. S k/eps table**
- *Committed medians:* reproduce. *Rotating-channel values:* not in the log or repository, so I could not check them.
- *Unstable side low:* supported at these Reynolds numbers.
- *Stable side high:* **NOT EARNED.** At Re_tau 150 the band d 0.1 to 0.3 is y+ 15 to 45, less in that wall's own units. The plain channel at Re_tau 180 already has 11.5 at y+ 17 and 5.5 at y+ 28. The source's non-rotating cases at the same Reynolds numbers (WL7, WL8) are the missing control.
- The stable core's 2.8 equals the plain channel's at Re_tau 180.
- **limits.** The pipe rows use axial shear only. With A, N = 1 gives about 6.7 in the core, above 6. The page's own standing check asks for A.
- **minor.** "At most 14%" is 17% for the pipe at N = 0.25.

**NOT CHECKED:** the vector reading of figure 7 (only by eye), Imao's own friction, the Kasagi files. Worktree removed.
