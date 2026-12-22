# B1D further yardstick: k-epsilon, Launder-Sharma (1974) low-Reynolds-number form

**Status: statement of the model, committed before any solve.** It is a comparison model: published constants, no Yap or
other correction, no tuning, and no scored row has been solved or compared with its target. [`SPEC.md`](SPEC.md) governs;
this page adds what SPEC and [`solver_equations.md`](solver_equations.md) say for the other two-equation models. The
column is **not** one of SPEC section 7's three reference models. Code: `src/turbmom/b1d_ke.py`.

## 1. Sources

The primary paper (B. E. Launder and B. I. Sharma, "Application of the energy-dissipation model of turbulence to the
calculation of flow near a spinning disc", Letters in Heat and Mass Transfer 1 (1974) 131-137) was **not obtained and
not read**. The model is taken from three texts that quote it:

| Key | Source | Where |
|---|---|---|
| NASA | Bardina, Huang & Coakley, "Turbulence Modeling Validation, Testing, and Development", NASA TM-110446 (1997), section 3, eqs. 3.1-3.8 | pp. 9-10; https://ntrs.nasa.gov/citations/19970017828 |
| HPS | Hunsaker, Phillips & Spall, "Smooth-wall boundary conditions for energy-dissipation turbulence models", arXiv:1907.13045, eqs. 56, 59 | https://arxiv.org/abs/1907.13045 |
| OF | OpenFOAM `LaunderSharmaKE.C` (an implementation, not a publication) | https://github.com/OpenFOAM/OpenFOAM-dev, `src/MomentumTransportModels/.../RAS/LaunderSharmaKE` |

## 2. Equations

`eps` below is the source's "effective" (isotropic) dissipation, zero at a wall; the total dissipation is `eps + D`.
Incompressible: `rho = 1`, `mu = nu`.

```
mu_t = rho Cmu fmu k^2/eps,           Re_t = rho k^2/(mu eps)
fmu  = exp(-3.4/(1 + Re_t/50)^2),     f1 = 1,     f2 = 1 - 0.3 exp(-Re_t^2)
k:    div[(mu + mu_t/sk) grad k]   + P - rho eps - D = convection
eps:  div[(mu + mu_t/se) grad eps] + C1 f1 P eps/k - C2 f2 rho eps^2/k + E = convection
P    = mu_t S^2,    S^2 = 2 S_ij S_ij
D    = 2 mu (d sqrt(k)/dn)^2
E    = 2 (mu mu_t/rho) (d^2 u_s/dn^2)^2          u_s: velocity parallel to the wall, n: wall normal
Cmu = 0.09, C1 = 1.44, C2 = 1.92, sk = 1.0, se = 1.3
wall: k = 0, eps = 0.       symmetry: zero normal gradient of u, k, eps.
```
No limiter on `P`, no floor on `mu_t`, no realisability bound: none is part of the model.

## 3. Variants between sources, and the choice

| Item | Variants | Chosen, and why |
|---|---|---|
| `C1` | 1.44 (HPS, attributed to Launder & Sharma; OF; NASA's own table of free-shear constants, p. 84) · 1.45 (NASA eq. 3.5, p. 10) · 1.55 is Jones & Launder 1972, another model | **1.44**: every source but that one equation, and one of them quotes the paper itself |
| `E` | normal second derivative of the wall-parallel velocity (NASA eq. 3.7, HPS eq. 56) · all second derivatives, `|grad grad U|^2` (OF) | **normal derivative**: what both written sources give, fixed at commit 29ff402 before any solve. In planar flow the two are identical. In `r` they differ by terms like `(u'/r)^2`, and **the difference is not small on thin inner cylinders** (section 7). The judge ruled (2026-12-22, at 456ed33c) that the chosen form stays and that the tensor form's value is printed beside every row solved in `r`, never scored: `b1d_ke.py` `e_form="tensor"`, `tools/b1d_ke_rows.py` field `e_tensor` |
| `E` for swirl or curved flow | the sources say "velocity parallel to the wall" and no more | `(u'')^2 + (w'')^2`, `u` axial and `w` azimuthal, `w` relative to the walls. It vanishes for solid-body rotation |
| `D` | written as `2 nu (d sqrt(k)/dy)^2` or in expanded forms (HPS): equal | as above |
| wall condition | `k = eps = 0` (NASA, HPS eq. 59, the original) · `k = dk/dn = 0` with no condition on `eps` (HPS's proposal) | **`k = eps = 0`**: the model as published. HPS show the two have the same continuous solution |
| damping | `exp(-3.4/(1+Re_t/50)^2)` in all; `exp(-2.5/(1+Re_t/50))` is Jones & Launder 1972 | as above |
| corrections | Yap (1987) length-scale term; a swirl / Richardson-number factor on `C2` used with this model for rotating flows; Pope (1978) round-jet term | **none** (task: no correction). Whether the 1974 note itself prints a swirl factor was not checked |

## 4. Compressible flow (F6)

As `solver_equations.md` section 5 and SPEC section 4 for the two-equation reference models: conservative
variable-density `k` and `eps` equations as written above with `div(rho u phi)` form, `mu_t`, `Re_t`, `D`, `E` with local
`rho`, `mu`; `Pr_t = 0.9` (also NASA eq. 3.5); no compressibility correction; no `2/3 rho k` in the stress and no `k`
diffusion in the energy equation.

## 5. Reduction to each flow of SPEC section 3

Domains, driving terms and outputs are those of `solver_equations.md` section 6, unchanged. `m = 0` planar, `m = 1` in
`r`, operator `(1/r^m) d/dr (r^m ...)` for both turbulence equations; `'` is d/dy or d/dr.

| Flow (rows) | `S^2` | `E/(2 mu mu_t/rho)` | Turbulence boundary conditions | Note |
|---|---|---|---|---|
| channel, open channel (F1) | `u'^2` | `u''^2` | wall; symmetry at the centre or free surface | |
| pipe (F1) | `u'^2` | `u''^2` | symmetry at the axis; wall | |
| annulus (F1) | `u'^2` | `u''^2` | two walls | |
| Couette (F2) | `u'^2` | `u''^2` | wall; symmetry at the centre, where `u` is fixed and `u'' = 0` | |
| Couette-Poiseuille, KKH, CPQS, flow rate (F2) | `u'^2` | `u''^2` | two walls | |
| Couette-Poiseuille, Cheng (F2) | `u'^2` | `u''^2` | wall; `k = eps = 0` at the zero-shear wall too | |
| rotating channel (F3) | `u'^2` | `u''^2` | as channel | **The model has no rotation term.** In the wall frame the two walls are equal: `Re_tau` unstable = stable |
| rotating pipe (F3) | `u'^2 + (r (w/r)')^2` | `u''^2 + w''^2` | axis; wall | momentum: `solver_equations.md` section 1 |
| curved channel (F3) | `(r (w/r)')^2` | `w''^2` | two walls | no curvature term |
| injection/suction (F4) | `u'^2` | `u''^2` | two walls, smooth-wall values | convection `V k'`, `V eps'`; no transpiration correction |
| rough pipe and channel, transitional (F5) | - | - | - | **cannot run**, section 6 |
| supersonic channel, pipe (F6) | `u'^2` | `u''^2` | as incompressible | section 4 |
| sink flow (F8) | `f'^2` | `f''^2` | wall; outer edge Dirichlet | below |
| free shear (F7) | - | - | - | below |

**Sink flow.** `eta = y/L`, `u = U_e f`, `K = nu/(U_e L)`, `k = U_e^2 kap`, `eps = U_e^3 e/L`, `nu_t = U_e L Cmu fmu
kap^2/e`, `Re_t = kap^2/(K e)`. As `solver_equations.md` section 7, the only convective terms left are the decay of the
turbulence quantities: `k` equation `- 2 f kap`, `eps` equation `- 4 f e` (`k ~ 1/L^2`, `eps ~ 1/L^4`).
`D = 2 K (d sqrt(kap)/deta)^2`, `E = 2 K n_t (f'')^2`. Outer edge `eta_e = 3 eta99`: `f = 1`, `kap = kap_inf`,
`e = Cmu kap_inf w_inf` with `w_inf = 10` (the translation of SPEC's "omega outside held at 10 U_e/L" through
`nu_t = k/omega`), `kap_inf` from 2.25e-7 reduced tenfold as SPEC section 4.

**Free shear.** No walls: `fmu = f2 = 1`, `D = E = 0`, `mu = 0`, so the model is the standard high-Reynolds-number
k-epsilon with `C1 = 1.44, C2 = 1.92, sk = 1, se = 1.3`. Similarity forms as `rows_f7_f5t.md` section 2 with
`eps = U_s^3 e/x` (jets), `u_s^3 e/delta` (wakes), `dU^3 e/x` (mixing). Convection terms, in the place where that page
gives them for `k`:

| | `k` | `eps` |
|---|---|---|
| jets | `-2p f kap - p F kap'/eta^m` | `-(3p+1) f e - p F e'/eta^m` |
| wakes | `-S (2(m+1) kap + eta kap')` | `-S ((3m+4) e + eta e')` |
| mixing | `-F kap'` | `-f e - F e'` |

with `D_k = g/sk`, `D_e = g/se`, `g = Cmu kap^2/e`, sources `g f'^2 - e` and `C1 g f'^2 e/kap - C2 e^2/kap`.
**Own statement for ambient, starts and laminar test** (SPEC section 4 "Free shear" gives it for `k` and `omega`): the
same levels `j`, with `nu_t,e` and `omega_e` as there, `k_e = nu_t,e omega_e` and `eps_e = Cmu k_e omega_e`
(that is, `Cmu k_e^2/nu_t,e`). Starts: the same `nu_t` and `k`, `eps = Cmu k^2/nu_t`. Laminar test unchanged.

## 6. Rough walls: cannot run

Neither NASA, HPS nor OF gives a rough-wall condition, and a web search (2026-12-22, not exhaustive) found none that is
part of this model. Rough-wall low-Reynolds-number k-epsilon models that exist (for example Zhang, Faghri & White,
J. Fluids Eng. 118 (1996) 66) change the damping functions and are other models; they were not read. So all F5 rows (7 fully
rough, 6 transitional) are **"cannot run"**, which SPEC section 5 counts as a fail.

## 7. Wall-bounded solves: starts, size of the `E` choice

Starts as SPEC section 4 step 4 (`nu_t = min(0.41 u_tau d, 0.09 u_tau L)` and ten times that; `k = u_tau^2/0.3` where
that `nu_t` exceeds `nu`, falling as `d^2` to the wall), with `eps = Cmu k^2/nu_t` in place of `omega = k/nu_t`.
**Size of the choice of `E` in `r`** (off-row, `validation/turbmom_b1d_ke_published.log`, tensor against normal-derivative
form): inner-wall C_f of an annulus -5.5 % at radius ratio 0.05 (R_b 5000) and -0.92 % at 0.12 (R_b 8000), outer wall
-0.1 % and -0.06 %; at ratio 0.3 -0.15 %; supersonic pipe C_f -0.30 %; pipe, rotating pipe and curved channel 0.03 % or
less. These exceed some row bands, so a row near its limit can depend on it.

## 8. Known failures reported in the literature

Recorded from general knowledge of the literature; **none of these papers was read for this page** except NASA TM-110446,
so they are pointers, not findings.
- Round jet: the standard k-epsilon constants overpredict the spreading rate by roughly a third to a half while the
  plane jet is close (the "round-jet / plane-jet anomaly"; Pope, AIAA J. 16 (1978) 279).
- Plane wake: spreading underpredicted.
- Adverse pressure gradient and separated flow: near-wall length scale too large, wall shear too high, separation late
  (Rodi & Scheuerer 1986; Yap 1987; NASA TM-110446 ranks this model worst of its four on separation).
- Rotation and curvature: no sensitivity (rotating channel symmetric, curved walls nearly equal), a property of the
  equations in section 5.
- Low Reynolds number and near the wall: peak `k` underpredicted (Patel, Rodi & Scheuerer, AIAA J. 23 (1985) 1308).
- Supersonic cold walls: epsilon-based models do not reproduce the compressible log law (Huang, Bradshaw & Coakley,
  AIAA J. 32 (1994) 735).
- Numerics: stiff near the wall through `D` and `E`; solutions can depend on the start, including a laminar one (HPS).

## 9. Honesty

The wall-bounded and free-shear rows and their targets are printed in this repository, and this page was written with
access to them. Nothing above was chosen by a result: no solve of this model had been made when it was committed.

## 10. Numerical choices made while solving (added after sections 1-9 were committed)

None was chosen by distance from a target; no scored row has been solved. Code: `src/turbmom/b1d_ke.py`,
`b1d_ke_free.py`. The frozen solver files are not edited.

| Choice | Why | Effect |
|---|---|---|
| `mu_t = 0` imposed at wall nodes | it is exactly zero there; without it a difference quotient in the wall's `k` (at `eps = 0`) enters the Jacobian as an enormous `mu_t` | none on a solution |
| Jacobian by central differences (frozen iteration: one-sided) | `E` goes as `u''^2` and the system is ill-conditioned: with one-sided quotients Newton left a good state and diverged on 400 intervals | path only |
| sink flow: steps of `k`, `eps` in that Jacobian relative to each node's value | both fall by many decades in the free stream | path only |
| sink flow: own time march (all unknowns together, real time derivative) | the frozen march, which splits momentum from turbulence and leaves positive sources explicit, did not reach a solution | path only |
| sink flow: `omega = eps/(Cmu k)` decays to `b1d.SINK_OMEGA_FLOOR` (1e-7 U_e/L), not to zero: `eps` equation `- 4 f eps + 2 f Cmu k floor` | SPEC section 4's floor, written for `eps` | changes the equations; size in `validation/turbmom_b1d_ke_sinkfloor.log` |
| sink flow: `k` decays to 1e-12 U_e^2: `k` equation `- 2 f (k - 1e-12)` | without it `k` and `eps` run to zero together and no relative change settles. **New for this model** | changes the equations; size in the same log |

Free shear: no change of equations. `eps` is held in the slot the frozen code uses for `omega`.

## 11. Laminar check, calibration labels, the runner

**Laminar exact solutions (SPEC section 8 check 1) are inherited.** The subclass adds no term to momentum or energy:
their residual, wall stresses, constraints and outputs are the frozen methods, and the model enters only through `mu_t`.
With `mu_t = 0` the discrete momentum equations are those of the frozen laminar solve, node for node
(`tests/test_b1d_ke.py`), so `validation/turbmom_b1d_solver_laminar.log` applies. The free-shear extension likewise keeps
the frozen momentum and continuity.

**Calibration labels.** No constant or function of this model was fitted here. What its authors fitted it on was **not
read** (the primary paper was not obtained), so every label is *unverified*. From general knowledge of the family: `C2`
from decaying grid turbulence; `Cmu`, `C1`, `se` from the log layer and free shear flows; `fmu`, `f2` and `E` from
low-Reynolds-number pipe and boundary-layer data, with relaminarising accelerated layers (sink flow among them) as the
application the family was built for (Jones & Launder 1972, 1973). So F7, F8 and the low-Reynolds-number rows of F1 may
not be unseen tests of this column, and it says so wherever it is printed.

**Runner.** `tools/b1d_ke_rows.py`, with its own record folder (`ke_records/`) and run list (`ke_runs.jsonl`). A scored
row is solved only with the launch permission of the reference runner naming the model `ke`. It stores, beside each value:
the tensor-`E` value for rows in `r`; for sink rows the accepted ambient level and, from six tenfold reductions on (where
`k` outside is below the k floor of section 10), the floor test there. The frozen adapter and publisher know the three
reference models only; `tools/b1d_ke_answers.py` reads these records (section 14).

## 12. Verification results (no row is in them)

| Check | Result | Log |
|---|---|---|
| manufactured solutions, wall equations | 49 entries at order 2.00 | `turbmom_b1d_ke_mms.log` |
| manufactured solutions, free shear (jets, wakes, mixing) | 20 entries at order 2.0 | `turbmom_b1d_ke_free_mms.log` |
| published channel, Re_tau 300 | +0.04 % | `turbmom_b1d_ke_published.log` |
| SPEC section 4 on 36 off-row wall cases | 35 turbulent from both starts; `injection_x` (V/U_m 0.008) not finished in 1200 s | `turbmom_b1d_ke_status.log` |
| second code (spectral elements, another session, from the pages) | 34 cases within 0.006 %; `injection_x` not compared (not finished) | `turbmom_b1d_ke_compare.log`, `turbmom_b1d_ke_second.log` |
| sink: accepted ambient level | 1 on all three sink cases, so the floor test at six or more reductions does not arise | `turbmom_b1d_ke_sinkfloor.log` |
| free mixing layer r = 0.3 | both codes settle from both starts: S 0.070757 and 0.070763 (+0.008 %). The second code holds floors on k and eps in the free stream that the pages do not state | `turbmom_b1d_ke_free_status.log`, `turbmom_b1d_ke_second_free.log` |

**F4 (injection and suction): held back** (coordinator, 2026-12-22; `NOT_SOLVED` in the runner) until the judge has
seen the cause and the fix below. The rows read "not run: not verified".

## 13. The transpiration failure: cause and fix (2026-12-22)

At 9a4de317 the first code did not converge with the grid off-row at Re_m 5000, V/U_m 0.0035 (C_f blown 0.003602,
0.003534, 0.003430, 0.003373 on 200 to 1600 intervals from one start; the other failed). Laminar injection flow was
exact in both codes, so momentum convection, wall stress and the flow-rate constraint were not the cause.

**Cause: false convergence, not the scheme.** Next to the blown wall `k` is as small as 6e-13, smaller than the step of
the finite-difference Jacobian (about 1e-12, scaled with the field's maximum). The quotient then straddled `k = 0` in
`eps^2/k`, so the first node's Jacobian entries were meaningless, Newton and the march could not move that node, and "the
change is small" passed with a residual of 5e-2 in the `eps` equation there. The held-row correction uses the same
Jacobian and did not see it (9e-9).

**Fix, for transpired flows only** (`V != 0`): the step of `k` and `eps` is at most 1e-4 of the node's value, and the
march takes all unknowns together (as for the sink flow; the split march then no longer reached a solution). Capping
the step in every flow was tried and lost the quotient in round-off (the smooth channel no longer finished). Every other
flow runs the code it ran before: the status and comparison tables are unchanged.

After the fix both starts give 0.003737, 0.003534, 0.003469, 0.003451 on 200 to 1600 intervals (second order; the
second code gives 0.0034449), with residuals below 1e-9 (`turbmom_b1d_ke_transpiration.log`). `injection_x`
(V/U_m 0.008) still does not finish.

**What this shows about the diagnostic.** The held-row correction is blind to an error of the Jacobian itself. On every
other off-row case the two codes agree, which is the check that would show it.

## 14. Launch tools

`tools/b1d_ke_rows.py` (wall rows without F4 and F5; free shear not in this launch) and `tools/b1d_ke_answers.py`
(answers for the frozen scorer and the column's quoted page: notes per row with both starts, finer grids and their
labels, failed solves, held rows with their record hash, faults and repeats, then the scorer's tables).
