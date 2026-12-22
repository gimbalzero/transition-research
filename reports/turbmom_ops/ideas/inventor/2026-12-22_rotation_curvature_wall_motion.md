INVENTOR REPORT  blocker=no-rotation-curvature-wall-motion-input  commit=cb3ccbe (my checkout; I did not pull the newer main you mentioned)

BOTTOM LINE
- I found no single ingredient that repairs rotation, curvature and Couette together.
- The exact rotation terms with a local-equilibrium stress model work for mild curvature (screen-grade). They fail for strong rotation or curvature.
- A moving wall is not a possible input, by Galilean invariance.
- My judgement, not a test: nothing here will pass all 27 F3 rows at limits of 0.5-1.46%.

DISCLOSURE: F4 DATA ALREADY SEEN
Before your limit arrived I had read the injection/suction README (per-wall friction values), the first ~15 rows of sumitani_kasagi_bs.dat, and the start of the F4 lines in rows.json, including one centre. I compared no candidate with them and propose no screen on them. The transpiration statements below are paper only.

SUMMARY
1. C1, local algebraic-stress factor on the principle's length. Mild curvature survives; strong rotation or curvature and the rotating pipe are killed (screen run).
2. C2, C1 plus one transported departure ratio for non-local supply. Not screened. This is the one I would derive first, and only if its screen passes.
3. C3, full elliptic-blending Reynolds-stress transport. Its swirl ingredient was partly screened and holds only at weak rotation. The full model was not screened.

COMMON DEFINITION
g is the mean shear and W = Omega/g.
- Rotating channel: Omega is the frame rotation, with W > 0 on the destabilised side.
- Curved channel: g = dU/dr - U/r and W = -(U/r)/g.
- Straight flows: W = 0.
For 2-D/3-D (R2, R11), Omega must become mean vorticity plus the rotation rate of the strain axes (Spalart & Shur 1997). That needs a Lagrangian derivative of S. I did not check it.

====================================================================
CANDIDATE 1: local algebraic-stress rotation factor

Mechanism. Rotation and curvature enter the Reynolds-stress equations as exact production terms. They move energy between u'u' and v'v' and change how much shear stress a unit of turbulent energy carries, s = -uv/k. With the eddy dissipation length L unchanged and production equal to dissipation, -uv = s k and k^1.5/L = -uv g give -uv = s^3 L^2 g^2.

Field form.
- nu_t = nu_t(principle-c1) x [s(W)/s(0)]^1.5.
- s(W) solves 0 = P_ij + F_ij (Coriolis or curvature) + Pi_ij - (2/3) eps delta_ij, with eps = P_k.
- With the LRR-IP pressure-strain (C1 = 1.8, C2 = 0.6, applied to inertial production) it is closed form:
  b = v2/k = 2/3 + (4W - 2 C2 W + 2 C2/3 - 2/3)/C1
  a = u2/k = 2/3 + (2 - 4W - C2(2 - 2W - 2/3) - 2/3)/C1
  s^2 = [b(1-C2) + W(a-b)(2-C2)]/C1
- The SSG pressure-strain version is the same balance, solved numerically.

Exact, assumed, fitted.
- Exact: the production and Coriolis terms.
- Assumed: the pressure-strain model, no transport, P = eps, and L unaffected by rotation.
- Constants: LRR-IP adds 2, SSG adds 7, all "chosen" from the literature, none fitted by us. The principle's 6 are unchanged.
- Caveat: SSG's constants were, to my memory, calibrated partly on rotating homogeneous shear. That is outside your allowed list for our own fitting, so a judge must rule on using them.

What it says on paper.
- W = 0 gives a factor of exactly 1. Channel, pipe, Couette, Couette-Poiseuille, sink flow, high Re, jets, wake and mixing layer are identical to principle-c1. It keeps every miss it has there, including Couette, jets and mixing layers.
- Transpiration: no change from c1. It says nothing new about mean convection of stresses.
- Rotating channel: LRR-IP turbulence exists only for W in [-0.118, 0.404]. It dies on the destabilised side before zero absolute vorticity (W = 0.5), which the DNS core sits near (already known, R28). SSG survives to about W = 0.53 and dies on the stabilised side at about W = -0.09.
- Rotating pipe: the scalar W is zero, so there is no effect. It needs the swirl stresses (C3).
- Curved channel: the screen is below.

Requirements. R1 holds. R2/R11 are open (frame rate above). R4 holds, with one code path. R5 holds through c1's damping. There is a "laminar" status risk at high rotation. It resembles R21/R38/R46, a local function of local rotation. It differs in that the function comes from the stress balance instead of being fitted. It does not escape R46's conclusion that strong curvature needs non-local supply, and my screen agrees.

Screen (run, screen-grade).
- Kill line: median error in s(W)/s(0) above 15%.
- Data: Porpora Re_b 40000 (the scored rows are Re_b 87000), against channel Re_tau 2000, at 0.2-0.6 of each wall's region.
- DNS / LRR-IP / SSG, as s relative to channel:

| r_c/H | convex | concave |
|---|---|---|
| 40.5 | 0.92 / 0.93 / 0.89 | 1.29 / 1.09 / 1.20 |
| 20 | 0.82 / 0.86 / 0.78 | 1.59 / 0.86 / 1.21 |
| 10 | 0.78 / 0.73 / 0.57 | 1.56 / 0 / 0.76 |
| 6 | 0.75 / 0.56 / 0.11 | 1.41 / 0 / 0.44 |
| 3 | 0.59 / 0 / 0 | 1.04 / 0 / 0.38 |

Verdict: killed for r_c/H <= 10. SSG survives at 20 and 40.5 (errors 3-15%).

Weakest point. Even where it survives, errors of 3-15% in s become several percent in nu_t, against 1% limits.

====================================================================
CANDIDATE 2: C1 plus one transported departure (non-local supply)

Mechanism. In a strongly curved or rotating channel the stabilised side and the core keep stress that no local balance can produce. Energy is carried to them from the destabilised side. Transport only the ratio r = k/k(principle), so that straight flows are untouched.

Field form (cylindrical form uses (1/r) d/dr(r ...)).
- nu_t = nu_p sigma(W) r^0.5, with sigma = s(W)/s(0) from C1.
- 0 = d/dy[(nu + nu_t/sigma_k) dr/dy] + s(0) |g| r^0.5 (sigma(W) - r), with dr/dy = 0 at walls.
- With no transport, r = sigma and nu_t = nu_p sigma^1.5, which is C1.
- With W = 0, r = 1 exactly, so every straight-flow row is bit-identical. Same trick as ledger #78 (D62).
- Where g goes to 0 at the velocity maximum, the source vanishes and diffusion fills the region. This is the only non-local element. It extends to 2-D/3-D as a convection-diffusion equation for one scalar.

Exact, assumed, fitted. As C1, plus sigma_k = 1 (chosen). Dropping the k_p weighting inside the diffusion term is a further assumption that a derivation must justify or replace. Fitted: 0.

What it says on paper.
- All straight flows (channel, pipe, Couette, Couette-Poiseuille, sink, jets, wake, mixing, high Re) and transpiration are the same as c1. r = 1 has no convective contribution.
- Rotating and curved channel: supply reaches the velocity maximum and the stabilised layer. Laminarisation remains possible where sigma = 0.
- Rotating pipe: no effect. It does not cover those 5 rows.
- Likely misses: strong concave curvature where Taylor-Gortler rolls carry stress, the pipe, and Couette.

Requirements. R1, R4 and R9 hold. r = 0 also solves the equation, so the two-start test could return "not unique" or "laminar". It resembles the k-length closures that missed wall rows (R96). It escapes that on straight flows by construction. It resembles "history or non-local transport" (R21, R46), which is untested.

Screen (not run). It solves the candidate's linear-source ODE on DNS mean fields, which I treated as outside a data-only check.
- Input: DNS g, U and each wall's stress. nu_p comes from the principle's length.
- Data: Porpora Re_b 40000, r_c/H = 6, 10, 20, at 0.2-0.6 of each region. Not rows, but a benchmark flow, so it counts as a screen.
- Prediction: model nu_t / DNS nu_t, divided by the same ratio in the straight channel, lies in 0.85-1.15 on both sides at r_c/H = 10 and 20.
- Kill: any median outside 0.75-1.25.
- My expectation: the convex side passes, and the concave side at 10 is doubtful. SSG's sigma there is half the DNS value, and diffusion can only raise r toward neighbouring values.

Weakest point. sigma multiplies nu_t directly, so transport cannot repair a wrong structure function. The screen above suggests SSG's is wrong on the concave side.

====================================================================
CANDIDATE 3: full Reynolds-stress transport (elliptic blending)

Mechanism. Carry every stress. Production by shear, rotation, curvature and swirl, and convection by transpiration, are then exact. Only pressure-strain, dissipation and turbulent diffusion are modelled. Wall blocking comes from an elliptic function (Manceau & Hanjalic 2002).

Field form.
- D R_ij/Dt = P_ij + F_ij + Phi_ij - eps_ij + d/dx_k[(nu delta_kl + C_s T R_kl) dR_ij/dx_l]
- Phi - eps = (1 - alpha^3)(wall form) + alpha^3 (SSG - (2/3) eps delta)
- alpha - L^2 laplacian(alpha) = 1
- One eps equation, with L = C_L max(k^1.5/eps, C_eta nu^0.75/eps^0.25).
In 1-D the unknowns are up to 6 stresses, eps, alpha and the mean velocities. It is already a tensor closure with no wall distance or label.

Constants. About 15, all chosen from publications. This is from memory; I did not verify the set. Fitted by us: 0. It replaces principle-c1.

What it says on paper.
- Log layer: kappa follows from the eps-equation constants. It is not our 0.401.
- Rotating channel and curvature: correct trends and asymmetry, with transport included.
- Rotating pipe: the only candidate with a swirl profile. <v_r v_theta> = 0 at high Re can hold with V not solid-body, because w2 exceeds v2.
- Couette and Couette-Poiseuille: diffusion into the core is present, but not the rolls (D81 context).
- Transpiration: exact mean convection of each stress, with no new constant. The near-wall pressure-strain model sets the response.
- Sink flow and high Re: defined.
- Round and plane jet: the known round-jet anomaly is expected. Wake and mixing layer are uncertain.
- Likely misses: many of the 0.5-1% channel and pipe rows that c1 passes now, jets, F3 at high rotation, Couette.

Requirements. R1, R2, R4, R10 and R11 are natural. R7 is handled by the blending. Rough and compressible rows would need extra definitions. The D80/D82 obstacle of chosen eps constants applies. It is published work, so novelty is N0.

Screen run on its swirl ingredient (screen-grade). With <v_r v_theta> = 0, measured normal stresses give n = dlnV/dlnr:
- IP on inertial production: n = 3.5 w2/v2 - 2.5
- IP on production minus convection: n = 2 w2/v2 - 1

| N | DNS n | median error, first form | median error, second form | eddy viscosity (n=1) |
|---|---|---|---|---|
| 0.25 | 2.0-2.1 | 0.11-0.17 | 0.33-0.47 | 1.0-1.1 |
| 0.5-1 | 1.8-2.1 | 0.24-0.75 | 0.12-0.34 | 0.76-1.06 |
| 2-4 | 1.3-1.65 | 1.06-1.75 | 0.34-0.86 | 0.34-0.65 |

Verdict: anisotropy explains the parabolic swirl at weak rotation. The kill line (both forms above 0.3) fires at N = 2 and 4. The first form is the frame-invariant one, and it is within 0.3 only at N = 0.25 and in one Re case at N = 0.5.

I also tried a closed-form shear-stress suppression from the same equations, with the time scale frozen at its non-rotating value: T = 1/(1 + tau0^2 M). It is within 7-22% at N = 0.25 except for one 45% case, and misses by 47-99% for N >= 1. Killed. A post-hoc version with P = eps kills the turbulence outright at N >= 1. The full transported model was not screened, and these failures do not test it.

Cheapest next screen (not run). A published EB-RSM or SSG solution of our rotating-channel and curved points, if one exists in the literature, would cost nothing to compare. I did not search for it. Kill: more than 5% in wall friction at mild rotation.

Weakest point. It gives up the rows already held and is very unlikely to reach 1%.

====================================================================
MOVING WALL / COUETTE (a finding, not a candidate)
- A moving wall cannot be an input (R1). What distinguishes Couette is d(tau)/dy = 0.
- Screen (screen-grade), at y/h 0.2-0.9:
  - Couette v'+ is flat at about 1.10. Channel v'+ divided by sqrt(tau) is about 1.16-1.23 at y/h 0.4-0.6, so v2 roughly follows the stress the principle already uses.
  - uv/v2 is 0.78-0.83 in Couette against 0.59-0.72 in the channel at y/h 0.2-0.6.
  - nu_t/(v' y) rises from 0.34 to 0.54 in Couette and falls from 0.31 to 0.10 in the channel.
- So a v2 carrier alone adds little for Couette. The difference is in the structure ratio and the length. None of C1-C3 is shown to fix it.

====================================================================
RANKING (chance of surviving x rows it could move)
1. C2. It covers up to 22 rows (rotating plus curved channel), cannot disturb other rows, and addresses the failure C1 showed. Derive it first, after its screen. The strongest reason it fails: SSG's structure function is already 50% off on the concave side at r_c/H = 10, and the limits are 0.5-1%.
2. C1. It is cheap, fully specified and safe for other rows, but already killed for strong cases. As a version on its own it would probably move very few rows.
3. C3. The widest physics and the only route to the pipe, with a large risk of losing passing rows.
Rows that cannot move under C1 or C2: the 5 rotating-pipe rows and the 6 Couette rows. One arithmetic note, not a comparison: the rotating-channel rows at Ro 2.7 sit at or within 0.7% of the laminar value sqrt(3 Re_b) = 300. SPEC counts a laminar solution as a fail, so some turbulence must survive in the model.

CONSTRAINT ON EXISTING WORK
R38's a and m were fitted on the rotating channel, which is a scored flow. Under your new fitting limit they cannot be carried into a new version.

====================================================================
SCREENS: every formula-to-benchmark-data comparison I made (all screen-grade)

| # | Candidate | Flow and data file | Compared | Count (formulas or values x flows) | Outcome |
|---|---|---|---|---|---|
| 1 | C3 | rotating pipe, rotating_pipe_dns/stats_inn_Retau{500,1140,2000}_N{0.25..4}.dat, summary_all_cases.dat | swirl exponent: n=1 and two IP forms | 3 x 1 (15 cases) | table in C3; unfavourable at N >= 2 |
| 2 | C3 | same files plus N0 | shear-stress factor, frozen tau, two forms | 2 x 1 | unfavourable for N >= 0.5 |
| 3 | C3, post hoc | same | s(N)/s(0) with P = eps | 1 x 1 | unfavourable: zero at N >= 1; 0.74-0.84 against DNS 0.94-0.98 at N = 0.25 |
| 4 | C1 | curved channel, curved_channel_dns/R{3,6,10,20,40}_Re40000_stats_out.dat; channel_dns/hoyas_jimenez_Re2000.prof | LRR-IP s(W) and b=v2/k(W) | 2 x 2 | s: 1-6% convex at 10-40.5, 26% at 6, 100% at 3; concave 8% at 40.5, 46% at 20, 100% at <= 10. b/b_channel model against DNS: convex within about 0.15; concave 2.57/2.60 at r=3, 2.55/2.34 at 6, 2.46/1.85 at 10, 1.97/1.23 at 20, 1.33/0.95 at 40.5 |
| 5 | C1, post hoc | same | SSG s(W) | 1 x 2 | convex 4%, 5%, 27%, 85%, 100%; concave 3%, 15%, 54%, 69%, 64% (r = 40.5, 20, 10, 6, 3) |
| 6 | Couette finding | couette_dns/coue507.dat, coue986.dat; channel_dns/hoyas_jimenez_Re{550,950,2000}.prof | uv/v2, nu_t/(v' y), v'+ (no constant) | 3 x 2 | as above; v2 carrier alone not supported |

No constant was fitted. No F4 comparison, no vault file or flow, no solver run.

ALREADY KNOWN (read in result files, not recomputed)
- R21: one local Ri law cannot serve curved channel and rotating pipe.
- R20/R28: the linear Ri factor over-predicts pipe drag reduction and under-does rotating-channel stabilisation.
- R38: held-out rotating channel up to about 19% in wall friction.
- R46: redefining the rotation rate does not fix strong convex curvature.
- R29: zero absolute vorticity on destabilised sides does not transfer to curvature.
- R32: stress-region ownership in Couette-Poiseuille.
- D36/R99: the Couette length and cap findings.

NOT CHECKED
- Novelty was not searched; C1 is probably a rotation form of the Mellor-Yamada stability function, and I claim nothing new.
- I did not run the repo's requirement checks or read novelty.md, prior_art.md in full, or lines.json beyond its start.
- D34-D37, D81, D88 and several result files were read only in part.
- The SSG solve uses constants and sign conventions written from memory. It is not verified against the paper or a second code. Its non-rotating s = 0.321 is plausible.
- C1's mapping from curvature to rotation is exact for the production terms only.
- No solver-level effect on any scored number was estimated.
- None of the papers below was fetched in this session.

Scripts and pre-written predictions are in /tmp/claude-0/s/755704392552/scratchpad/inventor_1d/: predictions.txt, screen.py, screen2.py, screen3.py, ssg.py. Run them with /home/user/transition-research/.venv/bin/python. Predictions for S1-S4 were written before running; the post-hoc screens are labelled. I changed no repository file.

PAPERS (cited from memory; links not verified)
- Launder, Reece & Rodi 1975, JFM 68, 537. doi:10.1017/S0022112075001814
- Speziale, Sarkar & Gatski 1991, JFM 227, 245. NASA ICASE report version on ntrs.nasa.gov. doi:10.1017/S0022112091000101
- Gatski & Speziale 1993, JFM 254, 59. doi:10.1017/S0022112093002034
- Manceau & Hanjalic 2002, Phys. Fluids 14, 744. doi:10.1063/1.1432693
- Spalart & Shur 1997, Aerosp. Sci. Technol. 1, 297. doi:10.1016/S1270-9638(97)90051-1
- Speziale, Younis & Berger 2000, JFM 407, 1 (rotating pipe closure). doi:10.1017/S002211209900751X
- Mellor & Yamada 1982, Rev. Geophys. 20, 851. doi:10.1029/RG020i004p00851
