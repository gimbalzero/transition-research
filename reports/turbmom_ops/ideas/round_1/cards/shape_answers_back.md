# THE CARD: the shape answers back

## Core, in my words
Turbulence at a point isn't described by how much of it there is, but by its shape: how the energy is shared between directions, and how strongly two directions move together. The mean flow works on that shape directly, by pulling fluid across its own gradient. The pressure answers by pushing the shape back towards round, and gives part of the mean flow's work to the directions that receive none. The momentum flux is one entry of the shape. It is never computed from the local shear alone.

What must be true in nature:
- The flux at an instant depends on what the shape was before, over a few turnover times.
- Two flows with the same shear rate but a different turning of the flow differ in flux, because the mean flow then feeds different directions.
- The answer of the pressure depends only on the present shape, the energy, its loss rate and the mean gradient.

**Everyday picture.** Dough on a table: rolling stretches it one way, springiness pulls it back. What you see is the balance, and turning the dough while rolling changes it.

**Carried or given up.** Carried: the six stresses R_ij = <u_i u_j> and the loss rate e. Given up: an eddy viscosity, and any mixing length.

## Common pieces
- k = R_ii/2. Shape: a_ij = R_ij/k - (2/3) d_ij, which is zero when round.
- S_ij and W_ij: symmetric and antisymmetric parts of G_ij = dU_i/dx_j. In a frame turning at rate O, W is the absolute one: W_ij - eps_ijm O_m.
- Work of the mean flow: P_ij = -(R_im G_jm + R_jm G_im), P = P_ii/2. In a turning frame the exact term C_ij = -2 O_m (eps_mpi R_pj + eps_mpj R_pi) is added; its trace is zero. C_ij needs no assumption and no constant.
- D R_ij/Dt = P_ij + C_ij + A_ij - (2/3) e d_ij + spreading.
- D e/Dt = (e/k)(c1 P - c2 e) + spreading.
- Spreading: d/dx_l [ c_s (k/e) R_lm dq/dx_m ], q = R_ij with c_s = 0.22, q = e with c_e.

## Forms

**F1, shape and shear together.**
A_ij = -(1.7 e + 0.9 P) a_ij + 1.05 e (a_im a_mj - a:a d_ij/3) + (0.8 - 0.65 sqrt(a:a)) k S_ij + 0.625 k (a_im S_jm + a_jm S_im - (2/3) a:S d_ij) + 0.2 k (a_im W_jm + a_jm W_im).
- c1 = 1.44, c2 = 1.83, c_e = 0.185.
- The bracket on S_ij: a round state under sudden shear must get exactly 0.8 k S_ij (exact result for round turbulence).
- c2 comes from decay: exponent 1/(c2 - 1) = 1.20.
- c_e is set by the log layer with kappa = 0.41 (below). The numbers 1.7, 0.9, 1.05, 0.65, 0.625 and 0.2 are chosen on plain shear and on the return to round; no other flow was used here.

**F2, a fixed share.**
A_ij = -1.8 e a_ij - 0.6 (P_ij + C_ij/2 - (2/3) P d_ij).
- The pressure returns 60% of whatever the mean flow puts in, in every direction. Round turbulence then gets 0.8 k S_ij exactly, so 0.6 is not free.
- c1 = 1.44, c2 = 1.90 (decay exponent 1.11), c_e = 0.206 from kappa = 0.41.
- One free number, 1.8, for the return to round.

**F3, no memory.**
As F1, but the shape is the one at which D a_ij/Dt = 0. Then a_ij solves an algebraic system for given k/e, S and W, and only k and e are carried.
- Same constants as F1. Same late state as F1 in steady shear. Several roots are possible; the one connected to the round state is taken.
- Not computed beyond that. It is wrong wherever the flow changes in less than a turnover time.

## Comparison with calibration data

**Uniform shear, no walls.** Late state, started from round turbulence:

| | b_11 | b_22 | b_33 | -b_12 | P/e | S k/e | growth rate of k per S t |
|---|---|---|---|---|---|---|---|
| F1 | 0.219 | -0.146 | -0.073 | 0.164 | 1.89 | 5.76 | 0.154 |
| F2 | 0.192 | -0.096 | -0.096 | 0.185 | 2.05 | 5.53 | 0.189 |
| data (mean of sources) | 0.212 | -0.157 | -0.055 | 0.156 | 1.3 to 1.8 | - | - |

(b = a/2.) F2 can't tell the two cross directions apart; the data can.

**The three simulations**, started from the measured state at S t = 4 and run to the last station. Energy gained:

| run | to S t | measured | F1 | F2 |
|---|---|---|---|---|
| S = 14.1 | 14 | 2.68 | 1.88 | 2.59 |
| S = 28.3 | 16 | 3.75 | 2.85 | 4.22 |
| S = 56.6 | 28 | 17.9 | 17.6 | 40.8 |

F1 is 25 to 30% low in the first two. F2 is more than twice too high in the third.

**Log layer** (spreading of R_ij left out, P = e):

| | b_11 | b_22 | b_33 | -b_12 | k/u_*^2 |
|---|---|---|---|---|---|
| F1 | 0.201 | -0.127 | -0.074 | 0.160 | 3.12 |
| F2 | 0.148 | -0.074 | -0.074 | 0.170 | 2.95 |
| boundary layer, Re_tau 1990, y+ 220 | 0.229 | -0.159 | -0.070 | 0.123 | 4.06 |
| the same, y+ 450 | 0.199 | -0.138 | -0.061 | 0.131 | 3.81 |

The measured layer carries about 25% more energy for the same flux. A flat wall also takes energy out of the wall-normal direction, and neither form knows the wall. The log-layer condition on the constants is kappa^2 = (c2 - c1) / [c_e (k/u_*^2)^2 (<vv>/u_*^2)].

**Channel and pipe:** not computed. Both forms hold only outside the viscous layer (y+ above about 50).

## Exact limits

| limit | F1 | F2 | F3 |
|---|---|---|---|
| wall | not met: no viscous or blocking part | same | same |
| zero stress | nothing special; flux set by the balance, so zero stress and zero gradient separate | same | they coincide in plane flow |
| no shear | return to round, decay as a power law | same | round at once |
| round state, sudden shear | 0.8 k S_ij, exact | exact | not met |
| no viscosity | all terms finite | same | same |
| shift of velocity | invariant | invariant | invariant |
| turning frame | exact term plus absolute W | same | same |
| two-component state | not guaranteed realisable | not guaranteed | not guaranteed |

## Predictions for flows off the list (no data compared)

**Uniform shear with rotation** (R = 2 Omega/S). Energy relative to the start, from round turbulence with S k/e = 3.4:

| R | -1.5 | -1.0 | -0.5 | 0 | +0.2 | +0.5 |
|---|---|---|---|---|---|---|
| F1, S t = 8 | 0.31 | 1.19 | 4.01 | 1.94 | 0.72 | 0.35 |
| F1, S t = 14 | 0.20 | 1.63 | 16.4 | 4.47 | 0.56 | 0.21 |
| F2, S t = 8 | 0.32 | 0.46 | 2.90 | 2.44 | 1.14 | 0.42 |
| F2, S t = 14 | 0.22 | 0.33 | 10.2 | 7.14 | 1.28 | 0.28 |

- F1: energy grows in the end for R from about -1.05 to +0.18, fastest near -0.5. F2: growth ends between -1 and -0.75 on one side and between +0.2 and +0.3 on the other.
- At R = -0.5 the shares along and across the flow are nearly equal in F1 (b_11 0.014, b_22 0.060).
- No constant was added for rotation.

**Two walls with unequal stress.** The flux at a point where the gradient is zero is not zero: the shape is carried there from both sides. The zero-stress plane lies off the velocity maximum, towards the side with less turbulence. No number: it needs a solve and a wall treatment.

**Thin cylinder in a wide pipe.** Nothing beyond the exact curvature terms of P_ij.

## The one surprising prediction
**Turning the frame against the shear at a quarter of the shear rate (R = -0.5) makes the energy grow about 3.7 times as much by S t = 14 as with no turning (F1: 16.4 against 4.5; F2: 10.2 against 7.1),** while the same turning the other way makes it die. The sign and the lack of symmetry about R = 0 come from the exact terms; the amount depends on the pressure's answer.

## Conditions from the packet, section 2
- 1: b_22 and P/e met by F1; b_12 met by F1, not by F2; F2 misses b_22.
- 2: F1 survives at R = -1, but with 1.6 times the start at S t 14, not 4.4. F2 does not survive.
- 3: met by both (upper end below +0.5).
- 8: zero, so failed: the only state is the stress, and no coefficient depends on rotation.
- 9: linear total stress by the momentum balance; level not computed.
- 10: met by construction of c_e.
- 4 to 7, 11, 12, 14 to 16: not computed. 14 to 16 need the missing viscous layer.
- 13: does not apply (the return is not a rebirth).

## Reach, and 2-D and 3-D
- Could reach flows where the mean flow turns: rotation, curved walls, swirl, unequal walls.
- Written in tensors, one code for all dimensions. Seven carried quantities.
- Out of reach until there is a wall treatment: everything that depends on the viscous layer, friction included.

## What would kill
- **F1:** energy that dies at R = -0.5, or grows at R = +0.5.
- **F2:** measured cross directions that stay different in plain shear (already seen), or survival at R = -1.
- **F3:** a flux that lags a sudden change of shear by a turnover time or more.
- **Core:** rotating shear whose growth is symmetric about R = 0, or doesn't depend on R; or a flux that follows the local shear at once after a sudden change.

**Open point.** The wall: what blocks the wall-normal motion and how the viscous layer enters.

## Forms tried: 3
| # | form | state |
|---|---|---|
| 1 | F1 shape and shear together | kept |
| 2 | F2 fixed share | kept, weaker on b_22 |
| 3 | F3 no memory | kept, hardly computed |
