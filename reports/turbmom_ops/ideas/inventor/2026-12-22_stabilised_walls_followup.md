INVENTOR REPORT  blocker=stabilised-wall-friction follow-up  commit=c73cc039

All screen-grade; no solver, no repository change. I fetched your branch to read that commit.

BOTTOM LINE
- C1 is dead.
- I found no single derivable mechanism. A rate equal to the Rayleigh frequency matches the pipe's u_r u_z loss, but only after the fact, and it misses u_theta u_z. It fails my line on the convex wall and has the wrong sign on the stable rotating wall.

1. THE ARITHMETIC
Notation: rz = u_r u_z, tz = u_theta u_z, s = |tz/rz|, Ω = V/r, τ = k/eps. "Pressure-strain" here means everything non-exact (pressure, transport, dissipation anisotropy), with transport not separated. Medians over r/R 0.3-0.7.
- **tz:** the requirement is pressure-strain_tz = +2Ω rz (plus a tiny u_r u_theta term) at every N, whatever the sign or size of tz. It must cancel the Coriolis source.
  - If the model's slow return term is kept, the rest must cancel 0.92-1.08 of that source (both signs, N 0.5 and 1). The model's rapid term cancels 0.10.
- **rz:** the required loss rate times τ is A = U' rr τ/rz ± 2Ωτs. The first part is 1/Ceff.
  - The tz sign changes A by only ±3-6% at Re_b 19000 (N 0.5 and 1) and at 5300 N 0.5. At 5300 N 1 the range is 18-27.

| Re_tau0 1140 | N 0 | 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|---|
| 1/Ceff | 6.9 | 8.0 | 9.6 | 13.5 | 26.0 | 32.1 |
| extra over N 0 | 0 | 1.1 | 2.8 | 6.6 | 19.1 | 25.2 |
| 2Ωτ | 0 | 1.9 | 3.3 | 6.8 | 18.9 | 44.3 |

- **Scaling, noticed after seeing the numbers:** the extra rate is about 2Ωτ, coefficient 1, up to N = 2.
  - As a ratio A(N)/A(0), predicted against data at Re 2000 for N 0.25-2: 1.27/1.25, 1.48/1.53, 1.93/1.96, 3.62/3.45. Re 1140 is as close.
  - Re 500 is rougher (N 1: 2.31 against 2.80). Re 180 is poor (N 1: 3.66 against 5.33).
  - It fails at N = 4 at every Re (for example 7.4 against 4.7).
- With tz from the simulation, the turning term 2Ω tz is small in the rz balance. So the model loses rz through a spurious tz, and lacks the real loss in rz's own pressure-strain.

2. IS C1 DEAD?
Yes. The pre-written line was met, but it only tested whether the published turning is too strong, not my remedy. C1's quantitative form (one χ on the turning, fitted to rz) predicts s of 0.7-1.3 against 0.07-0.35. That is a failed prediction, and the S-DIM pass does not offset it. I also withdraw my reading that screened turning explains the lost u_r u_z. The naming of the model's shear-pair pressure-strain stands.

3. ONE MECHANISM?
The only candidate the arithmetic suggests is loss of coherence at the frequency of the linear inertial oscillation: ω² = 2(V/r)(V' + V/r), the Rayleigh discriminant.
- **Expression:** an extra rate ω on the shear stress when ω² > 0, and nothing otherwise.
- **One invariant form:** it is 4Ω² in the pipe, 2Ω(2Ω - U') on the stable rotating wall, the usual discriminant on curved walls, and 0 in plane shear.
- **Not derived:** pure-rotation linear theory gives algebraic phase mixing of part of the anisotropy, not an exponential rate with coefficient 1.

| Place | What it predicts | Against the published model's error |
|---|---|---|
| pipe rz, N 0.25-2 | fits (post hoc) | - |
| pipe tz | s = 0.58-0.82 at N 0.5 and 1 | simulated 0.07-0.37: fails |
| stable rotating wall | ω/S = 0.29-0.40 at Ro 0.15. With an assumed Sτ of about 4, a further 15-30% off the shear efficiency | **wrong sign** (model already over-suppresses, share 1.66) |
| unstable rotating wall | nothing (ω² < 0) | share 0.65 left as is |
| concave wall | nothing | share 0.45-0.58 left as is |
| convex, r_c/H 40.5, 20 | more suppression | right sign (shares 0.56, 0.86) |
| convex, r_c/H 10, 6, 3 | more suppression | wrong sign (shares 1.15-1.32) |

So it fits only the pipe, and only its rz. Damping tz at that rate cannot make tz small, because tz needs a term proportional to Ω rz that cancels its source. Fitting that separately would be a second factor, which I do not propose.

4. SCREEN (line written first, run)
- **Data:** curved channel at Re_b 40000 (not a row Reynolds number), convex side, simulated stresses, eps = P, against the plane channel at Re_tau 950. Band d/δ 0.2-0.6.
- **Line:** (required extra rate)/(ωτ) in 0.5-1.5 at three or more of r_c/H 40.5, 20, 10, 6.

| r_c/H | 40.5 | 20 | 10 | 6 |
|---|---|---|---|---|
| required extra rate × τ | 0.72 | 0.72 | 0.59 | 0.43 |
| ωτ | 0.87 | 1.32 | 1.85 | 2.32 |
| ratio | 0.82 | 0.54 | 0.32 | 0.19 |

**Killed:** 2 of 4. I had predicted failure at 40.5 and 20; it failed at 10 and 6 instead. The required rate falls as curvature grows while ω rises.

WHAT REMAINS
No candidate of mine stands for this blocker. The useful constraint for the next one is this: under streamwise rotation, the pressure term must cancel nearly all of the Coriolis source of u_theta u_z, and separately raise the loss rate of u_r u_z. A rapid-pressure model has to do both from one expression before it is worth solving. That is a two-number check on the Ashton data.

COUNT FOR M
About 20 more: 16 on the rotating pipe (four quantities at four Reynolds series) and 4 on the curved channel (one expression at four curvatures).

FILES
In `/tmp/claude-0/s/755704392552/scratchpad/inventor_stab_followup/`: `lines.md`, `pipe.py`, `pipe.out`, `curved.py`, `curved.out`. `pipe.py` uses `/tmp/claude-0/s/755704392552/scratchpad/inventor_stabilised/dpipe.py` and reads the Ashton CSV from c73cc039.

PAPERS
Ashton, Davis & Brehm, AIAA 2019-2966, https://par.nsf.gov/servlets/purl/10317510 (used through your digitised data; not read by me).
