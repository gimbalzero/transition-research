# State of line `stability`

Kept by the line lead; the coordinator reads it at each strategy review. Newest entry first. Sketch-lane numbers in
this file are screen-grade and are never quoted as results.

## HANDOVER (at most 60 lines; current at every outcome)

- **Where the line stands (2026-12-13).** Benched after S1-S8 and D49 (judged: SOUND WITH LIMITS, scoped diagnostic
  negative). Returned with turnover charter I24 (scout_2026-12-13.md, Charter 2; prior art
  `prior_art_reports/I24_stochastic_linear_response.md`, N2): stresses = steady covariance of the eddy-damped
  linearised NS about the mean, white forcing with variance proportional to eps(y). Lane: sketch. Entry exam: not attempted.
- **Closed (screen-grade, this line):** S1-S4 (marginal-stability readings), S5 optimal-disturbance length (dead),
  S6, S7, S8 KH width in the separated layer (dead). D49 judged; nothing else on the ledger from this line.
- **S9 outcome (run once at freeze 42dc968, after the coordinator's ack):** `VERDICT S9: DEAD; screen-grade`.
  Logs: `sketches/s9_runs.log`, `sketches/s9_verdict.log`, per-grid `sketches/s9_*.npz`. DEAD on every one of the
  seven grids, every reading outside its band. Band-L channel readings are **semi-blind, not blind**: their targets
  are in `entry_exam.md` (coordinator's note). Nothing was tuned.
- **Caution before any ledger use (not investigated; the project paused at hand-over):** the paper prediction P1
  held only in part. k grew by more than 1.5x with kmax doubled (as predicted), but N and -uv grew by about 1.4-3.3x
  too, against the predicted < 10%. Several readings are implausibly extreme: Couette/channel vv/k about 90,
  channel N/(-uv) above 100, and (iii) false. That points to either a real small-scale anisotropic pile-up or an
  implementation fault, such as the channel vv being nearly zero. The solver passed its frozen self-checks, but no
  stress-level check against a published eddy-damped covariance was made. So: the DEAD verdict stands under the
  frozen rule, but the cutoff fact is **not** ready for the ledger until the script is audited.
- **Next step (for the next lead):** audit `s9_i24_lyapunov.py`. Compare the channel uu, vv, ww and uv profiles from
  `s9_ch1000_base.npz` against a published eddy-damped white-forcing case (e.g. Hwang & Cossu 2010 spectra), and
  check the forcing entry B for the vv channel. Then decide whether the S9 verdict is physics or code. No new run
  without a new freeze.
- **Pitfalls.** The forcing amplitude (the charter's one energy constant) cancels from every ratio: this test does
  not exercise the energy closure. Couette eps in E1 is from LM500 only (both boxes); the Hoyas-Oberlack 2000 combos
  are not modelled (cost), so E1 here is over 4 of the 6 combos. `selfcheck` prints solver checks only.
  Under-resolved operators go unstable (ch5200 at Ny 48): the run records max Re(lambda) at every wavenumber and
  the verdict marks such a variant INVALID.

## Now

- 2026-12-13: line returns on I24 (turnover charter); S9 frozen at 42dc968, acked, run once: VERDICT S9: DEAD; screen-grade (caution in HANDOVER). Project paused for hand-over.

- 2026-12-12: attempt-2 sketch S8 dead (see below); recommendation to bench sent to the coordinator.

- 2026-12-12: **D49** (reserved by the coordinator; first drafted as a class statement, now a scoped diagnostic negative), entry in
  `reports/turbmom_derivations.md`, check script `validation/turbmom_d49_operator_scale.py` with committed log.
  Judge report 1: UNSOUND. Report 2 on revision 2: SOUND WITH LIMITS; revision 3 applies its fixes (Re_tau 2004
  negative only, window sensitivity table, measurement spread, wavelength dropped).

- 2026-12-12: owner instruction to keep researching autonomously; sketch S5 declared below.

- Lane: sketch (entry exam not attempted).
- Lead session: launched 2026-12-11.
- Prior art read: `prior_art.md`, `prior_art_reports/stability.md` (leads only; no source relied on yet).
- S1-S4 closed (see log); recommendation to the coordinator below. The round-jet statement is screen-grade and stays out of the ledger unless it goes
  through a derivation and the judge (coordinator, 2026-12-11). Next: wait for the prior-art check on anisotropic/two-point wave operators and on
  jet transient growth; then decide between open items (a) and (b) below, or recommend a change of foundation.

## Log

### S9 (2026-12-13, FROZEN before running; time box 3 h) — I24 kill test: energy-constrained stochastic linear response

**Model (as chartered, nothing tuned).** Linearised NS about the measured DNS mean U(y) (Lee-Moser channel 1000 and
5200, Lee-Moser Couette 500 both boxes), effective viscosity nu + nu_t with the Cess form (kappa 0.426, A 25.4;
Couette: the same form on its half-gap with its Re_tau), body forcing white in time and in space, each component
independent, variance proportional to the DNS dissipation eps(y). Covariance from one Lyapunov solve per (kx, kz),
summed over the quadrant x4. Velocity-vorticity form, Chebyshev, clamped v. The forcing amplitude (the charter's
energy constant) cancels from every ratio below: no constant enters this test, and the energy closure is not tested.

**Paper first: does this form escape the published normal-stress failure?** (Holford, Lee & Hwang 2023b: uu
strongly over-predicted, vv and ww under-predicted; Gupta 2021: v worst.)
1. *Large scales.* For K = |k| below about 1/l (l the Cess mixing length, l^2 S = nu_t), the shear time is shorter
   than the eddy-damping time, lift-up acts, and the response is streaky: uu >> vv, ww. This is the same operator
   and the same forcing structure as the published models, so for this part the charter adds nothing that could
   change the published outcome: N/(-uv) from the large scales is expected too large.
2. *Small scales (the new point).* For K >> 1/l the response is forcing-dominated: X ~ eps/(2 nu_t K^2) times the
   solenoidal projector, which averages to an isotropic tensor. Spatially white forcing has a flat spectrum in all
   three directions, so the isotropic part of k and of vv grows like the integral of d^3K/K^2, i.e. linearly with
   the cutoff wavenumber (per (kx, kz) the y-integral converges, about 1/(nu_t k); the (kx, kz) sum then grows like
   kmax). The first shear correction feeds uv only and converges (integrand K^-4 d^3K); N enters at second order and
   converges. So: **k and vv have no converged value; N and -uv do.** The form "escapes" the uu over-prediction only
   through an isotropic small-scale pile-up whose size is set by the truncation, a length the charter does not have.
3. *Consequences, stated before the run.*
   - P1: band-L k and vv grow by a factor >= 1.5 from `base` to `kmax_double`; N and -uv change by < 10%.
   - Channel vv/(-uv) (blind) is not converged and grows with kmax; it will lie far above the DNS band.
   - Couette/channel vv/k tends to 1 as kmax grows (both isotropic), outside 0.56-0.77; N/k ratio may converge
     (both N/k vanish like 1/kmax with comparable prefactors at matched points), so (i) is not the decisive part.
   - Channel N/(-uv) (blind, converged) carries the published lift-up failure: expected above the DNS band.
4. **Kill written from this (P-kill):** if P1 holds, the charter's form is dead as stated, whatever the ratios at
   one grid are: any converged stress needs a forcing colour or a cutoff length, which is the charter's own clause
   (e) ("forcing must be coloured or fitted": Zare's negative). If P1 fails (k converged), the paper argument is
   wrong and the ratios below decide.
   Expectation: DEAD, by P1 and the resolution kill; (ii) and blind vv/(-uv) fail at every grid.

**Readings and pass bands (targets from `entry_exam.md`; screen-grade).**
- (i) E1 Couette/channel N/k: model at the DNS matched pairs (E1 rule, LM channel 1000/5200 x LM Couette 500 two
  boxes = 4 combos), median of combo medians. Pass 1.45-2.02. Charter kill: < 1.3.
- (ii) E1 Couette/channel vv/k, same pairs. Pass 0.56-0.77. Charter kill: >= 0.8.
- Blind (never tuned to; nothing in the script is adjustable): channel band L (y+ >= 30, 0.1-0.3), model at the DNS
  heights, median per case then over 1000/5200: N/(-uv) pass 2.56-3.97, vv/(-uv) pass 1.29-1.49. Prior-art kill:
  N/(-uv) > 4.94 (1.5 x 3.29) reproduces the published uu over-prediction.
- (iii) (charter, blind): channel N/k at y/delta 0.2 above that at 0.9, both Re.
- Per grid: ALIVE if all five pass; DEAD if any kill fires; else FAIL.
- **Resolution kill:** seven grids: base (Ny 96 for channel 1000 and Couette, 160 for channel 5200; 8 points per decade in kx and kz
  from 0.05/h to kmax h = 0.1 Re_tau, i.e. lambda+ 63), Ny halved/doubled, density halved/doubled (4, 16 per
  decade), kmax halved/doubled (kmax+ 0.05, 0.2). If the verdict differs between any two grids: DEAD (resolution kill).
- **Final verdict line** printed by `s9_i24_lyapunov.py verdict`. Run once; no change to the script after the ack.

**Outcome (screen-grade; run once at 42dc968 after the ack; `s9_runs.log`, `s9_verdict.log`).** `VERDICT S9: DEAD;
screen-grade`. All seven grids are DEAD, and all operators were stable (max Re(lambda) < 0 at every wavenumber).
- E1 N/k ratio: 0.78-0.95 (charter kill < 1.3 fires). E1 vv/k ratio: 68-120 (kill >= 0.8 fires).
- Channel band-L N/(-uv): 102-253 (kill > 4.94 fires). vv/(-uv): 1.6-4.8. These are semi-blind: the targets are
  in entry_exam.md.
- (iii): false at both Re.
- P1 (kmax doubled / base, band L): k 2.8-3.2x, vv 1.5-1.9x, N 3.0-3.3x, -uv 1.4-2.7x. So P1 is confirmed for k
  and vv and refuted for N and -uv: nothing converges with the cutoff.
- The extreme magnitudes are suspect (see HANDOVER caution). They have not been audited, because the project was
  paused.

### S5 (2026-12-12, declared before running; time box 2 h) — owner asked the line to keep researching

**Context.** The line is benched (coordinator, 2026-12-11) and the I11 audition died (`line/sheartime`). The owner
asked this session to keep going autonomously. S5 is a new foundation inside "an operator of the mean" (scout I8,
source 4), seeded by the one positive fact of the I11 channel test.

**Seed (screen-grade, I11 test 1).** On the measured channel profile (Re_tau 550), with molecular viscosity only and
no wall distance, the optimal transient disturbance for horizon T sits at a height y_c(T) and has a half-power width
w(T), and w is about 1.4-1.5 y_c across the log region. Each horizon picks its own height, so the map T -> (y_c, w)
has no constant in it. That is a wall-distance-free length supplied by the operator of the mean.

**Idea (optimal-disturbance length, ODL).** The mixing length at height y is a fixed fraction of the size of the
optimal linear disturbance of the mean flow that lives at that height: l(y_c) = a w(y_c), nu_T = l^2 |dU/dy|. One
constant a. In a log profile the operator is scale-invariant, so w/y_c is fixed by the profile and a sets kappa: the
predictive content is everywhere else (outer layer, pipe, free shear, pressure gradients).

**Requirements on paper.** R1-R3 (lengths from the operator), R4 (one a, one map), R9 hold. R10: defined wherever the
optimum can be placed; whether the map reaches the channel core is part of the test. R7/R5: viscous sublayer not
reached by the optimum (y_c+ >= 9 seen): a damping statement would be needed; not tested here.

**Operator (stated per the coordinator, 2026-12-12).** Molecular viscosity only on the disturbance, no eddy viscosity:
a Cess-type nu_t in the operator would put the wall distance back in and make the test circular. Published prior
art with nu_t (del Alamo & Jimenez 2006; Pujals et al. 2009; Hwang & Cossu 2010) already gives optimal spanwise
spacing proportional to y in the log region; ours differs in having no nu_t and in turning the size into the
closure's length.

**How ODL differs from I11 in kind.** I11 took a time scale (a short-horizon gain) and set a spreading rate from it;
it needed an eddy viscosity on the disturbance and one horizon constant, and died because wall and free shear needed
horizons 15x apart. ODL takes no time scale and no horizon constant: every horizon is swept, each picks its own
height, and the only output used is the disturbance's size, which becomes the mixing length of the closure.

**Data and definitions (fixed before the run).** Committed channel profiles only (`data/channel_dns`, Hoyas &
Jimenez Re_tau 550 and 2000; no held-out data). Mixing length l_m = sqrt(-uv)/|dU/dy| from the same DNS file.
Windows as declared below. Every number is screen-grade.

**Decisive test** (`sketches/s5_odl_channel.py`): measured channel profiles Re_tau 550 and 2000; horizon sweep T+
5 to 3e4; a fixed by least squares on 30 < y+ < 0.15 Re_tau against the measured mixing length
l_m = sqrt(-uv)/(dU/dy) from the same DNS file; then compare a w with l_m over 0.15 < y/h < 0.6.
- **Alive** if (i) the map reaches y/h >= 0.5 at both Re, and (ii) a w is within 20% of l_m on 0.15-0.6 at both
  Re with one a, and (iii) a agrees between the two Re within 10%.
- **Dead** otherwise; say which part failed.
- Expectation written beforehand: uncertain; the optimum may saturate in the buffer/log region and never reach the
  core (long-horizon optima are large-scale outer modes centred near y/h 0.2-0.3, Butler & Farrell; del Alamo &
  Jimenez), which would fail (i).

**Interim (screen-grade; `s5_re550_n120.log`, `s5_re550_n160.log`, `s5_re2000_n200.log`), 2026-12-12.**
- Re_tau 550: the map reaches y/h 0.53-0.55 (i: yes). a = 0.246 (N 160; 0.25 at N 120). a w / l_m = 0.93-1.11 over
  y/h 0.17-0.55 (ii: yes). The optimum's w/y_c is 1.2-1.6 in the log layer and falls to about 0.95 at the centre,
  where l_m/w stays near 0.23-0.26: the core length comes out without any extra ingredient.
- Re_tau 2000 (N 200): the declared horizon range (T+ up to 3e4, only 15 h/u_tau) stops the map at y/h 0.25, still
  climbing; a w / l_m = 1.06-1.19 on y/h 0.16-0.25. a = 0.289, 18% above Re_tau 550 (iii fails by the letter).
  l_m/w is not constant across the declared log window at Re_tau 2000 (0.15 at y+ 30 to 0.34 at y+ 100), so the fit
  depends on the buffer-layer end of the window.
- Follow-up (declared now, before running): Re_tau 2000 at N 200 and N 260 with horizons to T+ 2e5 (100 h/u_tau,
  about the outer-unit range the Re_tau 550 sweep covered). The verdict on (i) and (iii) is taken from these runs;
  if the N 260 run moves a by more than 5% from N 200, resolution is the issue and is reported as such. The window
  and the 10% tolerance stay as declared.

**Outcome (screen-grade; `s5_re2000_n200_long.log`, `s5_re2000_n260_long.log`): DEAD on (ii) and (iii).** With
horizons to T+ 2e5 the Re_tau 2000 map reaches y/h 0.51 (i: yes). a = 0.289 at N 260 (0.298 at N 200, 3% apart), 17%
above Re_tau 550 (iii fails). With that a, a w / l_m rises to 1.23-1.31 on y/h 0.31-0.51 (ii fails). The pattern
under the numbers: l_m/w is about 0.30 in the genuine log layer (Re_tau 2000, y+ 60-200) and 0.22-0.23 in the core
at both Re (550: 0.227-0.237; 2000: 0.220-0.228). The core ratio is Re-independent; the log ratio is not reached at
Re_tau 550 (too short a log layer, 0.25). So the optimal disturbance is about 1.33 times too large in the core
relative to the log layer. A compromise a = 0.26 keeps |error| under 15% for y+ > 40 at both Re, but then
kappa = a w/y_c is about 0.33, outside L1 (0.38-0.41). Drop the envelope width as the length.

### S8 (2026-12-12, declared before running; time box 2 h) — attempt-2 sketch, separated family

Proposed to the coordinator as the line's attempt 2 (sketch first). **Idea:** in the separated shear layer behind the
step, the mixing length is a fixed fraction of the width of the local inviscid Kelvin-Helmholtz eigenfunction of the
measured mean profile (no wall distance, no layer-width definition; Gaster, Kit & Wygnanski 1985 report that local
linear theory on the measured mean reproduces mode shapes). One constant shared with the free mixing layer.
**Rival:** a layer width (vorticity thickness), for which D43 found "mixed" scaling.

**Data (committed, a priori):** Driver & Seegmiller (1985) alpha = 0 LDV profiles, stations x/H 1, 1.5, 2, 2.5, 3, 4,
5, 5.5, 6 (reattachment 6.26); Mehta (1991) r = 0.5 similarity profile (`data/mixing_layer_mehta1991/SHL02_C01.dat`,
U* = (U-U2)/dU, Uo = dU). No held-out data. Definitions fixed now: l_m = sqrt(-uv)/|dU/dy| at the height of peak -uv
(U' from a smoothing spline); delta_omega = (U_e - U_min)/max|U'|; w_KH = half-power width of the energy envelope
(|u|^2 + |v|^2) of the most amplified temporal mode (max omega_i over alpha), from a primitive-variable operator on
the spline profile with walls at y = 0 and y = 4H and a small viscosity (Re = 2e4 on H, U_ref) for regularisation.

**Decisive test** (`sketches/s8_kh_width.py`):
- **Alive** if (i) l_m/w_KH stays within +-15% of its mean over the nine stations, (ii) the free layer's l_m/w_KH is
  within 15% of that mean, and (iii) the max/min spread of l_m/w_KH over the stations is smaller than that of
  l_m/delta_omega.
- **Dead** otherwise. If dead, I recommend benching the line (message to the coordinator, 2026-12-12).
- Expectation written beforehand: uncertain; the KH width probably tracks delta_omega closely, so (iii) is the
  likely failure.
- Addendum (written before the results were read, answering the coordinator's checklist): uv is the CSV column `uv`
  (u'v' over U_ref^2, negative in the shear layer; -uv is used) and, for Mehta, column 6 (u'v'/dU^2). The free-layer
  reference is Mehta 1991 r = 0.5, not Rogers & Moser 1994: the committed R&M directory holds normal stresses only,
  no U or uv profile. The width is the half-power level of |u|^2 + |v|^2 of the most amplified temporal mode over a
  geometric alpha grid. (iii) in numbers: max/min of l_m/w_KH over the nine stations must be smaller than max/min of
  l_m/delta_omega over the same stations.

**Outcome (screen-grade; `sketches/s8_kh_width.py`, `.log`): DEAD on (i) and (iii), at all four settings (N 80/120,
Re 2e4/5e4, two spline smoothings).** l_m/w_KH over the nine stations: max/min 5.0-9.2 (range 0.31-2.9 of its mean),
against max/min 1.46-1.65 for l_m/delta_omega. Where they differ (prior-art report item b): from x/H 3 on, the most
amplified mode is not the shear-layer mode but a near-wall mode peaking at y/H 0.03-0.08, below the lowest LDV point
(0.10), where the spline extrapolates; its width (0.11-0.75 H) is unrelated to l_m. Reverse flow (min U/U_ref) is
-0.13, -0.18, -0.20, -0.17 at x/H 2, 2.5, 3, 4: at 2.5-4 it is at or above the 15-20% level where the profile is
absolutely unstable and local convective theory does not apply (prior-art item c). Even at x/H 1-2.5, where the
mode is the shear-layer mode (peak at y/H 0.89-1.00), w_KH jumps irregularly (0.15-0.56 H) between settings and
stations, and l_m/w_KH ranges 0.12-0.39. (ii) was not evaluated: the free-layer branch failed on a parsing error;
not repaired, since (i) and (iii) already fail. Keep: nothing. Per the declared rule: recommend benching the line.

### S7 (2026-12-12, declared before running; time box 1 h) — does the operator's wall-distance surrogate see Couette?

**Seed.** S6: the optimal-streak wavelength of the molecular operator satisfies lambda_z/y_c = 4.3-5.1 from the log
layer to the centre of the channel, so lambda_z/4.7 is an operator-defined surrogate for wall distance (reported to
the coordinator as a backlog seed). Its value for L9 (models under-predict Couette drag) depends on whether it differs
from the wall distance where the measured mixing length differs: the Couette core, where l_m is larger than in the
channel at the same y/h.

**Test** (`sketches/s7_couette.py`; committed Couette DNS of Hoyas & Oberlack 2024 at Re_tau 1033 and 1975, channel
from S5/S6 at 550 and 2000; streaks alpha = 0, so only U' enters; molecular viscosity only). Compute, at
y/h 0.3-0.5: (A) R_op = [lambda_z/y_c]_Couette / [lambda_z/y_c]_channel at matched Re; (B) R_lm = [l_m/y]_Couette /
[l_m/y]_channel from the same DNS files.
- **Alive (worth a backlog charter for L9)** if R_op > 1.15 and R_op is at least half of R_lm - 1 above 1, i.e.
  R_op - 1 >= 0.5 (R_lm - 1), at both Re.
- **Dead** if R_op is within 1 +- 0.15 (the surrogate is just the wall distance there) or moves the wrong way.

**Outcome (screen-grade; `sketches/s7_cou1033.log`, `s7_cou1975.log`, channel from `s5_re550_n160_long.log` and
`s5_re2000_n260_long.log`): DEAD.** At y/h 0.3-0.5, lambda_z/y_c is 5.1-6.0 (Couette 1033) and 5.2-5.3 (Couette 1975)
against 4.3-4.9 (channel 550) and 4.4-5.0 (channel 2000). R_op is about 1.19 at Re_tau ~1000 and 1.10 at ~2000,
while R_lm is 1.3-1.9. The surrogate moves the right way (larger in the Couette core) but by less than half of the
mixing length's excess, and at Re_tau ~2000 by less than the 15% bar (comparable to the beta-grid quantisation of
about 10%). The operator's wall-distance surrogate is close to the wall distance itself in both flows; it does not
carry L9. Seed note for backlog I12 only; not pursued (I12 is unassigned and touches Result 61).

### I5 paper check (2026-12-12; no run) — the length from the width of the vorticity-bearing region

Done on paper before any audition, as `requirements.md` asks. The statement "the length is set by the width of the
region that carries the mean vorticity" has three readings, and each reduces to something already known:
1. **One global width per layer** (l = c W, W = width where |dU/dy| exceeds a fraction of its peak). In a free layer
   this is Prandtl's 1942 closure with a shape factor. In a channel W is the half-height for every y: l is constant,
   so there is no log layer (fails L1 and the entry exam). The I8 statement does not save it: the scale is the layer
   width, which is the wrong scale in the log layer.
2. **A local width** (the distance over which the vorticity falls by a fixed factor, |Omega / dOmega/dy|). This is
   von Karman's 1930 length kappa |U'/U''|: l = y in the log layer, but l -> 0 at the channel centre, where U' -> 0
   and U'' is finite, while the measured l_m stays near 0.11 h. It is also backlog I7's equilibrium limit, killed on
   `line/vortgrad` (2026-12-11).
3. **Distances to the vorticity edges on either side** (Result 61's two-edge harmonic form with vorticity contours as
   edges). Toward the centre of a channel the edge is the centreline. Toward the wall the vorticity rises, so there
   is no edge unless the wall itself is counted as one, which is the wall distance. That is the incumbent (Result 61),
   and D43 already found the width scaling in the separated shear layer "mixed".

**Verdict: not auditioned.** I5 has no reading that is both new and free of wall distance. The useful part, a layer
width in free shear, is Prandtl 1942 or Result 61's edge distance, both already tested. Recorded for the coordinator.

### I10 prior-art read (2026-12-12; no run) — forced linear response of the mean as the stress

Backlog I10 (stress as the forced linear response of the mean flow, energy-neutral forcing) uses this line's tools,
so I read its prior art before spending a sketch. Source: Zare, Jovanovic & Georgiou 2017, "Colour of turbulence",
JFM 812, 636-680 (arXiv:1602.05105; ar5iv text read for sections 1-4, later sections only as a summary).
- With the molecular-viscosity operator about the turbulent channel mean, white-in-time forcing **cannot** reproduce
  the DNS one-point statistics. The obstruction is a sign condition: A X_dns + X_dns A* has eigenvalues of both signs
  (section 4.1, Re_tau 186), while white forcing needs it negative semi-definite. Earlier statements: Jovanovic &
  Bamieh 2001; Jovanovic & Georgiou 2010.
- Every model in that paper that matches uu, vv, ww and -uv takes them as constraints, i.e. fits the forcing to DNS
  second-order statistics (fails R9). Moarref et al. 2014 (resolvent, 12 modes): -uv within 25% with DNS-informed
  weights.
- Not covered there: white forcing with an eddy-viscosity operator against one-point stresses. But that needs a nu_t,
  which brings back the scale-source problem (I8) that the whole idea was meant to avoid.
- **Verdict on paper: I10 as stated (energy-neutral, i.e. white, forcing of the molecular operator) is a published
  negative; the working published versions fit the forcing to DNS.** Not run. Papers to register: Zare2017
  (10.1017/jfm.2016.682, read in part), Jovanovic2005 (Componentwise energy amplification in channel flows, JFM 534,
  145-183; not read), Moarref2014 (not read).

### S6 (2026-12-12, declared before computing; uses the S5 runs, no new solve) — spanwise wavelength as the size

**Idea.** The natural size of a streak is its spanwise wavelength lambda_z = 2 pi / beta of the optimum, the quantity
the published eddy-viscosity studies find proportional to y. l = a' lambda_z(y_c). Same data, operator (molecular
only), definitions and criteria as S5: a' fitted on 30 < y+ < 0.15 Re_tau at each Re; alive if a' lambda_z / l_m is
within 20% on y/h 0.15-0.6 at both Re and a' agrees within 10% between Re. Caveat written now: beta sits on a
geometric grid (ratio about 1.2), so lambda_z is quantised to about +-10%; a verdict within that margin is reported
as undecided, not as a pass.

**Outcome (screen-grade; `sketches/s6_lambda_z.py`, `.log`): DEAD, well outside the quantisation margin.** a' = 0.061
(Re_tau 550) and 0.078 (2000), 27% apart. On y/h 0.15-0.6, a' lambda_z / l_m is 0.81-1.66 (550) and 1.08-1.44
(2000). The reason: lambda_z/y_c stays at 4.3-5.1 from the log layer to the centre at both Re, so the optimum's
wavelength never saturates, while the measured mixing length does (l_m/h about 0.11-0.12 at the centre).

**What S5-S6 establish (screen-grade, of general use).** The optimal linear disturbances of the measured channel mean
profile, with molecular viscosity only and no wall distance, supply a length proportional to y in the log layer.
Their size keeps growing into the core (wavelength fully, envelope width partly), while the mixing length
saturates. So the linear operator of the mean supplies the log-layer scale but not the outer cap. That is the
same missing ingredient as the ledger's "outer cap" negatives (D34-D37), now seen from the operator side.

### S4 (2026-12-11, declared before running; time box 1 h) — open item (a), two-point (scale-dependent) wave operator

**Prior art.** `prior_art_reports/stability_transient_growth_and_lessen.md` (coordinator, read): nothing published
uses a wave operator of this kind to set a free-shear spreading rate; jet resolvent work fits its eddy viscosity to
data. Lessen's numbers remain unread.

**Paper argument first.** Any dissipative wave operator (scalar, anisotropic tensor or two-point, if its stress does
negative work on the wave) can only lower growth below the inviscid value. S2 found the round jet already 12x short
of the plane jet inviscidly, so a fix must damp the plane jet's waves far more than the round jet's. S1 says how
much: at the measured R_T, the plane jet is 8x supercritical and the round jet 1.4x. The one feature that separates
them is wavelength: the plane jet's critical sinuous mode is long (alpha y_1/2 about 0.15) against the round jet's
(about 0.29), and the mixing layer's instability survives at any Re only because diffusion damps long waves as
alpha^2 while they grow as alpha. A Richardson-type two-point eddy viscosity, nu_wave(k) = nu_T (k_0/k)^(4/3) with
k_0 = c / y_1/2, damps long waves more (as k^(2/3)), gives the mixing layer a finite Re_c, and penalises the plane
jet more than the round jet. One constant c. Expected penalty ratio plane/round about 2^(4/3) = 2.5, short of the
6 needed, so the expectation is dead; the test is cheap.

**Requirements.** R1-R3 (length from the half-width), R4 (one c), R6 (positive), R9 hold; R10: a fractional-Laplacian
(non-local) operator, definable in any geometry, wall treatment open.

**Decisive test** (`sketches/s4_two_point.py`): Re_c of each similarity profile (sech^2, Schlichting n=1, Gaussian
wake, erf layer) under nu_wave(k), for c in {0.1, 0.2, 0.5, 1, 2}; margins m = R_T(band)/Re_c.
- **Alive** if for some c the four margin intervals overlap within a factor 1.5.
- **Dead** otherwise.

**Outcome (screen-grade; `sketches/s4_two_point.py`, `.log`): DEAD.** A pure power-law operator only rescales: every
Re_c goes as c^(4/3), so the margin ratios do not depend on c (c = 0.1, 0.2, 0.5 give the same spread to 3 digits).
At c = 0.5: margins plane jet 5.7-6.3, round jet 1.3-1.5, wake 2.8-4.9, mixing layer 1.5-2.7 (now finite, unlike
S1). Worst-case spread 3.8 against 1.5 allowed. The two-point operator narrows S1's spread (5 for the jets, infinite
with the mixing layer) but the plane jet stays about 4x more supercritical than the round jet. Drop. Remaining
freedom would be an operator tuned to separate plane from round waves, which is a patch, not a principle.

### S3 (2026-12-11, declared before running; time box 2 h)

**Idea (non-modal: threshold transient growth over one spreading time).** S1 and S2 both find the self-similar
round jet modally weak compared with the plane jet, while the two spread alike. Wall flows are also modally stable
and live on non-modal growth (lift-up, Orr). The free-shear version of the threshold-transient-growth idea
(Markeviciute & Kerswell 2024 state it for the channel with DNS inputs): the flow spreads at the rate at which the
best linear energy gain available within one spreading time just reaches a fixed threshold,
max over (a, b or n, symmetry) of G(T; R_T) = G*, with R_T = k/S (uniform-nu_T similarity, exact) and
T = c/S in half-width and velocity-scale units. Two constants (c, G*), both free here; the test is whether any pair
works.

**Requirements on paper.** As S2 for R1-R3, R8, R9. R4: one statement; the horizon is set by the spreading itself.
R10: the gain is defined in any geometry, including a parallel wall flow (where the horizon needs another
definition: open). R5: G falls with R_T, so the condition fails at low Re (no turbulence): consistent.

**Decisive test** (`sketches/s3_transient_gain.py`, primitive-variable operators, eigenvector expansion; N = 80
against N = 110). S grid 0.02-0.6, c in {0.25, 0.5, 1, 2, 4}, G* in {2, 3, 5, 10, 30, 100}.
- **Alive** if some (c, G*) puts plane jet, round jet and plane wake all in their public bands.
- **Dead** if no pair does; then record the ratio round/plane it gives.
- Expectation written beforehand: dead at long horizons (plane jet modal growth dominates), possibly alive only at
  short horizons where every gain is set by the peak shear alone; if so, the "stability" content is nil and that is
  what is reported (a short-horizon gain is a shear-time rule, which the line must say plainly).

**Outcome (screen-grade; `sketches/s3_transient_gain.py`, `.log`; N = 110 partial log covers the plane and round
jets, gains within 1-2% of N = 80; the N = 110 run was cut by a worker restart before the wake): PASSES THE LETTER AT
ONE CORNER POINT ONLY, DROPPED.** Of 30 (c, G*) pairs, only c = 0.25, G* = 2 puts all three in band (plane jet
0.105, round jet 0.086 on the band's lower edge, wake 0.089). The neighbouring G* = 3 already fails (all three near
0.06-0.07). That point is the shortest horizon and smallest threshold on the grid: T = 0.25/S, about 2.5 half-width
times, where G = 2 is the first shear-driven growth and depends on the profile's peak shear, not on its stability.
The trend confirms it: as the horizon shortens, round/plane rises (0.41 at c = 4 to 0.82-0.86 at c = 0.25) and
wake/jet tends to 0.85; as the horizon lengthens, the plane jet's modal growth takes over and round/plane falls,
as in S1 and S2. So, as declared beforehand, the only working regime is a shear-time rule with no stability
content, two constants tuned on three flows. Keep: nothing for this charter. A short-horizon (rapid-distortion) gain
as a spreading-rate rule is outside the charter; noted for the coordinator, not pursued here.

### Recommendation after S1-S4 (2026-12-11)

Free shear: four readings of marginality (scalar viscous modal; inviscid net amplification; finite-horizon transient
gain; two-point viscous modal) all mis-order the round and plane jets; only the short-horizon limit, where stability
plays no role, orders them right. Open item (a) is spent in its principled form. Open item (b), the wall entry exam
by Malkus-type marginality plus maximum transport, needs an operator under which measured channel profiles are near
marginal; the published record (molecular: factor 25; scalar eddy viscosity: stable) and S1-S4 give no candidate.
Recommendation: bench the line (zero judged attempts, so nothing for the ledger beyond the screen-grade note) or
rewrite the charter in kind. A charter rewrite I can defend: "the spreading is set by the shear time of the mean
profile" (S3's short-horizon limit, round/plane and wake/jet both about 0.85 independent of the threshold), but that
is a different foundation and belongs in the backlog as its own charter, with a prior-art check first.

### Where the line stood after S1-S3 (2026-12-11)

- Free shear: three ways of reading "marginal" off the linear dynamics of the time-mean self-similar profile fail L5
  for one reason: the round jet's mean profile is linearly weak compared with the plane jet's, yet they spread
  alike. Only when the horizon is so short that stability plays no role do the ratios come out right.
- Wall flows: the published negatives (molecular and scalar eddy-viscosity operators) stand; nothing tried here.
- These are sketch negatives, not judged negatives; the turnover count is unchanged (0 judged).
- Open, in decreasing order of promise for this charter: (a) an anisotropic or two-point operator on the wave,
  which would have to change the round/plane ordering by an order of magnitude (a hard test I can set cheaply:
  what operator change is needed for S2's round/plane ratio to reach 0.78?); (b) the entry exam with a
  marginality-plus-maximum-transport statement (Malkus) under such an operator. Prior-art check on (a) requested.
### S2 (2026-12-11, declared before running; time box 2 h)

**Idea (marginality for a spreading flow).** A parallel eigenvalue is the wrong measure in a flow that spreads: a
wave of fixed frequency meets a thicker layer downstream and its growth stops. The statement tried here: the mean
flow spreads at the rate that limits the net linear amplification of every wave to a fixed amount, ln G = N.
Simplest version: no eddy viscosity on the wave (Rayleigh), leading-order slowly-varying gain, most amplified mode.
For a self-similar flow with width b and local frequency Omega = omega b / U_s growing as x^p,
ln G = J / (p S_b), with J = integral over the unstable band of (-alpha_i b) dOmega/Omega (spatial; jets, p = 3/2
plane, 2 round) or of (omega_i b / U_s) dk/k (temporal reading; small-deficit wake and mixing layer, p = 1).
So S_b = J / (p N): one constant N, and the ratios between flows carry no constant at all.

**Read before relying.** Markeviciute & Kerswell 2024 (arXiv 2206.09681v3, read in full): their transient-growth
threshold is a diagnostic that takes the DNS mean profile, the DNS eddy-turnover time and the DNS streak amplitude
as inputs, in a channel only. As published it is not a rule that predicts anything (fails R9), so it is not used.

**Requirements on paper.** R1 (wave growth is frame-independent in the temporal reading; jets are in still fluid),
R3 (scales from the profile), R4 (one N; p follows from the momentum integral of each flow, not from a label, but
this must be restated without the similarity exponent before any derivation), R8 (profiles are the similarity
profiles), R9 hold. R5, R7 not addressed. R10: not defined for a parallel wall flow as it stands. That is the open
problem for the entry exam and is not hidden.

**Decisive test.** Rayleigh shooting (validated against the collocation solver of S1). Profiles: sech^2 plane jet
(sinuous, varicose), Schlichting round jet (n=1, n=0), Gaussian wake (sinuous, varicose), tanh layer. Compute J,
then the N each flow needs to sit in its public band (plane jet 0.100-0.110, round jet 0.086-0.102, plane wake
0.060-0.105, mixing layer 0.06-0.11).
- **Alive** if one N puts all four in band, i.e. the four N intervals overlap (equivalently the constant-free
  ratios round/plane and wake/jet fall in 0.78-1.02 and 0.55-1.05).
- **Dead** if they do not overlap; then say which flow is out and by how much.
- Expectation written beforehand: uncertain. The tanh layer alone suggests N near 4-7.

**Outcome (screen-grade; `sketches/s2_net_amplification.py`, `.log`): DEAD.** J unchanged between continuation
densities 20/40 and 60/120 wavenumbers (to 4 digits); the tanh peak growth 0.1895-0.1897 matches Michalke (0.1897).
N needed per band: plane jet 4.52-4.98, wake 2.56-4.48, mixing layer 4.14-7.59, **round jet 0.35-0.41**. The three
plane flows nearly share one N (about 4.5; the wake misses by 1%); the round jet is out by a factor of about 12.
Constant-free ratios: round/plane 0.072 (band 0.78-1.02), wake/jet 0.54 (0.55-1.05), mixing/plane jet 0.92 (fits).
The round jet's n=0 mode is inviscidly stable and n=1 is weak (peak -alpha_i r0 0.054 against 0.276 for the plane
jet's sinuous mode). Keep: nothing as a rule. Of general use (reported for the ledger): every linear modal measure of
the self-similar mean profile ranks the round jet far less unstable than the plane jet (peak growth over peak shear
about 6x lower; net amplification about 14x lower; uniform-nu_T Re_c about 7x higher in half-width units), while
their spreading rates differ by under 10%. A marginality condition monotone in the modal instability of the
time-mean profile cannot meet L5 of the forms examined.
### S1 (2026-12-11, declared before running; time box 2 h)

**Idea (Lessen-type, the simplest version on free shear).** A uniform scalar eddy viscosity acts on the disturbance
as it does on the mean. The self-similar mean flow is then the laminar similarity profile with nu replaced by nu_T,
and marginality says the turbulent Reynolds number R_T = U_s delta / nu_T equals the critical Reynolds number Re_c of
that profile under the Orr-Sommerfeld operator (temporal, parallel). Since S = k / R_T exactly for each similarity
solution (plane jet: S = 3.5255/R_b; round jet: S = 5.149/R_r0), the spreading rate follows with no constant.

**Requirements on paper.** R1-R3, R5, R9 hold (velocity differences only, scales from the profile, no turbulence
when Re < Re_c). R4: one statement, no switch. R6: nu_T >= 0. R7 not addressed (free shear only). R8: similarity
solutions satisfy the momentum integrals. R10: defined in principle as an eigenproblem in any geometry. Avoids the
ledger's "local algebraic eddy-viscosity shape law" only in that the level is set by a global eigenvalue.

**Decisive test.** Own solver (Chebyshev collocation; validated against published laminar Re_c: Bickley jet about 4,
round jet n=1 about 37.6 for U=(1+r^2)^-2, tanh layer 0). Compute Re_c for: sech^2 plane jet (sinuous, varicose),
Schlichting round jet (n=0,1,2), Gaussian plane wake, tanh mixing layer. Convert to S and compare with the public
bands (plane jet 0.100-0.110, round jet 0.086-0.102, ratio round/plane).
- **Alive** if the margin m = R_T(band)/Re_c is the same within a factor 1.5 across plane jet, round jet and wake,
  and the mixing layer has a finite Re_c.
- **Dead** otherwise; then record which ingredient is left (non-uniform nu_T, anisotropy, non-parallel terms,
  transient-growth threshold).
- Expectation written beforehand: dead. Laminar literature values suggest margins near 9 (plane) and 1.5 (round),
  and Re_c = 0 for the mixing layer.

**Outcome (screen-grade; `sketches/s1_uniform_nut.py`, `.log`): DEAD, as expected.** The solver reproduces the
published laminar values (Bickley sinuous Re_c 4.017; round jet n=1 37.68), unchanged from N = 80 to 120. Plane
wake (Gaussian, y_1/2 and U_s units) sinuous 3.756. Round jet n=0 and n=2 stable at Re 2000. Mixing layer: still
unstable at Re = 0.1 (Re_c = 0 in the literature; our long-wave numerics lose it near 0.02). Margins R_T(band)/Re_c:
plane jet 8.0-8.8, round jet 1.3-1.6, plane wake 3.5-6.2, mixing layer infinite. Implied S: plane jet 0.88, round
jet 0.14, wake 0.37. Ratio round/plane 0.16 against 0.78-1.02. Keep: nothing. Drop: uniform scalar eddy viscosity
on the disturbance with a modal criterion. Of general use: under this operator the round jet is near marginal and
the plane jet eight times supercritical.
