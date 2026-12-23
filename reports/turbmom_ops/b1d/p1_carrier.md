# P1, carrier: stress plus the direction of the eddies, in homogeneous turbulence

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

> **Outcome, 2026-12-23: P1 stops.** L1 and L3 pass; L2, L7 and L8 fail. See [p1_result.md](p1_result.md), corrected after the [audit](../judge/v2_p1_audit.md): the verdicts stand, the broken assumption is not identified. The text below is as it stood before the run.

**Screen-grade. Not evidence for a law.**
**Status:** derivation and test lines, 2026-12-23. **Judge on 1943ef6f: derivation SOUND WITH LIMITS, gate GO WITH CONDITIONS** (`../judge/v2_p1_carrier.md`); the required changes are in (section 11). **Lines written before any code of this model existed (1943ef6f) and before any comparison.** Sections 5 and 7 completed the same day, still before any run. Homogeneous turbulence only: no wall, no transport, no row.
Package P1 of [version2_direction.md](version2_direction.md); conditions from [what_a_rule_needs.md](what_a_rule_needs.md), section 2. R = 2 Omega/S; R = -1 is zero absolute vorticity.

## Answer
1. **The carrier is a published model:** the Interacting Particle Representation Model (IPRM) of Kassinos & Reynolds (1996, 1997). We call it that. It is stated completely in two free reports.
2. **What is ours:** one constant set, fitted on homogeneous shear without rotation only; and the lines below.
3. **Two constants are fitted to three independent numbers.** That is a weak test: one degree of freedom, and the published set is already known to lie inside the ranges.
4. **Known against it before we start:** the authors report a *weak decay* at R = -1 (1996, p. 42; I found no starting S k/eps stated for that figure). L2 asks for growth from a fast start.
5. **A pass says nothing about the pipe or friction.** The two pipe lines carry no verdict.

## 1. The state
At a point: for every direction n of an eddy's wave vector, the stress R|n of the eddies lying that way (three numbers, since R|n · n = 0). Plus the dissipation eps.

    R_ij = <R|n_ij>    D_ij = <tr(R|n) n_i n_j>    r = R/q^2,  d = D/q^2,  f = I - r - d,   q^2 = 2k

*Why not the smaller one-point form* (R, D and Q\* as tensors): its coefficients are "to be published separately" (1997, p. 186), and rotation needs a further model. It can't be stated from public text, so it is out.

## 2. The equations, by kind
G_ij = dU_i/dx_j of the mean flow relative to the frame, Omega the frame's rotation, W_ik = 2 e_ijk Omega_j (Coriolis). **W is our addition; the briefs do not print it.** It is exact.
**Axes for shear: G_12 = S, Omega_3 = -R S/2,** so that R = -1 is zero absolute vorticity. Pipe: r, theta, z; G_zr = S, G_theta r = A, Omega along z.

    dn_i/dt    = -Gn_ki n_k + Gn_kr n_k n_r n_i
    dR|n_ij/dt = -(Gv + W)_ik R|n_kj - (Gv + W)_jk R|n_ki + [(Gn + Gv + W)_km (R|n_im n_k n_j + R|n_jm n_k n_i)]
                 - Cr [2 R|n_ij - tr(R|n) (I - n n)_ij]
    Gn = G + (rho/T) r d,    Gv = G + (1/T) r d

**Exact** (rapid limit, T to infinity)
| | Term | Check planned |
|---|---|---|
| X1 | production by G; Coriolis; turning of n by the *relative* gradient only | plain shear against a closed form to S t 20; eddies with n along the span at four R by hand; k(14)/k(0) at R = -1, +1/2, -3/2 against the judge's 7.1, 0.82, 0.56 |
| X2 | rapid pressure: the bracket, for S, A and Omega alike. No M tensor to close | first response of isotropic turbulence: db/dt = -(4/15) S |
| X3 | rotation alone changes no eddy's energy; n stays fixed in the frame turning with the fluid | energy constant |
| X4 | R|n · n stays zero | to rounding |
| X5 | eddies with n at right angles to the rotation axis don't feel Omega; they do feel A | the pipe numbers of `../ideas/v2_rapid_pressure.md` |

**Closed** (each can be wrong)
| | Assumption | Physical reason given | Source | What would break it |
|---|---|---|---|---|
| C1 | other eddies act on an eddy like an extra mean gradient, proportional to r d | an eddy sits in the velocity gradients of the others; r says how strong they are, d along which directions they vary | 1996, eq. 32 | plain shear |
| C2 | the same tensor acts on n and on the velocity, in a fixed ratio rho | in simulations d stays nearer to isotropy than r under weak strain, so n is disturbed faster | 1996, p. 39 | plain shear |
| C3 | eddies' velocity is scrambled about n at a rate Cr = (kap/T) Omega\* (n·f·n), Omega\*_i = e_ipq (r d)_qp | mean rotation dephases velocities about n; the eddies' own rotation should do the same. No effect where the circulation lies in the plane normal to n | 1996, eq. 37 | plain shear; HOM12 |
| C4 | T follows from the dissipation: 1/T = eps/(q^2 r_ik d_km r_mi) | the energy the extra gradient takes must be the dissipation | 1996, eq. 41 | where eddies align, r d r changes much: relative to isotropy it runs from 0.21 (R = 0) to 2.2 (R = -1) in linear theory at S t 14 (judge). **The slow rate at given eps/q^2 then changes about tenfold between L1 and L2** |
| C5 | d eps/dt = -C0 eps^2/q^2 + (Cs/2) P eps/k: production and loss only | spectral transfer in balance with production | standard | rotating shear |
| C6 | rotation doesn't act on eps directly | none; a deletion | **ours:** the published term (constant 0.01) uses the mean vorticity. In shear without rotation it can't be told apart from Cs, so our list can't set it | rotating shear. The judge's estimate: at most 5% in k(14) |

**No constant for rotation, swirl or curvature exists in the law.** (Cv of the paper drops out: only rho = Cn/Cv and kap = 8.5/Cv act.) *Signs:* the 1996 brief prints C0 and Cs negative, the 1997 brief positive; the positive ones fit the equation as printed. *The vorticity in the published term* is taken as the absolute one.

**Calibrated**
| Constant | Published | Set here by | Label |
|---|---|---|---|
| C0 | 11/3 | decay k ~ t^-1.2, published exponent, no data held: C0 = 2 (1.2 + 1)/1.2 = **3.667** | elementary flow |
| Cs | 3.0 | P/eps in plain shear: P/eps = (C0 - 2)/(Cs - 2). With the mean 1.661: **3.003** | elementary flow, direct |
| rho | 2.2 | fitted, plain shear, between 0.5 and 10 | fitted |
| kap | 8.5 | fitted, plain shear, between 0 and 50 | fitted |

## 3. The fit
- **Data:** homogeneous shear without rotation, the seven sources and stations of [screen_route_a_plan.md](screen_route_a_plan.md), section 3. They come from four papers, and the mean is taken **over papers**, each with weight one:

| | b_11 | b_22 | b_33 | b_12 | P/eps |
|---|---|---|---|---|---|
| mean of four papers | 0.205 | -0.153 | -0.052 | -0.155 | 1.661 |
| standard deviation between papers | 0.026 | 0.025 | 0.010 | 0.010 | 0.23 |
| range of the seven sources | 0.167 to 0.319 | -0.225 to -0.118 | -0.094 to -0.039 | -0.165 to -0.141 | 1.28 to 1.84 |

- **Model state:** start isotropic, S k/eps = 2.36 (Rogers & Moin's start), marched with the eps equation; mean over S t 15 to 25.
- **Objective:** sum over b_11, b_22, b_33, b_12 of ((model - mean)/standard deviation)^2. *These are three independent numbers; b_33 is counted twice.*
- **Optimiser:** `scipy.optimize.least_squares`, method trf, in ln rho and ln kap; bounds rho 0.5 to 10, kap 0.01 to 50 (kap = 0 is tried apart); difference step 0.03, xtol 1e-3, ftol 1e-4. Starts (rho, kap) = (2.2, 8.5), (1, 2), (5, 20). The lowest is taken; all three are reported. Constants are rounded to four decimals.
- The curvature at the best point is printed: it says whether both constants are determined. So is the model's P/eps over S t 15 to 25.
- **Order:** script, objective and this page are committed before the fit. The constants (`../constants/drafts/iprm_p1.json`) are committed before the run.
- **Published set** (2.2, 8.5, C0 11/3, Cs 3.0, the vorticity term 0.01): run beside it on every line. **The verdict is on the fitted set only.** The published constants were probably tuned with rotation in view: the 1996 brief says that this version was found to give good results for homogeneous shear and for flows with elliptic streamlines, which rotate.

## 3a. Code check against the authors' own table (allowed by the judge; limits written before it was run)
- Published constants with the 0.01 term, isotropic start, S k/eps = 2.36; b over S t 15 to 25. Compared with the **model** column of Table 1 (1996, p. 45) only: r_11 0.59, r_22 0.16, r_33 0.25, r_12 -0.16.
- **Limit: 0.01 on each** (the table is rounded to 0.01).
- **P/eps** against its closed form, 1.667 + 0.02 (S k/eps) sqrt(d_33), within 1%. The table prints 1.86; the printed equations give at most 1.79 at the printed S k/eps (judge). So the table and the equations disagree there, and a right code misses 1.86 and probably 5.97 for S k/eps.
- A mismatch may change code only: no constant, no line, no objective.

**Result** (`screens/p1_check_table1.txt`, run once at 92cd8313): r_11 0.587, r_22 0.158, r_33 0.256, r_12 -0.158: **all four within 0.01.** The closures and their coefficients are coded as the authors ran them.
**P/eps missed its limit:** 1.704 against 1.738, 2% low where 1% was allowed. *Cause, checked afterwards:* the closed form holds once S k/eps has settled, and over S t 15 to 25 it is still rising slowly. The ratio is 0.968 at S t 15, 0.992 at 25 and within 0.5% of 1 from S t 40 on. No code was changed. S k/eps settles at 5.5; the table prints 5.97, which the printed equations don't give.

## 4. The lines
*Seen* means: I had seen these numbers before writing the line. **All were seen, so the test is blind to the constants only.**

| Line (condition) | Computation | Passes if | Grade; seen |
|---|---|---|---|
| **L1** (1) plain shear | the fit's end state | all four b inside the range of the seven sources; steady: b over S t 15 to 20 and 20 to 25 differ by less than 0.01 | measured; seen, fitted. **Weak** |
| **L2** (2) R = -1 | isotropic start, S k/eps = 18, eps equation on | k(14)/k(0) between 2.2 and 8.8 (measured 4.40) **and** k still rising at S t 14 | measured to S t 14, one low-Reynolds paper; seen. **A pass does not show survival; linear theory alone gives 7.1** |
| **L3** (3) R = +1/2; and -3/2 | the same | k(8)/k(0) between 0.40 and 0.90 (measured 0.60), and between 0.24 and 0.55 (0.36). The factor 1.5 is a choice | the same |
| **L7** (7) HOM14 | b equation driven by measured strain, rotation and eps/k from the measured first station | rms error of the stresses over q^2 at most 0.0595: 10% below the published elliptic model's 0.0661 | measured, no uncertainty stated; seen |
| **L8** (8) HOM12 | the same, for ducts a to d | exit uu/q^2, rotating minus not: between half and twice the measured +0.037 (b - a) and +0.039 (d - c), both ducts | measured; seen. Up to a third of it can come from different inputs: **ducts b and d are also printed with rotation switched off** |

**Printed beside every line:** linear theory (nonlinear part off) and the published elliptic stress model.

**Reported, no verdict: the pipe** (conditions 4 and 5; they were lines L4 and L5 until 2026-12-23).
- *Computation:* local S, A, Omega from the simulation (medians over r/R 0.3 to 0.7, Re_tau 1140 and 2000), eps/k held at the simulated value, isotropic start, marched to total shear 40.
- **Transport is left out and its size in the pipe is not known.** The rapid, slow and total shares are printed, with the source defined as (2 Omega + A) u_r u_z and, beside it, with S u_r u_theta added.
- u_theta u_z over u_r u_z, simulated: 0.07 to 0.35 at N = 0.5 and 1, 0.67 and 1.65 at N = 3, Re_b 5300 and 19000; none at N = 0.25 and 2.

**Also reported, no verdict:** a lasting equilibrium at R = -1: whether k still grows at S t 14 to 60. u_r u_theta over u_r u_z (exact value near zero). R = 0 and -1/2. k with eps/k held at the measured value. Rms error of HOM12.

**Start of the ducts.** The measured stress does not fix the directions. Two starts are run. (i) Isotropic turbulence under a rapid, steady strain without rotation, acting for unit time: diagonal in the axes of the measured b, no volume change, its two free rates set so that b matches. (ii) n evenly spread, R|n = P Q P, Q diagonal in the same axes with trace 3, its two free numbers set so that b matches. If Q is not positive, that start has no result and the line has no verdict. **L7 and L8 pass only if both starts pass.**

**Fail:** a line outside its limits; no steady state where one is asked for; a stress that leaves the realisable range. **No verdict:** the numerics below not met.
**Numerics:** two direction sets (26 x 52 and 38 x 76 on the half sphere for each placed set) and a halved time step: b within 0.003, k ratios within 2%.
- *Placing of directions,* declared 2026-12-23 from tests with arbitrary constants that printed grid differences only: one even set thins out from S t of about 15 on. Several sets are joined, each placed by the linear map that carries n in the flow itself, with balanced weights (`p1_iprm.py`, `adapted` and `solve`). No interpolation; the equations are unchanged. Checked against the closed form at S t 20.
- *Pipe,* changed during the run, before any value was looked at: its runs (no verdict) blocked the others for 20 minutes, so they come last and use sets of 14 x 28 and 20 x 40. Finished jobs of the verdict lines were kept.
- *Constraint,* repaired 2026-12-23: the first try of the fit (f7519bab) stopped with an overflow at (rho, kap) = (5, 20) and gave no constants. Cause: step errors in R|n · n = 0 grew. R|n is now put back into its plane after each step, as the equations demand. Settings that had blown up then agree to all printed digits, with steps of 0.1 and 0.02. Line, objective and constants untouched.
- *Time step:* at most 0.1 shear times, less where the fastest rate in the equations asks for it.

## 5. Stop rule
- **Stop if L1 fails or L2 fails.**
- L4 was a stop until 2026-12-23; removed before any comparison, because its target is the total pressure term and leaves transport out. **That loosens the stop,** and is recorded as such.
- If L3, L7 or L8 fails, P1 has not passed and is not joined. If L1 or L2 has no verdict, P1 has not passed.
- **P1 passes only if L1, L2, L3, L7 and L8 pass; this says nothing about the pipe.**
- After a stop: name the assumption among C1 to C6 that broke, as far as the run can tell. No extra constant, no term for rotation.
- The run is made once and **all lines are reported**, whichever stops it.

**What each failing line would point to, written before the run** (no verdict hangs on this):

| Line fails | First suspect | Second | Can the run tell them apart? |
|---|---|---|---|
| L1, any component | C1, C2 (extra gradient, ratio rho) if a normal stress is off | C3 if b_12 alone is off | partly: rho and kap move different components; the printed curvature shows it |
| L1, no steady state | C1: the extra gradient turns directions without end | - | yes, seen in the directions |
| L2, too little growth | C1: the loss it takes from eddies long in the stream | C5, C6: eps grows too fast | yes: k with eps/k held at the measured value is printed beside |
| L3, k falls too fast or too slowly | C5, C6 | C3 | the same way |
| (pipe, rapid share small) | C1, C2: they set how many eddies lie along the pipe. The rapid part itself is exact | C3 | partly: the share is printed with n_z^2 averages |
| (pipe, u_theta u_z large) | C3: the scrambling feeds or drains u_theta u_z | C1 | yes: slow and rapid parts printed apart |
| L7 | C1, C3 | the unknown start of the directions | yes: two starts |
| L8, effect too large | C3 too weak: rotation's turning isn't scrambled away | the start | partly |
| L8, effect too small | C3 too strong | the start | partly |

C4 can fail through its denominator: L1 good and L2 bad, with the held eps/k not helping, would point to it.

## 6. My odds, before any run
| L1 | L2 | L3 | L7 | L8 | all |
|---|---|---|---|---|---|
| 85% | 55% | 45% | 45% | 25% | 4% |

*Changed after the judge's report:* L2 was 30%. Linear theory and the published stress model both pass it, so it asks less than I thought.

**Why L8 is weak:** an earlier direction-based law of ours gave three times the measured effect.

## 7. What each claim rests on
| Claim | Rests on |
|---|---|
| the state must hold more than the stress | **the contraction with rotation** (condition 8): the measured effect is about 0.04, and exactly zero for a law with the stress alone and coefficients blind to rotation. Also algebra: the rapid pressure needs 27 numbers |
| the pressure must cancel most of the source of u_theta u_z | **the rotating pipe** only (conditions 4 and 5), condition 4 with our reading in it |
| turbulence lives at R = -1 and dies at +1/2 | **rotating homogeneous shear** only, one paper |
| the published elliptic model does better or worse in strain with rotation | **HOM14** only |
| the nonlinear part C1 to C3 is right | plain shear, and then all of the above |

**The scored rotating channel is not used as an argument for this model.** Why the published stress model misses there is open; the likelier cause is its blending of two constant sets (`../discriminator/v2_rotation_response_design.md`).

**The strongest argument against it,** from P3 (`ideas/v2_p3_integral.md`, branch `claude/v2-p3-rival`): S-V2-1 and S-RENEW carried *all* directions exactly and still failed, so direction alone isn't what was missing. I agree: **only C1 to C3 can win this.** One point there doesn't apply: the IPRM carries all 27 numbers, not 18.

## 8. Earlier work this must not repeat
- *Isotropic rebirth with equal lives* has a ceiling of 0.281 on -uv/k (condition 13). The IPRM has no rebirth, so the ceiling doesn't apply. The authors' own shear stress is 0.32.
- *S-V2-1 and S-RENEW* used the same exact part with other nonlinear parts. C1 to C3 are what is new to this repository; an older report here lists the model but never ran it.
- *The authors' numbers for plain shear* (1996, Table 1, through our earlier report): r_11 0.59, r_22 0.16, r_33 0.25, r_12 -0.16. In our notation b = 0.257, -0.173, -0.083, -0.160: inside the range of the seven sources.
- **The same table gives measured values with uncertainties** (Tavoularis & Karnik): r_11 0.51 ± 0.04, r_22 0.22 ± 0.02, r_33 0.27 ± 0.03, r_12 -0.16 ± 0.01, P/eps 1.47 ± 0.14. The published model misses r_11, r_22 and P/eps by two to three of these. I had missed the table: it is on p. 45.

## 9. If it passes: what stays open
- **Cost.** The state is three numbers for each of some hundreds of directions at every height. That is allowed in 1-D and heavy in 3-D (R11).
- **Transport and walls** have no form in it. The published pipe computation used the one-point version with an elliptic wall treatment.
- Curvature of streamlines enters like the pipe: exact in the frame turning with the fluid.

**Count for the register** (logged there before the run)**:** two constant sets on four flows outside calibration (rotating shear, all R as one flow; rotating pipe; HOM14; HOM12): 8. Plain shear, a calibration flow: 2 more. Together 10.

## 10. Sources
Kassinos & Reynolds 1996, CTR Annual Research Briefs, 31-51 (pp. 33 to 43 read; equations from page images; Table 1, p. 45, through the judge). Kassinos & Reynolds 1997, the same series, 179-193 (text; p. 183 from the page image). Data: as listed in `screen_route_a_plan.md`; Brethouwer 2005; `data/rotating_pipe_dns`.

## 11. Changes after the judge's report, all before any comparison
All fifteen are in; number 4 (map and direction page) is the coordinator's. Besides:
- **A wrong sign was caught by it.** My draft runner had Omega_3 = +R S/2, which would have put L2 at twice the vorticity instead of zero. None of my checks would have shown it. The sign is now fixed by hand solutions at four rotation rates.
- *May be claimed if L1, L2, L3, L7 and L8 pass:* one set fitted on plain shear meets these homogeneous lines, all data seen before. *Not:* blind, derived, new, survival at R = -1, anything about the pipe or friction. A stop refutes this constant set and these closures, not direction-carrying models as a class.
