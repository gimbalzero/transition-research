GROWER REPORT  idea=lock_or_tumble  commit=15a518590d796946ab09d3e6505b43060c363906

All numbers are screen-grade. HEAD moved to 83b41b58 while I worked, and `grower_packet.md` and `log.md` of round 1 show uncommitted edits. None of that is mine: I wrote nothing in the repository.

# CARD

## Summary
- **What came out.** An eddy is an arrow (its push) on a plate (its wave plane). Shear and pressure turn both exactly, and neighbours give them small random turns. This is the equation of a tumbling rod in a stirred liquid.
- **What fits.** Two constants (c 0.19, c_n 0.50) reproduce the three measured anisotropies of plain shear. They then give the log-layer balance without further fitting: S k/eps 3.69 and -uv/k 0.27. The channel simulation at Re_tau 1000 has 3.7 to 3.9 and 0.25 to 0.27.
- **Wall.** With a wall that hides the arrow's wall-normal part, the local form solves the pipe. The velocity profile was fitted at R+ 3327. U_b+ is then within 0.4% at all three Reynolds numbers, two of which were not used for the wall constants.
- **What does not fit.**
  - Stress builds up too slowly in the first four shear times.
  - Low-Reynolds-number channels come out 15 to 30% low when the measured k is put in.
  - Near the wall the spanwise and streamwise energies are shared wrongly.

## Core
**In my words.** An eddy's push has a direction. The mean flow turns it, and pressure undoes part of that turning, depending on how the eddy's plate lies. Neighbours keep knocking arrow and plate a little off course. The stress is what is left of the tilt. If turning beats knocking, the push goes round and its contributions cancel (tumbling). If the flow holds the arrow at one angle, the eddies pull together (locking).

**Everyday picture.** Weathervanes on a windy, crowded square. The wind sets them and the crowd bumps them. Next to a wall you see only the part of each vane that points along the wall, which is the palm.

**Carried.** The distribution of plate directions, and of arrows on each plate.
**Given up.** That energy alone tells the stress.

**What must be true in nature**
1. Fast shear acts on eddies as linear theory says.
2. What eddies do to each other is a random turning at a rate proportional to eps/k, and it moves no energy.
3. A wall removes the wall-normal part of the push that shows. It does not destroy the load.

**An exact result found on the way** (script agrees to 5 digits). If plates lie at random around an arrow, pressure cancels all turning of the arrow by the mean flow. Seen from an inertial frame, the arrow stays put and only its strength changes. New stress then comes from selective growth at the known rate -(8/15) k S_ij, not from tilting. Tilting starts only once the plates have lined up. The concealed store of the palm is therefore the plate direction.

## Common equations (all kept forms)
**Notation**
- A_ij = dU_i/dx_j. W is the matrix of the frame's rotation, W w = Omega x w. n is the plate normal.
- C(n) is the arrow covariance on plates with normal n, with C n = 0. The free store is R~ = average of C over the sphere, and k~ = tr R~/2.
- omega = eps/k. N = grad(alpha)/|grad(alpha)|.
- Wall screen: B = I - (1 - alpha) N N.
- What shows: **R = B R~ B**, k = tr R/2.
- Gradients felt by the store: A' = B A B, W' = B W B. This makes the store's production equal to the visible production exactly.

**Store equation**

dC/dt = -div_n(n' C) + G C + C G^T - omega C - omega K C + transport

- n' = -A'^T n + n (n.A'n)
- G = -(A' + 2W') + n n^T (2A' + 2W')
- **K = c [l(l+1) - s^2] + c_n s^2**. Here l is the order of the spherical harmonic. s = 0 for the energy part e(n)(I - nn). s = ±2 for the trace-free in-plane part.
- c is the random turning of the plate, c_n that of the arrow about its plate normal.

**Coding it**
- Basis, orthonormalised within each l:
  - Y_lm (I - nn), l even.
  - Trace-free part of P (Hess Y_lm) P, l even and ≥ 2.
  - The same turned by 45° about n, l odd and ≥ 3.
- Use the weak form on a Gauss grid. The operator is linear in A' and W', so 12 constant matrices do for every flow.
- l ≤ 6 gives 73 numbers, 39 of them for a flow that is 1-D on average. l ≤ 8 gives 122.
- Moving l from 6 to 8 changes U_b+ by 0.1% (local form with F4b's smoothing) to 0.3% (F3).

**Scales**
- d(omega)/dt = omega[(C1 - 1) P/k - (C2 - 1) omega] + div((nu + c_w k/omega) grad omega), with P = -u_i u_j A_ij. At a wall omega -> 6 nu/((C2 - 1) y^2).
- L^2 lap(alpha) - alpha = -1, with alpha = 0 at walls and zero normal gradient at a centre.
- L = C_L max( sqrt(k)/omega, C_e (nu^3/(k omega))^(1/4) ).

**Constants**

| Constant | Value | Set by |
|---|---|---|
| c, c_n | 0.19, 0.50 | homogeneous shear: b11 +0.212, b22 -0.157, b12 -0.156 at S k/eps 5.9 (5.5 to 6.3 tried) |
| C2 | 1.8333 | decay, n = 1.2 |
| C1 | 1.4548 | computed: the model's own P/eps = 1.83 in steady plain shear |
| c_w | 0.0415 | computed from kappa = 0.42 |
| kappa | 0.42 | pipe profiles; 0.38, 0.40 and 0.42 were compared |
| c_s (diffusion of the store) | 0.09 | **chosen, not fitted.** 0.05 to 0.15 moves U_b+ by at most 0.3% |
| C_L, C_e | F1: 0.0543, 48.4. F3: 0.0758, 34.2. F4b: 0.060, 53 | pipe profile at R+ 3327.5 |
| C_f (F4, F4b only) | 0.2 | pipe profile and channel stress; steps of 0.1 tried |

That is seven fitted or chosen numbers for F1 and F3, and eight for F4b. Uniform shear is blind to diffusion, alpha and C_f.

## The kept forms

**F1. Local algebraic law.**
- C has its steady shape: the fastest-growing eigenvector of [A' and W' terms - omega K].
- Its size is k~, from: 0 = div((nu + c_s k/omega) grad k~) + P - omega k~.
- In 1-D the stress is a function of alpha S/omega and Omega/omega, tabulated once.
- The solve is fast: about 100 iterations.

**F2. The same with one constant**, c = c_n = 0.305.
- Homogeneous shear gives b = 0.190, -0.164, -0.026, b12 -0.160. All are within the spread.
- It gives C1 = 1.44, and at P = eps Cmu = 0.083 and -uv/k = 0.289.
- With F4b's smoothing the pipe profile is as good as with two constants (rms 0.31, 0.21, 0.22).
- It differs from F1 mainly in rotation, so it is the natural rival inside the family.

**F3. Carried quantity.**
- The whole store equation, with transport div((nu + c_s k/omega) grad C).
- In a pipe this adds (nu + c_s k/omega) Gx^2 C / r^2, where Gx turns the whole frame about the axis.

**F4 and F4b. Integral over a neighbourhood.** The eddy works over its own body, l = C_f sqrt(k)/omega.
- **F4** smooths the gradient: S_f - div(l^2 grad S_f) = S.
  - A 1/y gradient passes through *unchanged* for any C_f, so the log law needs no extra condition.
  - It fits the channel best a priori.
  - In a solve it means un-smoothing. The pipe centreline then grows a spike: the exchange coefficient -uv/S there fell from 0.0076 to 0.0024 on refinement. At C_f 0.3 it did not converge.
- **F4b** is the mend: smooth the stress instead of the gradient. Constant stress passes unchanged. The spike is gone and the pipe profile is the best of all.

## Results on calibration flows

**Homogeneous shear, steady state.** A separate particle simulation confirms the solver.

| | b11 | b22 | b33 | b12 | P/eps |
|---|---|---|---|---|---|
| data | +0.212 | -0.157 | -0.055 | -0.156 | 1.28 to 1.84 |
| model | 0.212 | -0.160 | -0.052 | -0.155 | 1.83 |
| particle code | 0.210 | -0.159 | -0.051 | -0.154 | 1.81 |

- Three numbers were fitted with two constants. P/eps is an outcome, and sits at the top of its band.
- **-uv/k hardly depends on the shear rate.** In the one-constant form it stays between 0.30 and 0.33 while the knocking rate changes fourfold. The constancy of -uv/k near 0.3 comes out and is not put in.

**Homogeneous shear in time.** Measured eps/k put in, isotropic start.
- Too slow at first. At St 2, b12 is -0.06 to -0.08 against a measured -0.14 to -0.18. Linear theory without knocks gives -0.165.
- Final energy is 0.44 to 0.70 of the measured value in four runs. In the high-shear run it is 2.3 times too large.
- rms error of b from St 4 on: 0.027 to 0.071.

**Pressure split.**

| | Rapid share of production, uv | Slow share |
|---|---|---|
| Channel Re_tau 179, y+ 64 to 104, data | 0.25 to 0.31 | falls from 0.51 to 0.27 |
| model | 0.37 | 0.51 |

- In the high-shear simulation the measured slow coefficients for 11 and 22 are 0.5 to 1.0. The model has about 2.
- For 12 the measured coefficient rises to 4.9. The model has 2.6.

**Pipe.** Profile rms in wall units. U_b+ is the coarser of two grids; the finer grid differs by at most 0.1%.

| R+ | U_b+ data | F1 | F3 | F4b | rms F1 / F3 / F4b |
|---|---|---|---|---|---|
| 3327 (fitted) | 21.73 | 21.65 | 21.68 | 21.90 | 0.43 / 0.41 / 0.35 |
| 19778 | 26.06 | 25.98 | 26.00 | 26.22 | 0.33 / 0.31 / 0.23 |
| 127920 | 30.51 | 30.45 | 30.48 | 30.70 | 0.38 / 0.36 / 0.23 |

- kappa was chosen on all three profiles. The two higher R+ are therefore a test of the wall constants, not of kappa.
- With kappa 0.39, U_b+ at the highest R+ is 31.6, which is 3.5% high.

**Channel and boundary layer, a priori.** Measured S, k and eps put in; C_L and C_e refitted on four channels together. These are different values from the pipe solves, because the measured omega differs from the modelled one near a wall.

| -uv, rms for y+ > 50 | ch 180 | ch 550 | ch 1000 | ch 2000 | BL 1000 | BL 2000 | BL 4060 |
|---|---|---|---|---|---|---|---|
| F1 | 0.139 | 0.095 | 0.040 | 0.042 | 0.145 | 0.109 | 0.049 |
| F4, C_f 0.2 | 0.084 | 0.057 | 0.013 | 0.048 | 0.102 | 0.068 | 0.018 |
| 0.074 k²/eps S | 0.135 | 0.069 | 0.090 | 0.244 | 0.124 | 0.068 | 0.097 |

- Boundary layers were not fitted.
- F1 beats the plain eddy viscosity only at the higher Reynolds numbers. Its stress rises with k as Re_tau rises, and the measured stress does not.
- Near the wall ww is far too large: 3.4 against 1.3 at y+ 10, with uu 5.4 against 7.5.
- In the log layer b11 is 0.15 against 0.23, and b33 -0.03 against -0.06.

## Exact limits (all kept forms)
- **Wall.** The screen gives -uv one power of y, and v² two, on top of the store, and uu grows as y^3.2 to 3.3.
  - F1: -uv as y^7.2, v² as y^5.2. This is faster than the required y³, but steeper than real flows.
  - F3: v² as y^5.2. Below y+ about 0.6, -uv has the wrong sign, with size 1e-7 or less. At y+ 0.94 and above it is right.
- **Zero stress.** -uv is zero where S is zero by symmetry, yet k, v² and the exchange coefficient stay finite. In F3 and F4b the point of zero stress can move off the point of zero slope when the two sides differ.
- **No shear.** b decays without oscillation. For eps t/k = 0.5, b12 falls to 0.24 of its value and b11 to 0.42. No measured return is on my list.
- **No viscosity.** nothing special: L goes to C_L sqrt(k)/omega.
- **Laminar.** C = 0 is a solution. The decay to it was not run.
- **Change of frame.** Only gradients enter, so it is Galilean invariant. Rotation enters as the exact Coriolis terms, with no constant. Solid rotation gives no production.
- **Realisability.** The full equation keeps C non-negative. A cut at finite l can break this. It did at S k/eps above about 20 and R ≥ 0.75 or ≤ -1.1, so numbers there are not used.

**Terms the calibration list can't set.** All Coriolis terms vanish in plain shear. They carry no constant, but how strongly they act depends on c and c_n, which are known only as well as b11, b22 and b12 are.

## The surprising prediction
**Uniform shear in a frame turning so that absolute vorticity is zero (R = -1).** The displaced-parcel argument calls this exactly as neutral as plain shear. The model says it is a different state. **v² becomes the largest component and u² the smallest.**

| steady state | b11 | b22 | -uv/k |
|---|---|---|---|
| R = 0 | +0.21 | -0.16 | 0.31 |
| **R = -1** | **-0.16** (16 to 84%: -0.22 to -0.06) | **+0.12 ± 0.02** | **0.21** (0.13 to 0.27) |

- The range comes from redrawing the plain-shear targets within their spread 60 times.
- In 12 of the 60 draws there was no steady state at R = -1 above eps/(S k) = 0.02.
- The one-constant form F2 gives b22 +0.12 and -uv/k 0.14. The sign and size of b22 are therefore the firm part, and the stress is the soft part.
- Particle code: b11 -0.161, b22 +0.125, -uv/k 0.206.

**Other predictions for rotating shear (F1)**
- At equal S k/eps of 3.7, a rotation of R = +0.1 lowers -uv/k by 16%, and R = -0.1 raises it by 15%.
- The strongest stress is at R = -0.5: -uv/k 0.42.
- Growth is lopsided. It ends abruptly just below R = -1 and fades slowly on the stabilised side.
- Energy over its start at R = +0.5, St 8: 0.30, 0.48 or 0.69 for a starting eps/(S k) of 0.50, 0.29 or 0.17. At R = -1, St 14: 0.69, 1.28, 2.29.

## Against the conditions page

| # | Status |
|---|---|
| 1 | Met; P/eps at the top edge |
| 2 | Survives at R = -1, but grows at most 2.3 times by St 14 against 4.4. The start of the measured runs isn't known to me |
| 3 | At R = +0.5 energy falls, and 0.60 lies inside the range above. But a very slow growth returns later (0.03 S), so there is no sharp upper end |
| 9 | F1 and F3 hold the linear stress exactly in the pipe |
| 10 | Log law kept; pressure shares are not -4/3, +2/3, +2/3, since dissipation here follows R, not isotropy |
| 11 | Not met by F1: a streamwise roll meets a mostly dissipative stress. F3 not checked |
| 13 | Avoided: there is no rebirth. Life is replaced by gradual turning |
| 4 to 8, 12, 14 to 16 | Not computed |

## Reach
- **By family.** Plain shear, pipe, channel and boundary layer at high Reynolds number are in hand. Spin and curvature follow without a new constant. Jets and wakes need F3, because the store is carried downstream; not tried. Compressible and rough flows have no new physics here.
- **2-D and 3-D.** The equations above are already in tensor form, with 12 fixed matrices for any gradient. F1 becomes an eigenvector or table lookup per cell. F3 carries 73 numbers per cell, which is costly. Where grad alpha is zero, alpha is close to 1 and the choice of N doesn't matter.

## What would kill what
- **F1:** a developed flow where stress clearly lags or leads local S and omega. The start-up runs already show this for the first four shear times.
- **F2 against F1:** b33 or -uv/k at R = -1 (0.14 or 0.21).
- **F3:** u² remaining larger than v² at R = -1.
- **F4b:** a finite jump in S where the stress is smooth.
- **The wall screen:** ww near the wall is the weak spot. It would fail if the store behind the wall proved not to exist, meaning v² does not recover quickly when a wall is removed.
- **The core:** steady shear at R = -1 with v² below u² *and* a stress that depends only on energy and shear rate. Or single-eddy tracking that shows no preferred arrow angle in plain shear.

## Every form tried: 12 in numbers, 2 on paper only

| # | Form | Outcome and the assumption that failed |
|---|---|---|
| 1 | F0. Arrow without pressure, random renewal: -uv/k = x/(1.5 + x²), times 1/(1 + 4R(1+R)x²), x = S T | Set aside. v² = w² always, and all growth ends at R = 0. Failed: no pressure |
| 2 | Exact rapid turning with pressure, equal lives, isotropic rebirth | b12 at most 0.11 to 0.12 at P/eps 1.6, against 0.156. Failed: the newborn has no direction |
| 3 | The same, thinned eddies die sooner (life ~ wavenumber to the power -2/3, -1, -2, -4) | b12 up to 0.126. Same cause |
| 4 | Children inherit the parent's push, with a fresh plate (share 0.96) | Plain shear good: b12 0.155, P/eps 1.73. Set aside: -uv changes sign at R = -1. Failed: forgetting the plate but not the arrow |
| 5 | The same with thinning | No better |
| 6 | Small random turns, one constant | **Kept: F2** |
| 7 | Small random turns, two constants, local | **Kept: F1** |
| 8 | Two moments only (cut at l = 2 or 3) | -uv/k 0.43 to 0.52 instead of 0.32. Failed: too few moments |
| 9 | Wall as a torque that turns v² into the plane, knocks switched off | Negative energies near the wall. Failed: turning in a truncated store |
| 10 | Wall as a screen on a free store, all carried | **Kept: F3** |
| 11 | Gradient smoothed over the eddy | **Kept a priori: F4.** Spike at the axis |
| 12 | Stress smoothed over the eddy | **Kept: F4b** |
| paper | Plate knocked about its normal only; plate spun about its arrow only | The first gives the wrong sign of stress. The second is symmetric in ±R |

## PARKED
- **The slow start.** Data show almost no knocking in the first three shear times. A knocking rate that builds up with the eddies' own history would do it, but I have no derivation. Missing: the slow pressure term over time in plain shear at higher Reynolds number.
- **k that carries no stress.** Large flat motions near walls raise k and not -uv. Missing: a derivation of how the screen acts on eddies taller than the distance to the wall. This is probably also the cause of the wrong ww.

# QUESTIONS FOR THE LIBRARIAN
1. Has a rotational-diffusion term on (plate, arrow) been tried here, or only jump-like renewal? Condition 13 reads like the second.
2. Was a wall screen of the form R = B R~ B with an elliptic alpha used before, and how did ww near the wall come out?
3. What starting S k/eps do the two rotating-shear runs behind conditions 2 and 3 have?
4. Is there an earlier finding on smoothing with l proportional to y leaving S ~ 1/y unchanged?
5. Has "inherit the push, forget the plate" been tried, and did it also fail at R = -1?
6. Published relatives that I know from memory and did not look up: linear theory at finite strain, and the structure-based particle models of Kassinos and Reynolds. How close are they to F1?

# FILES READ (29)
**Project pages (4):** `grower_packet.md`; `seeds/polymers_active.md`; `seeds/wild_stage_magic.md`; `datapack.txt`. The other seeds sit in those two seed files, so they were on screen; I used none of them.
**Tool (1):** `tools/b1d_row_guard.py`, first 40 lines.
**Data READMEs (6):** Rogers-Moin; Tavoularis-Corrsin; HOM21/22; decay review; round wake; Gerolymos.
**Data (18):**
- `HOM24/velocity.dat`; `HOM25/moonlee.dat`
- `LM_Channel_1000_mean_prof`, `_vel_fluc_prof`, `_RSTE_k_prof`
- `hoyas_jimenez_Re180`, `550`, `950`, `2000`: `.prof` and `.bal.kbal` (8 files; 950 only for a budget check)
- `pressure_strain.csv`
- `bl_dns/vel_1000`, `2000`, `4060`, with their `wall_budget_dns/zpg` budgets (counted as 3 pairs)
- `LM_Channel_0180_mean_prof` header only (1)

Headers of `zpg_sillero/Re_theta.6500.prof` and `.bal.uu` were also printed. No web page was opened and no closed flow was seen.

# COUNTS
- **Forms:** 12 computed, 2 on paper.
- **Wall-flow solves:** about 715, all smooth pipe at the three data-pack conditions, all through the row guard. It never stopped a run. Nearly all are repeats inside fits. About 35 belong to one fit that crashed, so the total is approximate.
- **Channel and boundary layer:** a priori only. No friction or bulk velocity was compared.
- **Checked by second code:** the homogeneous steady states at R = 0, -1 and +0.5 (Galerkin against particles). The pipe was solved by two solvers (F1, F3), which share the turning matrices, so that check is partial.
- **Not checked:** jets, wakes, laminar decay, conditions 4 to 8, 12 and 14 to 16.
- **Scratch:** my directory is removed. Nobody else's files or processes were touched.
