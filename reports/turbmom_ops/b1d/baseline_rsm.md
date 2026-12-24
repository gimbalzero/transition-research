# A full Reynolds-stress yardstick for B1D: SSG/LRR-ω (SSG/LRR-RSM-w2012)

Reference model, published form and constants; nothing here is ours and nothing is tuned. Sections 1-8 were written and
committed before the solver was run (commit 82eaaae); the judge then ruled
([report](../judge/b1d_baseline_rsm_derivation.md)), and the corrections it asked for are marked "after the ruling".
Sections 9-11 came later.

**Status:** the wall, sink and supersonic rows have since been solved, opened once and audited: results and what may be
said of them in [rsm_column/README.md](rsm_column/README.md), audit in
[judge](../judge/b1d_rsm_run_audit.md). Sections 1 to 21 are kept as written at their time; where they say that no row is
solved, that was true then.

**Free shear, the five rows: "not run: solver not verified on these flows"** (coordinator): the second code does not
converge for the mixing layer and the plane wake at 25600 cells ([rsm_free_shear.md](rsm_free_shear.md),
`validation/turbmom_b1d_rsm_free_second_note.md`). Disclosed by the second code's session: debugging output in its
transcript (no file of the repository) showed velocity profiles of unaccepted or partly accepted mixing r = 0.3 and
round-jet states, from which a width could be worked out; and a broad search displayed version-1 rule values including
free-shear S. No scheme choice used either.

## 1. Sources

| Source | Read | Role |
|---|---|---|
| NASA Turbulence Modeling Resource (TMR), [SSG/LRR page](https://tmbwg.github.io/turbmodels/rsm-ssglrr.html) (last updated 2022-01-25) | whole page | **governs** the equations, constants, wall conditions |
| Eisfeld, Rumsey & Togiti, AIAA 2015 conference version, [NTRS 20160006056](https://ntrs.nasa.gov/api/citations/20160006056/downloads/20160006056.pdf) (open) | model section, constant tables 1-2, verification section head | second statement; agrees with TMR |
| Eisfeld, Rumsey & Togiti, AIAA J. 54 (2016) 1524, [10.2514/1.J054718](https://doi.org/10.2514/1.J054718), and erratum | **not read** (paywalled); cited by TMR | primary journal form |
| Cécora et al., AIAA J. 53 (2015) 739, [10.2514/1.J053250](https://doi.org/10.2514/1.J053250); Launder, Reece & Rodi (1975); Speziale, Sarkar & Gatski (1991); Menter (1994); Daly & Harlow (1970) | **not read** here; as cited by TMR (SSG was read for [the other stress model](rsm_equations.md)) | primary parts |
| Yin (2026), preprint, [arXiv:2612.09393](https://arxiv.org/abs/2612.09393), sections 2.4 and 4.1 (Table 1) | 1-D finite-volume channel results of this model | the published numbers reproduced (section 8) |
| TMR flat-plate pages for this model | pages and data files | wall-law check (section 8) |

## 2. Which stress model is the better yardstick

SSG/LRR-ω, on published use and not on any result of ours: it is on TMR with verification data, it was implemented
independently in three production codes (CFL3D, FUN3D, TAU) that agree (Eisfeld et al.), it is the stress model of
DLR's aerodynamic code, and every constant and wall condition is stated. The elliptic-blending model of
[rsm_equations.md](rsm_equations.md) (Manceau 2015) resolves the wall layer by construction, is used in Code_Saturne
and OpenFOAM and in much heat-transfer work, but has no TMR entry, leaves five constants unstated in what was read, has
many published variants, and set two constants on plane-channel DNS. Both have exact Coriolis and curvature production
and both carry SSG's rapid terms, which were fitted partly to rotating homogeneous shear: neither is blind on rotation.
Keep both columns if both can be run; SSG/LRR-ω is the one to quote as the standard.

## 3. The model

Density constant (compressible form: section 7). Stresses `R_ij = <u_i u_j>`, `k = R_ii/2`, `ω`, wall distance `d`.

    D R_ij/Dt = P_ij + F_ij + Π_ij − (2/3) ε δ_ij + D_ij
    P_ij = −(R_ik ∂U_j/∂x_k + R_jk ∂U_i/∂x_k),    P = P_ii/2,    ε = C_μ k ω
    Π = −(C1 ε + C1* P) a + C2 ε (a a − tr(a a) I/3) + (C3 − C3* √(a:a)) k S + C4 k (a S + S a − (2/3) tr(a S) I)
        + C5 k (a Wᵀ + W aᵀ),          a = R/k − (2/3) I,   S = sym ∇U,   W_ij = (∂U_i/∂x_j − ∂U_j/∂x_i)/2
    D_ij = ∂/∂x_l [ (ν δ_lm + D k R_lm/ε) ∂R_ij/∂x_m ]                       (generalised gradient diffusion)
    Dω/Dt = α ω P/k − β ω² + ∂/∂x_l [(ν + σ k/ω) ∂ω/∂x_l] + σ_d max(∇k·∇ω, 0)/ω

`C1* P` is TMR's `(1/2) C1* P_kk`. No production limiter, no wall-reflection terms, no pressure diffusion.

**Blending.** Every coefficient φ (α, β, σ, σ_d, C1 … C5, D) is `F1 φ^ω + (1 − F1) φ^ε`, with

    F1 = tanh(ζ⁴),  ζ = min[ max(√k/(C_μ ω d), 500 ν/(ω d²)),  4 σ^ε k/(CD d²) ],  CD = σ_d^ε max(∇k·∇ω, 0)/ω

Where `CD = 0` the second argument of the min is infinite (TMR gives no floor, unlike SST). Far from every wall
(d → ∞) F1 → 0. **At a channel or pipe centre** (after the ruling) ∇k = 0, so CD = 0 and F1 returns towards 1: the core
takes the near-wall constants. This is what TMR's text gives and it is run as published. A floor on CD exists only as a
separately named variant, "SSG/LRR-ω, CD floored" (option `cd_floor`, SST's 1e-10 in solver units), shown beside a row
that does not settle, never in its place.

**Constants** (`C_μ = 0.09`, `C2^LRR = 0.52`):

| | α | β | σ | σ_d | C1 | C1* | C2 | C3 | C3* | C4 | C5 | D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ω (near wall, LRR) | 0.5556 | 0.075 | 0.5 | 0 | 1.8 | 0 | 0 | 0.8 | 0 | (18·0.52+12)/22 | (20−14·0.52)/22 | 0.75 C_μ |
| ε (outer, SSG) | 0.44 | 0.0828 | 0.856 | 1.712 | 1.7 | 0.9 | 1.05 | 0.8 | 0.65 | 0.625 | 0.2 | 0.22 |

(These are SSG's 3.4, 1.8, 4.2, 0.8, 1.3, 1.25, 0.4 written for `a = 2b`.) `D k R/ε = (D/C_μ) R/ω`.

**Walls.** `R_ij = 0`. TMR: `ω_w = 10 · 6ν/(β^ω Δd1²)`, Δd1 the first point's distance. That is a grid device whose
limit is the near-wall solution `ω → 6ν/(β^ω d²)`; the codes here impose that limit exactly (section 5), as the
benchmark's SST does (`solver_equations.md`, section 8, choice 4) and as Yin does at the first cell. Choice, recorded.
**Free stream** (TMR): isotropic `R = (2/3) k I`, `ω = k/ν_t`. The 1-D wall flows have none; sink and free shear use it.
**Eddy viscosity** `ν_t = k/ω` appears only in the start, the laminar test and the energy equation.

**Rotating frame** (rate Ω about the third axis of the flow). Add `F_ij = −2 Ω_k (e_ikm R_jm + e_jkm R_im)` and use the
absolute `W_ij + e_mji Ω_m` in Π. The TMR page does not mention rotating frames; this is the exact Coriolis term plus
objectivity of the model's W, and it is what SPEC section 4 requires of a stress model; Yin (section 2 of the
preprint) states the same term and absolute W for this model. The ω equation has no rotation term. No rotation or curvature correction exists in the published model and none is added.

## 4. The 1-D forms (checked: `validation/turbmom_b1d_ssglrr_terms.py`, every difference zero)

Steady, fully developed. Laplacian-type operator `(1/r^m)(r^m ·)'`, m = 0 plane, 1 cylindrical; `' = d/dy` or `d/dr`.

### 4.1 Plane, `U(y)`, rotation Ω about z, constant transpiration V_n, drive G = −∂p/∂x

    V_n U' = G + (ν U' − R_uv)'
    σ = U'/2,   w = U'/2 − Ω (absolute W_xy),   a = R/k − (2/3)I,   II = a_uu² + a_vv² + a_ww² + 2 a_uv²
    P = −R_uv U'

| stress | production + Coriolis | pressure-strain, with A = C1 ε + C1* P |
|---|---|---|
| uu | −2 R_uv U' + 4Ω R_uv | −A a_uu + C2 ε (a_uu² + a_uv² − II/3) + (2/3) C4 k a_uv σ + 2 C5 k a_uv w |
| vv | −4Ω R_uv | −A a_vv + C2 ε (a_vv² + a_uv² − II/3) + (2/3) C4 k a_uv σ − 2 C5 k a_uv w |
| ww | 0 | −A a_ww + C2 ε (a_ww² − II/3) − (4/3) C4 k a_uv σ |
| uv | −R_vv U' − 2Ω (R_uu − R_vv) | −A a_uv + C2 ε a_uv (a_uu + a_vv) + (C3 − C3*√II) k σ + C4 k (a_uu + a_vv) σ + C5 k (a_vv − a_uu) w |

Each stress: `V_n R' = [(ν + (D/C_μ) R_vv/ω) R']' + production + Π − (2/3) ε δ`. `R_uw = R_vw = 0`. D/C_μ is the
blended value. ω: `V_n ω' = α ω P/k − β ω² + [(ν + σ k/ω) ω']' + σ_d max(k'ω', 0)/ω`.

### 4.2 Cylindrical, axial `U(r)`, swirl `V(r)` relative to a frame rotating at Ω about the axis

    z:      0 = G + (1/r) [r (ν U' − R_rz)]'
    θ:      0 = K/r + (1/r²) [r² (ν (V' − V/r) − R_rθ)]'                                  (K = −∂p/∂θ)
    S_rθ = (V' − V/r)/2,  S_rz = U'/2;   W_rθ = −(V' + V/r)/2 − Ω,  W_rz = −U'/2;   other components of S, W zero
    P = −R_rθ (V' − V/r) − R_rz U'

Production + Coriolis − convection by the swirl (`(V/r) L(R)`; the curvature terms):

| stress | value |
|---|---|
| rr | 4 (V/r + Ω) R_rθ |
| θθ | −2 (V' + V/r + 2Ω) R_rθ |
| zz | −2 U' R_rz |
| rθ | 2 (V/r + Ω) R_θθ − (V' + V/r + 2Ω) R_rr |
| rz | 2 (V/r + Ω) R_θz − U' R_rr |
| θz | −(V' + V/r + 2Ω) R_rz − U' R_rθ |

Pressure-strain: the tensor expression of section 3 with these S and W (it is algebraic: no further curvature term).
Dissipation `−(2/3) ε I`. Diffusion, with `D = νI + (D/C_μ) R/ω` and `L(X) = Λ X + X Λᵀ`, `Λ_θr = 1`, `Λ_rθ = −1`
(`L_rr = −2X_rθ`, `L_θθ = 2X_rθ`, `L_rθ = X_rr − X_θθ`, `L_rz = −X_θz`, `L_θz = X_rz`, `L_zz = 0`):

    D_ij = (1/r) [r (D_rr R' + D_rθ L(R)/r)]' + L( D_θr R' + D_θθ L(R)/r ) / r

(the blended D sits inside the two derivatives). `tr L = 0`, so k and ω have only the scalar operator
`(1/r)(r D_rr-type q')'`; ω diffuses with `ν + σk/ω`, and `∇k·∇ω = k'ω'`.

## 5. The unknown for ω and the boundary conditions

The wall flows are solved in `s = ω^(-1/2)`, which is zero on a wall and linear there. Multiplying the ω equation by
`−s³/2`, with `Γ = ν + σ k s²`:

    V_n s' = (1/r^m)(r^m Γ s')' − 3 Γ s'²/s − α P s/(2k) + β/(2s) − σ_d s² max(−k' s', 0)        (+ time: ∂s/∂t = RHS − V_n s')

(the ω-equation's cross term keeps its own max; `−k' s' > 0` exactly where `k'ω' > 0`). At a wall `s = 0`, `Γ = ν`, and
the balance of the two singular terms gives `s' = √(β^ω/6ν)`, which is the near-wall solution of section 3, so no
value of ω is prescribed anywhere.

| end | U, V | R | s |
|---|---|---|---|
| wall (at rest or moving) | wall speed | 0 | 0 |
| symmetry plane, free surface | zero gradient | R_uv = R_vw = 0, others zero gradient | zero gradient |
| Couette centre (half domain) | U given | **all** zero gradient, R_uv included (the symmetry is a half turn about z, not a mirror); R_uw = R_vw = 0 | zero gradient |
| axis | U even, V odd | rr, θθ, zz, rθ even; rz, θz odd; regularity gives R_rr = R_θθ, R_rθ = 0 there | even |
| shear-free wall (Couette-Poiseuille, Cheng) | zero shear stress of U | 0 | 0 |

**Starts** (SPEC section 4): `ν_t = min(0.41 u_τ d, 0.09 u_τ L)` and ten times it; `k = u_τ²/0.3` where that ν_t exceeds ν,
falling as d² to the wall; `R = (2/3) k I` with the shear stresses `−ν_t` times twice the mean strain (limited to 0.6 k);
`ω = max(k/ν_t, 6ν/(β^ω d²))`; U, V from a momentum solve with a damped mixing length. **Laminar** (changed after the
judge's finding, before any row): the largest `k/(ων)` below 1 everywhere. The largest `|R_shear·S|/(ν |S|²)`, which this
page's code used before, is printed beside; a turbulent row where it is below 1 is named "turbulent, shear stress below
viscous". This is for models that transport the stresses; algebraic stress models are not covered. All other convergence
rules are SPEC section 4's.
In the notes beside the answers every row with a shear ratio below 1 prints its distance from laminar friction, and a pass
there is not a prediction of turbulent transport. A held row comes back through the reader's `--blind` and `--rulings`.

## 6. Flow by flow

`d` is the distance to the nearest solid wall (channels, annulus, curved channel: the nearer of two). The shear-free
upper wall of Cheng's Couette-Poiseuille flow counts as a wall; a free surface does not.

| flow | domain, coordinate | unknowns | drive; scored output | defined by the publication? |
|---|---|---|---|---|
| 1 channel | 0..h, wall + symmetry | U, uu vv ww uv, s | G from Re_τ; U_b⁺ | yes |
| 2 pipe | axis to wall | U, rr θθ zz rz, s (V = 0, R_rθ = R_θz = 0) | G from Re_b or Re_D; U_b⁺, λ | yes |
| 3 plane Couette | wall to centre (point symmetry) | as channel | speed; C_f | yes |
| 4 spanwise-rotating channel | 0..2h, two walls, frame at Ω | as channel | Re_b, Ro = 2Ωh/U_b; Re_τ each wall | yes, with the frame statement of section 3 |
| 5 axially rotating pipe | axis to wall, frame of the wall | U, V, all six, s | Re_b, N = ΩR/U_b; λ | yes, same. V ≠ 0: a stress model does not keep solid-body rotation |
| 6 curved channel | r_c ∓ H/2, two walls | V (= the streamwise flow), rr θθ zz rθ, s | K from Re_b (r-weighted mean); C_f each wall | yes. 1-D: no Dean cells |

r increases from the convex (inner) to the concave wall in flow 6. In flow 4 with Ω > 0 and U > 0, the wall y = 0 is the
anticyclonic (unstable) one.

Other wall flows (same equations; only boundary conditions and drive differ):

- **Annulus, open channel, Couette-Poiseuille:** plane or cylindrical forms above; defined.
- **Injection/suction:** 4.1 with V_n. Defined. No mass-transfer condition on ω exists; smooth-wall values (SPEC).
- **Sink flow** (corrected after the ruling): similarity forms with the model's exact production, section 9.
- **Transitional and fully rough walls (13 rows): no defined form.** TMR gives no roughness condition for this model and
  none was found by one search; a NATO AVT-349 review
  ([10.1080/14685248.2024.2360186](https://doi.org/10.1080/14685248.2024.2360186), cited by the judge; not read here)
  says none is proposed for Reynolds-stress models in the open literature, and reports this model run with Wilcox's rough
  ω (close to SST up to k_s⁺ about 80, worse above). Such a run would be a labelled variant, never this model's score:
  the model's status on these rows is "cannot run".
- **Supersonic channel and pipe:** TMR's compressible form (ρ-weighted stresses, `S − (tr S) I/3` in Π, heat flux with
  `ρk/ω` and Pr_t = 0.9, and the energy equation taking half the trace of D_ij). Defined. Judge's ruling: the energy
  diffusion is kept (TMR is explicit; SPEC's exclusion names k-ω and SST only). SPEC's uniform pressure governs and is a
  **departure**: the model implies `p + ρR_nn` uniform in the channel, and `d(p + ρR_rr)/dr + ρ(R_rr − R_θθ)/r = 0` in
  the pipe. Its effect is printed beside each score.

**Free shear** (last): `d = ∞`, so F1 = 0 and the model is SSG with the ω equation (σ_d = 1.712); TMR's free-stream
condition and SPEC's ambient sequence apply to `k_e`, `ω_e` with isotropic `R_e`. Similarity forms: section 9. Defined;
not coded here.

## 7. What the code does and does not cover

`src/turbmom/b1d_ssglrr.py` (added after this page's first commit) covers the incompressible plane and cylindrical forms of 4.1 and 4.2 with the boundary
conditions of section 5. The sink, compressible and free-shear forms were coded later, in `b1d_ssglrr_layers.py`
(sections 12 and 16; free shear is unfinished); rough walls cannot be run.

## 8. Verification plan and pass lines (fixed before the first solve)

Every case is checked against `frozen_inputs.json` before solving: a case whose inputs all lie within 2% of a row's is
refused.

| check | cases | pass line |
|---|---|---|
| terms, symbolic | section 4 | all differences zero |
| laminar exact | channel, pipe, Couette, rotating channel, rotating pipe, curved channel, annulus, injection | 400 cells, every output within 1e-4 |
| manufactured solutions | plane two walls (rotation), plane symmetry, transpiration, annulus, axis to wall with swirl and rotation | order ≥ 1.8 on the finest pair, error < 1e-3 |
| grids and starts | the six flows of `solver_cases.json` (none a row) | SPEC section 4 steps 2-4, pair limit 0.1% |
| second code | the same six, written separately from this page | 0.1% |
| published 1-D channel (Yin, Table 1) | Re_τ 178.1, 392.2, 587.2: C_f ×10³ = 8.80, 6.69, 5.93; U_c⁺ = 17.55, 19.53, 20.52 | C_f within 1%, U_c⁺ within 0.5%, **with his wall cell and y1⁺ = 0.12** (after the ruling: his numbers are not the grid limit; the fine-grid limit is checked against the second code). Re_τ 1994.8 is not solved (within 0.5% of a row) |
| TMR flat plate, wall law | channel at Re_τ 3000 against TMR's u⁺(y⁺) at Re_θ 10000, y⁺ 1 to 200 | reported, no line: a boundary layer is not a channel |

Realisability (normal stresses ≥ 0, `R_ij² ≤ R_ii R_jj`, and positivity of the whole tensor) and any laminar collapse
are reported, never patched.

**Disclosure.** While reading Yin's section 4.1 and searching the preprint for the model's frame convention, a few lines
of its rotating-channel discussion at the benchmark's Re_b were on screen (a remark that this model tracks the
stable-wall decay closely at low rotation and misses a feature at high rotation). No value was taken, and nothing here
was chosen on it. Its Table 1 also prints DNS channel values at Reynolds numbers that are not rows.

## 9. Self-similar flows with exact production (after the ruling; checked: `turbmom_b1d_ssglrr_similarity_terms.py`)

TMR: the production term is exact. For an eddy viscosity the terms that "shear-only production" drops are small; for a
stress model they enter at first order. Components 1 streamwise, 2 across, 3 spanwise or azimuthal; `r_ij(η)` scaled
stresses; rates below in the unit stated. Only `∂V/∂x` is dropped (higher order in η). `P_11 = −2(r_11 e1 + r_12 f')`,
`P_22 = −2 r_22 e2`, `P_33 = −2 r_33 e3`, `P_12 = −(r_22 f' + r_12 (e1 + e2))`, `P = tr/2`, `S = diag(e1, e2, e3)` plus
`S_12 = f'/2`, `W_12 = f'/2`.

| flow | e1 | e2 | e3 | unit of rate | convection (enters the right-hand side with a minus sign) |
|---|---|---|---|---|---|
| plane jet (m = 0), round jet (m = 1), `p = (m+1)/2`, `F = ∫ f η^m dη` | −p f − η f' | f + η f' − p f + p m F/η^(m+1) | 0 (plane); f − p F/η² (round) | U_s/x | −2p f r − p F r'/η^m |
| mixing layer, `F' = f` | −η f' | η f' | 0 | ΔU/x | −F r' |
| sink flow, `η = y/x`, x to the sink, s downstream | f + η f' | −e1 | 0 | U_e/x | 2 f r |
| small-deficit wake | 0 | 0 | 0 | | as `rows_f7_f5t.md`: the dropped terms vanish with the deficit, so shear-only is exact |

The ω equation takes the same P, `α ω P/k`, and keeps its own convection (`rows_f7_f5t.md` section 2; sink `−2 f w`).
Diffusion is across the layer only, `[(D/C_μ) r_22/w r']'` (round: `(1/η)(η (D/C_μ) r_22/w r')'`), plus in the round jet
the azimuthal part `(D/C_μ)(r_33/w) L(L(r))/η²`: rr gets `−2(r_rr − r_θθ)`, θθ `+2(r_rr − r_θθ)`, rx `−r_rx`. Mean
momentum is the thin-layer one already fixed (shear stress only). Sink flow: zero ambient, floor and domain rules as for
k-ω; `K` replaces ν in η.

Exact production puts η explicitly into the mixing layer's equations (through e1 = −ηf'), so F(0) = 0, the dividing
streamline, is a choice of axis: the layer can no longer be shifted freely. The normal-stress term of mean momentum and
the streamwise parts of diffusion are dropped too, although they are of the same order as the terms kept (SPEC section 2:
about 12% of S in the round jet and 17% in the plane jet).

**Amendment to SPEC section 4**: accepted by the coordinator with the judge's wording (judge at commit d8d5b78) and in
SPEC.md on this branch (sink flow and free shear).

## 10. Results of the verification (`validation/turbmom_b1d_ssglrr_*.log`)

| check | result |
|---|---|
| terms, symbolic (1-D wall forms; similarity forms) | all differences zero |
| laminar exact, 8 geometries, 400 cells | largest error 6·10⁻⁵ |
| manufactured solutions, 22 cases (all terms, F1 from 0.001 to 1) | order ≥ 1.99, errors below 1.3·10⁻⁴ |
| six flows, two starts, 100-800 cells | all pass: 400/800 within 0.034%, starts identical; settles with the published CD |
| realisability, same solves | normal stresses and the smallest eigenvalue ≥ 0; largest R_ij²/(R_ii R_jj) 0.31 |
| laminar collapse | none at the verification cases (rotating channel Ro 1: stable side Re_τ 306 against 399, turbulent) |
| Yin's three channel points, his wall cell | C_f +0.40, +0.24, +0.22%; U_c⁺ −0.04, −0.05, −0.04%; peak R11⁺, R22⁺ to the printed digit (R22⁺ 1.214 against 1.22) |
| Yin's Re_τ at Re_b 31600 without rotation | 1520.7 with his wall cell (published 1523); 1531.9 in the wall limit |
| TMR flat-plate u⁺, y⁺ 1-200 | within 0.4% of a channel at Re_τ 3000 |
| fine-grid limit of the three Yin points | C_f ×10³ 9.0040, 6.8290, 6.0486: about 2% above his coarse wall cell |

The one stiff point: the rotating-pipe verification case from the ten-times start needs the march on the 100-cell grid.
**Not done:** Yin's rotating points at Re_b 20000 (only in a figure whose other panels show benchmark conditions); any
published pipe or curved-channel value (none found); the AIAA J. 2016 paper and erratum. At the time of this section sink,
supersonic and free shear were not coded (for the first two see section 16). SPEC's procedure takes every row to at least 3200 cells: one start of the channel, rotating pipe or curved
channel to 3200 took 4-5 s on one core, and a tenfold tighter solve there 4-9 s.

## 12. Sink, supersonic and free shear (added after the coordinator's second task; sink and supersonic completed in section 16, free shear NOT ready)

Code `src/turbmom/b1d_ssglrr_layers.py`. Manufactured solutions (`turbmom_b1d_ssglrr_layers_mms.log`): sink (4 cases) and
supersonic channel and pipe (6 cases) second order; plane jet second order. **Free shear is unfinished and parked:**

| flow | state |
|---|---|
| plane, round jet (`turbmom_b1d_ssglrr_free.log`) | two starts agree; 400/800 cells differ by 4.9e-4 and 3.6e-4, above the plan's 2e-4. Round-jet manufactured solution: FAILED (no convergence, 50-400 cells), truncation error second order |
| mixing layer r = 0.3 | two starts agree; grid differences 1.4e-3, 4.4e-4, 1.1e-3, no clear order. Manufactured solution: FAILED (error stays at 6e-2 while the truncation error falls at second order): the discrete layer is not convergent as it stands, so its values are not to be used |
| plane wake | solved on 100 cells; **FAILED** on refinement to 200 cells (development runs: after 80-150 s), and on 128 cells from 64 (about 60 s); stronger start failed on some attempts. Manufactured solution FAILED (no convergence) |
| round wake | **FAILED**: no solve on 100 cells (development runs: about 55 s without the viscosity continuation, over 10 min with it). Manufactured solution converges on 400 cells only |

No S was printed or stored. One development command that would have printed jet and wake profiles (from which S can be
read) was refused by the session's safety check before it ran.

## 13. Before the wall rows: runner, held correction, extremes (added after the coordinator's order; no row solved)

**Runner.** `tools/b1d_rsm_rows.py` (column "SSG/LRR-omega (SSGLRR-RSM-w2012)", permission name `ssglrr`, off-row unless
`--run-rows`, own run list `rsm_runs.jsonl`, one record per case as it finishes, sha256 of every source and tool in the
record). 39 row cases on the six wall flows. Refusal tests: `tests/test_b1d_rsm_rows.py`. The records
are turned into the scorer's answers by `tools/b1d_rsm_answers.py` (tests `tests/test_b1d_rsm_answers.py`, made-up
records on the trial cases only), which reads nothing until every part is in and all parts carry identical source hashes.
A failed solve records, for its start and grid: the largest k, both viscosity ratios, each quantity's distance from the
laminar solution and the last residual. The SPEC section 4 procedure is
`src/turbmom/b1d_ssglrr_rows.py`: grids from 100, the accepted pair, the tenfold tighter tolerance, finer grids to 3200,
both starts. An off-row trial of all six flows ran in under a minute on four processes.

**Held correction** (`b1d_ssglrr_rows.correction`): J by central differences, the drive and its constraint bordered in;
s against its local value, every stress against the local k with a floor of 1e-6 of its maximum, velocities against the
field's maximum. The stress scale is a choice for the judge (SPEC's text names k, ω and ν̃ only). Off-row: about 1e-10
against the line of 1e-5.

**Extremes** (`turbmom_b1d_ssglrr_extremes.log`; second code written from the TMR text):

| off-row case | difference |
|---|---|
| pipe Re_b 8e6 | 6·10⁻⁶ |
| curved channel r_c/H 3.5 and 35, Re_b 90000 | 2.4·10⁻⁵ |
| rotating channel Re_b 40000, Ro 1.6 and 2.0 (`turbmom_b1d_ssglrr_rotation.log`, added after the judge's finding) | 9·10⁻⁵, 6·10⁻⁵; turbulent by k/(ων) (49, 7.8), shear ratio 0.69, 0.11 |
| rotating pipe Re_b 150000, N 1.4 (same log) | 1·10⁻⁴; k/(ων) 59, shear ratio 0.33 |
| rotating channel Re_b 40000, Ro 2.5 | **unconverged** in both codes as tried: k falls towards zero on 100 and 200 cells (first), 200 nodes (second), and neither meets its stop test |
| rotating pipe Re_b 150000, N 3 | **unconverged**, the same; the first code's λ reaches 64/Re_b on 200 cells |

The two-code comparison therefore reaches Ro 2.0 and N 1.4; rows above carry "no two-code comparison at this rotation".
At the two unconverged cases this solver reports "unconverged", not "laminar": as k → 0 the s equation is singular and
the stop test is not met. That is stated for these two cases and these grids only; nothing is claimed about other
rotations or finer grids. Such a row runs up every grid to 25600 and can take hours.

**Still single-code or not run:** annulus, open channel, Couette-Poiseuille, injection/suction (no second code yet);
sink and supersonic (coded here, second code being written).

## 14. Starts of the two-wall cases (corrected after the judge's ruling on 74e7983e)

SPEC section 4 takes u_τ of the starting guess from each wall's own reference value. The runs at 52dfa9cf (rotating and
curved channel) and 7989db2b (annulus, Couette-Poiseuille, injection/suction) start **both walls from one rms value**.
The start can matter even where both starts agree (judge, off-row: annulus of radius ratio 0.05 on 200 cells, inner C_f
0.00977 from per-wall values and 0.01305 from the rms value; from 400 cells on both give 0.0130). So **all 24 two-wall
cases** (47 rows) are run once from SPEC's starts, before anything is opened, with the same grids, stopping and limits.
**Those results count**; the rms-start ones are printed beside and never scored. Retrying only failed rows would have
been one-sided. Runner: `tools/b1d_rsm_walls.py` with `src/turbmom/b1d_ssglrr_walls.py`, which changes the starting
fields only (without the option the start is bit for bit the old one, `tests/test_b1d_rsm_walls.py`).

**Couette-Poiseuille near zero stress, off-row** (`turbmom_b1d_ssglrr_walls_near_zero.log`; cp_kkh, Re_w 2200, P 0.0012):
here both starts converge on every grid from 100 to 6400 cells and give the same values. The judge found the tenfold
own-wall start not converged at 200 and 400 cells; that was not reproduced with the two starting friction velocities of
this log. The wall near zero stress is slow to settle with the grid (Re_τ there 16.752, 16.661, 16.635, 16.629, 16.627
on 200 to 3200 cells), so the accepted pair lies finer than on the other walls. On 100 cells it is another state
(Re_τ about 50). No setting is changed.

**Reading.** `tools/b1d_rsm_join.py --six --other --walls` reads each run with its own reader and writes nothing unless
all three are complete. Two-wall rows take the answers of the own-wall run; rms answers stand beside in the notes; no
other mixing. It also answers the rough-wall rows "cannot run", puts each flow's own second-code difference and section
8 logs in the answers (every flow solved has one), and writes the quoted page: front statements, faults and repeats from
the run lists, notes by row, then the frozen scorer's tables (`tools/b1d_publish.py` reads another record layout). Tried
on invented records for all rows; nothing of a run has been read.

**Six more starts (coordinator, after the launch at c4559a0f).** The five CPQS rows and Corenflos intermediate have
a source value for the wall without a row (τ_APG/τ_FPG in CPQS, u_τm in the Corenflos case file), so SPEC's starts
apply to them too. `tools/b1d_rsm_walls_add.py` solves these six rows from them (run list `rsm_walls_add_runs.jsonl`),
`b1d_rsm_join.py --add` joins them, and their results count; earlier ones are printed beside. No row has been solved
with it.

## 15. Second code on the other wall flows (after the run at 7989db2b was launched)

`turbmom_b1d_ssglrr_more_compare.log`: annulus (thin core too), open channel (to Re_b 5e5), the four Couette-Poiseuille
forms (one wall near zero stress) and injection/suction, ten off-row cases, first code against the code written from the
TMR text: largest difference 8.1e-05. The reader entry `tools/b1d_rsm_other.py` now reads that log instead of marking
these flows "single-code". No record and no solver setting is changed by this.

## 16. Sink flow and supersonic channel and pipe: runner, reader, second code (no row solved; part two, `baseline_rsm_part2.md`)

`src/turbmom/b1d_ssglrr_layer_rows.py` is the SPEC section 4 procedure for these flows (two starts, grid pairs, tighter
tolerance, the sink's ambient sequence and doubled domain, finer grids to 3200, held correction by central differences
with the global unknowns bordered in). `tools/b1d_rsm_layers.py` runs it with the same permission, locks and hashes as
the other runners (13 rows, 10 cases, run list `rsm_layers_runs.jsonl`) and reads it; `b1d_rsm_join.py --layers` joins
it. Beside each score: shear-only production for the sink, p + ρR_nn uniform for the supersonic flows.

One solver fault was found off-row and fixed before any row: the sink's step limiter also held a floor under the normal
stresses, which the wall cells of grids of 1600 cells and more sit below. Newton then stopped at a field that was not a
solution there (held correction 1.3e-3). The limiter now keeps the stresses positive only: correction 1e-11, the printed
values unchanged to six figures, laminar and manufactured-solution logs identical.

Second code (`turbmom_b1d_ssglrr_layers_compare.log`, off-row): supersonic channel and pipe 3.2e-7 and 1.1e-7, sink
flow Re_θ 1.6e-6 and H 3.5e-7.

## 17. Residual test and unequal starts (off the rows; no setting changed)

**Residuals** (`turbmom_b1d_ssglrr_residual.log`): every equation's residual at each converged solution, over its own
largest term, grids 100 to 3200: at most 3.6e-8 (Couette-Poiseuille in the CPQS definition at Re 4500, P 0.0041, and a
channel rotating at Ro 1.5). **Correction (judge, `judge/b1d_rsm_failing_parts.md`):** an earlier sentence here read "No false
convergence". It does not follow: the next paragraph of this section itself reports a state that exists on the coarse grid
only, with residual 8e-12, and coarse-grid states with a hole of collapsed turbulence exist for this model off the rows,
most with small residuals. A small residual, held correction or quantity change does not show the right solution. The run
records keep no final fields, so the residual cannot be applied to them without solving again.

**CPQS from unequal starts** (`turbmom_b1d_ssglrr_cpqs_starts.log`). The wall values enter the starting field only.
With the upper value taken from 0.09 down to 0.02 (lower 0.09), both starts converge on 100 to 400 cells to the same
solution as from 0.09/0.09 (differences 1e-12 or less). The tenfold start does so at 0.01 and 0.003 too. The first
start fails on 100 and 200 cells at 0.01 and on 100 to 3200 at 0.003 (each grid tried from the SPEC start, none
converged to continue from). At 0.01 it converges on 400 cells to another state (Re_τ 347.7 against 406.6, residual
8e-12), which carried to 800 and 1600 cells goes over to the common solution: that state exists on the coarse grid only.
So the solution the model has here is reached from other starts; the failure of the first start is the iteration's.
In short, upper values that work from both starts: 0.09, 0.06, 0.04, 0.02; upper values that do not from the first start:
0.01 (only the coarse-grid state, on 400 cells) and 0.003 (nothing); from the tenfold start all of them work.

## 18. Amendment: the grid of the six added cases is graded at each wall by its own value

**The six cases:** the permission check of the session first given them refused its setup step; that session made no
checkout, permission file or solve. They were started 2026-12-22 22:25 UTC on the coordinator's machine, after the
owner's approval.

Decided by the coordinator after the judge's off-row finding, when none of these six cases had been solved from own-wall
starts (the 24-case run from own-wall starts was under way, its values unopened).

**Reason.** The six cases of `tools/b1d_rsm_walls_add.py` (five CPQS rows, Corenflos intermediate) have walls of very
different friction. The choice made then: a grid graded at both walls by one wall's friction velocity is a poor grid for them,
and a failure caused by it would say nothing about the model. The later off-row cases below do not show the grid to be
the cause of the failure.

**Change.** Each wall's grid parameter is g = stretch_for(u_τ,wall Re, n = 200), the same rule as before; the two are
joined by Vinokur's two-sided tanh function, which is the old grid exactly when the walls are equal. The same rule holds
on every grid to 25600. Nothing else changes (`src/turbmom/b1d_ssglrr_graded.py`). An "unconverged" on these rows means
this iteration on this grid.

**What existed when this was decided.** Results of these six rows from equal starts for the two walls existed, unopened:
CPQS in the records of the run at 7989db2b, Corenflos intermediate in the 24-case per-wall run, which was still under
way when this was written. None had been solved from each wall's own start.

**Off the rows** (CPQS definition, Re 4500, P 0.0041, lower wall 0.09; `turbmom_b1d_ssglrr_graded.log`). Three grids:
one-wall (graded by 0.09 at both walls), rms (by the rms of the two, as the 24-case run does; this is the "grid from both
walls" of the judge's first finding, not the two-wall grid of this amendment) and two-wall. Grids of 100 to 3200 cells
on which the first start converges (the tenfold start converges on all of them, on every grid tried):

| upper wall | one-wall | rms | two-wall |
|---|---|---|---|
| 0.003 | none | 200 to 3200 | 100 to 3200 |
| 0.007 | 400 to 3200 | 100 to 3200 | 800 to 3200 |

**The judge's case** (off the rows, Re 9000, wall ratio 0.08; source: the judge's report
`../judge/b1d_baseline_rsm_wall_gate.md`, not in the log above): the first start converges from 800 cells on the one-wall
grid and fails on all of 100 to 3200 on the two-wall grid. So the two-wall grid is neutral, not a cure: it helps one case
and hurts another. On the rms grid the first start also converges more widely at 0.007 (from 100 cells against 800) and
slightly less at 0.003. There is no second grid change. An "unconverged" is worded only as: this iteration on this
grid; off the rows the same start reached the common solution on another grid. Not: the model has no solution, nor: the
row would converge elsewhere.

At every converged solve of the log the largest scaled residual is at most 7.4e-9 and the held correction at most 1.2e-8
(a small shift alone cannot tell a false state; a large correction can). From 800 cells up the one-wall and two-wall
values agree within 7.7e-7 (limit of step 2: 2e-4 and more).

**The weak wall.** In all six rows the weak wall's grid parameter sits at the floor of the rule (0.1, an almost uniform
half), so that wall is finer than y+ 0.4: it is not graded exactly by its own value.

**Two grid rules in one column.** The 24-case run grades both walls by the rms of the two starting values; these six rows
grade each wall by its own. In the 24-case run stronger over weaker wall is 8.7 for Couette-Poiseuille CP3 and 3.1 for
CP2 (the stronger wall's first cell at y+ 0.56 and 0.54 in place of 0.4, the weaker far finer than needed), at most 1.9
elsewhere. The judge accepted it; it counts, and it is not rerun on a regraded grid later.

## 19. Run 1 (52dfa9cf): two parts solved on a second machine

The coordinator ordered run 1's five waiting parts (031 032 035 036 037) onto a free machine. When the order arrived,
031, 032 and 035 had already started on the first machine, so only **036 and 037** moved. The first machine's permission
file for run 1 was removed at 21:58:46 UTC, so its shards cannot start a part (their logs will show 036 and 037 as not
run there). The second machine uses the same commit 52dfa9cf, options, package versions and run list (`rsm_runs.jsonl`,
copied as it stood), each part once. The coordinator then put the move on hold; the second machine had already set up
without a refusal and was solving, and was left running, as ordered for that case. No record was opened.

**Per-wall run (c4559a0f): moved, halted before any start, moved back.** Parts 017 to 023 were given to a further
session at 22:01:10 UTC; it was told to hold and had made no checkout, permission file or solve. The first machine's
permission file for that run had been removed at 22:00:22 (a first removal had named a wrong path) and was put back with
the same contents at 22:01:53, with part 016 still running. The run list showed no start of any part from 017 on. The
parts run on the first machine in their order, each once, at most four processes in all: beside the one-process shard,
`part` calls take the next index as a core gets free (017 from 22:03:10). The shard may log a refusal for a part that is
already running beside it; the part lock and the run list keep any part from being solved twice.

**Two refused launches, both before any solve** (no value or solver status opened to establish it). Per-wall shard,
part 017, between 23:26:08 and 23:27:25 UTC on 2026-12-22: "refused: ssglrr 017 is running in another process" (the
`part` call started at 22:03:10 held the lock). Run 1 shard 2/4, part 037, 23:11:43 UTC: "refused: frozen rows are not
solved without the permission of the launch (.b1d_scored_run.json: FileNotFoundError)" (that part ran on the second
machine). Neither has an attempt number or a "failed" event in the run list.

**The six added cases' records** were written on the coordinator's machine at 3aac98e3 (6 of 6, each attempt 1, no
failed event) and taken from 80acade: `rsm_walls_add/` and `rsm_walls_add_runs.jsonl`. Seal, run-list record hashes and
source hashes checked here without opening a record's values.

**A machine fault killed run 1 part 032** (the container restarted about 01:30 UTC on 2026-12-23, 3 h 25 min into the
solve; no record). On the coordinator's standing order it is in the run list as "failed", fault true, and the same
command was restarted at 52dfa9cf as attempt 2, alone, with run 1's permission file put back with its original contents
(removed again when the part is written). The per-wall run was already complete and pushed.

**Standby copy of part 032:** one standby start on the coordinator's machine stopped without a record at about 01:35 UTC
on 2026-12-23; none since. Attempt 2 on this machine is the only copy. The cause of the restart at about 01:22 UTC is not
established.

## 20. Sign of omega^(-1/2) and of k (before any value was read)

The solvers' omega variable is S = omega^(-1/2), used as max(|S|, 1e-30): a state with S through zero would be hidden,
not seen. It cannot arise here, by construction, at any node of any accepted or check solve:

| path that makes or moves a state | why S > 0 and each normal stress > 0 (so k > 0) |
|---|---|
| starting fields (one-wall, own-wall, sink, supersonic) | k = u_tau^2/0.3, falling as d^2 to a wall (d > 0 at every node), or a positive ambient value; omega a maximum including 6 nu/(beta d^2) > 0 |
| Newton step and pseudo-time march, wall flows (`Solver._limit`; the graded grid and the Cheng flow use it unchanged) | S kept in 0.5 to 2 times its previous value; each normal stress at least 0.2 times its previous value |
| the same, sink and supersonic (`Sink.limit`, `Compressible.limit`) | the same two rules |
| move to a finer grid or new domain (`interpolate`, `_move`, `sink_move`) | linear interpolation of positive values; below the first node a positive fraction of it (a wall's zero is at the wall face, not a node) |
| tighter tolerance, doubled domain, finer grids, sink ambient steps | the solves above, started from the states above |

A state with a non-finite entry is rejected (Newton) or ends the march with the previous state. **One state is not a
solve:** the held-row correction evaluates the outputs at q + J^-1 R without the limiter, only when that correction
exceeds 1e-5 and only to measure how far the quantity would move; the wall quantities do not use S.

Test off the rows (`validation/turbmom_b1d_ssglrr_positivity.log`, which since keeps only the counts of non-positive
values; the other figures here are the AVX-512 run of 19f3f57f and depend on the processor; 24 stand-in cases of all five solver variants, both
starts, to 200 cells): no non-positive node value in 15055 states, 164 solves (141 converged). Smallest over converged
solves: S/max S 6.9e-6, k 6.5e-13, normal stress 1.7e-13 (the sink's outer flow, where the ambient k is that small by
design). No sign-only replay of the records is therefore needed.

**What a solve had to pass** (in the publication's fixed text too): the step test of one unlimited Newton step at large
pseudo-time step. No node-by-node residual is part of it; the held-row correction J^-1 R is the only residual-based test.
Node by node, off the rows (`turbmom_b1d_ssglrr_node_residual.log`; the same 24 stand-ins, to 200 cells): at every
converged solve the residual over the size of the terms that move it (|R| / (|J| |q|), unclipped) is at most 1.5e-11 for
the wall flows, 2.5e-9 for the sink and supersonic on AVX-512. This is the script, not a test the row records passed: they keep no states.

On the emulated AVX2 class one **converged solve** of the pipe stand-in (tenfold start, 100 cells) is a false state: lambda 0.00926 against 0.02082. It is not an accepted value: the accepted pair is 200 and 400 cells, from both starts. Its node residual of 3.7e-1 is in symmetry-zero components and does not show the fault, since the correct 200-cell state has 2.4e-2 there. In the other equations it is 1.4e-6, and it falls to 1e-11 on solving further with the value unchanged. On AVX-512 the annulus stand-in has false states on 100 cells with residuals of 5e-15 or less. This figure measures how well the discrete equations are solved, not whether the state is right.

## 21. Saved progress for a repeated part (nothing of 52dfa9cf changes)

`tools/b1d_rsm_saved.py` wraps `solve` and `march` of the checkout's solvers from outside: each finished solve and its
driving value go to disk, and a restarted `part` takes them up again. The record names the file and its hash
(`provenance.saved_progress`). Log `validation/turbmom_b1d_ssglrr_saved.log`, off the rows (rotating pipe, channel,
compressible channel): killed with SIGKILL, inside or between solves, and resumed equals uninterrupted, byte for byte,
6 of 6. (2026-12-23: the proof missed its timed kill once on a busy CI runner. The repair changes only when that kill comes,
now as a chosen solve is under way; what is compared and what must hold are the same, and `tools/b1d_rsm_saved.py` is
untouched. Old and new log are both in the git history: 3e88b45a and 56a15df1.) One stand-in part also ran through the wrapper in the checkout of 52dfa9cf. **Nothing is saved inside a solve**:
one Newton step on 25600 cells takes about 3 s, so a solve of the row procedure (200 steps, or 600 of the march) costs
at most about half an hour of repeated work. It is used only if part 032 is lost again.

## 22. Residual replay of the written parts (stated before the first part)

Ordered by the coordinator. Every written part (run 1, run 2, per-wall, the six added, and the sink and supersonic run)
is solved again at the commit its record names (`tools/b1d_rsm_replay.py`; own checkouts, permission files, directory
and list, labelled "residual replay"; a replay cannot replace a record). Listed per part and nothing else
(`rsm_residual_replay.jsonl`): rows identical to the sealed record in every field (yes or no), converged (accepted and
check) solves, largest node residual |R| / (|J| |q|), non-positive omega^(-1/2) or normal-stress node values.
**Limit: a largest node residual above 1e-6 is reported**, as is a part that is not identical. Either changes nothing by
itself.

**Three parts above the line** (all identical to their records): run 1 part 13 (superpipe) and per-wall parts 1 and 4
(annulus). On the coordinator's order the wall rows are not opened until these are explained and it has read it, and
until every part of two hours or less is replayed.

**Reading, fixed before the diagnosis** (`tools/b1d_rsm_replay_why.py`). For each accepted solve with a node residual
above 1e-6: the state is an **artefact of the measure only if both hold**: (1) at the failing nodes |R| is at most 1e-9
of the equation's largest term in its column (the column's largest |J||q|), and (2) the full, unlimited Newton
correction from that state, node by node over the node's own value |dq|/|q| (no floor), is at most 1e-6 for every
variable everywhere. **If (2) fails, the state is not solved at that node**, whatever the size of the term there. For
such a solve the change of the row's quantity on continuing with full Newton steps to 1e-10 is given in percent, no
value.

**Outcome for the three** (`rsm_residual_replay_why.jsonl`). **By the reading fixed above, none of the three is an
artefact of the measure**: in U, R12 and R23 the full Newton correction is 1.0 of the node's own value, so condition (2)
fails on every solve above the line (start 2 only), accepted-pair solves included. Seen in addition, and not part of the
reading: those three components, which symmetry makes zero in these non-rotating flows, are at most 1e-27 (down to
1e-76) of the velocity or the largest normal stress, that is, round-off below any arithmetic meaning, and each failing
equation is one of them. In the other variables the correction is at most 7.8e-13 (superpipe), and at most 2.8e-10 on
every solve the records rest on; above 1e-6 it is only on two checks of per-wall part 1 (R13: 1.9e-4 on 100 cells,
1.5e-6 on 3200). The rows' quantities move by at most 4e-9 percent on continuing with full Newton steps to 1e-10. The
coordinator reads this before anything is opened.

**Ruling on the three** (judge, `judge/b1d_rsm_residual_replay.md`): upheld with limits. The outcome above, **none is an
artefact by the first reading**, stands as the first outcome. **The change of reading below was written after the numbers
had been seen.** Copied verbatim from the ruling:

> **Symmetry-zero components.** These are fixed by the case's inputs, never by a computed value:
> - plane flows with no spanwise wall velocity: U_z, R_xz, R_yz;
> - cylindrical flows with no frame rotation, no azimuthal drive and no azimuthal wall velocity: U_θ, R_rθ, R_θz;
> - cylindrical flows with no axial drive and no axial wall velocity: U_z, R_rz, R_θz;
> - every other case, the rotating pipe included, and the sink and supersonic solvers: none.
>
> For these components, on every converged solve of every part, the node-residual and Newton-correction tests are replaced by one test: their largest absolute value is at most 1e-12 of the largest velocity (for a velocity) or of the largest normal stress (for a stress). A larger value means "not solved, or symmetry broken"; the part is then reported and judged. Every other component keeps the 1e-6 line and, above it, both conditions of the first reading, unchanged.

By it the three parts pass on the committed numbers: every failing equation is U_θ, R_rθ or R_θz, and the largest size of
such a component is 1.3e-27 of its family. Parts at or below 1e-6 pass under either reading (their figure covered all
components). The replay tool applies the wording from here on, by the case's inputs.

**What follows from a failure** (fixed before the remaining parts were in): a part that is not identical to its record,
has a non-positive node or fails the reading makes its rows "pending the judge"; it is not solved again with other
settings, and family and total counts are withdrawn until the ruling.

**The five long parts**, which may follow the opening; on publication their rows carry "node-by-node replay pending":

| run | part | recorded time |
|---|---|---|
| per-wall | 017 | 3.17 h |
| per-wall | 016 | 3.62 h |
| run 1 | 027 | 3.71 h |
| run 1 | 028 | 3.71 h |
| run 1 | 033 | 4.93 h |

None of the added parts is long. The two per-wall ones are being replayed now, beside the rest. Run 1 part 032, still
being solved, has run longer than two hours as well and is named with them when it is written.

**What the residual figure leaves out:** nodes whose terms |J||q| are below 1e-12 of the column's largest (the size
filter). The "check" solves of the diagnosis include the tenfold tighter one, whose value the record stores.

**Two parts fail the ruled reading** (found when the parts above the line under the earlier, stricter figure were
measured again with the wording; `rsm_residual_replay.jsonl`, a later line for a part supersedes an earlier one). Both
on 100 cells, one node residual above 1e-6, |R| below 1e-9 of the column, but the Newton correction above 1e-6 in
components that symmetry does not make zero:

| part | rows | solve | residual | largest dq/q, not symmetry zero | quantity moves |
|---|---|---|---|---|---|
| run 1 029 | `rotating_pipe.lambda.Re0_3020.16.N0.25.case31` | a check (start 2; the accepted pair is 200, 400) | 1.2e-6 (R13, node 88) | 4.2e-4 (R23; also U, R12, R13 at the last nodes) | 4.6e-13 % |
| per-wall 008 | `cp_kkh.Retau_fixed.CP3`, `cp_kkh.Retau_moving.CP3` | start 1 on 100 cells, **not** in the accepted pair (corrected, note below) | 2.6e-6 (R33, node 56) | 3.9e-6 (R12, node 56) | 8e-13 % |

(The listed dq/q of per-wall 008 also shows 1.0 in U_z, R_xz, R_yz: those are its symmetry-zero components, which have
their own test, passed.) **By the rule fixed before: these three rows are "pending the judge", neither part is solved
again, and family and total counts are withdrawn until the ruling.** (Ruled since: they stand, section 23.)

**Correction (audit):** this section first said that per-wall 008's failing solve was in the accepted grids. It is not:
start 1's accepted pairs are 400 and 800 cells (fixed wall) and 800 and 1600 (moving wall); the failing solve is on 100.
The error was in the diagnosis tool's `accepted_pair_cells`, a union over rows and starts.

**A third part fails it: sink and supersonic run, part 007** (`sink_flow.H.K1.5e-06`, `sink_flow.Re_theta.K1.5e-06`;
identical to its record). One solve above the line, **in the accepted grids** (200 cells, start 2): one node (178),
residual up to 1.7e-5 (R33; also R11, R12, R22), |R| at most 1.4e-16 of the column, dq/q up to 4.5e-5 (R33). The
quantities move by at most 4.4e-14 %. Same consequence: both rows "pending the judge", not solved again. The diagnosis
tool was extended to this solver after the part was seen above the line (same reading, central differences).

## 23. The check for false coarse-grid states, over every row (frozen before it is run on any sealed record)

The judge (`judge/b1d_rsm_failing_parts.md`) did **not** uphold CP3 and the sink rows as resting on solved states: off the
rows such signatures belong to converged but false coarse-grid states. The ruling of section 22 on the first three parts
holds in the residual sense only, and passing the residual reading does not clear a part of holes. `tools/b1d_rsm_holes.py`
(tested on invented records, `tests/test_b1d_rsm_holes.py`) applies the judge's question 3, verbatim:

> It changes no threshold and uses only what SPEC section 4 already records. For each row, print yes or no, without values:
> - (a) both starts have an accepted pair, and their values agree within the step-2 limit;
> - (b) neither start carries "finer grid moved more than the limit" or "finer grid failed", with grids up to 3200.
>
> Then:
> - **(a) and (b) both yes:** the row stands with its SPEC status, even if a coarser solve fails the residual reading, provided |R| is at most 1e-9 of the column and the failing solve is not on the finest grid. The failure stays listed. No new ruling is needed.
> - **(a) no:** SPEC's own status applies ("not unique", "unconverged" or "laminar"). The row is named as possibly a coarse-grid state, and is not described as the model having two solutions.
> - **(a) yes, (b) no:** comes to me without values.
> - **A failure on the finest grid, |R| above 1e-9 of the column, a non-positive node, or a record not reproduced:** comes to me.
> - **An accepted pair already ending at 3200 or finer:** say that no finer grid tests it.

A row whose part also waits for its replay is checked by (a) and (b) now and by the residual rows when the replay is in.
It cannot exclude a false state shared by both starts on every grid to 3200.

**A fourth part is above the line: sink run, part 008** (`sink_flow.H/Re_theta.K2.5e-06`; identical to its record): two
solves of start 2 on 200 cells, one or two nodes (178, 179), residual at most 2.9e-6, |R| at most 4.5e-18 of the column,
dq/q up to 2.7 at node 180; quantities move by at most 6.7e-14 %.

**Outcome of the check** (`rsm_holes_check.txt`, run after 55bb7aab; 153 record rows of the records then written and
replayed or not; a row solved in two runs appears once for each): **stands 143; SPEC status applies, possibly a
coarse-grid state, 10** (run 1 5, per-wall 4, added 1); **to the judge: none.** The rows of the failing parts (CP3 two,
rotating pipe one, sink four) all have (a) and (b) yes and no failure on the finest grid or with |R| above 1e-9, so they
**stand** with their SPEC status; the failures stay listed. One record row has an accepted pair ending at 3200 or finer,
which no finer grid tests. Run 1 part 032 goes through the same check when it is written.

**Part 032** (`rotating_pipe.lambda.Re0_3020.16.N2.case34`, attempt 2, 4.32 h) is written and run 1 sealed (39 of 39,
`rsm_run1/`). The frozen check: (a) no, (b) yes, so **SPEC status applies (possibly a coarse-grid state)**. Its replay is
a long one and starts after the opening. All parts of two hours or less are replayed; the six long ones (run 1 027, 028,
032, 033; per-wall 016, 017) are pending.

**The status of a solve on a given grid can depend on the processor** (CI and replays on the AVX2 class,
`nightly_drift.md`): in the off-row CPQS studies of sections 17 and 18 a start and grid that fail on AVX-512 converge on
AVX2 and the reverse, for instance `cp_cpqs` walls 0.09/0.003, first start, 3200 cells. The logs named there are the
AVX-512 ones; class references stand beside them. The row records were made on AVX-512 machines.

## 11. Further disclosure

While reading Yin's section 4.3 for the value at Re_b 31600 without rotation, a sentence was on screen that gives the
friction-velocity ratio on the unstable wall at Ro 0.45 (a benchmark input) for two other models and for the DNS. It was
not used: no choice on this page or in the code depends on it, and the code was already solved and checked.
