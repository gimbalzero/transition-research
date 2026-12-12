# Plan: a claim-grade torque reference table for 2-D closures (draft for the discriminator and the judge)

Line `cleanslate`, 2026-12-12. This is a reservation-style plan, written at the coordinator's request after the
eighth strategy review. **Nothing in it has been run on DNS data.** It becomes a reservation only after the
discriminator (DESIGN) and the judge (GATE) have seen it. The tool it builds on is `torque_score/` (carried fact 37),
and its numerics are validated (`torque_score/validate.log`, v4 PASS). Prior art: Perot & Moin (1996) and Perot
(1999) for the torque as a closure quantity, rated N1. Using it as an a-priori score of published closures was not
found in that search.

## 0. Claim to be established

For named published 2-D closures with their authors' constants, evaluated a priori on fixed DNS mean fields of two
separated-flow geometries, the table gives:
- the error E in the cell-integrated turbulent torque T (= ∇²ψ₃, Perot & Moin eq. 7);
- the error E_N in its normal-stress part.

Each is given per region and set against a **measured noise floor of the DNS torque itself**. The deliverable is
the table with its bands. It is not a ranking claim beyond what the bands separate.

## 1. Closures and what "a priori on a fixed mean field" means for each

Two evaluation modes, each defined once and applied to every closure that admits it:
- **(F) Frozen-flow transport.** The closure's own transported scalars are solved to steady state with the mean
  velocity fixed at the DNS field, interpolated to the solver grid. Boundary conditions are those of the existing
  solver. The momentum equations are not solved. The closure's stress is then evaluated from its scalars and the DNS
  mean gradients. This is the standard a-priori meaning for a transport closure. It tests the constitutive relation
  together with the scalars that closure would produce on the right mean flow.
- **(O) Oracle inputs.** The closure's constitutive relation is evaluated with its scalar inputs taken from the DNS:
  k from the DNS, and ω = ε/(β\*k) with the closure's own β\*. This tests the constitutive relation alone. It is
  possible only where the DNS supplies k and ε (Xiao: uu, vv, ww, diss; Coleman: uu, vv, ww and the dissipation
  identity ν⟨ω'ω'⟩ that carried fact 26 notes).

| Closure | Source and constants | Modes | Extra fields needed |
|---|---|---|---|
| Spalart-Allmaras, "SA-noft2", TMR note 1(c) | Spalart & Allmaras (1994); constants of `src/turbmom/sa.py`, as in `rans2d.SA` / `rans2d_curv.SA` | F only (ν̃ has no DNS counterpart) | wall distance (existing); DNS U, V on the solver grid |
| k-ω 2006 | Wilcox (2006); constants of `komega.W06`, C_lim = 7/8, f_β = 1 in 2-D; `rans2d_curv.KOmega2006` | F and O | F: as SA. O: DNS k and ε |
| Explicit algebraic stress model | Wallin & Johansson (2000), J. Fluid Mech. 403, 89-132, with its published k-ω coupling and constants, in the 2-D closed form of the anisotropy. The 2-D form gives N = R₁₁ − R₂₂ independently of R₁₂, which is the point of including it | O (DNS k, ε); F if its k-ω companion is implemented, otherwise O only | DNS k, ε; mean strain and rotation (existing) |
| Boussinesq oracle (reference row) | `torque_score.boussinesq_oracle`, ν_t from the DNS's own R₁₂ and strain, mask 0.1 | (oracle by construction) | none |

All Boussinesq closures (SA, k-ω) give N = −4ν_t U,x. Their N-grade therefore tests the alignment assumption (A19)
at their own ν_t. Their T-grade tests ν_t level and alignment together.

**New code**, all in this line's directory until reviewed, with defaults of the existing solvers unchanged:
1. A frozen-flow driver that calls the solvers' existing `step` methods for the turbulence scalars only, with the
   velocity fixed. It is validated on a manufactured case: a laminar-like frozen field with an analytic ν̃ steady
   state is not available, so instead the frozen solve on a converged RANS field must return that RANS run's own
   scalars to within 1%.
2. An EARSM constitutive function (O mode), validated by reproducing the published homogeneous-shear anisotropies of
   Wallin & Johansson (their table or figure values, cited) to within 1%.
3. Interpolation of the DNS mean field to each solver grid. It is validated by interpolating back and comparing at
   the DNS points.

## 2. Two geometries

1. **Periodic hills, Xiao et al. (2020), 29 DNS at Re_H 5600.**
   - The torque cells use the committed columns (`data/periodic_hills_parameterized_xiao2020`).
   - Mode F needs the **full 2-D mean field** on the hill domain. It is in the gitignored source zip
     (`data/sources/periodic_hills_xiao2020/dns29.zip`, 1.21 GB, sha256 recorded in the data README), which is not in
     this container.
   - Plan: fetch it by the README's recorded URL, check the sha256, and extract only the cases used. The first stage
     uses the 3 cases nearest the standard hill (α = 1.0, L_y 3.036), to keep disk use bounded; all 29 only if
     stage 1 is stable.
2. **Flat-plate separation bubbles, Coleman, Rumsey & Spalart (2018), cases A, B and C.**
   - The committed columns are 121 stations at Δx ≈ 0.05 Y over x/Y −4…2, on a shared y grid with P (B, C). They
     cover **upstream, bubble and recovery**; the recovery is not covered by the hills.
   - **Loader needed:** a wrapper from `read_crs.columns(case)` to the `torque_score` column schema (x, y, U, V, uu,
     vv, uv), plus a **region rule for this geometry**. The hill rule (the lower half of the column up to the U
     maximum) does not apply under a transpiration boundary. The rule for the bubbles uses mean velocity and geometry
     only:
     - the layer is 0 < y ≤ δ₉₉.₅(x) from the surface file (generalised velocity, CRS eq. 3.1);
     - regions are upstream, recirculation (U < 0 at the cell centre), separated shear layer (U ≥ 0, x inside the
       bubble) and recovery, with the bubble ends from the C_f zeros as in T12.
   - **Cell size** scales with the layer: cells are δ/5 tall, one δ₉₉.₅ at the cell's x, and x-edges are 2 stations
     apart (≈ 0.1 Y).
   - Mode F needs the full field (gitignored zip, case C 82 MB, URL and sha256 in the data README) and the
     transpiration top boundary in `rans2d` (an INLET/OUTLET side with the prescribed V(x)). It needs checking that
     `rans2d` takes a prescribed normal velocity on the top side; if not, this is new solver code and is flagged for
     the judge.

## 3. Bands, resolutions and the noise estimate

- **Noise floor of the DNS torque, closure-free (new).**
  - For a steady 2-D mean flow, curl of the mean momentum equation gives exactly T = U·∇Ω − ν∇²Ω, with
    Ω = V,x − U,y.
  - Its cell integral is a boundary flux, ∬T dA = ∮(ΩU − ν∇Ω)·n ds, which needs only U and V. The pressure drops
    out.
  - Computing ∬T dA from the stresses (the tool) and from the mean vorticity flux (this identity) on the same cells
    gives E_noise = rms(I_T,stress − I_T,vort)/rms(I_T,stress) per region and geometry.
  - This measures together the DNS's sampling noise, its averaging inconsistency and the tool's discretisation.
  - It is validated first on the manufactured fields of `torque_score/validate.py`, where it must return
    E_noise ≤ 0.05.
  - For Coleman B and C, the x- and y-momentum residuals with P give a second, independent check.
- **Bands.**
  - A closure's E (and E_N) is reported with E_noise beside it.
  - A closure counts as **resolved** in a region only if E ≥ 2 E_noise. Below that it is reported as "within the
    data's noise".
  - Two closures are **distinguished** only if their E differ by more than 2 E_noise.
  - The screen lines 0.30 and 0.70 of the tool are kept for the per-closure grade.
  - All of these numbers are frozen before any closure is run on DNS data.
- **Two resolutions.**
  - The tool's resolution variants: x-derivatives from j ± 2, every other y point, grade agreement.
  - For mode F, the frozen-flow solve on two solver grids (the existing grid and one refined ×1.5 in each
    direction). The closure's I_T must agree within 2% between the two, per the project rule, or that row is not
    reported.
- **Coverage.** At least 80% of cells scored, or the row is "low coverage" (tool rule).
- **Replay.** Every row has a committed script and log reproduced by `tools/verify_logs.py`, as required for any
  number that leaves the sketch lane.

## 4. What would be worth stating, and what would be a null

**Worth stating:**
1. **The table itself.** Per closure, geometry and region: E, E_N and coverage, with E_noise and the grid check.
2. **Recirculation, and the source of the torque error.** If SA and k-ω (mode F) are resolved (E ≥ 2 E_noise), say
   whether their torque error there is carried mainly by N (E_N large with R₁₂ close) or by ν_t level. The tool's
   two grades separate these.
3. **What an explicit algebraic N buys.** If the EARSM's N-grade differs from the Boussinesq closures' by more than
   2 E_noise in the recirculation, that is a measured statement about the N-R₁₂ relation. It is the part A36 and A37
   say no parallel row tests.
4. **Geometry dependence.** Whether hill and bubble give the same ordering of closures. If they do not, the ordering
   is not a property of the closures alone.

**Null outcomes, any of which is reported as such:**
- E_noise ≥ 0.3 in a region: the DNS torque cannot grade any closure there.
- All closures within 2 E_noise of each other in every region: the table does not separate them.
- The mode-F grid check fails (> 2%) or coverage < 80% for a closure: no row for it.
- The two geometries disagree on the ordering, and neither has resolved separations: no geometry-free statement.

**Never stated:** "closure X is right for separated flow" (a good torque score is necessary, not sufficient, as
limit 6 of the tool's README says), or any number from mode O presented as the closure's prediction.

## 3b. Which derivative orders the committed hill columns support (coordinator, 20:50 UTC)

Layout facts (the data README and loader; no values):
- Columns are about 0.21 H apart in x and sit on a shared Cartesian y grid with Δy ≈ 0.007 H.
- y-derivatives of first and second order are well resolved.
- x-derivatives use three-point non-uniform stencils over about 0.42 H.

What each path needs:
- **Stress path (the tool).** Corner values of N (order 0), R₁₂,y (order 1 in y) and R₁₂,x (order 1 in x). The
  validated floor is E ≈ 0.01-0.04; F_x reads 5-14% low in sharp layers.
- **Vorticity path, convective flux ∮ΩU·n ds.** It needs Ω = V,x − U,y on the cell boundary: one x-derivative (V,x)
  and one y-derivative. This is the same order as the stress path, and it is supported.
- **Vorticity path, viscous flux ∮ν∇Ω·n ds.** It needs Ω,x on vertical edges (V,xx and U,xy) and Ω,y on horizontal
  edges (V,xy and U,yy).
  - V,xx and V,xy are second- and mixed-order x-derivatives on three columns 0.42 H wide. **The committed columns
    support these only coarsely.**
  - They are weighted by ν = 1/Re_H = 1.8 × 10⁻⁴.
  - Rule, frozen with stage 1: the viscous share of each cell's vorticity-flux torque is computed and reported. Cells
    where it exceeds 10% of the convective flux are excluded from E_noise, and the coverage after that exclusion is
    reported.
  - The manufactured validation includes the viscous term at ν = 1/5600, and the sharp layer a = 8, so the coarse
    second x-derivative is tested where it matters.
- **Mode O, dissipation: check done on paper (2026-12-12, sources only, no values read). The definition is NOT
  established.**
  - The committed column is source variable index 6 (`make_derived.py`: columns `[2, 3, 8, 9, 10, 11, 6]` → U, V,
    uu, vv, ww, uv, "dissipation").
  - The NASA TMR page for the dataset (https://tmbwg.github.io/turbmodels/Other_DNS_Data/parameterized_periodic_hills.html,
    read 2026-12-12) lists the 15 variables as x, y, u_mean, v_mean, w_mean, p_mean, **dissipation_mean**,
    vorticity_mean, uu, vv, ww, uv, uw, vw, pp. It describes them only as "mean velocity, pressure, dissipation, and
    vorticity fields". It gives no definition, sign or normalisation.
  - The paper (Xiao, Wu, Laizet & Duan 2020; arXiv:1910.01264, read for this question) does not define the field
    either; its uses of "dissipation" concern RANS models.
  - So whether the column is the k-dissipation ε = ν⟨∂u_i/∂x_j ∂u_i/∂x_j⟩, the pseudo-dissipation, or another
    quantity, and in which units (H, U_b presumably), is not stated by the source.
  - **Consequence: mode O on the hills is removed from stage 1.** It returns only if the definition is obtained from
    the dataset's authors or its GitHub repository (xiaoh/para-database-for-PIML, which has no LICENSE), or is fixed
    by a frozen consistency test agreed with the judge.
  - The full source files also carry p_mean, which is not in the committed columns. Stage 2's full-field fetch
    would therefore allow a momentum-residual check on the hills as well.

## 5. Order of work, each step frozen and sent before it runs

**Staging (coordinator, 20:50 UTC).** The first reservation holds only work that needs no new solver code and no
large download.

*Stage 1, reservation 1 (Result 108):*
1. The vorticity-flux noise identity in the tool's numerics, validated on the existing manufactured fields: E_noise
   ≤ 0.05 at a = 3 and 8, with the viscous term at ν = 1/5600.
2. E_noise per region on the committed hill columns, all 29 cases. These are columns, so no download is needed.
3. ~~Mode O on the hill columns~~: **removed** because the dissipation column's definition is not established (§3b).
   What stays is the EARSM constitutive function and its validation against Wallin & Johansson's published
   homogeneous-shear values, built so that mode O can run once a defined ε exists.
4. The Coleman loader and region rule with manufactured-column validation, and E_noise on the committed Coleman B
   and C columns. These are committed, so no download is needed. Mode O for Coleman only if a dissipation field is
   committed; otherwise it is deferred.
5. The stage-1 table: E_noise per region and geometry, with coverage. Stage 1 therefore answers one question: can
   the committed DNS torque grade a closure at all, and where?

*Stage 2, a second reservation, only if stage 1 is not null* (E_noise < 0.3 in at least one region and geometry):
the full-field fetch, the frozen-flow driver, the transpiration boundary if needed, mode F for SA and k-ω on two
grids, and the full table, then judge AUDIT.
