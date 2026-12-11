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

**Free shear flows (Result 18):** mixing layer and wake predicted; free jets spread 22–65% too fast (the wall-jet excess was a march artefact, Results 50 and 52). This section is historical: the current state is in `reports/turbmom_ops/RESTART.md`.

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
| `src/turbmom/scorecard.py` | Shared unified scorecard: one row list (wall flows, BLs, free shear, ratios), `score(model, mode="fast"/"full")` for any rule given as sigma.py options; usage and current table in `reports/turbmom_results/scorecard.md` |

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
- [Result 54: engulfment, the carried eddy length handed across the turbulent front (negative)](turbmom_results/R54.md)
- [Result 55: the wake target, re-read with the Moser–Rogers–Ewing DNS (data check, no model change)](turbmom_results/R55.md)
- [Result 56: an explicit region-size limit on the eddy viscosity, ν_t ≤ Λ W √τ_R (negative; shared structure found, extent missing)](turbmom_results/R56.md)
- [Result 57: finite eddies driven by the velocity difference across their span (competing hypothesis, negative)](turbmom_results/R57.md)
- [Result 58: the shape of ν_t inside a turbulent region; no local shape law reaches the free-shear ratios (decisive negative, Stage A only)](turbmom_results/R58.md)
- [Result 59: the region-size limit with a turbulent front (σ front, eddies as large as the region allows) (negative; APG +2% to +12%)](turbmom_results/R59.md)
- [Result 60: Result 52's entrainment boundary with the isolated fixes (stress-weighted r dr width, forcing-set min(τ̂,1)^p); wake/jet 0.64 kept, round jet 0.073, APG +18% (mixed, negative)](turbmom_results/R60.md)
- [Result 61: Result 52 with both levers (axis factor at the production site, geometric W); scorecard 51/73 (best), round jet marginal 0.086, m18n +14%; blind tests: round-jet ν_t shape, mixing-layer r_m and the axisymmetric wake (S 0.052 vs 0.27–0.68) fail (mixed, negative)](turbmom_results/R61.md)
- [Result 62: the axisymmetric wake as a blind discriminator; every transported closure as published (R41 H-σ, R50, R53, R54, k–ω 2006, SA) fails: round-wake S 0.038–0.17 vs 0.27–0.68, round/plane wake 0.55–1.38 vs 2.6–9.4 (negative)](turbmom_results/R62.md)
- [Result 63: a bounded (region-uniform) ν_t in front-owned regions; screened and confirmed negative: plane jet 0.30, wake 0.24, mixing layer 0.28, round jet 0.068, round/plane 0.22; the zeros of Result 61's length were carrying the free-shear amplitude (negative)](turbmom_results/R63.md)
- [Result 64: is the round wake freely decaying turbulence? Data-first k budget. Partly: the disk wake is 87-91% decay-fed (P/eps 0.09-0.13), but its dissipation length is shorter, not longer (0.59-0.86 r_1/2); the near-free-decay state amplifies any closure constant into S by eps/P = 3.5-9.4, so the rate needs the inlet intensity ratio u'/u0 as an input; the single carried-length screen fails (jets 2x, wake/jet 0.44) (hypothesis partly refuted)](turbmom_results/R64.md)
- [Result 65: a state-dependent C_mu = a1^2 eps/P (Bradshaw's identity) in the integral closed-form screen with measured shapes. Negative (decisive, screen). The structure parameter a1 is not constant (integral 0.24-0.32, 1.35x) and not a function of P/eps: the plane wake (P/eps 0.68) has a1 0.315, the jets (0.74-0.80) 0.24-0.25. a1 constant: wake/plane jet 0.56 (edge), round/plane wake 10.3 (disk, out), jets 1.5x too fast. Rodi's ASM a1(P/eps): round/plane 6.9 and 2.8 (in) but wake/jet 0.50 (out). P/eps can carry the round wake, not wake against jet](turbmom_results/R65.md)
- [Result 66: is the cross-stream normal stress v'^2 the missing state? Data-first a-priori test of B = -uv/v'^2 and C_v = nu_t eps/(v'^2 k) (v2-f's coefficient) across plane wake, plane jet, round jet and channel (mixing layer reported; round wake has no v'). Negative (decisive). Spreads 1.35/1.77 (B, integral/peak) and 1.24/1.43 (C_v) against a1 1.43/1.44 and C_mu 2.32/2.73: better, not collapsed. v'^2/k does explain the jets' low a1 (B wake/jet 0.88-1.01), but the channel carries 1.2-1.8x more stress per unit v'^2 (B 0.65-0.78 vs 0.44-0.55), and the mixing layer's C_v is at most 0.11 against 0.14-0.21](turbmom_results/R66.md)
- [Result 67: does the wall's extra stress per unit v'^2 follow y/delta (wall blocking) or tau_hat (local stress fraction)? Data-first a-priori test of B = -uv/v'^2, channel-fitted forms tested on Couette, pipe, ZPG and APG boundary layers. Negative (decisive). No form is within +-10% (best (b): Couette 6%, pipe 39%, APG up to +128%), and the channel fits put the free-stream limit at 0 (a, b) or 0.28 (c), not 0.44-0.55. Couette selects tau_hat (B flat 0.72-0.82); APG selects y/delta (B 0.54-0.69 while tau_hat 1.2-4.5): neither reading is the physics](turbmom_results/R67.md)
- [Result 68: can phi = v'^2/k be predicted? Data-first test of LRR-IP and SSG (equilibrium, with measured normal strain, and with measured advection) and of every monotone law in P/eps, Sk/eps, A/P, N/P. Negative (decisive). No predictor is within 10% in plane wake, plane jet, round jet, mixing layer and channel. Best: SSG passes both jets (1.00, 0.90 pair) but gives wake 0.64, mixing layer 0.53, channel 1.12-1.32. The wake and mixing layer hold v'^2 > (2/3)k (v'^2/w'^2 1.39, 1.70), which return-to-isotropy closures cannot produce in thin shear flow. The jets' low phi is slow return of u'^2 (effective IP c1 1.1-2.2 against 3.0 wake, 4.8 mixing layer), not normal strain or advection](turbmom_results/R68.md)
- [Result 69: (negative, data-first). The most-amplified Rayleigh mode of the measured mean profile does not predict phi = v'^2/k or B. The plane wake and plane jet have the same sinuous mode (R_v 0.998 vs 1.018, omega_i 0.155 vs 0.165), yet their phi is 0.70 vs 0.43. The far round jet is nearly stable (m=1 only, omega_i 0.011). The channel has no mode. No one-constant form passes, even across the free flows alone.](turbmom_results/R69.md)
- [Result 70: within-class test (same flow, different origin) of R66 Am. 1's nu_t = C_v v'^2 k/eps. Negative (decisive). Sources with both S and u', v', w' per origin: MRE 1998 fig. 5 (plane wake: unforced DNS, weakly forced DNS, W&M) and R&M 1994 fig. 14 (mixing layer: TBL, FTBL, GTBL, Bell & Mehta), digitised; Wygnanski 1986 gives u' only. Ratio-form predictions: wake unforced -3%, weakly forced +44%; mixing layer TBL +2%, FTBL +28%, GTBL +109%. Forcing adds v'^2 as 2-D roller energy (v'^2/w'^2 2.9-3.2) that raises S far less than the law says (measured d lnS/d ln phi 0.66 wake, 0.10 GTBL, against 1.3-1.8)](turbmom_results/R70.md)
- [Result 71 (negative, data-first): no eddy length with one constant explains both the within-class forced/unforced spread and the cross-class rates. Within class, L_nu = nu_t/sqrt(k) over the width is invariant (spread 1.14 wake, 1.08 mixing layer): forcing changes the velocity scale sqrt(k), not the length. Across classes L_nu/width is 0.19 (plane wake) vs 0.12-0.13 (jets, mixing layer) vs 0.25-0.42 (round wake).](turbmom_results/R71.md)
- [Result 72 (negative, data-first; plane wake not testable): the centreline streamwise integral scale Lambda_u,x does not explain the cross-class L_nu/width. L_nu/Lambda_u,x is 0.29 in the plane jet, 0.15-0.16 in the mixing layer and 0.57-0.76 in the round wake (disk), a 4-5x spread. Open sources have no plane-wake integral scales and no uv scales for any flow.](turbmom_results/R72.md)
- [Result 73 (negative on its committed criterion; data-first): the principle's wall residuals are located a priori (Couette: core l, rollers; APG: near-wall l 26-41% short). Kays-Crawford adverse-gradient damping (literature B_adv, nothing fitted) lifts the APG layers from 2/20 to 11/20 (committed dx 0.02/0.01; 15/20 vs 4/20 on converged steps). It overshoots m18n (+12%), so it misses on both counts.](turbmom_results/R73.md)
- [Result 74 (negative, solved): transported k with the solution's own stress-weighted width as the length, C and C_D fixed on the plane wake: plane jet S 0.175 (+67%), round jet 0.233 (+148%), mixing layer r_m 0.0110 (low), round wake with measured q 0.253 (disk) / 0.138 (DNS); the c_L each class needs is 0.69-0.78 (jets), 1.32 (mixing layer), 2.1-3.0 (round wake), reproducing R71's measured L_nu/width ratios.](turbmom_results/R74.md)
- [Result 75 (negative, data-first): turbulent-zone statistics do not collapse L_nu/width across free-shear classes. With k_t = k/gamma, nu_t,t = nu_t/gamma and the width taken at the gamma = 0.5 front, L_t/y_I is 0.127 (plane wake), 0.063 (round jet), 0.160 (mixing layer): spread 2.53x against 1.56x unconditional. The turbulent fronts sit at 1.58 (wake), 1.99 (round jet) and 0.94 (mixing layer) half-widths, ordered opposite to L_nu.](turbmom_results/R75.md)
- [Result 76 (negative, data-first): the plane wall jet (EKP 1998, x/b 70-200) is not "wall principle below + free plane jet above". Outer B = -uv/v'^2 equals the plane jet's within 1% (0.558 vs 0.554), but outer L_nu/(y_1/2 - y_m) is 1.13x the jet's (1.22x with the jet's own w' correction; stations to 1.24x). Inner l_mix is 20-36% above the principle's stress length; kappa y D without the stress factor tau^p is within 4-14% up to 0.8 y_m. The stress zero (y0 0.6 y_m) is not where the length law changes; the shear zero (y_m) is.](turbmom_results/R76.md)
- [Result 77 (negative, blind): with nothing retuned, the principle's Superpipe friction factor is 0/12 within 2% above Re_tau 12055 (-3.3% to -5.8%, converged), while it holds the log-region U+ within 1 (max +0.98) and the HRTF boundary-layer C_f within 0.8% to Re_tau 7.3e4. About 2.6% of the miss is a facility offset present in the overlap range (Superpipe lambda is 2.9-4.2% above the pipe DNS at matched Re_D). The rest is a drift of -3.2% to Re_tau 5.3e5, shared by SA and k-omega (kappa 0.40-0.41 vs the Superpipe's 0.421).](turbmom_results/R77.md)
- [Result 78 (literature synthesis): seven published mechanisms for the wake/jet eddy-viscosity factor at equal local state, ranked; the only published quantitative wake-vs-jet mechanism (C_mu(P/eps), Launder et al. 1972) is already falsified by R65; the top untested lead is a large-eddy transport scale (Townsend-Gartshore interface excursion), with numeric predictions for the jets, mixing layer and round wake.](turbmom_results/R78.md)
- [Result 78, parent screen (negative): the Townsend-Gartshore lead fails on open data. The rms excursion of the turbulent/non-turbulent interface is 0.42 half-widths in the plane wake and 0.41 in the round jet, so L_nu/sigma_I differs 1.5x (pass needed 1.15x); forcing raises the wake's sigma_I to 0.66 at unchanged L_nu.](turbmom_results/R78.md)
- [Result 79 (data-first; decisive criterion UNDECIDED): two temporal plane-jet DNS (van Reeuwijk & Holzner 2014; Cimarelli et al. 2021) give L_nu/half-width 0.142 and 0.151, between the plane wake (0.172-0.207 across MRE unforced/forced and W&M) and the spatial plane jet (0.116), outside both 15% bands. In normalised stress and energy the temporal jet is a wake (S 0.071 vs 0.060-0.105; k_pk/u_c^2 0.128 vs W&M 0.127; spatial jet 0.085), but its transport length is not.](turbmom_results/R79.md)
- [Result 80 (negative, data-first a-priori screen, 54 wall cases incl. the wall-jet inner layer, two-wall Couette-Poiseuille families and the new Kitsios et al. 2017 APG DNS at beta 1 and 39): no candidate for the length factor f = l_DNS/(kappa y D) is within 10% in every case. Local stress tau^p 33/54, geometric far boundary 24/54, maximum stress 20/54, layer-mean stress 33/54, nu_t = C v'^2 y 22/51, nu_t = C v' y 42/51 (best), Escudier 31/54. The wall jet (f 1.13-1.20 at tau 0.6-0.85) against the channel (f 0.82 at tau 0.79) rules out any monotone function of local or non-local stress; v' reconciles them but misses Couette by -10 to -13% and the beta-39 layer by +55 to +64%.](turbmom_results/R80.md)
- [Result 81 (negative as committed; data-first): pressure-gradient forms of the damping. Bounded literature forms (Cebeci-Smith, Nickels) and the no-constant local edge-stress form leave the near-wall APG length about 15% short a priori. The screen's pick, Kays-Moffat lagged Kays-Crawford damping (literature constants), passes 16/20 APG rows at x 1500-2300 on dx 0.005/0.0025 (principle 7, R73 15) and fixes every x 2300 row. It fails the regression clause: m18n x 1500-2100 goes from -0.5/+0.5/+0.9% to +15.5/+13.1/+10.4%.](turbmom_results/R81.md)
- [Result 82 (negative as committed; data-first): the outer length of the wall principle in strong APG. A priori, the outer excess is the edge cap's parabola, not tau^p: tau^p is never the active branch in any boundary layer, so "cap alone" and "stress capped at 1" are identical to the principle. An outer length lam x vorticity thickness (lam 0.0618, fixed on ZPG) tracks measured l/delta from ZPG to m18n and blind to Kitsios beta 39 (outer E 0.51 -> 0.13); Clauser/Zagarola-Smits alpha U_e delta* goes the wrong way. Solved, the cap-replacing form is ill-posed in the march: APG 0/20 (C_f +7 to +84%, dx pairs up to 68 points apart) and ZPG erratic (-10 to +35%).](turbmom_results/R82.md)
- [Result 83 (data-first; decisive FAIL): shape-free integral measures of transport (M1 = int|uv|/(dU int sqrt k), M2 = max|uv|/(dU sqrt k_max), M3 = max|uv|/(dU q_uv)) do not collapse the planar free-shear flows. The spread is 2.1-2.3x, wider than L_nu's 1.63x. They close most of the wake/temporal-jet gap (1.10-1.16 vs 1.29), but the mixing layers carry about half the wake's stress per dU sqrt(k). Convected frame: Mehta's spatial layers are kinematic for r 0.5-0.7 (1.01x) and depart from r 0.8. Both spatial families grow 17-29% faster in the convected frame than their temporal DNS.](turbmom_results/R83.md)
- [Result 83, parent screen (post hoc, hypothesis only): with the velocity excursion from the free stream to the plane of symmetry or antisymmetry (dU/2 for mixing layers) as the scale, uv_max/(U_ex sqrt(k_max)) is 0.103-0.124 over every temporal jet, wake and mixing layer, forced or not (1.20x), and 0.103-0.137 with the spatial mixing layers; the spatial still-air jet (0.081) is the outlier. To be tested blind in Result 85.](turbmom_results/R83.md)
- [Result 84 (negative as committed; screen-first): outer lengths with an edge fall-off, R81 near-wall damping held. Only the forms that reach zero continuously at the edge (those keeping the cap's factor 1 - y/(c delta)) are step-converged in the ZPG march; Klebanoff (residual edge step 8.5% of the plateau), Escudier and Cebeci-Smith outer are not (pairs 8-25% apart). The committed pick, (a) min(kappa y, lam d_om)(1 - y/(c delta)) with lam 0.239 fixed on ZPG drag, reaches 17/20 APG rows (converged) but m18n x 1500-2100 stays +10.8/+8.8/+6.6 (principle -0.5/+0.5/+0.9): regression clause failed. HRTF high-Re C_f unchanged (0.00 point); ZPG within 0.42 point.](turbmom_results/R84.md)
- [Result 85 (data-first, blind band; INCONCLUSIVE): M2 = uv_max/(U_ex sqrt(k_max)) with U_ex the free-stream-to-symmetry-plane excursion. Band 0.102-0.124 committed first. On 5 new in-scope datasets: two small-deficit plane wakes in band (0.106, with a k/u'^2 closure); two spatial mixing layers just above (0.126-0.129, intervals overlap); one temporal ML DNS above (0.141, max-over-x statistics). Still-air plane jet (Cafiero & Vassilicos) 0.044: the still-air jet stands apart. Post hoc: uv_max/U_ex^2 = C_shape x growth rate exactly; the M2 constancy is the square root of a growth-rate coincidence and a near-constant uv/k.](turbmom_results/R85.md)
- [Result 86 (negative, blind): the near-wall + outer-plateau option (R81 + R84(b)) on five self-similar layers needing no inflow profile (Spalart sink flows K 1.5/2.5/2.75e-6; Kitsios beta 1 and 39). Passing (+-5%, step-converged, start-independent): principle 2/5, option 1/5. The option is 2.8 points worse on sink K 2.75e-6 and far worse at beta 39 (C_f -25.5% against -7.9%), though its H there (2.38) is closer to the DNS (2.32) than the principle's (1.91). Both miss sink K 1.5e-6 by -10%.](turbmom_results/R86.md)
- [Result 87 (held-out, NEGATIVE for both forms; corrected): the k-L rule with plane-wake constants and the constant-free per-wall width W fails the annulus test (Orlandi 2025, 16 radius ratios, friction Reynolds number about 150). D5 form: 6 of 16 outside the band, inner-wall C_f -9.8 to +7.9%, outer +3.8 to +12.8%, channel limit +4.3%. D7 form (added after the D5 result, not blind): 8 of 16 outside, channel limit +3.4%. Wall-to-wall C_f ratio within -0.9 to +3.5% for inner radius/gap >= 0.125 (the principle: down to -42%), but -5 to -20% for a thin inner rod, where the near-wall damping choice alone moves the inner wall by 19 points. Two coding errors disclosed and fixed. Ducts not run.](turbmom_results/R87.md)
- [Result 88 (forward test, NEGATIVE): the frozen D7 rule (wake-constant k-L, 1/L^2 = 1/(1.43y)^2 + 1/W^2, W from the solution, energy advected) marched in a flat-plate boundary layer gives C_f +6.6 to +11.4% and H -3.1 to -5.4% at Re_theta 1007-4061 (0 of 9 within 3%; converged, start-independent). The stress-energy bound 0.30 never acts inside the layer. Solved energy and stress/energy match DNS within 6%, W is right (0.59-0.66 delta99), but the outer shear is 25-35% low: the outer length is too long at a free edge. The principle on the same stations: C_f -6.3 to -0.1%, H -1.5 to +1.1%.](turbmom_results/R88.md)
- [Result 89 (held-out, NEGATIVE for both caps): the D7 k-L rule on plane Couette-Poiseuille flows with cap = momentum-removal width l_s (D12) or cap = W. The two are identical wherever the stress falls linearly to zero (14 of 21 cases). Totals 7/21 each: Coleman 3/3 (velocity -0.4 to +1.9%); Cheng 0/4 (zero-stress angle 2.4-3.2% off; the principle is within 0.13 deg); Kuroda-Kasagi-Hirata 0/3 (velocities within 0.7% of DNS but outside the committed band, weak-wall stress ratio +20% / +79%); Corenflos 1/4; Zhang 3/7. Where they differ l_s is better: pure Couette +1.5 to +3.8% against +6 to +9%.](turbmom_results/R89.md)
- [Result 90 (blind, PASS on the decisive criterion): with L = G·W, G = l_s(axisymmetric)/l_s(planar) computed from the solution's own stress at every iteration (no new constant), the Result 74 k-width model gives round jet / plane jet spreading 0.972 (n 1001 0.975, grids within 0.3%; G 0.887, converged in about 45 iterations, n 4001 within 0.02%) against measured 0.90 (band 0.78–1.02); Result 74 gave 1.33. The pipe is reproduced exactly (solver G 0.666667, D7/R87 pipe numbers unchanged to 1e-4 points). Not fixed: both jets remain fast in absolute terms (round 0.170, plane 0.175 against 0.094, 0.105), the round jet's energy stays high (√k/Uc 0.39 against 0.30, P/ε 0.64 against 0.74, ν_t +67% at matched width), the annulus thin-rod friction ratio (−18 to −20%, as Result 87) and the round wake (S 0.095–0.23 against 0.27–0.68).](turbmom_results/R90.md)
- [Result 91 (forward test of D19, PARTIAL): adding the exact normal-stress term −∂(c_n k)/∂x (c_n 0.37, no new constant) to the spatial-jet momentum equation of the Result 74 k-width model lowers the plane jet from 0.1751 to 0.1564 (−10.7%) and its ratio to the plane wake from 2.061 to 1.841 (grids within 0.09%) against the pass mark 1.83 (measured 1.40–1.83); c_n 0.33–0.41 gives 1.86–1.82. The energy does not amplify the cut (q stays 0.347; the fixed-ν part alone is −13.7%), so D19's "about 20%, ratio 1.7" does not hold. Round jet −18.8% (0.233 → 0.189, still twice the measured 0.094).](turbmom_results/R91.md)
- [Result 92 (blind, FAIL on the decisive criterion): one outer length per turbulent region, L_o² = ½ΣT_i² (D20), in Result 87's D7-form solver. Orlandi annulus, 16 radius ratios: the thin-rod friction-ratio errors become −9.65/−0.82/+3.33% (R87: −17.71/−9.30/−4.95). The worst, −9.65%, misses the halving bar of 8.86, and r_i/gap 0.125–0.75 leave the ±5% band at +5.8 to +9.3% (R87/R90: within 3.5%). Reading B (y to the nearest wall) gives −8.41/+0.10/+4.02, PARTIAL by the letter, with the same overshoot. Channel and pipe are unchanged (0.0000 points). After the decisive number: Couette–Poiseuille 3/21 against R89's 7/21 (zero-skin-friction flows 0/7 against 3/7). Pure Couette +3.9 to +6.7%, between R89's B (+6.0 to +9.1) and A (+1.5 to +3.8).](turbmom_results/R92.md)
- [Result 93 (blind, PARTIAL): the wake's length pair in wall-bounded cores (D23); gates 15/37 → 16/37; the duct gain does not carry to the to-wall solver](turbmom_results/R93.md)
- [Result 94 (NOT CONFIRMED): one near-wall treatment for every flow; the boundary layer with the mixing layer's length is inside 2% at 2 of 9 stations; an 8-point Reynolds-number drift remains](turbmom_results/R94.md)
- [Result 95 (CONFIRMED on its criterion; judge audit: upheld with limits; provisional): boundary layer with the mixing layer's length pair at Re_θ 15000–50000: C_f within 1.2%, H within 0.8% of oil-film targets](turbmom_results/R95.md)
- [Result 96 (status table): one frozen candidate K1 across every family; ratios and shapes inside, absolute jet rates +28/+34%, ducts +2.2..+3.9%, boundary-layer C_f −5.7 → −2.0%](turbmom_results/R96.md)
- [Result 97 (decisive PASS on its criterion; judge audit: upheld with limits — not blind in outcome, k-ω 2006 passes the same jet rows, wake and mixing layer regress; PROVISIONAL): candidate K2 (ν_t = (3/2) C Φ √k Λ, C 0.1374 from the wall, Φ = ½/(1 + 0.175 Λ/y), so 0.75 C in free shear) puts both still-air jets inside their bands with no free-shear calibration: plane jet 0.1031 (0.100–0.110), round jet 0.0953 (0.086–0.102), ratio 0.924, jet energy levels 0.292/0.302 against 0.29/0.30; the plane wake moves out (0.0534, −25%), the mixing layer to 0.0137 (2% under 0.014), round wake 0.054 (expected). Part B (measurement, no value adopted): Φ follows the channel v²/k within 5% to y/h 0.6 and is 8–13% low at 0.8–0.9; the outer cap K2 needs is Λ_c ≈ 1.65 W (1.59–1.93) in ducts and ≈ 0.95–1.0 T in the boundary layer (ratio ≈ 1.7; reading B with Φ from the damped Λ: 1.06 W against 0.78 T, ratio ≈ 1.35). Every number on two grids within 0.6%.](turbmom_results/R97.md)
- [Result 98 (FAIL on its frozen criterion, not distinguishable; judge: upheld with limits): Couette oracle — with DNS dissipation lengths cpflow's D7 energy equation gives Couette drag −3.9%/−2.9% (Re_τ 509/989), channel −0.9%; against cpflow's own default (−16/−15%, itself ~9 points worse than the scorecard principle); at Re_τ 170 the oracle makes Couette worse. No causal attribution claimed.](turbmom_results/R98.md)
- R97 (reserved): candidate K2, wall-derived constant with an algebraic wall-normal share; blind on jets. `reports/turbmom_results/R97.md`

## Next steps

1. **Done (Results 2–4).** ~~Stress-dependent length.~~ Next tests of it: an annular pipe (curvature between channel and pipe), a square duct, Couette–Poiseuille (τ and pressure gradient varied independently), and a zero-pressure-gradient boundary layer (τ falls with no pressure gradient). The original item was: Test closures of the form l+ = f(y+, τ, ...) trained on channel flow only, for example a mixing length that scales with the local stress or with the distance to the zero-stress point. Score them on pipe and Couette with frozen constants.
2. **Model selection.** Inputs are added one at a time from (y+, η, τ, S+, Re_τ). Cross-validate by leaving out each Re and each geometry, and report the error against the number of inputs.
2b. **Non-local closure.** (SA done, Results 6 and 9.) Baseline the standard transport models (Spalart–Allmaras, k–ω) with published constants on all geometries, using a parallel solver for the internal flows and a marching solver for the boundary layer. Then search for the minimal non-local addition, e.g. a length that obeys a diffusion or relaxation equation sourced by the stress, which reduces to the local law where transport is negligible.
3. **Boundary layer and jets.** Boundary layer data, then jets (free shear: no wall, τ set by entrainment). Mark where the principle breaks down.
