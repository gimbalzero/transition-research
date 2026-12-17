JUDGE REPORT  mode=DERIVATION  item=D81 §9 + §9.1 (K2b)  commit=71fc41a
VERDICT: UNSOUND (narrowly)
Reason: the solver can no longer produce a pass or a kill on its own: a snap-back to the base is now VOID and leads to no verdict. But the decision text still has open forks, and they can move the verdict on the channel row. One is how the channel drag is normalised when τ_w ≠ 1. The others are what a VOID seed does to its row and which number must converge.

What I ran: `tools/verify_logs.py --jobs 2` on the saturation check, the steady check, the operator check and the manufactured check. All four are OK at 71fc41a. The saturation check takes about 3 minutes. I also read the §9 and §9.1 text and the diff of rolls.py and rolls_steady.py, the K2a log, and the Lee & Moser Couette files.

FINDINGS (most serious first)
1. Channel normalisation fork (fix 9 and the 1% VOID rule). §9.1 voids a channel run only when the mean τ_w is more than 1% off 1. It does not say whether U_b⁺ uses the nominal u_τ = 1 (reading A) or √(mean τ_w) (reading B). At the 1% edge, A and B differ by about 0.25 point in Cf error. That is my estimate from the outer increment, not computed. It is a quarter of the 1-point kill band, so it can decide a channel KILL near the threshold.
2. Row-class fork. Suppose one seed is ROLL and the other is VOID, for example the "NO ROLL with λ_b > 0" snap-back. Reading A ("that seed's value is carried; the other seed's class is reported") carries the ROLL, and that value can KILL. Reading B (item 4: "a VOID … on a D81 row" → no verdict) gives no verdict. The text leans to A, but the precedence is not stated. It matters most for the very fault that finding 1 of report 6 was about.
3. Convergence fork in the channel. The R1/R2 rule applies to "the composite error". The decision is made on Δ. If the rule is read on e_2D (≈3.5–4), the tolerance is about 0.07 point. If it is read on Δ, it is 2% of Δ with a 0.02 floor. The two readings can give different UNRESOLVED outcomes, though both are small next to the band.
4. The cap argument holds only with a Jacobian taken at the base, and only for real eigenvalues. §9.1 and the ptc docstring say the march "cannot settle on the base". With a lagged J, the step factor is 1 + λ_b dt/(1 − μ_old dt). That factor is 0 when μ_old dt = 1.5, so one step can land on the base, and the next update (< TOL) ends the march before J is refreshed. The VOID rule turns this into no verdict, so it does no harm to the verdict, but the sentence overclaims. More generally, implicit Euler at dt = 0.5/λ_b damps every unstable eigenvalue outside the disc |1 − λ dt| < 1. That includes oscillatory modes with |Im λ| > 1.73 λ_b, not only real modes above 4 λ_b, which is all §9.1 discloses. A ROLL state can therefore be a physically unstable root, and a KILL or SURVIVES then rests on the root the solver picked. No stability check of the root is required. The base mode itself is real (K2a log, Im λ about 1e-11), so the base snap-back analysis does apply.
5. The saturation check validates less than finding 1 asked for.
 - The sign and the Rayleigh–Bénard mapping are right. I re-derived them: ∂t u′ = −(S − 2Ω)v and ∂t ω_x = 2Ω ∂z u′, so the flow is unstable when 2Ω(S − 2Ω) > 0, with Ra = 2Ω(S − 2Ω)d⁴/ν². There is no stretching term in streamwise-invariant flow, and the code's Coriolis terms and curl match. The onset matches 1707.762 to 0.016% on n 48.
 - The "known saturated state" is the same code's small-dt march, which has the same roots and the same algorithm. Its Nu is not compared with any literature value.
 - The "Nu-analogue 1.6635" is the torque ratio. The Rayleigh–Bénard Nu is 1 + (τ/S − 1)/(1 − r) ≈ 1.79. C4 is still valid as a criterion.
 - The uncapped march also escaped, so the check cannot show that the cap does anything.
 - It is laminar. It has no algebraic ω rows, no clipping and no stiffness ratio like the turbulent problem's.
6. The claim that the harmonics grow more slowly than λ_b is not supported in the channel. nz 32 carries harmonics up to 15β (βh ≈ 300), but K2a scanned only βh ≤ 30, and g is still +1.249 at 21.05.
7. The DNS spread reading does not reproduce. The committed Lee & Moser files give U⁺ = 19.935 (100π box) or 19.885 (20π box) at y/δ 0.994, not 19.955. Re_τ is about 501.4. That gives a spread of about 1.0% in Cf, not 1.2%. This affects a reading only, not a band.
8. NO STEADY STATE may be slowness rather than unsteadiness. dt is held whenever the residual rises, as it does in the growth phase. With maxstep 4000 there is no time estimate for R2. It leads to no verdict only.

ACCEPTED (closed since report 6): KILL precedence; channel VOID; seed floor; e_1D defined on the same grid; mixed-grid classes; residual ≤ 1e-8 and clip checks, which the code reports after the clip; seed construction and scaling; the bands stated as kill thresholds only. The test can fail, and C0 does fail it at −11.5 points.

REQUIRED FIXES: close forks 1–3 in the file.

WHAT THE RESULT MAY CLAIM (once fixed): screen-grade drag of the converged steady root or roots reached from the two frozen seeds at the frozen periods, on the outer increment above y⁺ 100.

WHAT IT MAY NOT CLAIM:
- that the root is stable or is the attractor;
- that a NO STEADY STATE means the flow is unsteady;
- that the cap was shown to be necessary;
- anything at other periods;
- that the Couette row is independent of the DNS inner layer;
- any evidence for a law.

NOT CHECKED: the base check (not re-run); whether the saturation criteria were written before the first run (the commit history cannot show this); uncommitted runs; the turbulent secant; the memory and time of the R2 runs.
