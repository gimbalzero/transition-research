# THE CARD: the lifetime of the stirring

## Core, in my words
Every patch of turbulence has two properties that matter for carrying momentum: how much energy it holds, k, and how long that energy would last if nothing fed it, T = k/e. A lump of fluid moves with speed sqrt(k) for a time that is a fixed fraction of T before it gives up its momentum. That fixes how far it gets and how much it carries. Energy and lifetime have their own histories: they are fed by the work of the mean flow, carried along, and spread. So the local carrying power isn't set by the distance to a wall or by the local shear, but by what the turbulence has lived through.

What must be true in nature:
- The flux divided by the shear equals a fixed number times k T, wherever the turbulence has settled.
- The energy lost per unit time is set by the big eddies and doesn't depend on viscosity.
- The lifetime shortens when the mean flow does work, and lengthens when it doesn't.

**Everyday picture.** A crowd passing buckets: what gets across depends on how many people there are and on how long each keeps hold of a bucket, not on how far the wall is.

**Carried or given up.** Carried: k and e (or k and w = 1/T up to a factor). Given up: wall distance, and any length put in by hand. The length sqrt(k) T comes out.

## Common pieces
- S_ij = (dU_i/dx_j + dU_j/dx_i)/2, |S| = sqrt(2 S_ij S_ij).
- Flux: -<u_i u_j> + (2/3) k d_ij = 2 n S_ij, with n the carrying power.
- Work of the mean flow: P = n |S|^2, never negative.
- D k/Dt = P - e + d/dx_j [ (nu + n/s_k) dk/dx_j ], s_k = 1.

## Forms

**F1, energy and loss rate.**
- n = 0.09 k^2/e.
- D e/Dt = (e/k)(1.44 P - 1.92 e) + d/dx_j [ (nu + n/s_e) de/dx_j ].
- 0.09 = (u_*^2/k)^2 where P = e, for u_*^2/k = 0.30.
- 1.92 from decay: exponent 1/(1.92 - 1) = 1.09.
- 1.44 from growth in plain shear; s_e = 1.3 from the log layer: kappa^2 = s_e sqrt(0.09) (1.92 - 1.44), which gives kappa = 0.433.

**F2, energy and rate.**
- n = k/w, e = 0.09 k w.
- D w/Dt = (5/9)|S|^2 - 0.075 w^2 + d/dx_j [ (nu + n/2) dw/dx_j ].
- 0.075 from decay: exponent 0.09/0.075 = 1.20. 5/9 and the spreading number 2 from the log layer: kappa^2 = 2 sqrt(0.09) (0.075/0.09 - 5/9), which gives kappa = 0.408.
- Near a wall w goes as 6 nu/(0.075 y^2). The equation keeps this solution without a damping function.

**F3, the carrying power lags.**
- As F1, but n has its own history: D n/Dt = 0.35 (e/k)(0.09 k^2/e - n).
- 0.35: chosen, the lag is about three lifetimes. Not fitted.
- Same settled state as F1 when k T is constant. In growing turbulence it stays behind.

## Comparison with calibration data

**Uniform shear, no walls.** Late state, started from round turbulence with S k/e = 3.4:

| | -b_12 | P/e | S k/e | growth rate of k per S t |
|---|---|---|---|---|
| F1 | 0.217 | 2.09 | 4.82 | 0.226 |
| F2 | 0.184 | 1.50 | 4.08 | 0.122 |
| F3 | 0.107 | 2.08 | 9.74 | 0.111 |
| data (mean of sources) | 0.156 | 1.3 to 1.8 | - | - |

b_11 = b_22 = b_33 = 0 in all forms, against 0.212, -0.157 and -0.055 measured. P/e in F1 is (1.92 - 1)/(1.44 - 1), whatever the 0.09.

**The three simulations**, started from the measured state at S t = 4 and run to the last station. Energy gained:

| run | to S t | measured | F1 | F2 | F3 |
|---|---|---|---|---|---|
| S = 14.1 | 14 | 2.68 | 3.13 | 1.52 | 1.67 |
| S = 28.3 | 16 | 3.75 | 6.01 | 2.36 | 2.23 |
| S = 56.6 | 28 | 17.9 | 101 | 11.4 | 7.8 |

F1 grows too fast at high shear, five to six times in the third run. F2 and F3 are 35 to 45% low in the first two and 36 to 56% low in the third.

**Log layer.** k/u_*^2 = 3.33 in all forms. Boundary layer at Re_tau 1990: 4.06 at y+ 220, 3.91 at y+ 320, 3.81 at y+ 450. The number (u_*^2/k)^2 there is 0.061 to 0.069 rather than 0.09.

**Decay.** Exponent 1.09 (F1, F3) and 1.20 (F2), against 1.18 to 1.36.

**Channel and pipe:** not computed. F1 and F3 hold only outside the viscous layer (y+ above about 50); F2 can be taken to the wall, and that was not solved here.

## Exact limits

| limit | F1 | F2 | F3 |
|---|---|---|---|
| wall | not met: no viscous part | k = 0, n = 0; flux falls faster than y^3 | not met |
| total stress at wall | wall stress | wall stress | wall stress |
| zero stress | n finite; zero stress is at zero gradient | same | same |
| no shear | decay as a power law | same | same |
| round state, sudden shear | flux jumps at once; exact answer grows from zero | same | grows from zero, but not at the exact rate |
| no viscosity | all terms finite | same | same |
| no boundary at all | no difficulty; length sqrt(k) T | same | same |
| shift of velocity, turned axes | invariant | invariant | invariant |
| turning frame | no response | no response | no response |
| energy and loss rate | stay positive | stay positive | stay positive |

## Predictions for flows off the list (no data compared)

**Uniform shear with rotation** (R = 2 Omega/S). Only S_ij enters, so the numbers are those of plain shear at every R. Energy relative to the start, from round turbulence with S k/e = 3.4:

| | S t = 8 | S t = 14 |
|---|---|---|
| F1 | 3.56 | 13.5 |
| F2 | 2.05 | 4.24 |
| F3 | 0.67 | 1.16 |

**Two walls with unequal stress.** Energy spreads from the strongly stressed side across the zero-stress plane. The carrying power there stays finite and is set by that supply, not by the local shear. Zero stress and zero gradient stay together. The profile on the weakly stressed side is flatter than local mixing gives. No number: it needs a solve.

**Thin cylinder in a wide pipe.** The length near the cylinder follows the energy supplied from the outer layer, not the distance to the cylinder. The log layer on the cylinder is shorter than on a flat plate at equal y+.

**Jets, wakes, mixing layers.** They need no new constant and no edge rule: the edge is where k has spread to.

## The one surprising prediction
**In long-lasting plain shear the ratio of work to loss settles at one number whatever the shear rate and the start: 2.09 (F1, F3) or 1.50 (F2), and S k/e settles with it at 4.8, 9.7 or 4.1.** At the very high shear rate of the data pack (S q^2/e about 34) the ratio must therefore fall towards that number if the run is long enough.

## Conditions from the packet, section 2
- 1: b_12 met by none within +-0.010; P/e met by F2, a little high in F1 and F3; b_11 and b_22 not met.
- 2: energy grows at R = -1 (S t 14: 13.5, 4.2 and 1.2 times the start).
- 3: not met: energy also grows at R = +0.5.
- 8: zero, so failed.
- 9: linear total stress by the momentum balance; level not computed.
- 10: met, with kappa 0.433 and 0.408.
- 11: negative work on rolls, as for every eddy viscosity.
- 13: does not apply.
- 4 to 7, 12, 14 to 16: not computed.

## Reach, and 2-D and 3-D
- Could reach flows where turbulence is supplied from elsewhere: unequal walls, free layers, flow behind a step.
- Written in tensors, one code for all dimensions. Two or three carried quantities.
- Out of reach: unequal normal stresses and what they drive, such as corner flows.

## What would kill
- **F1:** growth in strong plain shear that stays several times below its prediction (seen in the third run).
- **F2:** P/e well above 1.5 in long-lasting shear (the runs reach 1.8 to 2.2).
- **F3:** a flux that follows a sudden change of shear within half a lifetime.
- **Core:** two settled flows with the same k, T and shear but clearly different flux.

**Open point.** Why the fixed number is 0.09 in one place and 0.06 to 0.07 in the measured boundary layer.

## Forms tried: 3
| # | form | state |
|---|---|---|
| 1 | F1 energy and loss rate | kept |
| 2 | F2 energy and rate | kept |
| 3 | F3 lagging carrying power | kept, the lag is a chosen number |
