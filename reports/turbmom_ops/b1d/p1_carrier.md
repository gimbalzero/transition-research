# P1, carrier: stress plus the direction of the eddies, in homogeneous turbulence

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** derivation and test lines, 2026-12-23, for the judge. **Lines written before any code of this model existed (1943ef6f) and before any comparison.** Sections 5 and 7 completed the same day, still before any run. Homogeneous turbulence only: no wall, no transport, no row.
Package P1 of [version2_direction.md](version2_direction.md); conditions from [what_a_rule_needs.md](what_a_rule_needs.md), section 2. R = 2 Omega/S; R = -1 is zero absolute vorticity.

## Answer
1. **The carrier is a published model:** the Interacting Particle Representation Model (IPRM) of Kassinos & Reynolds (1996, 1997). We call it that. It is stated completely in two free reports.
2. **What is ours:** one constant set, fitted on homogeneous shear without rotation only; and the lines below.
3. **Two constants are fitted to three numbers,** so plain shear is a real test here. In LRR or SSG it was not.
4. **Known against it before we start:** the authors report a *weak decay* at R = -1. Condition 2 asks for growth. **I expect the stop rule to fire: 70%.**

## 1. The state
At a point: for every direction n of an eddy's wave vector, the stress R|n of the eddies lying that way (three numbers, since R|n · n = 0). Plus the dissipation eps.

    R_ij = <R|n_ij>    D_ij = <tr(R|n) n_i n_j>    r = R/q^2,  d = D/q^2,  f = I - r - d,   q^2 = 2k

*Why not the smaller one-point form* (R, D and Q\* as tensors): its coefficients are "to be published separately" (1997, p. 186), and rotation needs a further model. It can't be stated from public text, so it is out.

## 2. The equations, by kind
G_ij = dU_i/dx_j of the mean flow relative to the frame, Omega the frame's rotation, W_ik = 2 e_ijk Omega_j (Coriolis).

    dn_i/dt    = -Gn_ki n_k + Gn_kr n_k n_r n_i
    dR|n_ij/dt = -(Gv + W)_ik R|n_kj - (Gv + W)_jk R|n_ki + [(Gn + Gv + W)_km (R|n_im n_k n_j + R|n_jm n_k n_i)]
                 - Cr [2 R|n_ij - tr(R|n) (I - n n)_ij]
    Gn = G + (rho/T) r d,    Gv = G + (1/T) r d

**Exact** (rapid limit, T to infinity)
| | Term | Check planned |
|---|---|---|
| X1 | production by G; Coriolis; turning of n by the *relative* gradient only | against our own linear solution of plain shear |
| X2 | rapid pressure: the bracket, for S, A and Omega alike. No M tensor to close | first response of isotropic turbulence: db/dt = -(4/15) S |
| X3 | rotation alone changes no eddy's energy and turns no n in the inertial frame | energy constant |
| X4 | R|n · n stays zero | to rounding |
| X5 | eddies with n at right angles to the rotation axis don't feel Omega; they do feel A | the pipe numbers of `../ideas/v2_rapid_pressure.md` |

**Closed** (each can be wrong)
| | Assumption | Source | What would break it |
|---|---|---|---|
| C1 | other eddies act on an eddy like an extra mean gradient, proportional to r d | 1996, eq. 32 | plain shear |
| C2 | the same tensor acts on n and on the velocity, in a fixed ratio rho | the same | plain shear |
| C3 | eddies' velocity is scrambled about n at a rate Cr = (kap/T) Omega\* (n·f·n), Omega\*_i = e_ipq (r d)_qp | 1996, eq. 37 | plain shear; HOM12 |
| C4 | T follows from the dissipation: 1/T = eps/(q^2 r_ik d_km r_mi) | 1996, eq. 41 | - |
| C5 | d eps/dt = -C0 eps^2/q^2 + (Cs/2) P eps/k: production and loss only | standard | rotating shear |
| C6 | rotation doesn't act on eps directly | **ours, by deletion:** the published term (constant 0.01) uses the mean vorticity. In shear without rotation it can't be told apart from Cs, so our list can't set it | rotating shear, HOM12 |

**No constant for rotation, swirl or curvature exists in the law.** (Cv of the paper drops out: only rho = Cn/Cv and kap = 8.5/Cv act.)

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
- **Objective:** sum over b_11, b_22, b_33, b_12 of ((model - mean)/standard deviation)^2. Started from rho, kap = (2.2, 8.5), (1, 2), (5, 20). If the starts end apart by more than 5% in the objective, the lowest is taken and the others are reported.
- The curvature of the objective at the best point is printed: it says whether both constants are determined.
- **Published set** (2.2, 8.5, C0 11/3, Cs 3.0, the vorticity term 0.01): run beside it on every line. **The verdict is on the fitted set only.** The published constants may have been tuned on rotating flow; I don't know.

## 4. The lines
*Seen* means: I had seen these numbers before writing the line. **All were seen, so the test is blind to the constants only.**

| Line (condition) | Computation | Passes if | Grade; seen |
|---|---|---|---|
| **L1** (1) plain shear | the fit's end state | all four b inside the range of the seven sources; steady: b over S t 15 to 20 and 20 to 25 differ by less than 0.01 | measured; seen, fitted |
| **L2** (2) R = -1 | isotropic start, S k/eps = 18, eps equation on | k(14)/k(0) between 2.2 and 8.8 (measured 4.40) **and** k still rising at S t 14 | measured to S t 14, one low-Reynolds paper; seen |
| **L3** (3) R = +1/2; and -3/2 | the same | k(8)/k(0) between 0.40 and 0.90 (measured 0.60), and between 0.24 and 0.55 (0.36) | the same |
| **L4** (4) pipe, N = 1 | local S, A, Omega from the simulation (medians over r/R 0.3 to 0.7, Re_tau 1140 and 2000), eps/k held at the simulated value, isotropic start, marched until steady | the **rapid** pressure cancels 0.80 to 1.20 of the source of u_theta u_z, at both Reynolds numbers | **our reading, transport left out;** seen |
| **L5** (5) pipe | the same, N = 0.25, 0.5, 1, 2 | size of u_theta u_z over u_r u_z at most 0.50 (measured 0.07 to 0.37) at all four and both Reynolds numbers | measured; seen |
| **L7** (7) HOM14 | b equation driven by measured strain, rotation and eps/k from the measured first station | rms error of the stresses over q^2 at most 0.0595: 10% below the published elliptic model's 0.0661 | measured, no uncertainty stated; seen |
| **L8** (8) HOM12 | the same, for ducts a to d | exit uu/q^2, rotating minus not: between half and twice the measured +0.037 (b - a) and +0.039 (d - c), both ducts | measured; seen |

**Reported, no verdict:** a lasting equilibrium at R = -1 (our inference, not measured): whether k still grows at S t 14 to 60. Condition 6: u_r u_theta over u_r u_z (exact value near zero; earlier screens used 0.15). N = 4. R = 0 and -1/2. Rms error of HOM12.

**Start of the ducts.** The measured stress does not fix the directions. Two starts are run: (i) isotropic turbulence strained rapidly without rotation until b matches; (ii) n evenly spread, R|n = P Q P with Q chosen so that b matches. **L7 and L8 pass only if both starts pass.**

**Fail:** a line outside its limits; no steady state where one is asked for; a stress that leaves the realisable range. **No verdict:** the numerics below not met.
**Numerics:** two direction sets, the finer with four times the points, and a halved time step: b within 0.003, k ratios and shares within 2%. If the direction set fails at long times because the points bunch up, a remeshed version is used and that is declared; no line changes. *Declared 2026-12-23, from tests with arbitrary constants that printed grid differences only:* one even set fails from S t of about 15 to 20 on. Sets placed by the flow's own maps are joined instead (`p1_iprm.py`, `adapted`): no interpolation, no change of the equations.

## 5. Stop rule
- **Decided (coordinator, 2026-12-23): P1 stops if L1 fails, or L2 fails, or L4 fails.**
- Then: name the assumption among C1 to C6 that broke, as far as the run can tell. No extra constant, no term for rotation.
- The run is made once and **all lines are reported**, whichever stops it.
- P1 passes only if every line passes.

**What each failing line would point to, written before the run** (no verdict hangs on this):

| Line fails | First suspect | Second | Can the run tell them apart? |
|---|---|---|---|
| L1, any component | C1, C2 (extra gradient, ratio rho) if a normal stress is off | C3 if b_12 alone is off | partly: rho and kap move different components; the printed curvature shows it |
| L1, no steady state | C1: the extra gradient turns directions without end | - | yes, seen in the directions |
| L2, too little growth | C1: the loss it takes from eddies long in the stream | C5, C6: eps grows too fast | yes: k with eps/k held at the measured value is printed beside |
| L3, k falls too fast or too slowly | C5, C6 | C3 | the same way |
| L4, share outside | C1, C2: they set how many eddies lie along the pipe. The rapid part itself is exact | C3 | partly: the share is printed with n_z^2 averages |
| L5 alone | C3: the scrambling feeds or drains u_theta u_z | C1 | yes: slow and rapid parts printed apart |
| L7 | C1, C3 | the unknown start of the directions | yes: two starts |
| L8, effect too large | C3 too weak: rotation's turning isn't scrambled away | the start | partly |
| L8, effect too small | C3 too strong | the start | partly |

C4 is a definition of T and can't fail alone.

## 6. My odds, before any run
| L1 | L2 | L3 | L4 | L5 | L7 | L8 | all |
|---|---|---|---|---|---|---|---|
| 80% | 30% | 50% | 50% | 40% | 50% | 25% | 2% |

**Why L2 is the weak point:** at R = -1 eddies uniform along the stream grow only algebraically in linear theory. The measured growth comes at S k/eps of 13 to 16, far from the model's own balance, and the authors report decay for a start at low S k/eps.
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

## 9. If it passes: what stays open
- **Cost.** The state is three numbers for each of some hundreds of directions at every height. That is allowed in 1-D and heavy in 3-D (R11).
- **Transport and walls** have no form in it. The published pipe computation used the one-point version with an elliptic wall treatment.
- Curvature of streamlines enters like the pipe: exact in the frame turning with the fluid.

**Count for the register if run:** two constant sets on four flows outside calibration (rotating shear, all R as one flow; rotating pipe; HOM14; HOM12): 8. Plain shear, a calibration flow: 2 more. Together 10.

## 10. Sources
Kassinos & Reynolds 1996, CTR Annual Research Briefs, 31-51 (pp. 33 to 43 read; equations from page images). Kassinos & Reynolds 1997, the same series, 179-193 (text; p. 183 from the page image). Data: as listed in `screen_route_a_plan.md`; Brethouwer 2005; `data/rotating_pipe_dns`.
