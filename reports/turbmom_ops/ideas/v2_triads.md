# The nonlinear term from the eddies' own state: the triad route

**Status: kept as a record. No test will be run** (coordinator, 2026-12-22). Derivation only; no closure evaluated, no solver run.
**Judge on ab39ab5:** exact part SOUND WITH LIMITS; the test NOT TESTABLE as written; not to be run now, because neither outcome changes what version 2 does for the wall flows. Corrections are in the text; section 7 lists them.
**Numbers:** `validation/turbmom_v2_triads_numbers.py` / `.log` (arithmetic on inputs, committed logs and data already read).
**R** = 2 Omega/S. **Slow term** = slow pressure-strain. Axes: 1 stream, 2 gradient, 3 span.

## Answer
1. **The route is not dead on paper for uniform shear.** It is the first one in this line whose slow term is not tied to the stress, needs no new constant and responds to rotation.
2. **It is not a version-2 rule for the 1-D flows.** With walls it becomes the benched LRA-T problem. A pass would give a tool for making slow-term data, not a rule.
3. **The pattern 1.7, 0.26, 0.35, 0.24 is a poor test.** Allowing for the energy of each run removes much of it. The test must use the components, above all their signs at R = -1.
4. **The published one-constant models, unchanged, are not a fair test:** they leave rotation out of the triad's memory. This repository already has a code that keeps all directions (`fp29`).
5. **The test proposed in section 4 is withdrawn.** Its deciding line can be met by a simple return term, and its gate has two faults (end of section 4).

## 1. What is exact

**Notation.** Q_ij(k): spectrum of the velocity pair. S_ijl(k,p,q): mean product of three velocity modes with k + p + q = 0. L(k): linear operator of one eddy (shear, rotation, rapid pressure), known exactly.

| | Statement | Consequence |
|---|---|---|
| X1 | dQ/dt = L Q + Q L^T - 2 nu k^2 Q + T + T^H, with T a sum over triads of S | everything unknown sits in S |
| X2 | The sum over k of T + T^H **is** the slow term. (The sum of the advection part is zero in homogeneous turbulence) | no separate model of the slow term is possible or needed |
| X3 | Each triad conserves energy; the slow term has no trace | no constant to set |
| X4 | dS/dt = [L(k) + L(p) + L(q) - nu(k^2 + p^2 + q^2)] S + (products Q Q) + K, with K the fourth cumulant | **shear and rotation act on all three legs of the triad by the same known operator.** Only K is unknown |
| X5 | S = 0 for a Gaussian field, whatever its stress | the slow term is **not** a function of the stress, nor of Q at one instant. That it is a functional of the **history of Q** holds only once T1 is assumed; exactly, the fourth cumulant is unknown too |
| X6 | Omega is in L only | given T1, rotation reaches the slow term in two ways: through Q, and through the memory of S. Exactly, also through K |
| X7 | For stream-invariant eddies the squared growth rate is -R(1 + R) S^2 (k_3/k)^2 | R = -1/2 grows at up to 0.50 S; R = -3/2 and 1/2 turn at 0.87 S; R = 0 and -1 do neither |

**With K dropped or replaced by damping, S follows without further choice:**

    S(t) = G_k G_p G_q (t,0) S(0)  +  integral over s from 0 to t of  G_k G_p G_q (t,s) (products Q Q)(s) ds

where G is the exact linear propagator of one leg, times its damping. **This answers what fixes rotation in the memory: X4 does, with no constant.**

**What is assumed**

| | Assumption | Where it could break |
|---|---|---|
| T1 | K is replaced by a damping, one rate per leg (quasi-normal with eddy damping) | strongly non-Gaussian streaks |
| T2 | the rate is nu k^2 + A (integral of p^2 E from 0 to k)^(1/2), blind to direction, shear and rotation | any strong anisotropy |
| T3 | the start field is Gaussian, or has the triple products of decaying isotropic turbulence | the first few shear times |
| T4 | correlation and response share one propagator (Q(t,s) = G(t,s) Q(s)) | the A2' failure of LRA-T |
| T5 | the damping is one number per leg, added over the three legs | anisotropic memory; about 30% in LRA-T |
| T6 | the constant, set at high Reynolds number, holds at Re_lambda 32 | the runs compared here |
| T7 | *stage A only:* the stresses follow linear theory | R = 0 |
| T8 | *stage A only:* the start spectrum is the paper's fitted form | the size of the slow term |

**Constant:** A alone, from the Kolmogorov constant of isotropic turbulence. Published choice 0.36; `fp28` gives 0.49 for the Lagrangian value.

**How much memory matters.** At the start of Brethouwer's runs a triad of energy-containing eddies remembers for **1.8 to 6.7 shear times.** The states compared are at 4 and 6. So the legs shear and turn a good deal while S still remembers, and S has not finished building up
(45 to 89% at St 4). Leaving L out of the memory is therefore not a small error here. The common steady form of the integral (memory taken as infinite) is not usable either: at R = -1/2 the three legs together can grow faster than the damping. Over a finite time the integral always exists.

## 2. What is published, and what we already tried

| Closure | Directions kept | L in the memory | Plain shear | Rotating shear |
|---|---|---|---|---|
| Mons, Cambon & Sagaut 2016; Briard et al. 2016 | second order only | no | growth 0.33, b12 -0.215 (data average 0.114 +- 0.037, -0.139 +- 0.027) | their own statement: not valid where the mean flow acts through triple products |
| Briard et al. 2018 | fourth order | no | 0.28, -0.18 | - |
| Zhu et al. 2019 | all in the linear part; second order in the triads | no | saturates; grows only with Weinstock's return term added | energy growth compared with simulation; no slow term found |
| Cambon & Jacquin 1989 (EDQNM2) | all | **rotation, yes; shear, no** | - | pure rotation only |
| Yoshida, Ishihara & Kaneda 2003 (LRA) | all | first order in S | inertial range only | - |
| **`fp29`, this repository** | **all** | no | **growth 0.11, b12 -0.158** (own target flow, larger box) | never run |

Page-level reading of the first five: `first_principles/lineD_theory/agent_report_prior_art_B_cambon_edqnm.md`. EDQNM2 is known only through later papers. HAL refused automated download today, so nothing was re-read. Novelty N0 for homogeneous flow (prior-art check).

**What the published growth miss says.** b12 and growth fall towards the data as more directions are kept: 0.215, 0.18, 0.158. **This does not show that the cut is at fault:** `fp29` also differs in shear number (near 5, not 10), constant (0.49), Reynolds number
and box, was scored FAIL as frozen, and its b33 is still 76% off.

**Is a published model, unchanged, a fair test at the five rotation rates? No.** If it failed, the missing memory could explain it, and nothing would be learned about triads.

### Our own closed attempts: what carries over

| Attempt | What broke | Wall-specific? |
|---|---|---|
| Channel closure (`DERIV_CHANNEL_CLOSURE.md`) | T2 has no derivation next to a wall; N_y^3 unknowns per triad | **yes** |
| LRA-T, scalar memory (section 9, A6) | one scalar per eddy was about 30% off the full operator memory; slope constant 1.43 to 1.93 | the slope number: yes. **The lesson carries over: keep the full operator.** Section 1 does |
| LRA-T, full operator (9.22 to 9.23) | the assumed link between correlation and response (Q = G R) gave negative two-time energy (A2'); not launched, then ruled unsound | **no: it carries over.** The integral in section 1 uses the same link, with a prescribed damping. Energy may go negative in a long run |
| `fp29` (uniform shear) | the box test blamed the box for most of the b11 and b33 errors; the b33 error that remains (+76%) is open: box, or shear left out of the memory (C2) | no. C2 is what section 1 removes |
| Births from triads (LOOPB5), triad hand-over (LOOPA2 to A4) | lumped forms with a fitted or maximised rate; shear stress far too low, or vv wrong | no. **They stay dead.** This is not one of them: no births, no free rate |
| Any slow term that is a function of b; equal, direction-only and age-only rates | R7; the judge's runs | no. They stay dead |

## 3. Much of the pattern is energy level, not rotation

Slow term in units of S k, over its value at R = 0, means of both runs, St 6:

| R | k/k0 | per unit b | also per k^(1/2) |
|---|---|---|---|
| -1/2 | 10.6 | 1.68 | **0.96** |
| -1 | 2.3 | 0.28 | **0.34** |
| -3/2 | 0.51 | 0.32 | **0.83** |
| 1/2 | 0.75 | 0.24 | **0.50** |

- **Why divide by k^(1/2):** the nonlinear rate goes as eddy speed over eddy size. The runs start alike, but their energies end up 20 times apart. At this Reynolds number eps/k does not measure that rate, because much of the dissipation is direct viscous loss. So equal S k/eps did not mean equal nonlinearity.
- **Then R = -1/2 and -3/2 look ordinary. R = -1 and, less so, 1/2 stay weak.**
- *Limits:* eddy size is taken as equal, which the paper does not let me check. At St 4 the same step overshoots at R = -3/2 (1.64). This was seen after the fact.

A model without rotation in its memory would thus give part of the pattern through Q alone. **The pattern cannot be the pass line.**

## 4. The test that was proposed (withdrawn; nothing run)

**Question:** does the triad sum, with a constant from isotropic turbulence only, give the slow term's **components** in rotating shear?

**Stage A: one integral per state.** S k/eps is 13 to 18, so the stresses follow linear theory closely in most runs (the paper says so, except R = 0 after St 6). Take Q(s) from viscous linear theory with the paper's own start spectrum. Then evaluate the integral of section 1 once, at St 4 and St 6. No closed loop, so energy cannot run negative.
- **V0:** L left out of the memory, build-up kept. The published choice, but with all directions.
- **V1:** L kept on all three legs. Nothing else differs.
- A = 0.36 for the verdict; 0.49 for sensitivity. If the verdict changes between them: undecided.
- Each leg depends on one wave vector only, so each history time costs about one step of `fp29`'s sum.

**Validity gate, before any slow term is looked at:** linear theory gives every measured b component within 0.05. A state that fails is dropped. I expect to lose R = 0 at St 6. At least four of the five rates must survive at St 4, R = 0 and -1 among them; if not, stage A is void.

**Code checks:** with L off and long times it reproduces `fp29`'s transfer; the trace is zero; X7 and zero absolute vorticity at R = -1 fix the sign of rotation; two lattices and two sets of history times agree within 5% of the slow term's size at R = 0.

**Target** (Brethouwer 2005, means of both runs, units of S k; reading error about 0.002; "half" is half the largest run difference):

| St 4 | 11 | 12 | 22 | 33 | half | | St 6 | 11 | 12 | 22 | 33 | half |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R = 0 | -0.051 | 0.049 | 0.057 | -0.005 | 0.003 | | | -0.060 | 0.073 | 0.062 | -0.002 | 0.005 |
| -1/2 | -0.034 | 0.071 | 0.039 | -0.005 | 0.003 | | | -0.062 | 0.144 | 0.032 | 0.030 | 0.009 |
| -1 | 0.020 | -0.006 | 0.010 | -0.031 | 0.002 | | | 0.022 | -0.006 | -0.001 | -0.020 | 0.002 |
| -3/2 | 0.010 | -0.026 | 0.001 | -0.011 | 0.002 | | | 0.005 | -0.013 | -0.003 | -0.002 | 0.002 |
| 1/2 | -0.019 | 0.005 | 0.013 | 0.006 | 0.002 | | | -0.014 | 0.009 | 0.011 | 0.003 | 0.001 |

**Pass lines** (St 4 decides; St 6 is reported for the states that pass the gate)
- **P1, size:** at R = 0 and -1/2 the error, as a tensor norm, is at most 35% of the measured slow term.
- **P2, weakness:** at R = -1, -3/2 and 1/2 the slow term's norm is at most 0.6 of the model's own value at R = 0.
- **P3, direction at R = -1:** the 11 part is positive, the 33 part negative, and the 12 part at most 0.02 in size. *(False, see below: first version said that no rescaling by a rate could produce this.)*

**What each outcome means**

| Outcome | Meaning |
|---|---|
| V1 fails P1 or P3 for both values of A | T1 with T2 cannot give the slow term even where nonlinearity is weak. The first version said "the triad route is closed". Too strong: any of T3 to T8 could be the cause |
| V1 passes, V0 fails | the memory must carry shear and rotation; every rule with a scalar memory lacks this |
| both pass | triads suffice; rotation in the memory is not shown to be needed |
| V1 fails P2 only | undecided: damping blind to rotation (T2) is the suspect |

**Predictions, before anything is run**

| At St 4 | V0 | V1 |
|---|---|---|
| size over R = 0, for R = -1/2 | 1.0 to 1.6 | 0.8 to 1.4 |
| R = -1 | 0.4 to 0.9 | 0.2 to 0.6 |
| R = -3/2 | 0.3 to 0.9 | 0.15 to 0.6 |
| R = 1/2 | 0.3 to 0.9 | 0.15 to 0.5 |
| P1 met | 45% | 60% |
| P3 met | 40% | 55% |
| **all three** | **12%** | **35%** |

These are judgement, not calculation. The lower V1 values at R = -3/2 and 1/2 come from legs that turn: for one eddy, turning alone cuts the integral to between 0.06 and 0.32 by St 6. **Seen beforehand:** all targets above, so the test is constant-free but not blind.

**Cost, 4 cores:** 40 integrals (5 rates, 2 times, 2 forms, 2 constants) of about 32 history times. From `fp29`'s own timing, 1.5 s per time on 48^3 points: about **30 minutes; 80 more on 64^3.** The code and its checks come on top.

**Stage B, only after a pass:** the closed run, stresses and slow term together, to St 6. About 2 to 3 hours per case on 48^3, so 10 cases on five machines take 4 to 7 hours. Gate there: energy never negative (the A2' failure).

**Why it could not decide (judge; the first point checked by hand):**
1. **P3 is not decisive.** A plain return term, -b at half the plain-shear rate, gives +0.03, +0.014, -0.02, -0.007 for 11, 12, 22, 33 at R = -1, St 4. That meets all of P3, and P2 there.
2. **The start spectrum sets the size of the slow term, and the gate can't see it.** The gate looks at b only.
3. **The gate itself is likely to fail at R = 0,** which it needs.

## 5. What a pass would and would not buy
- **Would:** slow term, dissipation tensor and their split by direction and size in uniform shear at S k/eps 3 to 6 without a wall. That is the missing evidence for R6 and R7 in our range, and today it hangs on a closed paper. It would be model output, so a guide for thought, not data.
- **Would not:** a rule for channels, pipes or curved walls. T2 has no form next to a wall, the cost there is that of LRA-T, and the A2' failure stays open.
- **Recommendation, changed the same day** (`v2_next.md`): do not run stage A now. Neither outcome would change what version 2 does at walls. It is worth its 2 hours only if the slow term in uniform shear becomes the question again. (First version: run it if the judge finds the lines fair.)

## 6. Not checked
- EDQNM2 (Cambon & Jacquin 1989), Weinstock 2013, Bertoglio & Jeandel 1987 and Parpais & Bertoglio 1996 have not been read.
- T3: Brethouwer's start field comes from decaying turbulence, so it has triple products. Stage A should be run with both start options. If P1 or P3 depends on that choice: undecided.
- How well linear theory gives the stresses is the paper's statement; the gate tests it.

## 7. Changes after the ruling
"Functional of the history of Q" and X6 made conditional on T1; T4 to T8 added; the reading of the published growth miss withdrawn; the fair-test conclusion rests on the memory alone; P3's claim corrected; "route closed" withdrawn; the three deciding faults recorded.
