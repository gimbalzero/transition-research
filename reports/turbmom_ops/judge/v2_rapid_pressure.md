JUDGE REPORT  mode=DERIVATION  item=V2 rapid pressure  commit=8d95f9de
OVERALL: UNSOUND as written. X1 to X5 are right; the main conclusion drawn from them leaves out the azimuthal shear A again. The log reproduces.

**1. Exact claims**
- *Turning, X2 to X5, no finite closed set:* **SOUND.** I rederived X1 to X3 and X5 by hand. X4 I checked for eddies with n_r = 0; the script covers the rest.
- *"Long eddies give no extra loss of u_r u_z":* **WRONG (decides).** It holds for Omega only. With n_z = 0 and A included, exponential lives of 0.38 k/eps give this loss relative to A = 0 (numerically and from the closed form on the rival page, E4):

  | N | 0.25 | 0.5 | 1 | 2 | 4 |
  |---|---|---|---|---|---|
  | long eddies | 1.06 | 1.15 | 1.32 | 1.68 | 2.04 |
  | data | 1.16 | 1.39 | 1.96 | 3.8 | 4.7 |

  About a third of the increase, with no tilt and no action of rotation. This is a diagnostic, not a model.
- *"The extra loss needs a one-signed tilt":* **NOT SHOWN.** A and S also act through rapid pressure, and the other terms of X3 are ignored.
- *15 to 19%:* the arithmetic is right, but the limit ignores the measured stresses, so "no no-go" is weak.
- *Cancellation:* long eddies are **sufficient, not shown to be the cause.** They cancel the 2 Omega part fully, the A part only partly: about 0.9 of the total at N = 1. The page's own dimensionality (0.2 to 0.25) says real eddies are far from this limit.

**2. "Better rapid pressure alone is not enough": SOUND WITH LIMITS.** Earned for swirl and stress ratio, at the *solved* shear, with S-V2-1's start and lifetime. Not earned for u_theta u_z, or for other nonlinear parts.

**3. Source (2 Omega + A): right.**
- The 92 to 108% used 2 Omega. With A it narrows to roughly 95 to 105%. The "10%" needs recomputing.
- "The inventor's equations contain A" is true of `run.py` and `post.py`, but **not** of `followup/pipe.py`, which gave 92 to 108%.
- S-V2-1 and my operator checks had A. My first report let the "Coriolis source" sentence pass without noting this. The u_r u_z loss is unaffected.

**4. Poroseva 2000: PARTLY FAIR.** I read the paper and figure 7 by eye.
- Swirl, u_r u_z/q^2, no collapse and the changing constant: fair. Energy is nearer 1.8 times too high.
- **limits.** "Small u_theta u_z works" holds at r/R = 0.5 only. At 0.7 to 0.8 the experiment is two to three times larger than the model, and exceeds u_r u_z at 0.8. This also conflicts with "small" in the simulations used here.
- **limits.** "Near both target numbers": the paper gives u_r u_z/q^2, not the loss coefficient. No friction is shown.
- Not said: its dissipation equation has an explicit rotation term.

**5. The stop: EARNED** for "no closed expression". But the effect of A on long eddies was passed over, so "leaves the other open" must be corrected first. It still needs a lifetime, so it does not lift the stop.

**NOT CHECKED:** Poroseva 2002, Kassinos 2000, Stylianou 2016, the Imao data. Worktree and paper copy removed.
