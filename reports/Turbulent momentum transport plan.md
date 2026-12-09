# Turbulent momentum transport: plan and evidence trail (living document)

**Goal.** Find a physical principle that predicts how turbulent eddies carry momentum from the geometry, the fluid properties and the forcing. It should predict the mean velocity profile and the wall drag at new Reynolds numbers and in new geometries, with no retuning. Start with channel flow, then test pipe, Couette and boundary layers, then jets. State where it stops being reliable.

## Current state (read this first)

**The principle in code:** `src/turbmom/principle.py`, with one set of constants. The full scorecard is `validation/turbmom_scorecard.log`, and the adverse-pressure-gradient boundary layers are in `validation/turbmom_apg_bl_localdamp.log`.

    l+ = κ y+ (1 − e^(−y+√τ/A)) · min( τ^p (r/R)^q ,  1 − y/(c δ_edge) ),   ν_t+ = l+² |dU+/dy+|

Constants: κ = 0.401, A = 25.2, p = 0.639 (channel); q = 0.35 (one pipe case); c = 1.12 (one boundary-layer station).

| Flow (Re range) | Drag error, constants frozen |
|---|---|
| Channel 550–4179 | −1.7% to +0.6% |
| Open channel 541–6010 | +0.4% to +1.5% |
| Pipe 496–12055 | +0.1% to +1.9% |
| Couette 170–1975 | −2.7% to −7.0% |
| Zero-pressure-gradient boundary layer, Re_θ 1007–4061 (marched) | −5.2% to +1.4% |
| Adverse-pressure-gradient boundary layers, β up to 4.5 (marched, x ≥ 1200) | −6.2% to +6.5% (SA: −10% to +0.3%) |
| Re_τ ≈ 180 channel / open channel | +10% / +3.5% (channel read at the header Re_τ; on its own grid, Re_τ 186.3, it is +1.7%, Result 37) |
| Supersonic channel and pipe, M 1.5–3, Re_τ* ≥ 335 (temperature predicted too) | −3.3% to +1.5%; at Re_τ* ≈ 145: +8% to +14% (cause and a one-constant option, not default: Result 42) |
| Square duct, Re*_τ 227–1055 | −2.9% to −9.2% (the DNS eddy viscosity without secondary flow: −7%) |
| Curved channel, r_c/H 6–40.5, Re_b ≥ 20000: total drag | −2.0% to +4.8% |
| Curved channel, split between the walls (no curvature term) | convex +13% to +68%, concave −1% to −17%: **outside the reliable range** |
| Rotating pipe, β frozen from the curved channel | N ≤ 0.5: −1% to −15%; N ≥ 1: −14% to −83% (drag reduction over-predicted) |
| Curved channel, with one Richardson curvature factor (β fitted on one case) | r_c/H ≥ 6, Re_b ≥ 20000: −6% to +13%; r_c/H = 3 and Re_b = 10000 still fail |

**Free shear flows (Result 18):** mixing layer and wake predicted; jets (free and wall) spread 19–65% too fast.

**Square duct (Result 19):** drag −3% to −9% (Re*_τ 227–1055); the error is the missing secondary flow (the DNS's own eddy viscosity gives −7%).

**Not yet tested:** curvature between channel and pipe (annulus). Rough walls: fully rough predicted given k_s (+4%, Result 39); the transitional roughness function is not.

**Where it is reliable (Results 17–21; figure `reports/figures/turbmom_reliability_map.png`):**
- **Reliable, constants frozen:** wall-bounded flows without streamline curvature (channel, open channel, pipe, Couette, zero- and adverse-pressure-gradient boundary layers, total drag of curved channels, square duct up to its secondary-flow limit), plus mixing layers and small-deficit wakes.
- **Over-mixed:** self-driven jets. Spreading is too fast by 65% (plane jet), 22% (round jet) and 19–31% (wall jet).
- **Needs a third input:** streamline curvature or rotation. The one-constant Bradshaw-Richardson law works only for mild curvature and weak swirl (N ≤ 0.5). No single local function of Ri fits both curved channels and rotating pipes (Result 21).
- **Outside any isotropic eddy viscosity:** the square duct's secondary flow (−7% to −9% in drag) and the true swirl profile of rotating pipes.
- **Definition sharpened:** τ is the stress set by the forcing, not (1+ν_t)|∂U/∂y| (Result 19).

## Framing

For a fully developed parallel flow, the mean momentum balance gives one exact equation:

    dU+/dy+ - <uv>+ = tau(eta),   tau = 1 - eta (channel, pipe),  1 (Couette)

**What must be predicted.** The only unknown is how the Reynolds shear stress relates to the mean flow. "The smallest set of flow quantities" therefore means the fewest local or global quantities that fix `<uv>+`. The candidates are:
- y+, the wall distance in viscous units;
- y/δ, the distance in outer units;
- τ(η), the local total stress;
- S+, the mean shear;
- the geometry, through τ and the curvature;
- Re_τ.

**How it is tested.** Each candidate closure is trained, if at all, on channel flow only. It is then scored at every Re and in every other geometry, with the constants frozen.

## Code

| File | Role |
|---|---|
| `src/turbmom/data.py` | Loads DNS mean profiles in one format (21 profiles, 4 geometries) |
| `src/turbmom/rans1d.py` | Solves the momentum balance for a closure; drag; errors against DNS |
| `src/turbmom/closures.py` | Reference closures, published constants |
| `validation/turbmom_baselines.py` | Scores the reference closures on every profile (`turbmom_baselines.json`) |

## Data in hand (public DNS)

| Geometry | Re_τ | Source |
|---|---|---|
| Channel | 180, 550, 934, 2000, 4179 | Hoyas & Jiménez 2006/08; Lozano-Durán & Jiménez 2014 (torroja.dmt.upm.es) |
| Pipe | 496, 1132, 1972, 3027, 6008, 12055 | Pirozzoli 2024 JFM 989 A5 (CC BY 4.0) |
| Couette | 170, 258, 509, 989 | Pirozzoli, Bernardini & Orlandi 2014 JFM 758 |
| Couette | 1033, 1975 | Hoyas & Oberlack 2024 JFM 987 R9 (www.fdy.tu-darmstadt.de) |
| Zero-pressure-gradient boundary layer | 252–1270 (Re_θ 677–4061) | Schlatter & Örlü 2010 JFM 659 (www.mech.kth.se/~pschlatt/DATA) |
| Open channel (wall + free-slip surface) | 181, 541, 994, 1996, 3009, 6010 | Pirozzoli 2023 (newton.dma.uniroma1.it/open_channel, CC BY 4.0) |
| Streamwise-curved channel | Re_b 5000–87000, r_c/H 3–40.5 (25 cases) | Porpora, Soldati, Palumbo, Di Mascio & Pirozzoli 2026, AIAA J. (newton.dma.uniroma1.it/curved_channel, CC BY 4.0) |

Check: the momentum-balance residual of every file is below 0.03. Pipe λ and Re_b recomputed from U+ match the values in the file headers.

**Still to get:**
- Boundary layers: Schlatter (KTH), Sillero (UPM).
- Jets: Hussein, Capp & George 1994 tables; any round or planar jet DNS.
- Lee & Moser channel at 5200: the UT Austin host is blocked by this environment's proxy.

## Results (one file per result)

Each result lives in its own file under `reports/turbmom_results/` (`RNN.md`). New results are new files: do not append them here. Sessions follow `reports/turbmom_session_brief.md`; `tools/verify_logs.py` re-runs a validation script and checks it reproduces its `.log` (CI runs it on every pushed branch). Numbers are in order of assignment, not of the evidence trail; read Results 50–55 for the unification work.

- [Result 1: no reference closure transfers across geometries](turbmom_results/R01.md)
- [Result 2: a stress-scaled mixing length, fitted on channel only, transfers to Couette](turbmom_results/R02.md)
- [Result 3: the open channel is predicted with nothing changed](turbmom_results/R03.md)
- [Result 4: the pipe needs one transverse-curvature factor, fixed by a single case](turbmom_results/R04.md)
- [Result 5 (falsification): the stress length fails in the boundary layer](turbmom_results/R05.md)
- [Result 6: Spalart–Allmaras baseline (parallel flows)](turbmom_results/R06.md)
- [Result 7 (diagnostic): the eddy length against the net force on a layer](turbmom_results/R07.md)
- [Result 8 (diagnostic): does the turbulent kinetic energy carry the non-locality?](turbmom_results/R08.md)
- [Result 9: boundary layer marched from Re_θ 677 to 4061](turbmom_results/R09.md)
- [Result 10: Wilcox k–ω baseline (parallel flows)](turbmom_results/R10.md)
- [Result 11: which inputs are needed, by leave-one-geometry-out](turbmom_results/R11.md)
- [Result 12: Couette at twice the Reynolds number (new data, nothing refitted)](turbmom_results/R12.md)
- [Result 13: why the transport models fail Couette, and one negative test](turbmom_results/R13.md)
- [Result 14: eddy memory (lag) brings the local law to the boundary layer](turbmom_results/R14.md)
- [Result 15: the turbulent-edge cap, and a held-out test on five adverse-pressure-gradient boundary layers](turbmom_results/R15.md)
- [Result 16: near-wall damping in local-stress units](turbmom_results/R16.md)
- [Result 17: where it stops, streamwise curvature (curved channel)](turbmom_results/R17.md)
- [Result 18: free shear flows (no wall), the wall-free reading of the edge cap](turbmom_results/R18.md)
- [Result 19: square duct, the first two-dimensional cross-section](turbmom_results/R19.md)
- [Result 20: does the curvature term transfer? Pipe rotating about its axis](turbmom_results/R20.md)
- [Result 21 (negative): no single local curvature law fits both curved channels and rotating pipes](turbmom_results/R21.md)
- [Result 22: fluid properties, supersonic cold-wall channels and pipes](turbmom_results/R22.md)
- [Result 23 (diagnostic): the low-Reynolds-number limit is not a simple function of Re_τ](turbmom_results/R23.md)
- [Result 24: profile shapes and the measured eddy length in free shear flows](turbmom_results/R24.md)
- [Result 25: the annulus, transverse curvature of both signs](turbmom_results/R25.md)
- [Result 26: held-out streamline curvature, azimuthal flow between cylinders](turbmom_results/R26.md)
- [Result 27: two axes at once, the supersonic square duct](turbmom_results/R27.md)
- [Result 28 (negative, held out): spanwise-rotating channel](turbmom_results/R28.md)
- [Result 29: searching for the shared rule under rotation and curvature](turbmom_results/R29.md)
- [Result 30: held-out curved channels at new Reynolds numbers and r_c = gap](turbmom_results/R30.md)
- [Result 31: rectangular duct, a held-out cross-section](turbmom_results/R31.md)
- [Result 32: a wall with zero friction (Couette–Poiseuille, held out)](turbmom_results/R32.md)
- [Result 33: wall jet inner layer, where wall ownership stops (held out, LDV)](turbmom_results/R33.md)
- [Result 34 (negative): a rule for when a zero-stress surface stops limiting the eddies](turbmom_results/R34.md)
- [Result 35: imported stress, a non-local ingredient that is exact wherever the neighbour is a mirror image](turbmom_results/R35.md)
- [Result 36 (negative): a stress-region rule for the free-shear eddy length](turbmom_results/R36.md)
- [Result 37: the low-Re failure. Mostly a data-reading error; the real remainder is a stress-gradient effect on the buffer layer that a damping rule cannot isolate](turbmom_results/R37.md)
- [Result 38: one rule for rotation and streamline curvature (stabilised factor + marginal cap), held out](turbmom_results/R38.md)
- [Result 39: rough walls, outer similarity holds, the transitional roughness function does not follow from one constant](turbmom_results/R39.md)
- [Result 40: Couette–Poiseuille with an interior zero-stress plane and friction on both walls (held out)](turbmom_results/R40.md)
- [Result 41 (mostly negative): turbulence history fixes jets as a class, but not the wake/jet ratio](turbmom_results/R41.md)
- [Result 42: the supersonic low-Re error is an intrinsic-compressibility thickening of the stress-gradient buffer layer; a one-constant rule fixes channels and pipes, the blind duct test is mixed](turbmom_results/R42.md)
- [Result 43: the zero-friction Couette–Poiseuille family over six decades of Reynolds number (held out, Cheng et al. 2023)](turbmom_results/R43.md)
- [Result 44: skewed (three-dimensional) Couette–Poiseuille flow, held out (Zhang, Pullin, Cheng & Luo 2024)](turbmom_results/R44.md)
- [Result 45: a fixed-before-solving stress-gradient input for the supersonic duct](turbmom_results/R45.md)
- [Result 46: an effective rotation number for strong convex curvature (a, m frozen)](turbmom_results/R46.md)
- [Result 47: does the plane wake remember its generator? Near-wake marching and the large-eddy reading](turbmom_results/R47.md)
- [Result 48 (negative): H-σ with λ = 9.61 does not keep the boundary layer; history is not one ingredient across boundary layers and jets](turbmom_results/R48.md)
- [Result 49: transitional roughness with a second geometry input (k_rms/k_s) and a sublayer-protrusion switch](turbmom_results/R49.md)
- [Result 50: one transported stress intensity for walls, jets and wakes](turbmom_results/R50.md)
- [Result 51: one invariant for the eddy length across wall flows, jets and wakes, searched in the data](turbmom_results/R51.md)
- [Result 52: walls and turbulent edges as one kind of boundary (one elliptic length rule for wall flows, jets and wakes)](turbmom_results/R52.md)
- [Result 53: the eddy length as a carried field (one transport law for l, walls as the only limiter)](turbmom_results/R53.md)
- [Result 55: the wake target, re-read with the Moser–Rogers–Ewing DNS (data check, no model change)](turbmom_results/R55.md)

## Result 54: engulfment, the carried eddy length handed across the turbulent front

**Question.** Result 53 carried the eddy length l with one growth constant α and walls as the only limiter. It keeps every parallel wall flow, but fluid that crosses a turbulent/non-turbulent interface (TNTI) enters with l = 0 and grows its eddies from nothing, so every TNTI acts as an l → 0 boundary (against Results 24 and 51), the free-shear rates are not grid-converged, and wake/jet stays at 0.47. The owner's candidate principle says the turbulent edge feeds the eddies by **engulfment**: large eddies fold around outer fluid and swallow it, and the swallowed fluid joins at the eddies' size, not at zero size. Can that one statement, added to Result 53's l/σ system as one term with no new constant, keep every parallel wall flow exactly, keep l finite at turbulent fronts, keep the ZPG layer at its designated calibration, and predict the held-out APG layers and the free shear flows?

### Data

Every data set of Results 50, 52 and 53, unchanged: channels (Hoyas & Jiménez, Lozano-Durán & Jiménez; Re_τ 186 read on its own grid, 550–4179), pipes and open channels (Pirozzoli), plane Couette (Pirozzoli et al.; Hoyas & Oberlack), Couette–Poiseuille (Kuroda, Kasagi & Hirata, CP1–CP3), the Schlatter & Örlü ZPG boundary layer (Re_θ 677–4061), the five Bobke et al. (2017) APG layers (held out), and the measured free-shear spreading rates (plane jet 0.10–0.11, round jet 0.086–0.102, plane wake 0.07–0.10 with wake/jet 0.71–0.98, mixing layer 0.06–0.11, wall jet 0.073–0.081 with y_m/y½ 0.13–0.17), plus Result 24/51's measured eddy lengths at the edge (plane jet l ≈ 0.2 y½ in the core, about half of that at the 1% point; ν_t flat to the interface in free flows). Script `validation/turbmom_unify_engulf.py` (log and json alongside); code: option `engulf=True` of `closure="carried"` in `src/turbmom/sigma.py` (every default unchanged). The principle and k–ω 2006 columns are read from `validation/turbmom_unify_sigma.json`, Result 52 from `validation/turbmom_unify_boundary.log`, Result 53 from `validation/turbmom_unify_length.json`.

### Rule fixed before solving (this subsection was committed before any free-shear or APG case was solved with it)

**Result 53's two equations, plus one engulfment term E in the l equation; nothing else changes.**

    u ∂σ/∂x + v ∂σ/∂y = l √σ S² − σ^{3/2}/l + (1/m) ∂/∂y( m C l √σ ∂σ/∂y )                     (Result 50/53, unchanged)
    u ∂l/∂x + (v + v_σ) ∂l/∂y = α √σ (1 − l/l_w) + E                                          (Result 53 + E)
    E = (√σ_e / l_e) (l_e − l)   in non-turbulent fluid (σ = 0) that a turbulent eddy reaches;  E = 0 elsewhere
    l_e = max { l(y′) : σ(y′) > 0,  |y − y′| ≤ l(y′)/κ }   (the largest eddy that reaches y);  σ_e = σ at that eddy
    ν_t = l √σ,   l_w = D κ d_w τ̂^p (r/r_w)^q (owning wall; ∞ where no wall owns the point),   v_σ = −2 C l ∂√σ/∂y

In words: an eddy of length l spans l/κ (the wall's own relation, l = κ d for an eddy that spans the distance d to a wall); non-turbulent fluid inside that span is swallowed by the largest such eddy and takes on its size at its turnover rate √σ_e/l_e. Once the fluid is turbulent (σ > 0) it obeys Result 53's equation exactly, so the engulfed fluid carries the front's eddy size across the front instead of zero.

- **Non-turbulent** means σ = 0: numerically σ ≤ 10⁻¹² of the profile maximum (the level of Result 53's denormal guard). Points where the wall length vanishes (l_w = 0: walls, and a zero-stress point of a wall-owned layer) keep Result 53's l = 0 (the wall limit prevails); engulfment does not act there.
- **No new constant.** The span l/κ is the wall relation that already defines κ; the rate √σ/l is the turnover already in the σ equation's dissipation σ^{3/2}/l with unit coefficient; the target is the engulfing eddy's own l. The only fitted constant beyond Result 53's frozen set is **α, re-fixed on the same designated case by the same procedure**: the ZPG boundary layer at Re_θ = 2001, marched from Re_θ 677 with the DNS inflow (σ₀ = −u′v′, l₀ = the DNS mixing length, both zero beyond 1.3δ₉₉), dx = 0.02 of the integral width; α by regula falsi/bisection so that the marched C_f at Re_θ 2001 equals the DNS (the closest α in [0.01, 1] if none does). κ 0.401, A 25.2, p 0.639, q 0.352 and C = 0.1 stay frozen.
- **Boundary conditions:** Result 53's, unchanged (walls σ = l = 0; symmetry planes zero σ flux, l by upwinding; free streams σ = l = 0 at the domain edge, which is outside every eddy's span).

**How each flow reduces.**
- *Every parallel wall flow* (channel, pipe, open channel, Couette, Couette–Poiseuille): σ > 0 at every interior point except where l_w = 0, so there is no non-turbulent fluid and no front. E ≡ 0, and the solution is Result 53's **bit for bit** (to be verified: maximum difference zero). This is requirement (1): engulfment is inactive without a turbulent front.
- *Free shear* (l_w = ∞): outer fluid that comes within the span of the jet's or wake's largest eddies takes their size before the σ front reaches it, so l at the front is the interior large-eddy size, and the σ front then advances at the finite speed 2Cl|∂√σ/∂y| instead of stalling with l. Requirement (2).
- *Boundary layers:* the same term acts above the layer's σ front. There the stress has fallen to zero, so l_w → 0, and once the engulfed fluid becomes turbulent the wall-length relaxation α√σ(1 − l/l_w) pulls its l back to l_w at the fast rate α√σ/l_w. The engulfed size is therefore felt only through the front's speed and the recalibrated α.

**Expectations, stated in advance.**
- Parallel wall flows identical to Result 53 (bit for bit).
- Free shear: l stays finite at the front (Λ = l/y½ at the 1% point at least 0.3 of its maximum, against 0.05–0.1 in Result 53), the turbulent region widens toward the measured 1% point (about 2.3 y½ in the plane jet, 1.03–1.06 in Result 53), every spreading rate rises above Result 53's fine-grid value, and the similarity solutions become grid-converged because the length no longer falls to zero at a sharp front. Nothing in the term separates a wake from a jet beyond what Result 53 already has, so wake/jet is expected to stay near 0.5 (0.45–0.65), short of 0.71.
- ZPG layer: little change; α re-fixed close to 0.30.
- **APG layers: not expected to be repaired.** Result 53's APG excess sits at η ≈ 0.3–0.7, where τ̂ reaches 2.5 so l_w is large and only history limits l. Engulfment acts above the σ front, where l_w → 0, so it adds no outer limit there; it changes the APG layers only through α. The hypothesis that engulfment also supplies the boundary-layer outer limit is therefore tested, and expected to fail, in the held-out APG rows.

**Code path and numerics (declared).** One module, `sigma.py`, option `engulf=True` of `closure="carried"` in all three of Result 53's drivers, which are reused unchanged otherwise:
- `parallel()`: pseudo-time on σ and l (exactness check);
- `march()`: ZPG layer, the five APG layers (x = 347 start with the LES U_e(x) and inflow, as in Results 15, 52, 53), mixing layers r = 0, 0.6, 0.9, the wake cross-check, and the wall jet with Result 52's shelf-free inertia floor (u ≥ 10⁻² U_m);
- `similarity()`: plane jet, round jet, plane wake, with Result 53's amendment-1 iteration (2 inner sub-steps per velocity update, relaxation 0.2), arithmetic σ face diffusivity and denormal guard.
- E enters the implicit upwind l step as rate √σ_e/l_e on the diagonal and (√σ_e/l_e) l_e on the right-hand side, evaluated from the current σ and l at each sub-step (or Picard iterate).
- **Grid convergence of every free-shear number is checked:** similarity n = 1001, 2001 and 3001; mixing layer r = 0.6 at n 801/dx 0.01 against n 1601/dx 0.005; wall jet dx 0.005 against 0.0025; ZPG dx 0.02 against 0.01. A free-shear rate is reported as converged if the two finest solutions agree within 2%.

**Scorecard and pass criteria (declared).** Columns: measured, current principle, Result 52, Result 53, k–ω 2006, Result 54. Rows: channel Re_τ 186–4179, pipe, open channel, plane Couette, Couette–Poiseuille (KKH), ZPG layer Re_θ 1007–4061, five APG layers (x 600–2300), plane jet, round jet, plane wake, mixing layer (r = 0, 0.6, 0.9), wall jet; wake/jet and round/plane ratios.
- (1) Parallel wall flows: identical to Result 53 (maximum drag difference 0).
- (2) Free shear: l at the 1% velocity point at least 0.3 of the profile's maximum; rates inside the measured ranges and grid-converged; wake/plane jet in 0.71–0.98, round/plane in 0.82–1.0.
- (3) ZPG within ±2 points of the principle at every station; APG layers held out, scored against the LES and against the principle.
- Failing rows are reported and diagnosed; no switch is added.

## Next steps

1. **Done (Results 2–4).** ~~Stress-dependent length.~~ Next tests of it: an annular pipe (curvature between channel and pipe), a square duct, Couette–Poiseuille (τ and pressure gradient varied independently), and a zero-pressure-gradient boundary layer (τ falls with no pressure gradient). The original item was: Test closures of the form l+ = f(y+, τ, ...) trained on channel flow only, for example a mixing length that scales with the local stress or with the distance to the zero-stress point. Score them on pipe and Couette with frozen constants.
2. **Model selection.** Inputs are added one at a time from (y+, η, τ, S+, Re_τ). Cross-validate by leaving out each Re and each geometry, and report the error against the number of inputs.
2b. **Non-local closure.** (SA done, Results 6 and 9.) Baseline the standard transport models (Spalart–Allmaras, k–ω) with published constants on all geometries, using a parallel solver for the internal flows and a marching solver for the boundary layer. Then search for the minimal non-local addition, e.g. a length that obeys a diffusion or relaxation equation sourced by the stress, which reduces to the local law where transport is negligible.
3. **Boundary layer and jets.** Boundary layer data, then jets (free shear: no wall, τ set by entrainment). Mark where the principle breaks down.
