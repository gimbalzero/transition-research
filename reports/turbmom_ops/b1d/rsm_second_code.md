# EB-RSM: second code, the unconverged points, and a published case

Numerics only, asked after screen [S-RSM](screen_rsm.md). No constant changed; no benchmark row solved.

## 1. Second code

`validation/turbmom_b1d_rsm2.py` (log beside it) was written by a fresh agent from sections 1-3 of
[rsm_equations.md](rsm_equations.md) and the appendix of Manceau (2015), told not to open the first solver, its
scripts or logs, and reporting that it did not. It imports nothing from the project. Degree-4 finite elements on Lobatto
nodes (the first code is second-order cell-centred finite volumes), its own Newton iteration, its own derivation of the
cylindrical terms (no difference from section 3 found; the plane rotating forms were compared by hand).

| Point | Quantity | first code | second code | difference |
|---|---|---|---|---|
| plane channel Re_tau 392.2 | C_f | 6.3947e-3 | 6.3942e-3 | 0.01% |
| rotating Ro 0.15, unstable / stable | u_tau^2/U_b^2 | 2.8720e-3 / 1.1777e-3 | 2.8716e-3 / 1.1771e-3 | 0.01% / 0.05% |
| rotating Ro 0.45, unstable / stable | u_tau^2/U_b^2 | 2.4501e-3 / 5.1832e-4 | 2.4493e-3 / 5.1823e-4 | 0.03% / 0.02% |
| rotating pipe N 0.5 | lambda | 0.018114 | 0.018112 | 0.01% |
| rotating pipe N 1 | lambda | 0.0055721 | 0.0055708 | 0.02% |
| curved r_c/H 20, convex / concave | C_f | 4.1928e-3 / 5.6925e-3 | 4.1912e-3 / 5.6901e-3 | 0.04% / 0.04% |

**All agree within 0.05% (the line was 1%).** First-code values are from the screen and channel logs. The -31% on the
stable wall and the -59% in the pipe at N = 1 are the model's, not a solver's.

## 2. A published solution of the same model

Manceau (2015), figure 8: u_tau over the non-rotating u_tau on each wall, Re_b 2500 and 7000, Ro 1/6, 0.5, 1.5.
Expected values and pass line were committed first ([page](rsm_published_rotating.md)).
**12 of 12 reproduced within 0.001** (`turbmom_b1d_rsm_published.log`). The published curves already drop the stable
wall to 0.60 at Ro 1/6, Re_b 7000, where the paper's LES has 0.78 (read from the figure).

## 3. The unconverged points

`turbmom_b1d_rsm_branches_rotating.log`, `..._pipe.log`: continuation from a converged neighbour, and a time march where
no steady solution is reached.

**Rotating channel, Re_b 20000.**
- Ro 0.9 and 1.5: **one steady solution**, the same upward from Ro 0.12 and downward from 1.5, to round-off. The screen's
  "unconverged" there is its x10 start failing to converge, not a second answer.
- **Near Ro 0.15 there are two states.** The upper branch of the stable wall (1.16e-3 at Ro 0.151) is steady from below
  up to 0.151 and not at 0.153. The lower branch (7.50e-4 at 0.156) is steady from above down to 0.156. At 0.151 and
  0.153 the march from above (at 0.153 also from below) settles into a sustained oscillation of the stable wall between
  about 5e-4 and 1.5e-3 (middle and last thirds of 75 turnovers alike; periodic or irregular not told apart). So at
  Ro 0.151 the steady upper state and the oscillating state **both exist**. The second code reported a second branch in
  this range from unlogged runs of its own.
- The screen's mild point Ro 0.15 sits at the edge of this: its stable-wall error is -31% on the upper branch and would be
  about -56% on the lower one at Ro 0.156.

**Rotating pipe, Re_b 44001.** Continuation upward from N = 1: at N = 1.25, 1.5, 2 and 4 **the turbulence dies** and the
answer is the laminar one (lambda = 64/Re_b). No turbulent steady or oscillating state was found above N = 1. Zero
stresses solve the model at every N, so laminar also coexists with the turbulent solutions at N <= 1; its stability was
not tested. Ashton et al. (2019, AIAA 2019-2966) report the same kind of behaviour for an elliptic-blending model with
somewhat different constants.

**Not checked:** no eigenvalue analysis of stability; the time march is first order in time with a fixed step of 0.05
turnovers, which damps fast oscillations; the fold was not traced by arclength continuation.
