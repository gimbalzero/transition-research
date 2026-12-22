# B1D further yardstick: the algebraic structure-based model (ASBM) of Langer & Reynolds (2003)

**Status, 2026-12-22: DROPPED. The model can't be stated from public text** ([the test](asbm_r4_test.md)): reading R4
below (form C) fails the report's fig. 5.1, and two other forms of F pass both fig. 5.1 and the channel figures. The rest
of this page is kept as written, as a record; no row of this column is to be solved.

*As first written:* **statement of the model, written before any solve.** A comparison column with the published constants and no
tuning. It is **not** one of SPEC section 7's three reference models, and no scored row has been solved or compared with
its target. It asks one question: does carrying the eddies' structure, not only the stress, help on rotation and moving
walls? [`SPEC.md`](SPEC.md) governs. Code (next step): `src/turbmom/b1d_asbm.py`.

**Rotating channels are not blind for this model.** Its constants `b0, b1, b2` were optimised for channel flow with
spanwise frame rotation (p. 28). Every table with these rows says so.

## 1. Source

C. A. Langer and W. C. Reynolds, *A new algebraic structure-based turbulence model for rotating wall-bounded flows*,
Stanford report TF-85, December 2003, https://web.stanford.edu/group/tfsa/TF_reports/TF-085_Langer.pdf. It is a scanned
report; its pages were read as images. Page numbers below are the printed ones. Equations: structure model section 3.11
(pp. 37-41, with the body of 3.5-3.10, pp. 15-36), scale equations section 4.9 (pp. 72-73), channel system section 5.2
(pp. 77-80), appendix B (pp. 109-110). The earlier papers it builds on (Reynolds et al. 2000; RLK02) were not read.

## 2. Equations

`G_ij = du_i/dx_j` of the velocity relative to the walls; `S_ij`, `W_ij` its symmetric and antisymmetric parts
(`S*` the traceless part); `W^f_ij = (1/2) e_zji Of_z`, where `Of` is the **frame vorticity**, twice the frame's angular
velocity (p. 22); `W^T = W + W^f`. Mean vorticity vector `O_i`, total `OT = O + Of`. `R_ij = 2 k r_ij`.

### 2.1 Eddy-axis tensor (pp. 17-18)
```
a^s = I/3 + tau (S* a^s + a^s S* - (2/3) tr(S* a^s) I) / (a0 + 2 sqrt(tau^2 tr(S* S* a^s)))     (3.15)
a^h = H a^s H^T,   H = I + h1 W/sqrt(W_pq W_pq) + h2 W W/(W_pq W_pq)                            (3.16-3.17)
h1 = sqrt(2 h2 - h2^2/2)                                                                        (3.19)
h2 = 2 - 2 sqrt((1 + sqrt(1 - r))/2)   (r <= 1);   2 - 2 sqrt((1 - sqrt(1 - 1/r))/2)  (r >= 1) (3.22)
r  = a_pq W_qr S*_rp / (S*_kn S*_nm a_mk)                                                       (3.23)
```
`H` uses the mean rotation only; the frame does not turn the eddies' axes (p. 17). **Which `a` stands in `r` is our
reading: the final `a^h`** (section 3, R1).

### 2.2 Structure scalars (pp. 20, 28-32)
```
Om^2 = -a_ij W_ik W_kj,  OT^2 = -a_ij W^T_ik W^T_kj,  Sh^2 = a_ij S_ik S_kj,  X = a_ij W^T_ik S_kj,  a2 = a_pq a_pq
eta_m = sqrt(Om^2/Sh^2),   eta_f = eta_m - sign(X) sqrt(OT^2/Sh^2)                              (3.27-3.30)
```
`a` in these is the homogeneous `a^h`. Along `eta_m = 1` (subscript 1), with `A = 1 - a2`, `Q = sqrt(a2 - 1/3)`:

| | `phi1` | `beta1` | `chi1` |
|---|---|---|---|
| `eta_f < 0` (3.46) | `(eta_f - 1)/(3 eta_f - 1)` | `1/(1 - b0 (eta_f/A)(1 + Q))` | `beta1/2` |
| `0 <= eta_f <= 1` (3.47) | `1 - eta_f` | `1` | `1/2 + (1/2)(1 - (1-eta_f)^2/(1 + b1 eta_f/A))` |
| `eta_f > 1` (3.48) | `(eta_f - 1)/(3 eta_f - 1)` | `1/(1 + b2 ((eta_f-1)/A) eta_f Q)` | `1 - (1-beta1)(eta_f-1)/(A + eta_f - 1)` |

Along `eta_m = 0` (subscript 0; 3.50-3.55), with `z = (2 eta_f)^2/(3/4)`:
```
eta_f <= sqrt(3)/4:  phi0 = 0.145 (z - z^9),  beta0 = 1,  chi0 = -(0.342 z + 0.658 z^6)
eta_f >  sqrt(3)/4:  beta0 = 1/(1 + b3 ((eta_f - sqrt(3)/4)/A) eta_f Q),  chi0 = -beta0,  phi0 = (1 - beta0)/3
```
Between, `eta_m <= 1` (3.58-3.61):
```
eta* = -eta_m + (4/sqrt(3) + (2 - 4/sqrt(3)) eta_m) eta_f
phi* = P0 + (P1 - P0) eta_m^2,  beta* = B0 + (B1 - B0) eta_m^2,  chi* = C0 + (C1 - C0) eta_m^4
```
`P1, B1, C1` are the `eta_m = 1` functions at `eta_f = (eta* + 1)/2`, and `P0, B0, C0` the `eta_m = 0` functions at
`eta_f = sqrt(3) eta*/4` (**our reading**, section 3, R2). Beyond, `eta_m > 1` (3.62-3.64), with
`g = 1 + (eta_m - 1)/A`: `phi* = 1/3 + (phi1(eta_f) - 1/3)/g`, `beta* = beta1(eta_f)/g`, `chi* = chi1(eta_f)/g`.

Homogeneous scalars (3.65-3.67, 3.26), with `D = |eta_m - eta_f|`, `q = sqrt((3/2)(a2 - 1/3))`:
```
phi_h = phi* (D^2/(D^2 + A^2)) (D q/(D q + p0 A)),   beta = beta*,   chi = chi* (q^2)^p1
gamma_h = beta sqrt(2 phi_h (1 - phi_h)/(1 + chi))
```

### 2.3 Wall blocking (pp. 35-37)
```
L^2 lap(Phi) = Phi,   Phi = 1 on walls,  dPhi/dn = 0 at open boundaries,   L u_tau/nu = 23        (3.74-3.76)
B_ij = Phi n_i n_j,  n = grad Phi/|grad Phi|                                                     (3.77)
a = H' a^h H'^T,  H' = (I - B)/Da,  Da^2 = 1 - (2 - B_kk) a^h_mn B_nm                             (3.72-3.73)
phi = 1 + (phi_h - 1)(1 - Phi)^2,    gamma = gamma_h (1 - Phi),    chi unchanged                  (3.80-3.81)
```

### 2.4 Flattening, helix, stresses and structure tensors (pp. 17-19)
```
b = v v^T/|v|^2,  v = O + Cb Of                                                                  (3.24)
gamma_k = gamma OT_k/|OT|                                                                        (3.25)
r_ij = (1-phi)(delta_ij - a_ij)/2 + phi a_ij
     + (1-phi) chi [ (1 - a:b) delta_ij/2 - (1 + a:b) a_ij/2 - b_ij + a_in b_nj + a_jn b_ni ]
     + (-gamma OT_k/|OT|)(e_ipr a_pj + e_jpr a_pi) M_kr                                          (3.13)
M_kr = [1 - chi(1 - a:b)] delta_kr/2 + chi b_kr - chi a_kn b_nr
d_ij = [1 - chi(1 - a:b)] delta_ij/2 - [1 - chi(1 + a:b)] a_ij/2 + chi b_ij - chi (a_in b_nj + a_jn b_ni)   (3.12)
f_ij = delta_ij - r_ij - d_ij                                                                    (3.14)
```
with `a:b = a_nm b_mn`, all with the blocked `a`, `phi`, `gamma`.

### 2.5 Scale equations (pp. 56, 72-73)
`w2` is the large-scale enstrophy, `fd = f_ij d_ji`, `rdf = r_ij d_jk f_ki`.
```
Dk/Dt     = -R_ij G_ij - eps + d_j[(nu delta_jk + 2 alpha_k/sigma_k  r_jk sqrt(k) l/F) d_k k]      (4.76)
eps       = F k^(3/2)/l + nu w2,     F = Ce (3 fd)^(1/6)                                         (4.20, 4.77)
D(w2/2)/Dt = w2 f_ij G_ij - (C_T - 9 rdf C_P) w2 sqrt(k)/l - C_nu nu w2/l^2
             + d_j[(nu delta_jk + 2 alpha_k/sigma_w r_jk sqrt(k) l/F) d_k (w2/2)]                 (4.78)
l^2 = lh^2/(1+Cl1) [1 + Cl1/(1 - B_kk)^2] [1 + Cl2 |grad lh|^2],     lh^2 = k/w2                  (4.10)
tau^2 = (k/eps)^2 + Ctau^2 nu/eps                                                                (4.8)
wall: k = 0 and dk/dn = 0; no condition on w2                                                    (4.80)
```
The factor 2 in the two diffusivities is **our reading** (section 3, R3). Momentum: `-d_j R_ij` in the mean equations.

### 2.6 Constants

| Constant | Value | Page | Constant | Value | Page |
|---|---|---|---|---|---|
| `a0` | 1.6 | 41 | `Ce` | 0.3 | 60, 73 |
| `Cb` | -1.0 | 41 | `C_T` | 2.56 `Ce` | 65, 73 |
| `b0, b1, b2, b3` | 1.0, 100, 0.8, 1.0 | 28, 29, 41 | `C_P` | 1.73 `Ce` | 65, 73 |
| `p0, p1` | 1.3, 1.0 | 32, 41 | `C_nu` | 5/6 | 66, 73 |
| `L u_tau/nu` | 23 | 35, 41 | `Cl1, Cl2` | 0.1, 20 | 73 |
| `alpha_k` | 0.25 | 73 | `sigma_k, sigma_w` | 1, 1.45 | 72-73 |
| `Ctau` | 2.0 | 55, 73 | | | |

## 3. Where the report cannot be taken literally: our readings

The checks use only the report's own numbers: `validation/turbmom_b1d_asbm_readings.py` and its log. No flow is solved.

| # | The text | The problem | Our reading, and the evidence |
|---|---|---|---|
| R1 | eq. 3.23 does not say which `a` enters `r`; section 3.6 and appendix B build `a` from `a^s` in two steps | With `a^s` the numerator is zero for every flow (`a^s` commutes with `S*`), so the rotation of 3.16 would never act | the **final** `a^h` (implicit). It gives the rotated state of eq. 3.21 in the rapid limit, and in the log layer `r12 = -0.147` at `P/eps = 0.98` (report: -0.15 at 1; `r11, r22, r33` = .51, .20, .29 against .53, .19, .28). With `a^s`: `r12 = +0.010` |
| R2 | eqs. 3.59-3.61 write `phi0(eta*)`, `phi1(eta*)`, with `eta* = 2 eta_f - 1` on `eta_m = 1` | Passing `eta*` as the functions' `eta_f` contradicts their definition as values along `eta_m = 0` and `1`, and jumps at `eta_m = 1`, where every parallel shear flow sits | map `eta*` back to the line's own `eta_f`. The literal reading gives `beta = 0.24` in the fixed channel where figure 5.4(d) shows `beta = 1`, and `r12 = -0.074`. A discontinuity at `eta_m = 1` is reported as a source of convergence trouble (Pecnik et al., CTR 2012; not read for this page) |
| R3 | `alpha_k = 0.25`, `sigma_k = 1` with `r_jk` of trace one (4.76, 4.79) | Half of the flux the report says it fits (p. 61: "`alpha_k/sigma_k` should be close to 2 x 0.25"); its `sigma_w = 1.45` at `kappa = 0.38` (4.74-4.75) then does not follow (`kappa` would be 0.55) | diffusivity `2 (alpha_k/sigma) r_jk sqrt(k) l/F`, the `nu_T = 2 Cnu r22 sqrt(k) l/F`, `Cnu = 0.25`, of eq. 4.47. It gives `sigma_w = 1.40` against 1.45 |
| R4 | eq. 4.77 and the summary give `F = Ce (3 fd)` | Sections 4.6.3 and 4.8.2 (pp. 65, 72) say it was changed to `(3 fd)^(1/6)`, and `C_T`, `C_P`, `sigma_w` were computed for that | **1/6** |
| R5 | p. 79 writes `C_T = 2.56`, `C_P = 1.73` | pp. 65, 73, 77 give `C_T/Ce`, `C_P/Ce` | the **ratios** |
| R6 | p. 57 calls `Of` the angular velocity in the momentum equation (4.12) | chapter 3 uses `Of` as frame vorticity (eq. 3.31, table 3.1) | each as written in its place: in 2.2-2.4 `Of` is twice the angular velocity |

| R7 | eqs. 3.50-3.55 split at `eta_f <= sqrt(3)/4`, with `phi0, chi0` polynomials in `eta_f^2` | read with the sign of `eta_f`, `phi0 = 0.145 (z - z^9)` runs to -1e12 for negative `eta_f` | `phi0, beta0, chi0` are **even in `eta_f`** (`\|eta_f\|`), as the plane-strain solution is tabulated (table 3.2, `2\|eta_f\|`). Acts only where `eta_m < 1` and `\|eta_f\| > sqrt(3)/4` |

Readings R1-R3 were chosen by the report's own calibration numbers; R7 was found while solving (code), by the
formula itself. None was chosen with a benchmark target. The solved channel and rotating channel reproduce the
report's figures (`validation/turbmom_b1d_asbm_published.log`), which tests R1-R4 together.

**A property of the model, not a choice.** Where wall blocking is non-zero, the blocked `a22` differs from `a11` at zero
shear, and `gamma ~ sqrt(|shear|)`. So `R_xy ~ sign(shear) sqrt(|shear|)` at a point where the mean shear changes sign:
the effective viscosity is unbounded there (Couette-Poiseuille, rotating, curved flows). The stress stays continuous.
A second such point is `r = 1` (eq. 3.22, `sqrt|1 - r|`): parallel flows have `r <= 1`, but in curved flow `r` can cross 1
inside the layer, and the solution has a kink there. A manufactured solution that crosses it converges at order below
one; those that don't converge at order 2.

### 3.1 Reduction to one strain plane (conventions for both codes)
Axes: `x1` along the flow (`x`, or `theta` in the curved channel), `x2` across the layer (`y` or `r`), `x3 = x1 x x2`.
Shear `s = 2 S12`, vorticity measure `o = du1/dx2 - du2/dx1` (`W12 = o/2`): `s = o = du/dy` in a parallel flow;
`s = w' - w/r`, `o = w' + w/r` in the curved channel (`w` azimuthal). Flows of `solver_equations.md` section 6 give the
domains, boundary velocities, driving terms and outputs. Frame vorticity `Of = (0, 0, F)`: in the rotating channel
`F = Ro u_b/h` (`Ro = 2 Om h/u_b`), with the unstable wall at `y = 0` (where `du/dy > 0`); zero in every other flow.
Then `eta_m = |o/s|` and `eta_f = sign(o) F/|s|`. No curvature term appears in the model; production is
`-R_12 s` in `k` and `w2 f12 s` in `w2/2`; diffusion across the layer uses `r22` and `(1/r^m) d/dr (r^m ...)`.

## 4. Choices the report does not make

| Choice | Ours | Reason |
|---|---|---|
| `u_tau` in `L` | one value for the flow, from the solution: `u_tau^2` = mean of `\|tau_w\|/rho` over the wall **area** | p. 78 defines `u_tau` of the rotating channel, whose walls differ, as `2 u_tau^2 = u_tau1^2 + u_tau2^2`, and p. 80 uses `L u_tau/nu = 23` with it. Planar, equal or pressure-driven walls: the report's own. Couette-Poiseuille (stresses of either sign, or zero) and annulus, curved channel (area weights): our extension. One wall's `u_tau` may vanish without `L` becoming infinite |
| `0/0` at zero strain | parallel shear has `eta_m = 1`, `eta_f = Of/Gamma` identically; at `Gamma = 0` take the limits (`a` isotropic, `beta, chi, gamma -> 0`) | p. 28, first note. In a fixed frame `r = I/3` there for any `phi` |
| `b` when `v = 0` | planar flows: `b = zz` (the value on both sides). If `O = Of = 0` elsewhere, `chi = 0` there and `b` does not enter | continuity |
| `B_ij` where `grad Phi = 0` | channel centre: `Phi n n` (3.78 gives the same). Pipe axis: the limit from `r > 0` | 3.78 at the axis would give `diag(1/2, 1/2) Phi` at one point; `Phi` there is below 1e-3 for `R+ > 190` |
| `r < 0`, or no root of the implicit `r` | the solve fails ("unconverged") | cannot happen for one strain plane (`r = (W d/(S m))^2 >= 0`); could in the rotating pipe |
| Which root of `r` | the non-zero one; `r = 0` also solves the implicit form | the trivial root gives no rotation, which is reading R1's failure |
| Open channel | the channel on its half domain, `dk/dy = 0`, `dPhi/dy = 0` at the surface | SPEC's treatment for every model; 3.76 covers "open boundaries" |
| Symmetry | zero normal gradient of `U`, `k`, `w2`, `Phi` | standard |
| Starts (SPEC section 4, step 4) | `nu_t` and `k` as SPEC states; `w2 = max(k/l^2, 2 k/d^2)`, `l = Ce k^(3/2)/eps`, `eps = 0.09 k^2/nu_t`; at the wall from `dk/dn = 0` | the model has no `nu_t` of its own; `k/l^2` alone falls to zero at the wall, where `w2 = k''(0)` |
| Laminar test | `nu_t = max(-R_xy/(dU/dy))` over the layer | as SPEC's "largest `nu_t/nu`" |

## 5. Which B1D rows it can run

"As published": the report states and computes the flow. "Extension": the equations of section 2 applied, unchanged,
to a flow the report does not compute, with the choices of section 4.

| Family (rows) | Status |
|---|---|
| F1 channel (5) | **as published** (p. 77-80) |
| F1 open channel (6) | **as published** equations; free surface by symmetry |
| F1 pipe (12), annulus (12) | **extension**: the tensor form in cylindrical coordinates |
| F2 Couette (6) | **extension**: boundary velocities only |
| F2 Couette-Poiseuille KKH, CPQS, Corenflos, Cheng (16) | **extension**: unequal walls, `u_tau` rule of section 4 |
| F3 spanwise-rotating channel (12) | **as published**; not blind (constants optimised for it) |
| F3 rotating pipe (5) | **extension, not built**: two strain planes, implicit `r` in full tensor form, frame turning with the wall (SPEC). Status "not run" until built |
| F3 curved channel (10) | **extension**: cylindrical; `eta_m != 1`, so it uses 3.58-3.64 |
| F4 injection/suction (2) | **extension**: convection `V d/dy` of `U`, `k`, `w2`; smooth-wall conditions |
| F5 roughness (13) | **cannot run**: no rough-wall condition; `k = dk/dn = 0` and blocking are for smooth walls |
| F6 supersonic (7) | **cannot run**: the report is incompressible; what is conserved in the `w2` equation and its dilatation terms are not determined by it |
| F7 free shear (5) | **cannot run**: p. 70 says the constants violate the report's own condition for a well-behaved turbulent edge (`2 a0 Cnu >= sigma_k`), leaves the repair open, and states no ambient rule |
| F8 sink flow (6) | **cannot run**: the outer edge is such an edge (same ground) |

So at most 86 of 117 rows run (35 + 22 + 27 + 2); 31 are "cannot run", which SPEC counts as fail. A family table of
this column is not a headline comparison with columns that run everything.

## 6. Checks planned (SPEC section 8) and off-row solves

Laminar exact solutions; a manufactured solution with observed order (planar and in `r`); two starts; grid pairs by
SPEC section 4; the report's own channel figures at `Re_tau` 395 and 590 (figs. 5.2-5.4; neither is a row) with the
reading error; a second code written from this page. Every solve is compared by inputs with `frozen_inputs.json` and
refused if it is a row.

Both codes use [`asbm_cases.json`](asbm_cases.json). Numerics of the first code, which move no converged value: a fine
grid is reached by doubling from 100 intervals (it does not converge from the start itself); the velocity update is
halved or quartered when the full step cycles; `w2` at a wall comes from extrapolating `ln(sqrt(k)/d)` to the wall.
On the stable side of a strongly rotating channel the values converge at about first order in the grid.

### 6.1 State of the checks (first code, `src/turbmom/b1d_asbm.py`)

| Check | Result | Log |
|---|---|---|
| Laminar exact solutions, 12 flow types | within 1e-4 at 200 intervals, all | `validation/turbmom_b1d_asbm_checks.log` |
| Manufactured solutions: planar (4 regimes of `eta_f`), annulus, curved (both sides of `eta_m = 1`), pipe | observed order 2.00 (pipe 2.1) | same |
| Report's figs. 5.3, 5.4(a) (channel 590, 385) | within 0.017 (intensities) and 0.009 (`r_ij`): the reading error | `validation/turbmom_b1d_asbm_published.log` |
| Report's figs. 5.11, 5.12 (spanwise rotation, five cases) | `u_tau` within 0.010, `Re_b` within 59: the reading error | same |
| Report's fig. 5.2 | `Re_tau` 590: agrees. **`Re_tau` 3000: not reproduced**, `U+` 0.5 low (two reading errors) at `y+` 1000 and at the centre; grid and stretching don't move it (22.765 bulk); cause not found | same |
| Two starts, 12 off-row cases at 200 intervals | all converge; largest difference 5e-14 | `validation/turbmom_b1d_asbm_cases.log` |
| Grids 200 to 1600, same cases | second order in 10. Curved channel: not monotone at 1600 (`Cf` moves 2e-4). Rotating channel: below | same |
| SPEC's n/2n limit on rows; second code | **not done yet** | |

The rotating channel's stable wall converges at about first order (off-row `Re_b` 20000, `Ro` 0.6: `Re_tau` 487.3,
484.8, 483.4, 482.5 on 200 to 1600 intervals), so SPEC's 0.1% pair test may need 6400 intervals or more on such rows.

## 7. Honesty

The rows and their targets are printed in this repository, and other models' scores exist; no target or score was
opened for this page. The readings of section 3 were fixed by the report's numbers before any flow was solved.
Not checked: the report's earlier papers; Pecnik et al. 2012; whether later ASBM publications changed any equation
(they are a different model version and are not used here).
