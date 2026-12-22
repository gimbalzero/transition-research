# The elliptic-blending Reynolds-stress model in 1-D: equations, constants, sources

Reference model "EB-RSM" of Manceau (2015), as published. Code: `src/turbmom/b1d_rsm.py`. Term check:
`validation/turbmom_b1d_rsm_terms.py` (and its log). This is a reproduction step: nothing here is ours, and nothing is
tuned. No benchmark row is solved.

## 1. Sources

| Source | What was read | Role |
|---|---|---|
| Manceau, R. (2015), Int. J. Heat Fluid Flow 51, 195; author's version [HAL hal-01092931](https://inria.hal.science/hal-01092931v1) | Appendix C (equations, constants, wall conditions, table C.4) and the calibration passages of sections 4-5 | primary |
| Speziale, Sarkar & Gatski (1991), as ICASE 90-5, [NTRS 19900008687](https://ntrs.nasa.gov/api/citations/19900008687/downloads/19900008687.pdf) | section 4 (calibration) and summary | pressure-strain constants |
| OpenFOAM `EBRSM.C` ([gitlab](https://gitlab.com/openfoam/core/openfoam/-/raw/master/src/TurbulenceModels/turbulenceModels/RAS/EBRSM/EBRSM.C), [API 2506](https://api.openfoam.com/2506/EBRSM_8C_source.html)) | the whole file; not its header, wall boundary classes or tutorials | second statement of the equations |
| Yin, Z. (2026), [arXiv:2612.09393](https://arxiv.org/abs/2612.09393), preprint | baseline "eps-EBRSM" equations, section 4.1 and Table 1; other sections only searched | third statement; the published numbers |
| Manceau & Manceau-group TSFP 2015 paper ([4D-1](http://www.tsfp-conference.org/proceedings/2015/v2/4D-1.pdf)) | searched only | - |

**Not read:** Manceau & Hanjalic (2002); Durbin (1993); Sarkar & Speziale (1989); Bertoglio (1982);
Tavoularis & Corrsin (1981). The NASA TMR page was not reached (TLS name mismatch).

## 2. The model (Manceau 2015, Appendix C)

    D<u_i u_j>/Dt = P_ij + F_ij + d/dx_l[(nu d_lm + (Cmu/sig_k) <u_l u_m> T) d<u_i u_j>/dx_m] + phi*_ij - eps_ij
    P_ij = -(<u_i u_k> dU_j/dx_k + <u_j u_k> dU_i/dx_k),   P = P_ii / 2
    F_ij = -2 Om_k (e_ikm <u_j u_m> + e_jkm <u_i u_m>)                                        (frame rotating at Om)
    phi*_ij = (1 - a^3) phi_w + a^3 phi_h
    phi_h = -(g1 eps + g1s P) b + (g3 - g3s sqrt(b_mn b_mn)) k S + g4 k (bS + Sb - 2/3 {bS} I) + g5 k (b W^T + W b^T)
    b = <uu>/(2k) - I/3,  S = sym(grad U),  W_ij = (dU_i/dx_j - dU_j/dx_i)/2 + e_mji Om_m
    phi_w = -5 (eps/k) [<u_i u_k> n_k n_j + <u_j u_k> n_k n_i - (1/2) <u_k u_l> n_k n_l (n_i n_j + d_ij)]
    eps_ij = (1 - a^3) (<u_i u_j>/k) eps + a^3 (2/3) eps d_ij
    a - L^2 lap(a) = 1,     n = grad a / |grad a|
    T = max(k/eps, CT sqrt(nu/eps)),   L = CL max(k^1.5/eps, Ceta nu^0.75/eps^0.25)
    D eps/Dt = (Ce1' P - Ce2 eps)/T + d/dx_l[(Cmu/sig_e) <u_l u_m> T d eps/dx_m] + nu lap(eps)
    Ce1' = Ce1 (1 + A1 (1 - a^3) P/eps)
    wall: U = U_wall, <u_i u_j> = 0, eps = 2 nu lim k/y^2, a = 0

The g5 term is `g5 k (b_ik W_jk + b_jk W_ik)` in the paper's index form.

### Constants

| Constant | Value | Set on (as far as read) |
|---|---|---|
| g1 | 3.4 | return-to-isotropy experiments (Sarkar & Speziale 1989, as stated by SSG) |
| (g2) | 4.2 in SSG; **0 in this model** | same; Manceau drops the quadratic term (weak in channels; needed for the last stage of grid decay) |
| g3 | 0.8 | rapid-distortion theory, isotropic limit (Crow 1968) |
| g1s, g3s, g4, g5 | 1.80, 1.30, 1.25, 0.40 | a numerical best compromise between homogeneous-shear equilibrium values (Tavoularis & Corrsin 1981) **and rapid-distortion results for rotating homogeneous shear** (Bertoglio 1982: most unstable at Om/S = 0.25, restabilised above 0.5); SSG section 4. Their Ce1 = 1.44 came out of the same fit |
| Ce2 | 1.83 | decay of isotropic turbulence (exponent 1.2), SSG section 4 |
| CL, A1 | 0.133, 0.065 | **plane-channel friction against DNS, Re_tau 180 to 4200** (Manceau section 4; Moser 1999, Lozano-Duran & Jimenez 2014), high Re weighted more |
| wall term factors (-5, -1/2) | - | near-wall asymptotics, not fitted |
| Cmu, sig_k, sig_e, CT, Ceta | 0.21, 1.0, 1.15, 6.0, 80 | **not stated** in anything read |
| Ce1 | 1.44 | see g1s row; also the usual k-eps value |

**Answer to "which flows were the SSG constants set on":** isotropic decay, return to isotropy (plane strain and
contraction), homogeneous shear, and RDT of isotropic and of **rotating** homogeneous shear. The last is not on the B1D
calibration list of SPEC section 9 (it names homogeneous shear *without* rotation, though that list governs our
constants, not a published model's). A form derived from SSG inherits a rotation-informed choice of g1s-g5; this is the
coordinator's and judge's call.

### Where the sources differ

| # | Difference | Effect | Taken |
|---|---|---|---|
| 1 | OpenFOAM g5 = 0.2, paper 0.4 | none: its W is grad U^T - grad U, twice the paper's | 0.4 with the paper's W |
| 2 | OpenFOAM uses P = 0.5 abs(tr P_ij) | differs only where production is negative | paper (signed) |
| 3 | OpenFOAM has no frame-rotation term in W and no F_ij | rotating-frame runs differ | paper |
| 4 | OpenFOAM adds an eps stabiliser (implicit and explicit parts cancel) and an optional scalar diffusion (off) | none at convergence | not used |
| 5 | Yin sets eps in the first cell to 2 nu k1/y1^2; paper states the limit | discretisation only | limit, extrapolated from two cells |
| 6 | SSG and Manceau's variant of table C.4 keep g2 | changes results slightly | reference model (g2 = 0) |
| 7 | Manceau's table C.4 lists eight more variants (CL 0.105-0.45, fphi = a^2 or k a, other eps sources) | several published "EB-RSM" results use them | reference model only |

No difference found between Manceau, Yin (baseline) and the OpenFOAM code in any other term or constant.

## 3. The 1-D forms

Steady, fully developed: every quantity depends on the wall-normal coordinate only.
Convection of a stress: by a wall-normal velocity V (transpiration) `V d<uu>/dy`; in cylindrical coordinates also by the
swirl, `(U_t/r) L(R)`, where R is the stress tensor in (r, theta, z) and `L(X) = Lam X + X Lam^T`, `Lam_tr = 1`,
`Lam_rt = -1` (the turning of the base vectors). `L` components: rr = -2X_rt, tt = 2X_rt, zz = 0, rt = X_rr - X_tt,
rz = -X_tz, tz = X_rz. tr L = 0.

### Plane (U(y), wall-normal V const, spanwise rotation Om, driving f = -(1/rho) dp/dx)

    V U' = f + (nu U' - <uv>)' + 2 Om V
    <uu>: V<uu>' = -2<uv>U' + 4 Om <uv>        + diffusion + phi* - eps
    <vv>: V<vv>' = -4 Om <uv>                  + ...
    <ww>: V<ww>' = 0                           + ...
    <uv>: V<uv>' = -<vv>U' - 2 Om(<uu> - <vv>) + ...
    diffusion: d/dy[(nu + (Cmu/sig) T <vv>) d/dy]

`<uw> = <vw> = 0`. The `2 Om V` term (rotation with transpiration) is used by no row.

### Cylindrical (U_z = U(r), U_t = V(r), frame rotating at Om about the axis)

    z:      0 = f + (1/r) [r (nu U' - <rz>)]'
    theta:  0 = K/r + (1/r^2) [r^2 (nu (V' - V/r) - <rt>)]'          (K: azimuthal pressure drive of the curved channel)
    production minus swirl convection plus Coriolis, component by component:
    rr:  4 (V/r + Om) <rt>
    tt: -2 (V' + V/r + 2 Om) <rt>
    zz: -2 U' <rz>
    rt:  2 (V/r + Om) <tt> - (V' + V/r + 2 Om) <rr>
    rz:  2 (V/r + Om) <tz> - U' <rr>
    tz: -(V' + V/r + 2 Om) <rz> - U' <rt>
    S_rt = (V' - V/r)/2, S_rz = U'/2;   W_rt = -(V' + V/r)/2 - Om, W_rz = -U'/2
    diffusion of R: (1/r) [r (D_rr R' + D_rt L(R)/r)]' + L(D_rt R' + D_tt L(R)/r)/r,   D = nu I + (Cmu/sig) T R
    diffusion of a scalar (eps, a): (1/r) (r D_rr q')'

The result is the same in the rotating and the inertial frame (V + Om r for V, Om = 0): exact invariance, tested by the
code. The diffusion terms in `D_rt` and `L(R)/r` are exact and are easy to drop by mistake; they couple rr, tt and rt,
and rz with tz. At the axis the `L(R)/r^2` term itself enforces <rr> = <tt>; the wall term phi_w has no defined normal
there, and n = e_r is used everywhere (phi_w is even in n).

The script checks, against Cartesian operators with no curvature terms: velocity gradient, production, swirl
convection, gradient diffusion of the six stresses and of eps, the theta and z momentum operators, and the Coriolis
term from the fluctuating momentum equation. All differences are zero.

## 4. A point for the owner (SPEC, not changed here)

SPEC section 4 says that for rotating flows "the Coriolis force enters the mean momentum only". That was written for
eddy-viscosity models. For a stress-transport model the Coriolis production F_ij in the stress equations is exact, and
leaving it out would be wrong. With F_ij and the absolute W the answer does not depend on the frame, which satisfies
the purpose of the rule. The sentence should say so before a stress model is scored.

## 5. The solver and what has been checked

`src/turbmom/b1d_rsm.py`: cell-centred finite volumes, second order, on tanh-stretched grids (nested smoothly under
doubling); coupled Newton with a pseudo-time step on all unknowns. Unknowns per cell: two mean velocities, six
stresses, eps, alpha. It imports only numpy and scipy and changes nothing else.

- **Wall value of eps:** 2 nu times the linear extrapolation of k/d^2 from the two cells next to the wall.
- **Starts:** nu_t = factor x min(0.41 u_tau d, 0.09 u_tau L), factor 1 and 10, with k as in SPEC section 4;
  eps = u_tau^4 / (0.41 nu max(d+, 12)), not below u_tau^3/(0.41 L); shear stress from that nu_t.
- **Limits on trial states only:** eps and normal stresses fall at most fivefold in a step, shear stresses stay
  realisable, 0 <= alpha <= 1. Convergence is tested on the unlimited Newton step (relative change below 1e-9, pseudo
  time step above 1e4).
- **Grids in the runs:** 100, 200, 400 cells across a half channel or radius, first face at y+ = 0.4 on 100 cells.

| Check | Script and log in `validation/` | Result |
|---|---|---|
| terms, symbolic | `turbmom_b1d_rsm_terms` | all differences zero |
| laminar exact solutions, 10 cases | `turbmom_b1d_rsm_laminar` | within 0.01% on 400 cells. The two transpiration cases (V h/nu = 5) are 0.024-0.027% on 200 cells and 0.006-0.007% on 400 |
| manufactured solutions: plane with two walls, plane with symmetry, annulus, axis to wall; rotation, curvature, swirl, transpiration | `turbmom_b1d_rsm_mms` | second order in every group (lowest 1.97 on the finest pair) |
| two starts; two grids; tighter tolerance | `turbmom_b1d_rsm_channel` | channel and pipe: same solution from both starts; 200 to 400 cells changes C_f by 0.03% at most |
| published channel values | the same | 3 of 3 within the pass line of `rsm_reproduction.md`: C_f -0.24%, +0.86%, +0.81%; U_c+ +0.13%, -0.45%, -0.41% |

The pipe at Re_tau 180, 360, 1000 is solved and converged (lambda 0.038466, 0.030724, 0.023021). No published EB-RSM
pipe value was found, and nothing is compared.

**Not checked or not done.** No independent second code (SPEC section 8, item 3), so every pair would be
"single-code". The 0.8% gap at Re_tau 392 and 587 is inside the pass line and unexplained; the published code sets eps
in the first cell differently (difference 5 above), which was not tried. No variable density, roughness condition, sink
similarity, free shear or fixed-flow-rate driving: the B1D rows that need them cannot be run with this file yet (flow
rate: the pipe rows, among others). No B1D row was solved.

## 6. Solves on flows of SPEC section 3, for the register

One formula and constant set (the published reference model), on two flows, none of them a row value:
plane channel at Re_tau 178.1, 392.2, 587.2 and smooth pipe at Re_tau 180, 360, 1000. The same set was also solved on
the channel at 392.2 and the pipe at 180 while the solver was being made to converge (one of those channel values was
seen before the pass line was committed, and the pipe start x10 first stalled without converging). Data compared: the
published channel C_f and U_c+ only. No other flow of section 3 was solved or read.
