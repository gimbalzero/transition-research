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

## Result 1: no reference closure transfers across geometries

Scores use published constants, nothing tuned. "U_rms" is the RMS error of U+ over the profile, averaged over Re. "|Cf err| max" is the largest error in drag over Re.

| Closure | Channel U_rms / max drag error | Pipe | Couette |
|---|---|---|---|
| Van Driest mixing length κy (no outer limit) | 1.13 / 31% | 1.85 / 15% | **0.21 / 6%** |
| Nikuradse outer length + van Driest | 0.45 / 7% | **0.32 / 1.2%** | 1.77 / 35% |
| Cess / Reynolds–Tiederman eddy viscosity | **0.28 / 12%** (2.8% at Re_τ ≥ 550) | 0.97 / 9% | 2.68 / 52% |

**What fails.** Each closure works only in the geometry it was built for. The outer-layer length or eddy viscosity that fits pressure-driven flows (Nikuradse, Cess) under-predicts mixing in Couette flow by a large factor: drag is 35–52% low and U_c is 4–8 wall units high. Plain κy fits Couette flow but over-predicts mixing in the core of channels and pipes.

**What it implies.** Couette and channel differ only in τ(η). The outer mixing length must therefore be set by the stress distribution, i.e. by the forcing, not by the wall distance alone. This is the first concrete lead for the principle: **the eddy length scale is fixed locally by the total stress the eddies have to carry.**

## Result 2: a stress-scaled mixing length, fitted on channel only, transfers to Couette

**Closure.** l+ = κ y+ τ^p (1 − e^(−y+/A)). Fitted on channel Re_τ 550–4179 only, it gives κ = 0.406, A+ = 26.0 and p = 0.66. The run is `validation/turbmom_stress_length.py` (log alongside).

| | U_rms | Drag error |
|---|---|---|
| Channel 550–4179 (training) | 0.12–0.15 | within 1.2% |
| Channel 180 (held out, low Re) | 0.41 | +14% |
| **Couette 170–989 (new geometry, held out)** | 0.22–0.32 | −4% to −7% |
| Pipe 496–12055 (held out) | 0.59–0.90 | +4% to +6% |

**What it shows.** κ and A+ come out at their classical values without being imposed. Only one new number is fitted, the stress exponent. With it, the channel-trained model carries over to Couette flow, where the Nikuradse and Cess closures fail by 35–52%. **So, for planar flows, the stress distribution alone accounts for the difference between pressure-driven and shear-driven flow.**

**Pipe.** The pipe keeps a 5% drag error, which comes from its stronger wake. Using the flux through the cylinder, τ·r/R, in place of τ, still with no refit, overshoots to −2% drag and makes the profile worse (U_rms about 1). The curvature effect therefore lies between these two forms and is still open.

## Result 3: the open channel is predicted with nothing changed

The open channel has the same stress τ = 1 − η as a channel half, but a free-slip surface where the closed channel has its centreline. The DNS shows the eddies respond to the stress, not to the boundary:
- The channel-fitted stress length predicts open-channel drag within +0.5% to +1.6% at Re_τ 541–6010, with U_rms about 0.2. Nothing was fitted to open-channel data.
- The Nikuradse and Cess closures do worse: −3.3% to −4.2% and +2% to +4%.

## Result 4: the pipe needs one transverse-curvature factor, fixed by a single case

The DNS mixing length in the pipe is 10–17% below the channel's at the same η, already from η = 0.1. The pipe has the same τ(η) as the channel, so this is a geometric effect.

**Fit.** A factor (r/R)^q was added and fitted on **one** pipe case (Re_τ 1132), giving q = 0.35. With it, the pipe at Re_τ 496–12055 has drag within +0.7% to +1.9% and U_rms 0.28–0.38. This is a 24× range in Re with nothing retuned.

**Rounded exponents.** p = 2/3 and q = 1/3, with κ and A+ refitted on channel only (0.407, 26.0), change nothing material (`validation/turbmom_stress_length.log`):

    l+ = κ y+ τ^(2/3) (r/R)^(1/3) (1 − e^(−y+/A+))

| Flow (Re_τ) | Role | Drag error | U_rms |
|---|---|---|---|
| Channel 550–4179 | trained (κ, A+, p) | −1.2% to +0.7% | 0.13–0.15 |
| Pipe 1132 | trained (q) | +1.8% | 0.30 |
| Pipe 496, 1972–12055 | held out (Re) | +1.0% to +2.2% | 0.27–0.37 |
| Open channel 541–6010 | held out (new boundary) | +0.5% to +1.6% | 0.18–0.22 |
| Couette 170–989 | held out (new forcing) | −3.8% to −6.9% | 0.22–0.31 |
| Channel 180, open channel 181 | held out (low Re) | +6.5% to +13.5% | 0.41–0.48 |

**Where it is not reliable (so far):**
1. **Low Re (Re_τ ≈ 180).** There is no log layer to speak of, and the damping function and the stress law overlap.
2. **The Couette core.** The DNS mixing length exceeds κy there, by up to 1.4× at η = 0.8. That is the signature of the large streamwise rollers filling the core, i.e. non-local transport that a local closure cannot carry.
3. **The pipe centreline.** U_max reaches 1.1–1.4 there.

**Reading so far.** Three inputs fix the eddy length:
- the distance from the wall, y+;
- the local stress the eddies carry, τ;
- the transverse curvature, r/R.

Re_τ enters only through the stress distribution and the damping. Whether the exponents 2/3 and 1/3 have a reason, rather than being a fit, is open. Note that τ^(2/3)(r/R)^(1/3) = (τ · τ r/R)^(1/3), the geometric mean of the stress and the flux through the cylinder; that is suggestive only.

## Result 5 (falsification): the stress length fails in the boundary layer

**Test.** The boundary layer is not parallel, so this is an a-priori test (`validation/turbmom_bl_apriori.py`):
- take the DNS total stress τ(y);
- turn it into U+ with the channel-frozen closure;
- compare U_e and C_f.

| Closure | Drag error, Re_θ 677–4061 |
|---|---|
| p = 2/3 (the closure above) | **+10% to +22%**, growing with Re |
| p = 1 | −4% to +10% |
| p = 0 | +30% to +38% |

**What the DNS shows directly.** The DNS mixing length at Re_θ ≈ 4000 against channel Re_τ ≈ 930, as l/(κy) at η = 0.1 / 0.3 / 0.5 / 0.7, is:
- boundary layer 0.97 / 0.61 / 0.41 / 0.29;
- channel 0.97 / 0.70 / 0.55 / 0.45.

The boundary layer carries *more* stress than the channel at the same η (τ = 0.86 against 0.70 at η = 0.3) but has *shorter* eddies. So **τ is not the variable that sets the eddy length in general.** It worked across channel, open channel and Couette, but in the boundary layer the outer eddies are shorter than the stress would imply. This is consistent with the intermittent, entraining edge, where turbulent and irrotational fluid alternate.

**Von Kármán length also fails.** The parameter-free von Kármán similarity length κ|U′/U″| was tested as an alternative local length. The ratio l_DNS/L_vK ranges from 0.2 to 4.8 across the five flows, so it does not collapse them either.

**Conclusion so far.** A *local algebraic* closure built from (y+, τ, r/R) transfers among the internal flows to within about 2% in drag, except Couette at 4–7%. It does not transfer to the external boundary layer. The missing ingredient is non-local: how turbulence produced at one height is carried to another (turbulent transport, entrainment at the edge, the Couette rollers). The next question is the smallest non-local addition that fixes the boundary layer without breaking the internal flows.

## Result 6: Spalart–Allmaras baseline (parallel flows)

**Setup.** Standard SA constants, solved for each parallel flow with zero flux at the centre, axis or surface (`src/turbmom/sa.py`, `validation/turbmom_sa_baseline.log`). Errors are given as drag error and U_rms.

| Flow | SA | Stress length (Result 4) |
|---|---|---|
| Channel 550–4179 | −1.4% to +2.5%, U_rms 0.17–0.25 | −1.2% to +0.7%, 0.13–0.15 |
| Channel 180 | +5.0%, 0.25 | +13.5%, 0.41 |
| Open channel 541–6010 | +1.2% to +3.5%, 0.21–0.43 | +0.5% to +1.6%, 0.18–0.22 |
| Pipe 496–12055 | +1.3% to +5.5%, 0.38–0.88 | +1.0% to +2.2%, 0.27–0.37 |
| Couette 170–989 | **−15% to −17%**, 0.59–0.67 | −3.8% to −6.9%, 0.22–0.31 |

**What it shows.** For internal flows, the 3-input algebraic stress length matches or beats the SA transport model, except at Re_τ = 180, where SA's near-wall treatment is better.

**What it leaves open.** SA was calibrated on boundary layers and free shear flows. The fair test of whether its transport term is what the stress length is missing is therefore the boundary layer itself. That needs a marching boundary-layer solver, which is the next item.

## Result 7 (diagnostic): the eddy length against the net force on a layer

**The variable.** The DNS mixing length l/(κyD) was binned by ξ = −y (dτ/dy)/τ, where dτ/dy is the net force per unit volume on the mean flow and τ/y is the stress over the wall distance (`validation/turbmom_diag_stress_gradient.log`). The force comes from the pressure gradient in channels and pipes and from deceleration in the boundary layer. In Couette flow it is zero.

**What it shows.**
- All flows meet at l ≈ κy where ξ → 0: Couette everywhere, and every other flow near the wall.
- Each family falls monotonically with ξ, at its own rate. At ξ = 0.25–0.5, l/(κyD) is:
  - channel and open channel: 0.73–0.80;
  - pipe: 0.61–0.70;
  - boundary layer: 0.55–0.57.

**What it means.** The families are Re-independent within themselves. A single function of ξ would therefore need one more geometric or non-local input to separate them. It confirms Result 5: the eddy length is not a function of local stress quantities alone.

## Result 8 (diagnostic): does the turbulent kinetic energy carry the non-locality?

**The test.** If transport (non-locality) lives only in the energy k, the length l_k = ν_t/√k should be geometric and the same in every flow (`validation/turbmom_diag_tke_length.log`).

**What it shows.**
- **Structure parameter.** −uv/k is 0.22–0.26 for channel, pipe and open channel, 0.25–0.30 for the boundary layer and 0.18–0.22 for Couette. It is roughly universal, about 0.25.
- **The length l_k/(0.55κy)** at η = 0.1 / 0.3 / 0.5 / 0.7:
  - boundary layer 0.89 / 0.59 / 0.39 / 0.28;
  - pipe 0.70–0.73 / 0.54–0.57 / 0.40–0.45 / 0.30–0.33;
  - channel 0.76–0.80 / 0.66–0.69 / 0.51–0.53 / 0.39–0.40;
  - open channel 0.73 / 0.65–0.69 / 0.57 / 0.43–0.46;
  - Couette 0.79 / 0.73 / 0.86 / 1.10.

**What it means.** Taking k from the DNS brings the boundary layer onto the pipe, but the channel family stays about 25% higher and Couette rises in the core. So the energy carries part of the non-locality, not all of it. The length scale itself also differs between families. That is the role of the second transport equation in two-equation models (ε or ω), and of the large-scale structures (Couette rollers, channel-core interaction of the two walls' eddies).

## Result 9: boundary layer marched from Re_θ 677 to 4061

**Setup.** The marching solver is `src/turbmom/bl.py`. It uses implicit backward Euler in x, with v lagged one station. C_f is Richardson-extrapolated from two step sizes, with the step error as listed (`validation/turbmom_bl_march.log`).

**Spalart–Allmaras (standard constants).**
- C_f within ±0.5% for Re_θ 3000–4061 and −1.6% at 2537.
- Low by 3–7% at Re_θ 1000–2000, while it adjusts from the DNS inflow profile.
- U+ RMS 0.23–0.34 once adjusted.

So the transport model does what the local closure cannot.

**Stress length.** Marched, it is **ill-posed**. Its τ is the total stress of the solution itself, (1 + ν_t)∂u/∂y, so more eddy viscosity means more stress, a longer length and yet more eddy viscosity. In a parallel flow, τ is fixed by the forcing and this loop is closed by the momentum balance. In a developing flow it is not, and the march wanders: C_f +10% to +100%, not converging in step size. The a-priori result of Result 5 (+10% to +22%) is the meaningful one.

**Where this leaves the search.**

| | Internal flows (channel, open channel, pipe) | Couette | Boundary layer |
|---|---|---|---|
| Local stress length | about 2% | about 5% | fails |
| SA | 2–5% | 16% | under 1% |

**Neither model is the principle.** The target is one model that does all of them. The DNS diagnostics (Results 7–8) say what that model needs:
- a transported velocity scale (k-like);
- a length scale that is *not* the same function of y across families.

## Result 10: Wilcox k–ω baseline (parallel flows)

**Setup.** Standard constants (`src/turbmom/komega.py`, `validation/turbmom_komega_baseline.log`).

| Flow | k–ω 1988 drag error | k–ω 2006 drag error |
|---|---|---|
| Channel 550–4179 | +3.5% to +5.3% | **−1.2% to +0.6%** |
| Open channel 541–6010 | +4.5% to +7.1% | **−0.3% to +2.3%** |
| Pipe 496–12055 | +4.7% to +7.1% | **+0.3% to +2.9%** |
| Couette 170–989 | −6.6% to −10.1% | −9.8% to −13.3% |
| Re_τ ≈ 180 (channel, open channel) | +13% to +21% | +9% to +16% |

**What it shows.** k–ω 2006 is as good as the channel-and-pipe-fitted stress length on internal flows, with no geometry factor. Its cross-diffusion term, which is non-local, appears to do what the (r/R)^(1/3) factor did.

**Every model fails in Couette flow.** Three transport models (SA, k–ω 1988 and k–ω 2006) all under-predict Couette drag, by 7–17%. Only the local length κy, which happens to match the DNS out to η ≈ 0.5, gets Couette within 4–7%.

**Current map of reliability.**

| Regime | What carries it | Accuracy |
|---|---|---|
| Equilibrium internal flows | y+, τ and curvature (local), or k–ω (transported) | about 2% |
| Developing boundary layer | transport is required (SA, k–ω) | about 1% |
| Couette core (large-scale rollers) | no model here | 4–17% |
| Re_τ ≲ 200 | no model here | 5–20% |

**The open target.** One closure that keeps the transported models' boundary-layer accuracy and also gets Couette flow right. The Couette core is where the DNS mixing length exceeds κy, so the missing physics is momentum carried by structures larger than the wall distance.

## Result 11: which inputs are needed, by leave-one-geometry-out

**Setup.** Nested mixing-length models l+ = κy+D(y+)F(inputs) were fitted on three geometries (Re_τ ≥ 500) and scored on the fourth (`validation/turbmom_minimal_inputs.log`; rerun with the Hoyas & Oberlack Couette cases, which change no conclusion). The curvature exponent q is fixed at 0 when the pipe is held out: nothing else can identify it, and that row then carries no pipe knowledge. Scores are held-out mean U_rms / maximum drag error.

| Inputs | Channel | Pipe | Couette | Open channel | Mean |
|---|---|---|---|---|---|
| y+ | 0.50 / 5.7% | 1.05 / 7.8% | 1.14 / 17% | 0.50 / 9.3% | 0.80 |
| y+, η | 0.46 / 5.2% | 1.05 / 7.9% | **2.06 / 74%** | 0.47 / 9.0% | 1.01 |
| **y+, τ** | 0.31 / 3.5% | 0.83 / 6.3% | **0.49 / 9.6%** | 0.51 / 3.0% | 0.54 |
| y+, τ, r/R | **0.14 / 0.9%** | 0.83 / 6.3% (q not learnable) | 0.45 / 9.0% | **0.21 / 2.2%** | **0.41** |
| y+, η, τ | 0.33 / 4.4% | 0.76 / 5.6% | 0.64 / 15% | 0.45 / 3.7% | 0.55 |

**What it shows.**
1. **The second input must be the stress τ, not the outer distance η.** They are identical in pressure-driven flows. Only Couette flow separates them, and there η fails (74% drag error) while τ works (10%).
2. **Adding η on top of τ does not help;** it makes Couette worse. The minimal set for planar equilibrium flows is **{y+, τ}**.
3. **A curvature input r/R halves the error on every planar held-out flow.** This is because it stops the pipe from biasing the shared constants. It cannot predict the pipe itself unless a curved flow is in the training set. The annular pipe data (between channel and pipe) would make it testable.
4. **Fitted constants are stable** across held-out sets: κ = 0.38–0.40, A+ = 23–26, p = 0.56–0.76.
5. **Low Re (Re_τ ≈ 180)** is an extrapolation failure for all of them: channel +14% to +15%, open channel +7% to +8%. Couette at low Re is fine (−4% to −5%).

## Result 12: Couette at twice the Reynolds number (new data, nothing refitted)

**New data.** Hoyas & Oberlack (2024) give Couette flow at Re_τ = 1033 and 1975, from an independent code. At Re_τ ≈ 1000 it agrees with Pirozzoli et al. to 0.2 in U_c+ (21.75 against 21.55).

**Scores on these cases**, with the channel/pipe-fitted stress length (p = 2/3) unchanged:

| Re_τ | Stress length | SA | k–ω 2006 |
|---|---|---|---|
| 1033 | −5.2%, U_rms 0.26 | −14.4% | −11.8% |
| **1975** | **−2.2%, U_rms 0.16** | −11.0% | −8.9% |

**What it shows.** The local principle's Couette error *shrinks* with Re (−7% at 509, −6% at 989, −2% at 1975). So part of the earlier Couette deficit was a finite-Re effect, not missing physics. The transport models stay 9–14% low at all Re. The baseline logs were rerun to include these cases.

## Result 13: why the transport models fail Couette, and one negative test

**Couette at Re_τ = 1975 (DNS).** ν_t/(κδ) follows η to within 5% from the wall to the centreline: 0.19 / 0.40 / 0.66 / 0.92 / 1.06 at η = 0.2 / 0.4 / 0.6 / 0.8 / 1.0. The momentum is carried by attached eddies sized by the distance to the nearest wall, all the way to the centre.
- **SA** levels off at 0.49κδ at the centre and already falls short at η = 0.3.
- **k–ω 2006** levels off at 0.61κδ.

Their diffusion terms, together with the zero-gradient symmetry condition, smooth ν_t over the whole core. The DNS shows no such smoothing. **The transport models' Couette failure is a structural artefact of diffusive transport of ν_t,** and the local law has no such term. This is a constraint on any non-local fix: whatever repairs the boundary layer must not diffuse ν_t across a Couette core.

**Negative test: stress averaged over the eddy.** Replacing the local τ by its mean over the eddy's extent [y, (1+c)y], refitted on channel, leaves the internal flows as before. The boundary layer a-priori error is still +12% to +19% for c = 0.5–2 (`validation/turbmom_eddy_averaged_stress.log`). The boundary-layer deficit is not a spatial-averaging effect of τ.

## Result 14: eddy memory (lag) brings the local law to the boundary layer

**Model.** The local law is kept as the *equilibrium* value, and ν_t relaxes toward it along the mean flow with a memory of λ eddy turnover times (`validation/turbmom_bl_lag.py`, closure `lag` in `src/turbmom/bl.py`):

    u ∂ν_t/∂x + v ∂ν_t/∂y = (ν_eq − ν_t)/T,   T = λ l/√τ,   ν_eq from l = κy+τ^(2/3)(r/R)^(1/3)D

**Why this form.**
- In every parallel flow it is the local law exactly, so Results 2–12 are untouched. There is no ∂/∂y diffusion of ν_t, so the Couette core is untouched (the constraint of Result 13).
- In a growing boundary layer, the eddies at height y were formed upstream, where the layer was thinner and they were shorter. That is the sign the DNS wanted (Result 5).
- The lag also removes the ill-posedness of the marched local law (Result 9). The march is smooth and step-converged (dx 0.02 and 0.01 agree to 0.1%).

**Result.** λ fitted on **one** station (Re_θ = 2001) is **9.6 turnovers**. At the other eight stations, Re_θ 1007–4061:

| | Drag error | U+ RMS |
|---|---|---|
| Lag model | −1.6% to +4.4% | 0.13–0.61 |
| Unlagged local law (a-priori) | +10% to +22% | — |
| SA (standard constants) | −7% to +0.5% | — |

**Caveat.** The error drifts upward with Re: +2.2% at 2537 and +4.4% at 4061. Either the memory is not a fixed number of turnovers, or the drift is a remnant of the inflow profile; this is not yet separated. λ ≈ 10 is the physically expected order: Bradshaw-type outer-layer memory is about 10 large-eddy turnovers, roughly 10δ.

**Reading.** One principle now covers channel, open channel, pipe, Couette and the zero-pressure-gradient boundary layer within about 2% for the internal flows and about 4% for the boundary layer:
- **the eddy length is set by the wall distance and the stress the eddies carry,** with a transverse-curvature factor;
- **eddies remember that length for about ten turnovers as they are carried downstream.**

The parameters are κ, A+ and p (channel), q (one pipe case) and λ (one boundary-layer station).

**The decisive next test** is non-equilibrium boundary layers, with λ frozen:
- adverse and favourable pressure gradients (KTH: Bobke et al. 2017; Pozuelo et al. 2022);
- a sudden change of forcing.

There the lag is either right or wrong, with no constant left to adjust.

## Result 15: the turbulent-edge cap, and a held-out test on five adverse-pressure-gradient boundary layers

**Data.** Bobke et al. (2017, JFM 820), well-resolved LES of five boundary layers (`data/apg_bl_dns/`, extract of the KTH/FAU file):
- β ≈ 1 and β ≈ 2, at constant Clauser parameter;
- power-law free streams with m = −0.13, −0.16 and −0.18, where β reaches 4.5.

**What the data showed (a-priori, `validation/turbmom_edge_cap_apriori.log`).**
- **Inner layer:** where the adverse pressure gradient raises τ to 1.2–1.7, the stress law fits (l/(κyD) is 1.40 in the DNS against τ^(2/3) = 1.41).
- **Outer layer (η ≳ 0.2):** l/(κy) is *the same function of η* with or without the pressure gradient (0.62 against 0.61 at η = 0.3; 0.38 against 0.41 at η = 0.5), although τ is 2.5 against 0.86. The outer eddies are capped by the distance to the turbulent/non-turbulent edge, not by the stress.

**Principle, amended.** The eddy length is

    l+ = κ y+ D(y+) · min( τ^(2/3) (r/R)^(1/3),  1 − y/(c δ99) )

- The second term exists only where there is a turbulent/non-turbulent edge, i.e. in external flows. Internal flows (Results 2–12) are untouched.
- c = 1.12 was fitted on **one** zero-pressure-gradient station, a-priori.
- **No lag is needed.** Marched, the capped law is stable and step-converged (dx 0.02 and 0.01 agree). The zero-pressure-gradient boundary layer comes out at −4.7% to +1.8% over Re_θ 1007–4061, better than the lag model of Result 14.
- Adding the lag on top of the cap makes it worse. **Result 14 is superseded:** its lag was compensating for the missing edge cap.

**Held-out march (`validation/turbmom_apg_bl.log`).** Each case starts at x = 347 (Re_θ ≈ 630) with the LES U_e(x), every constant frozen. C_f error is given at the first station (x = 600) and over x = 1500–2300:

| Case (β) | Capped stress length | SA | Lag, no cap |
|---|---|---|---|
| b1n (β ≈ 1) | −20%, then −2% to −6% | −16%, then 0% to −4% | +4%, then +20% |
| b2n (β ≈ 2) | −25%, then −1% to −5% | −19%, then −1% to −5% | +6%, then +38% to +43% |
| m13n (β 1.6→0.8) | −25%, then −4% to −5% | −19%, then −1% to −4% | +10%, then +22% to +27% |
| m16n (β up to 2.8) | −31%, then −2% to −3% | −22%, then −2% to −4% | +13%, then +39% to +53% |
| m18n (β up to 4.5) | −30%, then −1% to +5% | −22%, then −5% to +0% | +11%, then +53% to +82% |

**What it shows.**
- **The capped stress length** comes within about 5–12% of the LES at β up to 4.5. It was built from channel flow plus one zero-pressure-gradient station. SA, calibrated on boundary layers, does somewhat better. The essential point is that the cap turns a 20–80% failure into a model of usable accuracy, with no pressure-gradient term.
- **The uncapped model fails** by 20–80%, worse as the gradient strengthens.
- **The early errors are not an inflow artefact (later-start check, `validation/turbmom_apg_bl_x0900.log`).** Starting at x = 900 instead of 347 reproduces the dip: just after the start the errors are −17% to −41% (capped) and −8% to −13% (SA). By x = 2300 the capped model is at −4% to −7% and SA at −1% to −3%. Both models need several δ to adjust from the LES profile to their own state, and the capped model's state is further from the LES under a strong adverse gradient.

  This is consistent with the a-priori error of the capped law at these low-Re stations (−8% to −12% at x ≈ 800–1200, Re_τ 250–450). The better downstream numbers from the earlier start partly reflect recovery after the dip, so they should not be read as a 2% model.

  **Honest summary:** in adverse pressure gradients at Re_τ ≲ 700, the capped stress length is 4–12% low in C_f. SA is closer, within about 3%. The capped law's error tracks Re (the zero-pressure-gradient boundary layer is also −4% at Re_θ ≈ 1000), not β. The obvious suspect is the near-wall damping at low Re, where both the zero-pressure-gradient and the adverse-pressure-gradient data are thin.

**Updated reading.** One principle covers channel, open channel, pipe, Couette, and zero- and adverse-pressure-gradient boundary layers:
- **eddies are sized by the wall distance and the stress they carry, with a transverse-curvature factor;**
- **in external flows they are also capped by the distance to the turbulent edge.**

Fitted constants: κ, A+ and p (channel), q (one pipe case), c (one boundary-layer station).

## Result 16: near-wall damping in local-stress units

**Change.** The van Driest damping is evaluated at y+√τ instead of y+, so the viscous length uses the *local* stress rather than the wall stress:

    D = 1 − exp(−y+ τ^s / A),   s = 1/2

Fitted on channel flow alone (Re_τ 180–4179), s comes out at 0.42. It was rounded to 1/2, the physically natural value. κ, A+ and p were then refitted on channel Re_τ ≥ 550: 0.401, 25.2, 0.639 (`validation/turbmom_local_damping.log`).

**Why.** The DNS mixing length near the wall (y+ 5–50) in the adverse-pressure-gradient boundary layers is 1.4–1.9× the model's, where τ is 1.2–1.7. In equilibrium flows the ratio is about 1 at every Re. Classical van Driest damping uses the wall stress and so over-damps wherever τ ≠ 1 near the wall.

**A-priori effect** (parallel flows solved; boundary layers fed the DNS τ):

| Flow | s = 0 | s = 1/2 |
|---|---|---|
| Channel Re_τ ≥ 550, open channel, Couette | unchanged | unchanged |
| Channel 180 | +13.7% | +10.5% |
| Open channel 181 | +6.6% | +3.7% |
| Zero-pressure-gradient boundary layer | −4.4% to +3.6% | −4.8% to +3.2% |
| Adverse-pressure-gradient boundary layers (20 stations) | −12% to −5% (mean −8.8%) | **−7.7% to −1.6% (mean −5.3%)** |

**Marched, constants frozen** (`validation/turbmom_apg_bl_localdamp.log`; edge cap c = 1.118 not refitted). C_f error over x = 1200–2300:

| Case | Capped stress length, local damping | SA |
|---|---|---|
| b1n | −6.2% to −2.2% | −6.7% to 0.0% |
| b2n | −6.0% to −0.5% | −10.3% to −0.8% |
| m13n | −4.9% to −3.4% | −6.1% to −0.7% |
| m16n | −2.1% to +0.2% | −7.9% to −1.5% |
| m18n (β up to 4.5) | −1.0% to +6.5% | −7.8% to +0.3% |

The dip just after the start shrinks to −14% to −17%, against SA's −16% to −22%.

**What it shows.** With local-stress damping, the principle built from channel flow plus one pipe and one zero-pressure-gradient station is now **as accurate as SA on the five adverse-pressure-gradient boundary layers**, and better in the strongly decelerated part (x = 900–1500).

**Updated statement of the principle.**

    l+ = κ y+ (1 − e^(−y+√τ/A)) · min( τ^p (r/R)^q ,  1 − y/(c δ_edge) )

The eddy length is set by the wall distance and the local stress the eddies carry, in both its inertial (τ^p) and viscous (y√τ/ν) parts, with a transverse-curvature factor. Where a turbulent/non-turbulent edge exists, it is capped by the distance to that edge.
- Inputs: y, τ, r/R, δ_edge.
- Constants: κ, A, p (channel), q (one pipe case), c (one boundary-layer station).

**Still open.**
- The low-Re channel (+10%).
- The pipe has not been re-scored with s = 1/2.
- c and q have not been refitted under the new damping.

## Result 17: where it stops, streamwise curvature (curved channel)

**Test.** Porpora et al. (2026) curved-channel DNS: flow between concentric cylinders, with a convex inner wall that stabilises the turbulence and a concave outer wall that destabilises it. The azimuthal momentum balance gives the total stress exactly, τ(r) = a r + b/r². The principle is applied unchanged on each side of the zero-stress radius, using the distance and the friction of the nearest wall. The constants a and b come from no slip at the outer wall and the bulk velocity. Script: `validation/turbmom_curved_channel.py` (log alongside).

**Result with constants frozen.**
- **Total drag** (mean of both walls): −2.0% to +1.7% for r_c/H ≥ 10 at every Re_b except r_c/H = 10, Re_b = 10000 (+8.8%). It is +1.3% to +4.8% at r_c/H = 6 (Re_b ≥ 20000) and +11% to +18% at r_c/H = 3. Curvature hardly changes what the principle is good at: the mean force balance with a wall-scaled eddy.
- **The split between the walls is wrong everywhere.**

  | | DNS | Principle |
  |---|---|---|
  | Concave/convex friction ratio | 1.3 (r_c/H = 40) to 2.6 (r_c/H = 3) | 1.03 to 1.5 (geometry only) |
  | Convex-wall friction error | | +13% to +68% |
  | Concave-wall friction error | | −1% to −17% |

  The peak of the velocity profile moves toward the convex wall in the DNS (y ≈ 0.27–0.67), but the model peak barely moves.

**One added term.** Bradshaw's (1969) curvature Richardson number, Ri = 2(U/r)(∂U/∂r + U/r)/(∂U/∂r − U/r)². Ri is positive on the stable side and negative on the unstable side (Rayleigh's criterion). It enters as l → l/(1 + β Ri). β = 2.30 was fitted on a single case (r_c/H = 10, Re_b = 40000) and frozen for the other 19 (`validation/turbmom_curved_channel_ri.py`). Results:
- **r_c/H 6–40.5, Re_b ≥ 20000:** convex error +4% to +13%, concave error −6% to +8%. The friction ratio is now right to within 10% for r_c/H ≤ 10, but still under-predicted at r_c/H = 40 (1.2 against 1.3–1.4).
- **Still failing at r_c/H = 3:** convex up to +32%, concave +11% to +16%. Curvature this strong is no longer a small perturbation of a wall-scaled eddy: the DNS has large Taylor–Görtler-like rollers spanning the gap.
- **Still failing at Re_b = 10000** (convex +29% to +39% at r_c/H ≤ 10). The convex-wall friction barely changes from Re_b = 10000 to 20000, which suggests that the stabilised side is partly relaminarised. The damping, calibrated on fully turbulent walls, does not represent this.

**Verdict.** The principle needs a third local input, the curvature (or rotation) Richardson number, whenever the mean streamlines curve in the plane of the shear. Even then, the result holds only for mild-to-moderate curvature (δ/r_c ≲ 1/12) and away from relaminarisation. This is the first mapped boundary of its reliable range. A single β does not fit both very weak and strong curvature, so the linear 1 + β Ri form is itself only a first-order law.

## Result 18: free shear flows (no wall), the wall-free reading of the edge cap

**Rule, fixed before solving.** The boundary-layer outer limit, κ y (1 − y/(c δ99)), is exactly κ d₁d₂/(d₁+d₂), where d₁ is the distance to the wall and d₂ the distance to the turbulent edge at c δ99. Without a wall, the two bounding surfaces are the two turbulent edges. Each edge is placed at c = 1.118 times the distance, from the flow's centre, of the 1%-velocity-difference point. There is no damping and no stress factor, since those describe wall-attached eddies. For the round jet, the pipe's axisymmetry factor (r/R)^0.352 is carried over unchanged, with the edge playing the role of the wall. ν_t = l²|∂U/∂y|.

**Method.** I solved the high-Re self-similar equations directly (`src/turbmom/freeshear.py`, `validation/turbmom_free_shear.py` with log):
- jets and the wake by shooting for the spreading rate;
- the spatial mixing layer by pseudo-time relaxation, at five velocity ratios.

The self-similar equations depend only on √S/λ, so S scales exactly with the square of the length. Measured values: Pope (2000) ch. 5 via the Iowa lecture notes. Hussein, Capp & George (1994) for the round jet.

| Flow | Predicted S | Measured S | Length factor needed |
|---|---|---|---|
| Plane mixing layer, U₂/U₁ = 0 … 0.97 | 0.065–0.071, independent of the ratio | 0.06–0.11 (DNS 0.062; experiment 0.069) | ≈ 1 |
| Plane wake (small deficit) | 0.070 | 0.075 (plate) – 0.103 (airfoil); depends on the body | 1.04–1.2 |
| Round jet, with the pipe's axisymmetry factor | 0.124 | 0.094 (0.086–0.102) | 0.87 |
| Round jet, without it | 0.216 | | 0.66 |
| Plane jet | 0.181 | 0.10–0.11 | 0.76 |

The alternative reading, eddies bounded by the centre plane and one edge as if by a wall, fails everywhere: every S is 63–85% too low.

**The wall jet** (a wall below, still air above) uses the principle's boundary-layer form unchanged: the wall and the turbulent edge are the bounding surfaces, the stress factor is normalised by the wall stress, and the stress comes from the momentum balance (`src/turbmom/walljet.py`, `validation/turbmom_wall_jet.py`). Taking the stress from the eddy viscosity itself instead made the step-size study diverge, the same instability as in Result 14. The spreading rate converges with step size to about 0.096. The measured values are 0.073 ± 0.002 (Launder & Rodi), 0.078 and 0.081, so the error is +19% to +31%. The velocity maximum sits at y_m/y½ = 0.094 against 0.13–0.17 measured. The outer, jet-like layer is over-mixed, as in the free jets, but less so, because the wall limits the eddies.

**Verdict.**
- **Predicted:** the mixing layer and the small-deficit wake, with nothing refitted.
- **Not predicted:** jets. The plane jet spreads 65% too fast, the round jet 22% and the wall jet 19–31%.
- **Axisymmetry:** the pipe's frozen factor turns the round jet from faster than the plane jet to slower, which is the measured ordering. This is the round-jet/plane-jet anomaly that standard RANS models get wrong, but the factor over-corrects the ratio (0.68 against 0.85–0.94), because the plane jet itself is too fast.

The flows that fail are those driven by their own momentum excess, with the velocity maximum inside the turbulent layer. Their eddies are about 25% smaller than the edge-to-edge geometry implies.

## Result 19: square duct, the first two-dimensional cross-section

**Data.** Pirozzoli, Modesti, Orlandi & Grasso (2018) DNS, Re*_τ = 150, 227, 519 and 1055, based on the perimeter-averaged friction. It is stored as compact `.npz` files in `data/square_duct_dns`.

**Method.** I solved ∇·((1+ν_t)∇U) = −G on one quadrant (`src/turbmom/duct.py`, `validation/turbmom_square_duct.py`). The principle is applied pointwise with the nearest wall, constants frozen.

**What τ means had to be stated.** I first took τ as the local total stress, (1+ν_t)|∇U|, normalised by the stress at the foot point on the nearest wall. This blew up along the corner bisector: ν_t reached thousands and τ about 50. The reason is a positive feedback, since at fixed gradient ν_t grows like ν_t^(2p) = ν_t^1.28. In a parallel flow the cross-flow gradient falls when ν_t rises, which caps the feedback. Along the bisector the gradient need not fall, so nothing caps it. This is the same ill-posedness that appeared when the local stress was marched in the boundary layer (Result 14) and in the wall jet (Result 18).

The well-posed reading takes **τ from the forcing alone: the stress field of the laminar flow driven by the same pressure gradient**, normalised at the foot point. In every flow tested before, this is exactly the τ already used (1−η in the channel and open channel, r/R in the pipe, 1 in Couette), so nothing earlier changes. Its perimeter-averaged wall stress is 1, the same as the turbulent flow's. With it the solve converges in about 20 iterations. A central-difference |∇U| also has to be replaced by face gradients, otherwise odd and even nodes decouple and ν_t forms a checkerboard.

**Results.** The grid is converged: n = 110 and 160 agree to 0.1%.

| Re*_τ | Principle, drag error | 2-D solve with the DNS's own eddy viscosity |
|---|---|---|
| 150 | +5.0% | −7.4% |
| 227 | −2.9% | −6.9% |
| 519 | −9.2% | −7.4% |
| 1055 | −9.1% | (shear stresses not in the file) |

**Reading.**
- **No isotropic eddy viscosity can do better.** Even the exact DNS eddy viscosity, |⟨u′v′⟩, ⟨u′w′⟩|/|∇U|, gives 7% too little drag without the secondary motions. Those motions are 1–2% of U_b but carry momentum into the corners.
- **Against that ceiling, the principle is within 2% at Re*_τ = 519.** It errs at low Re (+12% against the ceiling at Re*_τ = 150), as it does in the Re_τ = 180 channel.
- **Wall stress along the wall.** The principle has the laminar-like shape: 0.62 against 0.92 near the corner (z/h = 0.1) and 1.23 against 1.10 at mid-wall (Re*_τ = 519). The DNS distribution is flatter because the secondary flow redistributes momentum.

**Verdict.** The principle carries over to a two-dimensional cross-section with nothing refitted, once τ is taken from the forcing. Its reliability there is bounded by physics outside any eddy viscosity: about −7% to −9% in drag from the missing secondary motions of the second kind, plus a flattened wall-stress distribution.

## Result 20: does the curvature term transfer? Pipe rotating about its axis

**Data.** Xiao, Ceci, Orlandi & Pirozzoli (2024) DNS: 29 cases, Re_b 5300–133000 and rotation numbers N = ΩR/u_b from 0 to 4, with up to 69% drag reduction at constant flow rate. The files are in `data/rotating_pipe_dns`.

**Test.** The pipe principle, with nothing changed, plus Bradshaw's swirl Richardson number,

    Ri = 2(V/r²) d(rV)/dr / [(dU/dr)² + (r d(V/r)/dr)²],   l → l/(1 + β Ri),

with **β = 2.30 frozen from one curved-channel case** (Result 17). Each case is solved at the DNS bulk Reynolds number (`validation/turbmom_rotating_pipe.py`, log alongside). An isotropic eddy viscosity carries no net azimuthal stress, so the principle by itself implies solid-body swirl, V = Ωr. The DNS swirl, close to (r/R)², is used as an input for comparison. The two give nearly the same friction (for example, λ×10³ = 10.02 and 10.01 at Re_τ0 = 1137, N = 1), because the drag is set near the wall, where both swirls are about ΩR.

**Results** (friction-factor error; ranges over Re_τ0 = 495–3020):

| N | DNS drag reduction | No curvature term | β = 2.30, solid swirl | β = 2.30, DNS swirl |
|---|---|---|---|---|
| 0.25 | 6–13% | +6% to +17% | −6% to −10% | −1% to −8% |
| 0.5 | 17–27% | +20% to +39% | −11% to −26% | −6% to −15% |
| 1 | 31–44% | +45% to +79% | −24% to −53% | −14% to −31% |
| 2–4 | 36–69% | +56% to +221% | −63% to −83% | −36% to −78% |

**Reading.**
- **The term is needed.** Without it the principle predicts no effect of rotation.
- **It transfers in sign and trend,** and quantitatively for weak swirl (N ≤ 0.5, errors under 15% with the DNS swirl).
- **For N ≥ 1 it over-predicts the drag reduction,** roughly double the DNS value: 75–95% predicted against 31–69%.

The linear form 1/(1 + β Ri) suppresses turbulence too strongly at large Ri. In the curved channel at weak curvature it was too weak (Result 17). A law that is steeper at small Ri and saturates at large Ri would be needed. That requires a second constant, so it would have to be calibrated on more than one case.

**Verdict.** Streamline curvature and rotation are a third input the principle needs. The Bradshaw linear law with one constant is reliable only for mild curvature or rotation (Ri up to about 0.1–0.3, N ≤ 0.5 here). Beyond that, the reliability boundary is set by the form of the curvature law, not by the rest of the principle.

## Result 21 (negative): no single local curvature law fits both curved channels and rotating pipes

**Test.** A two-constant law, F = (1 + β Ri)^(−m), was calibrated on two curved-channel cases (r_c/H = 40.5 and 10, Re_b = 40000). It was then frozen for the other 18 curved-channel cases and all rotating-pipe cases (`validation/turbmom_curvature_law.py`, log alongside).

**Result.**
- **The fit:** β = 0.55, m = 5.7. This is steeper at large Ri than the linear law, the opposite of what Result 20 needs.
- **Curved channel (held out, Re_b ≥ 20000):**
  - r_c/H ≥ 6: convex error −3% to +9%, concave −4% to +11%;
  - r_c/H = 40.5: friction ratio 1.25–1.27 against 1.33–1.44 measured (the linear law gave 1.2);
  - r_c/H = 3: concave +12% to +17%;
  - Re_b = 10000 still fails (convex +22% to +30% at r_c/H ≤ 10).
- **Rotating pipe:** much worse than the linear law. Drag reduction is over-predicted already at N = 0.25 (18–24% against 6–13%), and the model predicts 86–97% at N = 4 against 42–69%.

**Reading.** The curved channel wants a strong response at small Ri. The rotating pipe wants a weak one at large Ri. One function of the local Richardson number cannot be both. With the solid swirl the principle implies, the pipe's Ri is large exactly where the shear is small, the outer layer, and suppressing the eddies there gives far too much drag reduction. The DNS shows the opposite: the turbulence of a rotating pipe survives in the core, and the drag reduction saturates.

**Verdict.** A *local* curvature or rotation input is not enough. The effect of rotation on the eddies is not a function of the local Ri alone; it likely depends on the eddies' history or non-local transport, or on the anisotropy that also sets the true swirl profile. This is a firm boundary for a local-length principle. The single-constant linear law (Result 17) stays the practical choice for mild curvature (δ/r_c ≲ 1/12) and weak swirl (N ≤ 0.5).

**Figure.** `reports/figures/turbmom_reliability_map.{pdf,png,csv}` shows every error range of Results 2–20 on one axis (`validation/turbmom_reliability_map.py`).

## Result 22: fluid properties, supersonic cold-wall channels and pipes

**Data.** Modesti & Pirozzoli (2016, 2019) DNS of isothermal-wall channels and pipes at M_b = 1.5 (Re_τ ≈ 215–1036) and M_b = 3 (Re_τ ≈ 450–510). Density varies by up to 2.8× across the layer and viscosity by up to 2×. The files are in `data/compressible_dns`.

**The principle with local properties** needs no new constants (`src/turbmom/compressible.py`). The eddy viscosity is ρ l²|∂U/∂y|, the eddy length uses absolute distance, and the near-wall damping uses local-stress, local-property units, y* √τ with y* = y√(ρτ_w)/μ. Two steps:
- **A:** density and viscosity profiles taken from the DNS.
- **B:** fully predictive. Temperature comes from the same principle for heat (turbulent Prandtl number 0.9, molecular Pr = 0.71), with an ideal gas at uniform pressure and μ ∝ T^0.683 (the exponent is a fluid property, fitted to the DNS μ(T)). Every case is solved at the DNS mass-flux Reynolds number and bulk Mach number. Script: `validation/turbmom_compressible.py`, log alongside.

| Case | Re_τ* (semi-local) | Drag error, A | Drag error, B | T_c/T_w, DNS / B | U⁺ rms error, B / constant properties |
|---|---|---|---|---|---|
| Channel M1.5, Re_τ 500, 1000 | 335, 680 | +1.7%, +0.9% | +1.5%, +0.6% | 1.37 / 1.37 | 0.2–0.3 / 2.4–2.5 |
| Pipe M1.5, Re_τ 520, 1040 | 337, 669 | 0.0%, −2.8% | −0.4%, −3.3% | 1.41 / 1.39–1.40 | 0.4–0.5 / 2.3 |
| Channel M1.5 Re_τ 215; M3 | 143 | +8.2%; +11.4% | +8.0%; +10.0% | 1.39 / 1.39; 2.57 / 2.58 | 0.8; 1.5 / 2.7; 8.9 |
| Pipe M1.5 Re_τ 230; M3 | 145, 148 | +12.8%; +15.7% | +12.3%; +13.6% | 1.43 / 1.43; 2.80 / 2.79 | 1.2; 2.0 / 3.3; 10.2 |

**Reading.**
- **Predicted:** drag (within ±3.3% at Re_τ* ≥ 335), the velocity profile, and the centreline temperature (within 1%, including the 2.8-fold heating at M3).
- **The property dependence is essential and captured:** ignoring it makes the velocity profile 5–7× worse.
- **The remaining failures are the low-Re cases, all at Re_τ* ≈ 145, whatever the Mach number.** The M3 cases fail not because of Mach number but because their semi-local Reynolds number is low (≈ 145), like the incompressible Re_τ = 180 channel (+10%).

**Verdict.** The fluid-property axis is predicted by the principle in semi-local form with nothing refitted. The one shortcoming, low semi-local Reynolds number, now shows up across channels, pipes, ducts and compressible flows. It is the next thing to fix.

## Result 23 (diagnostic): the low-Reynolds-number limit is not a simple function of Re_τ

**Question.** Errors of +5% to +16% recur at Re_τ (or semi-local Re_τ*) ≈ 140–230: the channel at 180, the pipe at 180 (rotating-pipe N = 0), the duct at 150, and the four supersonic cases at Re_τ* ≈ 145. Is there one Re-dependence behind them?

**A priori (channel and pipe DNS).** The deficit is in the buffer layer. At Re_τ = 180 the DNS eddy length at y⁺ = 10 is 0.82 of the model's (0.88–0.91 at higher Re), and the model's U⁺ is already 0.6 low at y⁺ = 20–30 (0.25 low at Re_τ = 4179).

**The damping constant each case would need to match its drag exactly:**

| Flow | A needed |
|---|---|
| Channel Re_τ ≥ 550 | 24.4–25.5 |
| Pipe 496–12055 | 25.3–26.2 |
| Open channel 181–6010 | 25.4–26.6 |
| Couette 170–1975 | 21.7–23.7 |
| **Channel 180** | **29.4** |

The open channel at Re_τ = 181 and Couette at 170 need no low-Re change, so the extra damping is not a function of Re_τ alone. A single "low-Re correction" would be an ad hoc fit, so none was added.

**Verdict.** The reliability limit stands as an explicit boundary: confined flows (channel, pipe, duct, compressible channel and pipe) at Re_τ or Re_τ* below about 300 carry +5% to +16% drag error.

## Result 24: profile shapes and the measured eddy length in free shear flows

**Question.** Results 18 tested only spreading rates. Do the predicted profile shapes match, and is the principle's length (harmonic combination of the distances to the two turbulent edges) the length the measurements imply?

**Data.** AGARD AR-345 chapter 6: plane jet (Gutmark & Wygnanski 1976), round jet (Hussein, Capp & George 1994), mixing layer U2/U1 = 0.6 (Bell & Mehta 1990). Script `validation/turbmom_jet_profiles.py`, log alongside. The measured length is l = √(−u'v')/|dU/dy|, with the edges placed by the same rule as the model (c × the 1% point) but taken from the *measured* profile, so the comparison is a priori (no solution of the model involved).

**Profiles (model solutions, constants frozen, ξ = y/y½).**
- Round jet (axis factor q = 0.352): U/U_c within 0.07 everywhere; u'v'/U_c² within 0.003 out to ξ = 1.0, 30% high at ξ = 1.5.
- Plane jet: U/U_c within 0.06 in the core, but it drops to zero at ξ ≈ 1.7 against a measured 1% point of 2.3; u'v'/U_c² is 60–70% high in the core (the spreading error of Result 18).

**Measured length / principle's length:**

| Position | Plane jet | Round jet (with axis factor) | Mixing layer |
|---|---|---|---|
| Core (shear region) | 0.43–0.53 | 0.71–0.79 | 0.69–0.75 |
| Near the edges | 0.9–1.1 | 0.9–1.2 | 1.0–1.7 |

The measured length is close to **uniform** across each layer: l/y½ ≈ 0.20–0.21 (plane jet), 0.22–0.24 (round jet); l/(y0.1−y0.9) ≈ 0.12–0.13 (mixing layer). That is Prandtl's constant-length picture, not the parabola-like shape of the harmonic edge length, which is too large in the core and vanishes at the edges.

**Why the mixing layer still spreads correctly.** Its length is 30% too large in the core and too small at the edges; the two errors cancel in the spreading rate. In the jets the core excess dominates. Normalised by the 1% half-width h, the measured length is 0.15 h in the mixing layer but 0.09–0.10 h in both jets, so no single length ∝ width fits both classes either.

**Verdict.** In free shear the bounding-surface geometry fixes the *scale* of the eddies only to within a factor of about 2: jets, whose shear changes sign across the layer, carry eddies about half (plane) or three quarters (round) of the bounding-surface size in the core, and the eddy length does not vanish at a turbulent edge as it does at a wall. The edge reading of the principle is therefore a calibrated interpolation for free shear, reliable for mixing layers and wakes, not a transferable law for jets.

## Result 25: the annulus, transverse curvature of both signs

**Data.** Concentric annuli at Re_b = U_b δ/ν = 3000 (δ = half gap), ε = R_i/δ = ∞, 2, 1, 0.2; DNS at M_b = 0.4 (Zhao, Wang & Lyu, arXiv:2601.04590, 2026, Table 1, the Re_τ of each wall). Script `validation/turbmom_annulus.py`, log alongside. Exact balance τ = −Gr/2 + C/r, nearest-wall distance and wall-normalised stress on each side of the zero-stress radius, constants frozen.

**Inner/outer wall stress ratio τ_i/τ_o (DNS: 1.112, 1.171, 1.597 at ε = 2, 1, 0.2):**

| Transverse factor | ε = 2 | ε = 1 | ε = 0.2 | Re_τ errors |
|---|---|---|---|---|
| Pipe factor (r/r_o)^q everywhere (pre-registered) | 0.912 | 0.880 | 0.942 | inner −7% to −22% |
| None | 1.050 | 1.081 | 1.217 | inner up to −10% |
| (r/r_wall)^q, the eddy's circumference relative to its own wall (chosen after the two above) | **1.108** | **1.179** | **1.478** | **−2.4% to +2.6%** |

**Reading.** The pipe's factor is not "distance to an axis". It is the ratio of the circumference at the eddy to the circumference of the wall that bounds it. That ratio is below 1 inside a concave wall (pipe, the annulus's outer wall), where eddies are squeezed, and above 1 outside a convex wall (the inner cylinder), where they have room to grow. The ratio leaves the pipe, the channel and every earlier result unchanged and adds no constant. The pre-registered reading (r measured from the axis) gets the inner/outer split backwards.

**Caveat at that point.** The circumference form was chosen after two variants failed on these four cases, at Re_τ ≈ 190.

**Held-out test (16 cases, nothing refitted).** Orlandi, Soldati & Pirozzoli (J. Fluid Mech. 1009, A29, 2025, Table 1; `data/annulus_dns/orlandi2025_axial.dat`): axial annuli at R_b = u_b·gap/ν ≈ 5000, r_i/gap from 0.025 to 95.5, C_f at both walls. Error in the ratio C_f,i/C_f,o:

| r_i/gap | DNS ratio | Circumference form | No factor | Pipe factor everywhere |
|---|---|---|---|---|
| 0.025 | 2.971 | −27.8% | −42.1% | −46.0% |
| 0.075 | 1.833 | −13.6% | −29.7% | −42.5% |
| 0.125 | 1.528 | −6.2% | −21.4% | −37.8% |
| 0.25 | 1.309 | −1.7% | −13.7% | −31.8% |
| 0.5 | 1.190 | −0.6% | −9.0% | −24.8% |
| 1.0 | 1.110 | 0.0% | −5.4% | −17.2% |
| 2.5 to 95.5 | 1.044 to 1.001 | −0.2% to +0.7% | −2.0% to 0.0% | −8.4% to −0.3% |

With the circumference form, absolute C_f is +4% to +5% at both walls for r_i/gap ≥ 0.25: the uniform low-Re offset (Re_τ ≈ 160, Result 23). The circumference form is better than both alternatives at every radius.

**Verdict.** Transverse curvature of either sign is predicted, with no new constant, down to an inner radius of about 50–100 wall units (r_i/gap ≈ 0.125–0.25 here). For thinner cylinders (r_i⁺ ≈ 12–35) the inner friction is under-predicted by 5–19% and the outer over-predicted by 10–13%. There the viscous sublayer itself is curved, and the near-wall damping, which comes from flat walls, does not know it.

## Result 26: held-out streamline curvature, azimuthal flow between cylinders

**Data.** The 18 azimuthal-flow cases of Orlandi, Soldati & Pirozzoli (2025, Table 1; `data/annulus_dns/orlandi2025_azimuthal.dat`): pressure-driven curved channels at R_b = u_b·gap/ν ≈ 5000, r_c/gap from 0.525 to 96. Script `validation/turbmom_azimuthal_annulus.py`, log alongside. The curvature factors were fitted only on Porpora et al. (Results 17 and 21) and are frozen here.

**Concave (outer) wall.** With the linear Richardson factor 1/(1 + 2.30 Ri), error is −0.8% to +4.3% for every case with r_c/gap ≥ 1.25 (12 cases). Without the factor it is −2% to −18%. This is a genuine held-out transfer of β to a new Reynolds number and a 4× wider curvature range.

**Convex (inner) wall.** It fails.

| r_c/gap | DNS C_f,i | Plain principle | Linear Ri factor | Power Ri law (Result 21) |
|---|---|---|---|---|
| 1.5 | 0.00616 | +0.5% | −3.8% | −7.3% |
| 3 | 0.00534 | +36% | +17% | +10% |
| 15 | 0.00476 | +75% | +54% | +49% |
| 96 | 0.00767 | +12% | +9% | +8% |

The cause: even at r_c/gap = 96, where Ri ≈ 0.01, the DNS convex friction is 8% below the straight channel's (0.0083). At r_c/gap ≈ 15 it is 0.0048, only twice the laminar value 12/R_b = 0.0024. The local friction Reynolds number of the convex layer is then about 100. The convex side is close to relaminarizing, and how close depends on Reynolds number (at R_b = 10⁴–8.7×10⁴ in Porpora's data the same curvature costs far less). A local closure for fully turbulent flow cannot represent proximity to relaminarization, whatever its curvature factor. Below r_c ≈ gap (r_i < 0.5) both walls fail by 20% to 270%: there the flow is dominated by the inner cylinder, closer to a vortex than a channel.

**Verdict.** The Richardson factor transfers on the destabilised (concave) side. On the stabilised (convex) side, at low Reynolds number, the flow is near relaminarization and the principle is not reliable. The flag is a convex wall with local Re_τ ≲ 150.

## Result 27: two axes at once, the supersonic square duct

**Test.** Does combining two validated axes, the 2-D cross-section (Result 19) and variable fluid properties with a predicted temperature (Result 22), introduce any new error? Data: Modesti, Pirozzoli & Grasso (2019), cold isothermal-wall square ducts D15A, D15B, D3 (`data/supduct_dns/`). Solver `src/turbmom/compressible_duct.py`: the duct operator with the semi-local closure and the energy equation, unchanged; ω = 0.683 from Result 22. Inputs: M_b and the mass-flux Reynolds number. Script `validation/turbmom_supersonic_duct.py`.

| Case | M_b | Re*_τ DNS | Model | C_f error | ρ_c/ρ_w DNS / model | Semi-local Re_τ* |
|---|---|---|---|---|---|---|
| D15A | 1.5 | 228 | 238 | +9.3% | 0.689 / 0.691 | 146 |
| D15B | 1.5 | 507 | 492 | −6.9% | 0.717 / 0.710 | 342 |
| D3 | 3 | 483 | 512 | +10.6% | 0.352 / 0.347 | 140 |

Grid-independent (n = 100 and 140 agree to 0.1%).

**Verdict.** The combined errors are exactly those of the separate axes. At Re_τ* ≈ 342 the error is the duct's isotropic-eddy-viscosity ceiling (−7%; incompressible duct −7% to −9%). At Re_τ* ≈ 140–146 it is the low-Re offset of the supersonic channel and pipe (+8% to +14%). The centreline density, which sets the heat-transfer balance, is within 1.4%. The wall stress near the corner is low, as in the incompressible duct, because the secondary flow is missing (0.88 against 0.62 at z/h = 0.1 for D15B). The principle composes across geometry and fluid properties without retuning.

## Result 28 (negative, held out): spanwise-rotating channel

**Data.** Brethouwer (2017, JFM; arXiv:1612.00254, Table I; `data/rotating_channel_dns/brethouwer2017_table1.dat`): 37 cases, Re_b = U_b h/ν = 3000–31600, Ro = 2Ωh/U_b = 0–2.7, Re_τ on the unstable and stable walls. Script `validation/turbmom_rotating_channel.py`, log alongside. Parallel flow, so the total stress is exactly linear. The two-wall solver of Result 17 uses Bradshaw's rotation Richardson number Ri = −2Ω(U′ − 2Ω)/U′², with β = 2.30 frozen from the curved channel.

**What the DNS does.** Rotation removes drag: at Ro ≥ 2.1 the friction falls to the laminar value Re_τ = √(3 Re_b), for example 301 against 300 at Re_b = 30000, where the non-rotating value is 1505. At moderate Ro the unstable wall carries 1.5–1.85 times the stable wall's friction velocity.

**Model, frozen.**
- Without the factor the model is symmetric and ignores rotation: Re_τ errors up to +377%.
- With the linear Ri factor the drag falls in the right direction, but far too little: Re_τ +4% to +18% at Ro = 0.15–0.45, +11% to +100% at Ro = 0.9–1.2, up to +190% at Ro ≥ 1.5. The friction-velocity ratio stays at 1.2–1.35 against the DNS 1.5–1.85.
- This is the opposite of the rotating pipe, where the same factor *over*-predicts the drag reduction (Result 20). It confirms Result 21 on new data: no local Ri law covers rotation and curvature.

**Diagnostic (chosen after the failure).** The turbulence on the unstable side holds the mean shear at U′ ≈ 2Ω, zero absolute vorticity (Johnston, Halleen & Lezius 1972; Brethouwer's S ≈ −1). Imposing U′ ≥ 2Ω on that side, with no constant:
- Unstable wall: −6% to +19% for Ro ≤ 0.9 at all five Re_b. This is the right physics for the destabilised side.
- Stable wall: still +20% to +130%.

The stable side relaminarizes far more than a local factor allows, as the convex wall did in Result 26.

**Verdict.** Rotation and curvature have two distinct non-local signatures, and no mixing-length factor of local quantities can represent either:
1. On destabilised sides, the turbulence drives the mean flow to marginal stability (zero absolute vorticity; solid-body swirl in the rotating pipe).
2. On stabilised sides, it decays toward laminar flow.

The principle remains reliable only for weak rotation (Ro ≲ 0.15), and on the destabilised side with the marginal-stability constraint.

## Result 29: searching for the shared rule under rotation and curvature

**(a) Marginal stability does not transfer from rotation to curvature.** The curvature analogue of Result 28's constraint is zero absolute vorticity, dU/dr + U/r = 0, i.e. constant angular momentum in the concave-side core. A priori, the curved-channel DNS supports this for r_c/H ≤ 10: ω/(U/r) ≈ −0.2 to +0.4 between the velocity maximum and the concave wall layer, against +1 to +20 at r_c/H = 40. As a model constraint, dU/dr ≤ −U/r on the concave side (`validation/turbmom_marginal_curvature.py`, 38 cases):
- At r_c/H ≥ 6 it never engages, because the model's concave core is already at or beyond neutral.
- At r_c/H = 3, and in the azimuthal annuli, it lowers concave friction by 10% to 40% too much.
- It improves only the extreme cases, r_c < gap: errors of +100% to +270% become −25% to −44%.

The rotating channel's fix is not a universal rule for destabilised sides.

**(b) What all three flows share is the stabilised side.** Every model failure under rotation and curvature over-predicts friction on the stabilised wall:
- convex walls, +9% to +54%;
- the rotating channel's stable wall, +20% to +130%.

In the DNS, the friction ratio Y = τ_w,s/τ_w,0 (stabilised wall over the same flow without rotation) was set against X = 2Ω_eff h/u_τ,s, the stabilising rotation rate in units of that wall's eddy turnover rate. For curvature Ω_eff = U_b/r_wall, by Bradshaw's analogy. Script `validation/turbmom_stabilised_side.py`; figure `reports/figures/turbmom_stabilised_side.png`.

| Flow | Cases with X ≤ 12 | Mean residual from one curve |
|---|---|---|
| Curved channel, convex wall (Porpora, Re_b 5000–43500) | 20 | +3% |
| Azimuthal annulus, convex wall (Orlandi, r_i/gap ≥ 1) | 8 | −5% |
| Rotating channel, stable wall (Brethouwer) | 3 | −10% |

Fit: Y = (1 + 5.5 X)^−0.15, rms ±10% over 31 points.

Above X ≈ 12 the flows separate. The rotating channel falls to its laminar floor (Y → 3Re_b/Re_τ0²). The strongly curved annuli (r_i ≈ gap) recover friction, because U/r is no longer uniform across the gap and the analogy fails.

**Verdict.** The stabilised-side friction is a single function of one dimensionless rate, for curvature and rotation alike, up to X ≈ 12. That rate is the stabilising rotation (system or streamline) over the wall's eddy turnover rate u_τ/h. This is the empirical form of the missing third input: a *global* rotation number of the stabilised layer, not the local Richardson number. Still to do:
- turn Y(X) into a closure, i.e. a stabilised-layer length factor that reproduces it;
- test it on the rotating pipe and on held-out data;
- explain the X > 12 branch, where the stabilised layer approaches laminar flow.

**(c) Held-out falsification: the axially rotating pipe.** With Ω_eff = V_wall/R and h = R, the pipe's 25 rotating cases (Xiao et al. 2024) lie far above the curve. At X ≈ 8–12, Y = 0.87–0.94 where the curve predicts 0.53–0.56, an error of about −40%. The pipe approaches the curve only at Re_τ0 = 3020 with N ≥ 2. So the collapse is not a law for all rotation. It holds when the rotation, system or streamline, is aligned with the mean-shear vorticity, as in spanwise rotation and streamwise curvature, where it couples to the shear directly. In the pipe the rotation axis lies along the flow, perpendicular to the shear vorticity. Its drag reduction acts through the swirl and its stresses, a different and much slower mechanism. A third input for rotation must therefore carry direction, i.e. the rotation component along the mean vorticity, Ω·ω/|ω|. A scalar rate is not enough.

## Result 30: held-out curved channels at new Reynolds numbers and r_c = gap

**Data.** Soldati et al. (2025, J. Fluid Mech. 1007, A28, Table 1; `data/curved_channel_dns/soldati2025_table1.dat`): Re_τ at both walls for:
- R40 at Re_b = 3000–87000 (3000–7500 and 30000 are new);
- R1, r_c/gap = 1.0, at Re_b = 3000–87000, a curvature not used anywhere before.

Scripts `validation/turbmom_curved_soldati.py` and `turbmom_curved_r1_marginal.py`; β = 2.30 frozen.

**R40, Ri factor.**
- Concave wall: −3% to +2% at every Re_b.
- Convex wall: +3% to +6% at Re_b ≥ 7500; +14% to +28% at Re_b = 3000–5000, where Re_τ,i = 82–139 and the convex side is close to transition (as in Result 26).

**R1, strong curvature.**

| Re_b | Ri factor: convex / concave | Ri factor + marginal stability: convex / concave |
|---|---|---|
| 3000 | −11% / +1% | −9% / −18% |
| 10000 | −9% / +11% | −3% / −9% |
| 20000 | −6% / +17% | +2% / −3.5% |
| 40000 | −4% / +22% | +6% / −0.6% |
| 87000 | −5% / +25% | +6% / 0.0% |

**Reading.** With the Ri factor alone, the concave error at strong curvature grows with Re. Adding the marginal-stability constraint (zero absolute vorticity, i.e. constant angular momentum, on the destabilised side; Results 28 and 29a) predicts both walls within +6% at Re_b ≥ 20000 with no new constant. It overshoots at low Re.

The emerging picture: on destabilised sides, fully developed turbulence drives the mean flow to the marginally stable state, both in the rotating channel and in strongly curved channels at high Re. At low Re, or weak curvature, the state is not reached. This is consistent with Result 29a: at r_c/H ≥ 6 the constraint never engaged, and at Re_b ≈ 5000 it overshot.

**Addendum: Moser & Moin (1987).** From NASA TM-85974: r_c/gap = 39.5, Re_b on the gap ≈ 5200, Re_τ = 155 (convex) and 180 (concave). With the frozen Ri factor the model gives 163 and 177: +5.5% and −1.7%. Soldati's R40 at Re_b = 5000, almost the same flow, has a convex Re_τ of 139 against Moser & Moin's 155. So the low-Re convex wall is uncertain by about 10% between DNS. Moser & Moin's restricted domain is known to make Taylor–Görtler vortices unnaturally coherent. The low-Re convex errors (+14% to +28%) are therefore partly within DNS uncertainty.

## Result 31: rectangular duct, a held-out cross-section

**Data.** Vinuesa et al. DNS at Re_τ ≈ 340 (Table II of arXiv:1612.01108): square duct, Re_b = u_b h/ν = 5693, Re_τ = 342; aspect-ratio-3 duct, Re_b = 5817, Re_τ = 336. The KTH FTP profiles could not be reached from this environment. `src/turbmom/duct.py: solve_rect` generalises the square-duct solver to a rectangle, with the same closure: τ is the laminar stress field of the same forcing, normalised at the foot point on the nearest wall. Script `validation/turbmom_rect_duct.py`.

| Duct | Re_τ DNS | Model | C_f error |
|---|---|---|---|
| Square | 342 | 338.6 | −2.0% |
| AR = 3 | 336 | 331.1 | −2.9% |

Grid-independent to 0.1%. With nothing refitted, the forcing-set stress input carries over to a new non-circular cross-section. The −2% to −3% is the expected shortfall of an isotropic eddy viscosity without secondary flow.

## Result 32: a wall with zero friction (Couette–Poiseuille, held out)

**Data.** Coleman, Pirozzoli, Quadrio & Spalart (2017, Flow Turbul. Combust., open access; `data/couette_poiseuille/coleman2017_table1.dat`). Plane Couette–Poiseuille flow with the pressure gradient tuned so that the upper (adverse-pressure-gradient) wall has zero mean friction. Three independent DNS codes, Re = U_w h/ν = 3000, 6000, 12000. The total stress falls linearly from τ_w at the lower wall to exactly zero *at* the upper wall, a stress distribution no earlier test contained. Script `validation/turbmom_couette_poiseuille.py`.

**Prediction.** P = −(dP/dx)h/(ρU_w²) at which the upper wall is frictionless, from Re alone. τ_w = 2h·dP/dx fixes u_τ, and the principle's ΔU⁺ across the gap must equal 2U_w/u_τ. Constants frozen.

| Re | P from DNS | (b) Each wall owns its stress region (the rule of every two-wall solver here) | (a) Frictionless wall bounds eddies like any wall |
|---|---|---|---|
| 3000 | 0.00440 | 0.00436 (−0.9%) | 0.00287 (−35%) |
| 6000 | 0.00385 (codes 0.00378 and 0.00391) | 0.00379 (−1.5%) | 0.00243 (−37%) |
| 12000 | 0.00350 (extrapolated from two runs) | 0.00332 (−5.4%) | 0.00207 (−41%) |

**Reading.** Rule (b) was not chosen for this test. It is the rule already used in the curved channel, the annulus and the rotating channel: the flow is split at the zero-stress surface, and each side uses the distance to, and the stress of, its own wall. In this flow the zero-stress surface lies *on* the upper wall, so the whole gap belongs to the lower wall. The DNS confirms that a frictionless wall does not bound the momentum-carrying eddies the way a stressed wall does. It acts like a channel centreline, and the stress factor τ^p alone makes the length vanish there. The competing reading of the same principle, "distance to the nearest solid surface", is wrong by 35–41%. That is also the wall distance that Prandtl's mixing length and Spalart–Allmaras use. Spalart–Allmaras with standard constants was checked on the same three cases (same script): P is −19.5%, −17.3% and −18.9%. Its transport equation recovers part of the error, but it is still 3–20 times worse than the stress-region rule. Wilcox k–ω (same script, two-wall variant with k = 0 and ω = 6/(βy₁²) at both walls) uses no wall distance at all, so it cannot make the nearest-wall error: k–ω 1988 gives −4.1%, −3.1% and −5.7%, comparable to rule (b); k–ω 2006 gives −7.9%, −7.0% and −9.6%. So the frictionless wall is not a case where the principle beats every transport model. It is a case where a *local* length gets the result of the best distance-free transport model, provided the distance is taken within the wall's stress region. The failure is specific to models that use the geometric wall distance (mixing length, SA).

**Verdict.** The second input of the principle is sharpened. The length is set by the distance to the wall *whose stress the eddy carries*, measured within that wall's stress region (wall to zero-stress surface), not by the distance to the nearest solid boundary. The geometric wall distance is the wrong variable whenever a wall carries no stress.

## Result 33: wall jet inner layer, where wall ownership stops (held out, LDV)

**Data.** ERCOFTAC case 055, the plane wall jet of Karlsson, Eriksson & Persson (Eriksson et al. 1998, Exp. Fluids 25, 50). Water LDV, with u_τ taken from the mean gradient below y⁺ = 4, and the inner negative peak of the shear stress resolved. Six self-similar stations, x/b = 20–200 (`data/wall_jet_ercoftac/`, `validation/turbmom_wall_jet_inner.py`). In a wall jet the shear stress falls to zero at y0, below the velocity maximum (y0⁺ ≈ 140–200, y_max⁺ ≈ 160–335). This is the first flow here in which a zero-stress surface borders a free shear layer rather than another wall's layer.

**Test.** Integrate the principle from the wall up to y0 with constants frozen, given (m) the measured stress, (l) a linear stress reaching zero at y0 (wall ownership, Result 32), or (x) a linear stress reaching zero at y_max (the classical inner-layer edge). Compare U⁺(y0) with the LDV value; Cf follows as 2/U⁺².

| x/b | y0⁺ | U⁺(y0) LDV | (m) | (l) | (x) |
|---|---|---|---|---|---|
| 40 | 145 | 16.43 | +9.5% | +11.0% | +9.7% |
| 70 | 168 | 16.66 | +8.0% | +11.5% | +10.0% |
| 100 | 174 | 16.73 | +9.1% | +11.5% | +9.2% |
| 150 | 182 | 16.81 | +9.0% | +11.6% | +9.3% |
| 200 | 197 | 16.29 | +16.5% | +16.2% | +13.9% |

**A-priori length.** l = √(−uv)/(dU/dy), and its ratio to y does not depend on u_τ:
- For y⁺ < 25, the measured length matches the principle within ±5% at every station.
- Beyond y ≈ 0.2 y0, the measured length grows to 1.5–2.8 times the principle's value and exceeds κy by 15–20%. It does not shrink toward the zero-stress surface as it does in channels, Couette–Poiseuille and annuli.
- The outer jet layer has l ≈ 0.16–0.20 y½ (about 300 wall units), against about 50 at y0. So the inner eddies are enlarged by the outer layer but not taken over by it.

**Verdict.** This is a new limit, and an honest failure. Near the wall the principle holds, but in the wall jet the inner layer is under-mixed, so U⁺(y0) comes out 8–16% high and the predicted skin friction 15–27% low. The two ownership readings, (l) and (x), are not distinguishable at these Reynolds numbers.

The stress factor τ^p is right when a zero-stress surface separates two wall layers (channel, annulus, Couette–Poiseuille), or lies on a frictionless wall. It is wrong when the surface borders a free shear layer whose eddies are 6–10 times larger. This is the same physics as the jet failures: the eddy length there is set by a free-shear source that the wall-stress inputs cannot see.

The earlier forward march (Result 18) got Cf about right (6.6×10⁻³ against 6.8×10⁻³), but with the velocity maximum too low (y_m/y½ = 0.094 against 0.13–0.17). That agreement is therefore partly cancelling errors.

**Addendum: what fixes it, and how far that transfers (Result 34).** Keep the measured stress and the damping, and drop only the stress factor τ^p (l = κyD up to y0). U⁺(y0) is then within −2.2% to +4.4% at all six stations (`turbmom_wall_jet_inner.log`, row (n)). So the wall's eddies in a wall jet keep their full wall size right up to the zero-stress surface.

## Result 34 (negative): a rule for when a zero-stress surface stops limiting the eddies

Two parameter-light rules were tried, both chosen so that the channel, pipe and frictionless-wall cases are formally untouched.

1. **Floor set by the neighbouring region:** F = max(τ^p, min(1, α W_nb/(κy))), with α = 0.084, the mean measured ratio of free-shear eddy length to stress-region width. Measured ratios: plane jet 0.088, round jet 0.10, mixing layer 0.075, wall-jet outer layer about 0.074. This removes the factor in the wall jet. But it shifts channel drag by +3–4% and pipe drag by +5–7% (`turbmom_neighbour_cap_check.log`). Rejected.
2. **Neighbour-share exponent:** p_eff = p·min(1, 2W_own/(W_own+W_nb)). Channel, pipe and CP0 are unchanged, and in the wall jet p_eff ≈ 0.09p. Tested on the 16 held-out Orlandi annuli (`turbmom_annulus_neighbour.log`):
   - The thinnest inner cylinder improves: Cf_i goes from −18.5% to +2.7%, and the worst wall-ratio error from −28% to −9%.
   - Moderate asymmetry gets worse: at r_i/gap = 0.125–1, Cf_i goes from +2–5% to +8–14%.
   - The mean |Cf_i| error rises from 5.5% to 6.7%. Rejected.

**Reading.** A small stress region next to a larger one is under-mixed in both the wall jet and the thin-cylinder annulus, so the direction is shared. But the wall jet needs the factor removed almost completely at W_nb/W_own ≈ 21, while the annulus needs it almost intact at about 2. No single function of the width ratio does both without being fitted to these two data sets.

The likely missing input is the *turbulence intensity* that the neighbouring region exports, not its size. In the wall jet, v′ near y0 is 1.7–1.8 u_τ (x/b = 100), against 0.67–0.76 u_τ in a channel at η = 0.7–1. The a-priori ν_t/(v′y) narrows the wall-jet/channel gap from a factor of 1.7 to 1.3. That points to a non-local (transport) ingredient, which the local principle cannot supply by construction. This is the boundary of a local stress-length law: it predicts every flow whose turbulence is produced in the stress region where it acts, and fails by 10–30% where turbulence is imported from a stronger neighbouring layer.

## Result 35: imported stress, a non-local ingredient that is exact wherever the neighbour is a mirror image

**Question.** Results 33–34 left a small stress region next to a region that exports strong turbulence under-mixed: the wall-jet inner layer (U⁺(y0) +8% to +16%) and the thinnest inner cylinders of the annulus (C_f,i −18.5% at r_i/gap = 0.025). Width-ratio rules failed. Is the missing input turbulence intensity imported by transport?

**Rule, fixed before solving** (`src/turbmom/nonlocal_stress.py`; script `validation/turbmom_nonlocal_import.py`, log alongside).
1. A stress-like intensity σ is carried over the *whole* flow. Its local source is the forcing-set stress magnitude |τ|. Its diffusion length is proportional to the geometric eddy size l_g, which is the principle's length with the stress factor removed (κ d D (r/r_w)^q, times the edge cap where there is an edge):

       σ − (1/m) d/dy( m C l_g² dσ/dy ) = |τ|,   m = 1 (planar) or r (axisymmetric)

2. The same equation is solved in each wall's own region alone, closed by zero flux at its zero-stress surface. This gives σ_self, the intensity the region would hold if its neighbour were its own mirror image.
3. The imported intensity is the signed excess σ − σ_self. The principle is used unchanged, with τ_eff = max(|τ| + σ − σ_self, 0)/τ_w,own in place of τ (in both the stress factor and the damping).

**Why this form.** The channel core is not locally produced either: it is fed from both halves. That symmetric self-import is already inside p, which was fitted on the channel. So only the import *beyond* a mirror image is new information. Every region bounded by a wall, a symmetry plane, a free-slip surface, a frictionless wall or a mirror-image neighbour has σ = σ_self identically. The channel, pipe, open channel, Couette, Couette–Poiseuille with a frictionless wall, and the single-region boundary layers are therefore the local principle to machine precision. There is no ∂/∂y diffusion of ν_t across a Couette core (Result 13's constraint).

**One new constant, C, fixed on one designated case:** the wall-jet inner layer at x/b = 100 only, with U⁺(y0) matched given the measured stress. This gives **C = 2.58**, a diffusion length of 1.6 l_g. The constant was committed before any other case was solved (commit "Imported-stress rule ... before any held-out solve"). Comparison variant: plain smoothing (τ_eff = σ/τ_w, no mirror subtraction), with C = 4.56 from the same station.

**Wall jet (ERCOFTAC 055), given the measured total stress** (as Result 33, row (m)). The source |τ| is the measured stress over the whole LDV profile, inner and outer layers. The inner region is [0, y0], and δ_e is the 1%-of-U_max height. This is not a forward march.

| x/b | U⁺(y0) LDV | Local principle | Imported stress | Plain smoothing | τ^p removed (Result 34) |
|---|---|---|---|---|---|
| 20 | 15.66 | +12.7% | +3.9% | +4.8% | +3.1% |
| 40 | 16.43 | +9.5% | +1.8% | +2.1% | +4.4% |
| 70 | 16.66 | +8.0% | −1.2% | −1.0% | +0.7% |
| 100 (calibration) | 16.73 | +9.1% | 0.0% | 0.0% | +2.6% |
| 150 | 16.81 | +9.0% | +0.4% | −0.8% | −2.2% |
| 200 | 16.29 | +16.5% | +3.1% | +2.0% | +3.1% |

At y0/2, τ_eff is 0.83–0.95 against τ = 0.50–0.70. The outer layer's stress, 4–6 τ_w, reaches the inner layer through its large eddies. The rule recovers the "full wall size up to y0" of Result 34 without being told to.

**Scorecard flows and the frictionless wall.** Channel and Couette were solved wall to wall, so that each half has a real neighbour.

| Flow | Local | Imported stress (max \|σ − σ_self\|) | Plain smoothing |
|---|---|---|---|
| Channel 180 / 550–4179 | +10.3% / −1.7% to +0.6% | identical (≤ 1.4×10⁻¹⁴) | −2.5% / −7.9% to −11.8% |
| Couette 170–1975 | −2.7% to −7.0% | identical (≤ 5×10⁻¹⁴) | identical |
| Open channel 181–6010 | +0.4% to +3.5% | identical (0) | −6.4% to −9.4% |
| Pipe 496–12055 | +0.1% to +1.9% | identical (0) | −2.5% to −5.2% |
| CP0, Re 3000 / 6000 / 12000 (P) | −0.9% / −1.5% / −5.4% | identical | −7.1% / −6.9% / −9.9% |

The mirror subtraction is what makes the rule admissible. Plain smoothing fixes the wall jet just as well, but it breaks the channel by up to 12%.

**Annuli (held out: Orlandi, Soldati & Pirozzoli 2025, 16 cases, C frozen).** The annulus solver puts the zero-stress radius on a grid node and continues in C from the local solution. Grid-converged: n = 1000–4000 per side agree to 0.01%.

| r_i/gap | Local: C_f,i / C_f,o / ratio | Imported stress: C_f,i / C_f,o / ratio | Plain smoothing: ratio |
|---|---|---|---|
| 0.025 | −18.5% / +12.9% / −27.8% | −10.1% / +12.3% / −20.0% | −27.6% |
| 0.050 | −10.0% / +11.0% / −18.8% | −2.0% / +10.2% / −11.1% | −20.4% |
| 0.075 | −5.4% / +9.5% / −13.6% | +1.7% / +8.6% / −6.4% | −16.2% |
| 0.125 | +1.7% / +8.3% / −6.2% | +7.6% / +7.3% / +0.2% | −9.6% |
| 0.25 | +4.5% / +6.3% / −1.7% | +8.4% / +5.3% / +2.9% | −5.3% |
| 0.5 | +5.1% / +5.8% / −0.6% | +7.4% / +4.9% / +2.4% | −3.5% |
| 0.75 | +4.8% / +4.4% / +0.4% | +6.4% / +3.6% / +2.7% | −2.0% |
| 1.0 | +5.0% / +5.1% / 0.0% | +6.2% / +4.4% / +1.8% | −2.0% |
| 2.5 | +4.9% / +4.2% / +0.7% | +5.4% / +3.8% / +1.6% | −0.3% |
| 5.5 | +4.5% / +3.8% / +0.7% | +4.7% / +3.6% / +1.1% | +0.2% |
| 14.5–95.5 | +3.8–4.2% / +3.7–4.0% / −0.2 to +0.2% | +3.8–4.2% / +3.7–4.0% / −0.1 to +0.3% | −0.2 to +0.1% |
| mean \|err\| | 5.5% / 5.9% / 4.5% | 5.3% / 5.5% / 3.2% | 8.7% / 4.8% / 5.5% |

The four Zhao annuli at Re_b = 3000 were seen before, since they were used to choose the circumference factor. Their τ_i/τ_o is 1.128 / 1.215 / 1.591 against DNS 1.112 / 1.171 / 1.597; the local principle gives 1.108 / 1.179 / 1.478.

**Sensitivity**, reported after the frozen run and not used for any choice:
- At C/2, the wall jet is +2.7% to +8.1%, and r_i/gap = 0.025 has ratio −22.6%.
- At 2C, the wall jet is −6.7% to −1.1%, r_i/gap = 0.025 still has ratio −17.2%, and r_i/gap = 0.5 goes to +3.7%.

No value of C both closes the thinnest annulus and leaves the moderate ones alone.

**Data handling, disclosed.** In the first frozen run, δ_e at x/b = 200 was misplaced: the LDV profile ends at 4.5% of U_max, before the 1% point, and the edge finder returned 322 wall units. That gave +14.7%. The outer tail is now extrapolated linearly to the 1% point (δ_e⁺ ≈ 5300). The local-principle column does not use δ_e. In the first annulus run, the root finder also returned spurious roots for the near-symmetric cases. Continuation in C fixed this. Neither change touched C.

**Verdict.**
- **Wall-jet inner layer:** fixed. The five non-calibration stations go from +8% to +16.5% to −1.2% to +3.9%. That is as good as removing τ^p by hand, but here it comes from a rule that leaves every scorecard flow and CP0 exactly unchanged.
- **Thin-cylinder annulus:** about half fixed. The import has the right sign: the large outer region feeds the small inner one. C_f,i improves from −18.5% to −10.1% at r_i/gap = 0.025 and is within ±2% at 0.05–0.075. The worst ratio error falls from −28% to −20%, and the mean ratio error from 4.5% to 3.2%.
- **Cost:** moderate asymmetry, r_i/gap = 0.125–1, is over-corrected. The ratio goes from within ±0.7% to +1.8% to +2.9%. C_f,i rises 2–4 points above the uniform low-Re offset of about +4%.

So intensity import explains the wall jet completely, and the annulus only partly. The rest of the thinnest-cylinder deficit (r_i⁺ ≈ 12–35) is consistent with Result 25's reading: the viscous sublayer itself is curved, which no import of outer turbulence can supply. The rule has not yet been tested on the other asymmetric two-region flows it would change: curved channels, the spanwise-rotating channel, the azimuthal annulus, and Couette–Poiseuille with friction on both walls. Nor has it been tested in a forward wall-jet march, where δ_e and the outer stress would be predicted rather than measured.

## Result 40: Couette–Poiseuille with an interior zero-stress plane and friction on both walls (held out)

**Data.** Kuroda, Kasagi & Hirata DNS (ERCOFTAC case 046, THTLAB database; `data/couette_poiseuille_kkh/`). One wall is fixed and the other moves with the pressure-driven flow. The zero-stress plane lies inside the gap, at y/δ = 1.556, 1.813 and 1.974 from the fixed wall, and the moving wall carries a small stress of the opposite sign. This is the first held-out flow in which wall ownership splits the gap into two unequal regions that both carry friction. It is also the cleanest test of the imported-stress rule of Result 35, which changes the answer only in flows like this one. Script `validation/turbmom_cp_kkh.py`.

**Prediction.** Inputs are the forcing only: U_wδ/ν and the pressure gradient. Solve for the fixed-wall stress such that U(2δ) = U_w; the moving-wall stress then follows from the linear stress. Constants frozen, and C = 2.578 frozen from the wall jet.

| Case | Re_τ fixed: DNS / local / imported | Re_τ moving: DNS / local / imported | zero-stress y/δ: DNS / local / imported |
|---|---|---|---|
| CP1 | 148 / 147.9 (−0.1%) / 145.5 (−1.7%) | 79.0 / 79.1 (+0.1%) / 83.4 (+5.6%) | 1.556 / 1.556 / 1.505 |
| CP2 | 152 / 151.5 (−0.3%) / 151.1 (−0.6%) | 49.0 / 54.5 (+11%) / 55.6 (+14%) | 1.813 / 1.771 / 1.761 |
| CP3 | 154 / 155.5 (+1.0%) / 152.2 (−1.1%) | 17.7 / 15.7 (−12%) / 27.6 (+56%) | 1.974 / 2.020 / 1.936 |

**Reading.** The local principle with wall ownership predicts the fixed-wall friction within 1% and the zero-stress location within 0.04δ in all three cases. It gets the moving-wall friction exactly in CP1. The CP2 and CP3 moving-wall values are tiny fractions of the fixed-wall stress (10% and 1.3%), so they are very sensitive. A 2% imbalance in CP2's DNS stress, the source's least converged case, alone moves its Re_τ,m by about ±10%. Even so, the zero-stress plane, which sets that stress, is within 2.4% of the gap.

The imported-stress rule, unchanged from Result 35, makes every moving-wall prediction worse: +5.6% in CP1 and +56% in CP3. It also moves the zero-stress plane away from the DNS. Here the small region next to the moving wall does *not* import turbulence from its larger neighbour the way the wall-jet inner layer does.

**Verdict.**
- **Local principle:** this is a strong held-out confirmation of wall ownership. The friction on both walls is predicted from the forcing alone, at Re_τ ≈ 150, where the channel shows a +5% Re_τ bias.
- **Imported stress:** this is a counter-example. Taken with Result 35, the import mechanism is not set by region size alone. A wall-jet inner layer is fed, and a small Couette–Poiseuille region beside a moving wall is not. The difference is that the wall jet's neighbour is a *free* shear layer with large eddies and v′ ≈ 1.75u_τ, while here the neighbour is a wall layer.
- **Decision:** the imported-stress rule stays an optional, flow-class-specific correction for wall layers beneath free shear, not part of the principle.

**Addendum: four more held-out annuli** (Wang, Zhang & Zhao 2026, `data/annulus_wang2026/`, `validation/turbmom_annulus_wang.py`). Local principle with the own-wall circumference factor, frozen:

| η = r_i/r_o | Re_f | Re_τ inner: DNS / model | Re_τ outer: DNS / model | τ_i/τ_o: DNS / model |
|---|---|---|---|---|
| 1 (channel) | 2450 | 157 / 161.4 (+2.8%) | 157 / 161.4 (+2.8%) | 1.000 / 1.000 |
| 0.5 | 2450 | 164 / 166.7 (+1.6%) | 155 / 158.2 (+2.1%) | 1.120 / 1.110 |
| 0.1 | 2450 | 194 / 188.6 (−2.8%) | 153 / 155.5 (+1.6%) | 1.608 / 1.471 |
| 0.1 | 3062 | 233 / 226.2 (−2.9%) | 185 / 187.9 (+1.6%) | 1.586 / 1.449 |

Every wall is within ±3% in Re_τ. The stress ratio is 8–9% low only for the thin inner cylinder (r_i⁺ ≈ 22–26), the known curved-sublayer limit of Result 25.
## Result 37: the low-Re failure. Mostly a data-reading error; the real remainder is a stress-gradient effect on the buffer layer that a damping rule cannot isolate

**Data.** Hoyas–Jiménez channels at 180–4179 and the Pirozzoli pipe, Couette and open-channel profiles were used a priori (DNS mixing length only). Held out: the rest of the scorecard, the pipe at Re_τ 180 and 495 (Xiao et al. 2024, N = 0, solved at the DNS Re_b), the eight supersonic channels and pipes (Modesti & Pirozzoli), the four Zhao annuli and the 16 Orlandi annuli. Script `validation/turbmom_lowre_damping.py`, log alongside.

**1. Data audit, done first.** `data.py` takes each channel's Re_τ from the file header. The Re180 file's own grid (y⁺/(y/h) at the centre row) gives **Re_τ = 186.3**. With the header value, η runs to 1.035, the DNS bulk velocity is integrated past the centreline (U_b⁺ 16.26 instead of 15.71, 3.5% high) and the model is solved at the wrong Re. The Re550 file is at 546.7 (η stops at 0.994).

| Channel | Re_τ header / grid | Drag error, header Re (all earlier results) | Drag error, grid Re |
|---|---|---|---|
| 180 | 180 / 186.3 | +10.3% | **+1.7%** |
| 550 | 550 / 546.7 | −1.7% | −0.3% |
| 934, 2000, 4179 | unchanged to 0.2% | +0.2%, +0.6%, −0.5% | +0.3%, +0.1%, −0.5% |

So the headline "+10% at Re_τ 180", Result 23's "A = 29.4 needed" and the channel-180 numbers in Results 2, 11 and 16 are mostly this reading error. Result 16's fitted s = 0.42 also used the misread case; s was rounded to 1/2 and refitted on Re_τ ≥ 550, so the frozen constants are not affected. The corrected reading is an option, `load_all(channel_re_from_grid=True)`. The default is unchanged, so the existing logs reproduce.

**2. A priori, the remaining physical effect.** A damping constant was fitted to each DNS mixing length over y⁺ 5–30, with κ, p, q and the τ dependence frozen:

| Flow | A fit, low Re → high Re | U⁺(30), low Re → high Re |
|---|---|---|
| Channel 186 → 4179 | 29.6 → 26.9 | 13.81 → 13.42 |
| Open channel 181 → 6010 | 30.5 → 26.6 | 14.00 → 13.41 |
| Pipe 496 → 12055 | 27.9 → 25.9 | 13.64 → 13.28 |
| **Couette 170 → 1975** | **25.9 → 26.7, flat** | **13.28 → 13.38, flat** |

The buffer layer thickens at low Re only where the stress falls away from the wall. A = A∞/(1 + B·dτ/dy⁺) collapses all 23 profiles (A∞ = 26.3, B = 23.9, rms residual 0.35 in A). The same form in Kays–Crawford's pressure-gradient parameter ν dP/dx/(ρu_τ³), which is −2/Re_τ in a pipe, collapses them less well (rms 0.45). This is the physical cause the task asked for: it is a function of the wall stress gradient p⁺ = dτ/dy⁺, not of Re_τ. That is why Couette at 170 needs nothing.

**Rule fixed before solving.** A_eff = A/(1 + B p⁺) for p⁺ < 0, unchanged for p⁺ ≥ 0. Here p⁺ = dτ/dy⁺ at the wall: −1/Re_τ in channel, open channel and pipe; each wall's own value in the annulus; in compressible flow the local semi-local value −(μ̂/√ρ̂)/Re_τ. Couette and the zero-pressure-gradient boundary layer are unchanged by construction, and adverse gradients are not addressed. Two variants:
- **V0 (no fitted constant):** B = 7.1 × 4.25 = 30.2, Kays & Crawford's published favourable-gradient value.
- **V1 (one constant):** B fixed by zero drag error on the designated case, channel Re_τ 186.3 (read on its grid): **B = 4.86**.

Everything else is held out, and κ, A, p, q, c are frozen. The option is `const={"Bp": B}` in `principle.py` and `compressible.py`; the default is off.

**Why the drag needs B ≈ 5 when the buffer layer asks for ≈ 24.** At Re_τ 186 the model's U⁺ is 0.6 low at y⁺ 20–30 and 0.5 high at the centre. The buffer-layer deficit is mostly paid back by an outer-layer excess, so correcting the buffer layer alone (V0) over-shoots the drag.

| Held-out flow (drag error) | Principle, grid Re | V1 (B = 4.86) | V0 (B = 30.2) |
|---|---|---|---|
| Channel 547 / 934 / 2004 / 4179 | −0.3 / +0.3 / +0.1 / −0.5% | −0.8 / 0.0 / 0.0 / −0.5% | −3.4 / −1.4 / −0.6 / −0.8% |
| Open channel 181 | +3.5% | **+1.8%** | −7.9% |
| Open channel 541–6010 | +0.4 to +1.5% | +0.3 to +1.2% | −2.2 to +0.9% |
| Pipe 496 / 1132–12055 | +0.1% / +0.8 to +1.9% | −0.4% / +0.8 to +1.7% | −3.4% / 0.0 to +1.2% |
| Couette 170, 258 (and all Couette) | −3.5%, −3.9% | unchanged | unchanged |
| Pipe Re_τ 180 (λ at Re_b 5301) / 495 | +5.8% / +0.4% | +4.4% / −0.1% | −3.8% / −2.7% |
| Supersonic, Re_τ* ≈ 143–148 (A; B) | +8.2 to +15.7%; +8.0 to +13.6% | +6.4 to +14.1%; +6.2 to +12.1% | −4.6 to +4.6%; −4.3 to +3.5% |
| Supersonic, Re_τ* 335–680 (A) | −2.8 to +1.7% | −3.1 to +1.0% | −4.8 to −1.2% |
| Zhao annuli, Re_τ inner/outer (ε ≥ 1) | +1.9 to +2.6% | +1.0 to +2.1% | −8.3 to −1.1% |
| Zhao ε = 0.2, inner | −2.4% | −5.7% | −28% |
| Orlandi annuli r_i/gap ≥ 0.25: C_f,i / C_f,o / ratio | +3.8..+5.1 / +3.7..+6.3 / −1.7..+0.7% | +0.3..+3.0 / +2.1..+5.2 / −4.6..+0.5% | −39..−7.5 / −7.4..+0.1 / −39..0% |
| Orlandi r_i/gap ≤ 0.125, C_f,i | −18.5 to +1.7% | −31.4 to −4.7% | −45 to +19% |

The Re_τ ≥ 500 scorecard moves by at most 0.5 points under V1 (channel 547: −0.3% → −0.8%), so it passes the non-degradation test. The zero-pressure-gradient boundary layer is untouched.

**Verdict.**
1. **Most of the low-Re failure was a data-reading error.** Read on its own grid, the channel at Re_τ 186 is +1.7%, not +10%. The data loader should be switched to the grid value. That changes channel 180 and 550 in the existing logs, so it was left as an option for now.
2. **There is a real low-Re effect, and its cause is identified.** The buffer layer thickens as the stress gradient p⁺ = dτ/dy⁺ grows. It is absent in Couette (p⁺ = 0) and collapses channel, open channel and pipe on one curve a priori. But the model's drag error at low Re is the small difference between a buffer-layer deficit and an outer-layer excess, so a damping-only rule cannot capture it:
   - The one-constant rule (V1) passes every non-degradation test. It gains 1–2 points on the low-Re incompressible cases: open channel 181 +1.8%, pipe 180 +4.4%, Orlandi annuli +2–3%.
   - It makes thin inner cylinders worse (C_f,i −18% → −31% at r_i/gap = 0.025). At a thin convex wall the stress gradient comes from geometry (τ ∝ 1/r), not from the pressure gradient.
   - **V1 is not adopted as default.** Its gain is the size of DNS-to-DNS differences, and it has a failure mode.
   - The zero-constant Kays–Crawford rule (V0) over-corrects all incompressible flows (channel 186 −9%). Rejected.
3. **The supersonic low-Re error (+8% to +16%) is a different effect and is not fixed.** V1 removes only about 1.7 points. Its buffer-layer deficit is twice the incompressible one (U⁺ 1.4 low at y⁺ = 30 in CH15A against 0.6 in the channel at 186) and grows with the property variation (CH3). The buffer-layer-consistent V0 brings these cases to within ±5%. That suggests the outer-layer compensation present in incompressible flow does not occur in semi-local form. This is a lead, not a result: V0 fails incompressible flow, and nothing was fitted on the supersonic data.
4. **The open problem is restated.** The low-Re issue is now a compressible buffer layer at Re_τ* ≈ 145 (+8% to +16%) plus a residual incompressible +2% to +6% at Re_τ 160–190. The latter is set by dτ/dy⁺ in the buffer layer and offset in the outer layer. A fix has to treat both layers together. One candidate is an outer length that also feels p⁺; it was not tried here, so as not to add a second constant.
## Result 39: rough walls, outer similarity holds, the transitional roughness function does not follow from one constant

**Question.** Does the outer part of the principle (τ^p, stress-region ownership, (r/R)^q) carry over unchanged to rough walls once the near-wall part is given a roughness description, so that the whole roughness effect is a velocity shift ΔU⁺(k_s⁺)? And can ΔU⁺ be predicted by one displaced-origin rule with at most one constant, fixed on one designated case?

**Data** (`data/rough_wall/`, sources and columns in `README_source.txt`):
- **Nikuradse (1933)** uniform-sand pipes, NACA TM 1292 tables 2–7 (NTRS public scan). Six r/k (507, 252, 126, 60, 30.6, 15), Re 4×10³–10⁶, k_s⁺ 1–3000. The table text was OCR'd. A row was kept only if its printed log(v*k/ν) agrees with the value recomputed from the printed Re, λ and r/k: 324 rows kept, 29 dropped.
- **Yang, Stroh, Chung & Forooghi (2022, JFM 941 A47)**: DNS of irregular Gaussian roughness G24 in channels, k⁺ = 25–100 (Re_τ 250–1000). The mean profiles are the plot data that ship with the arXiv source. The authors give k_s = 1.05k.

Script `validation/turbmom_rough_wall.py` (log alongside). The option is `principle.length(..., roughness=dict(ks_plus, d0, dD))`, with smooth walls the default; the scorecard is unchanged.

**Rule fixed before solving.** The eddies see the wall displaced to a virtual origin d0·k_s below the nominal wall. τ and r/R stay functions of the true y, so the outer part is untouched:

    l+ = κ (y+ + d0 k_s+) (1 − e^(−(y+ + dD k_s+)√τ/A)) τ^p (r/R)^q

- **Rule 1** (declared first): dD = d0, one origin for both the length and the damping.
- **Rule 2** (declared after rule 1 failed on the held-out rows; still one constant, fitted on the same single case): dD = 1, so viscous damping is removed up to the grain tops.
- **Designated case** for d0: Nikuradse r/k = 60 at its highest Re (log Re 5.962, k_s⁺ = 500, fully rough). This gives d0/k_s = 0.0513 for rule 1 and 0.0396 ≈ 1/25 for rule 2, close to the classical roughness length z0 = k_s/30.
- Everything else is held out: 323 Nikuradse rows and four DNS profiles.
- **References, not tuned:** Colebrook (1939), and the Cebeci–Chang (1978) shift Δy⁺ = 0.9(√k_s⁺ − k_s⁺e^(−k_s⁺/6)) put into the same principle. Its two constants were fitted to the same sand data, so it is not a one-constant rule.

**A. Nikuradse friction factor, held out.** Error is λ_model/λ_data − 1, given as mean [min, max]:

| Regime (n) | Smooth principle | Rule 1 | Rule 2 | Cebeci–Chang | Colebrook |
|---|---|---|---|---|---|
| k_s⁺ < 5 (49) | −0.1% [−5, +8] | +1.2% [−4, +9] | +11.7% [+4, +26] | +0.1% | +15.1% |
| 5 ≤ k_s⁺ < 70 (145) | −28% | −22.0% [−46, +7] | +17.3% [+4, +33] | −5.6% [−12, +6] | +15.6% |
| k_s⁺ ≥ 70 (129) | −64% | −20.2% [−47, +13] | **+4.2% [−2, +14], rms 5.6%** | −11.3% [−29, −6] | +0.7% |

Rule 2's mean fully rough error is +3% to +6% at every r/k from 252 to 15 (k/R from 1/252 to 1/15): +5.9%, +6.1%, +4.7%, +3.7%, +3.1%. The roughness function, ΔU⁺ = U_b⁺ of a smooth pipe minus U_b⁺ at the same Re_τ, is binned below by k_s⁺:

| k_s⁺ | 1–3 | 5–8 | 8–12 | 12–20 | 20–35 | 35–70 | 70–150 | 150–400 | 400–3000 |
|---|---|---|---|---|---|---|---|---|---|
| Data | 0.18 | 0.70 | 1.56 | 2.82 | 4.51 | 6.42 | 8.41 | 10.48 | 13.67 |
| Rule 1 | 0.30 | 0.42 | 0.48 | 0.71 | 1.05 | 1.89 | 3.98 | 8.54 | 13.94 |
| Rule 2 | 0.97 | 2.43 | 3.24 | 4.46 | 5.82 | 7.46 | 9.06 | 10.76 | 13.66 |
| Colebrook | 1.18 | 2.83 | 3.55 | 4.48 | 5.50 | 6.85 | 8.54 | 10.54 | 13.66 |

**B. Outer similarity in the same rows.** (U_max − u_b)/v* from Nikuradse's printed u_b/U_max:
- **Data:** 3.77 (k_s⁺ < 5), 3.75 (transitional), 3.75 (fully rough), and 3.74–3.77 for every r/k. It does not move with roughness size, regime, or k/R up to 1/15.
- **Rule 2:** keeps it within 0.1–0.2. The level is the smooth principle's own (5.9–6.0, against smooth DNS 4.4–4.8: the known pipe-centreline excess, Result 4). Nikuradse's level of 3.75 is also below the DNS value for his smooth rows, so only the invariance is tested.

**C. DNS, irregular roughness (G24, channel, k_s = 1.05k given).** Model ΔU⁺ is taken relative to the smooth principle at the same h⁺:

| Re_τ | k_s⁺ | ΔU⁺ DNS | Rule 1 | Rule 2 | Cebeci–Chang | U⁺ rms above crest, rule 2 |
|---|---|---|---|---|---|---|
| 250 | 26 | 3.30 | 1.17 | 5.34 | 3.75 | 2.38 |
| 500 | 53 | 6.56 | 2.54 | 7.53 | 5.84 | 1.17 |
| 750 | 79 | 7.57 | 3.85 | 8.53 | 6.96 | 0.72 |
| 1000 | 105 | 8.58 | 5.09 | 9.17 | 7.77 | 0.88 |

At Re_τ 250–750, the DNS velocity defect (U_c − U)⁺ at y/h = 0.1, 0.2 and 0.5 is within 0.1–0.6 of rule 2, and within 0.5 of the smooth principle except at y/h = 0.1, Re_τ = 250 (1.1). At Re_τ = 1000 the DNS defect is 0.6–1.6 larger. That run is in the reduced M0 box (3H × 1H), so the difference is not attributed to roughness.

**Verdict.**
1. **Outer similarity: confirmed, and the outer part needs no change.** In Nikuradse's data the velocity defect is invariant to 1% from hydraulically smooth to k_s⁺ = 3000, and the DNS defect matches the smooth principle. With the near-wall part replaced by a displaced origin (rule 2), one constant fixed on one case predicts all 129 held-out fully rough Nikuradse rows within +4% (rms 5.6%), with τ^p and (r/R)^q unchanged. The two G24 DNS profiles in the fully rough range are within 0.7–0.9 U⁺ rms. The fitted d0 ≈ k_s/25 is close to the classical z0 = k_s/30, so the constant is physically the roughness length.
2. **The transitional regime fails (negative), and it fails for every single-constant origin rule tried.**
   - Rule 1 keeps the damping at the displaced origin. It is not fully rough until d0⁺ ≫ A, i.e. k_s⁺ ≳ 1000: ΔU⁺ is 2–6 too small for 10 < k_s⁺ < 400, and λ is −20% on average.
   - Rule 2 removes the damping up to the grain tops. It reproduces the Colebrook curve almost exactly (+17%), and like Colebrook it misses Nikuradse's late, inflectional rise. It also gives +12% where the sand is hydraulically smooth (k_s⁺ < 5).
   - The two rules bracket the data. Nikuradse's transition needs a threshold, below which the grains hide in the sublayer. That is a second, roughness-specific function: Cebeci–Chang has one with two constants fitted to sand and gets −6% (transitional), but −11% when fully rough.
   - The irregular G24 surface lies *below* Nikuradse in the transitional range (ΔU⁺ 3.3 at k_s⁺ = 26, against about 4.5 for sand), while rule 2 gives 5.3. So the transitional ΔU⁺ is not a function of k_s⁺ alone. No rule driven only by k_s can be universal there: it needs a second roughness-geometry input (for example skewness or effective slope).
3. **Status:** rough walls join the reliable class for k_s⁺ ≳ 70 (fully rough), given k_s. The transitional roughness function stays an input, not a prediction.
## Result 38: one rule for rotation and streamline curvature (stabilised factor + marginal cap), held out

**Data.**
- Brethouwer (2017), spanwise-rotating channel: 33 rows with Ro > 0.
- Porpora et al. (2026), curved channels: 25 cases, r_c/gap 3–40.5, Re_b 5000–87000.
- Soldati et al. (2025): R40 and R1, 18 cases.
- Moser & Moin (1987): 1 case.
- Orlandi et al. (2025), azimuthal annuli: 18 cases.

Script `validation/turbmom_rotcurv_rule.py`, log alongside. Errors are in wall friction τ_w (C_f), model/DNS − 1. Results 28 and 30 quoted Re_τ errors, which are about half as large.

**Rule fixed before solving** (script docstring, committed before the evaluation run).

Rotation enters through one signed rate Ω_s, the rotation component along the mean-shear vorticity: Ω_s = −Ω for system rotation, and Ω_s = U/r for streamline curvature (Bradshaw's analogy). With g the strain (U′, or dU/dr − U/r):
- B = 2Ω_s/g;
- Ri = B(1 + B);
- the mean absolute vorticity is g + 2Ω_s.

Each wall's stress region (wall to zero-stress surface, Result 32) is **stabilised** if sign(τ_w)·Ω_s > 0, and **destabilised** otherwise.
- **Destabilised region:** l → l/(1 + βRi), β = 2.299 frozen (Result 17b). Plus marginal stability: the absolute vorticity may not change sign, so U′ ≥ 2Ω and dU/dr ≤ −U/r. This needs no constant.
- **Stabilised region:** l → l·G(X), with G = (1 + aX)^(−m) and X = 2|Ω_s| d/u_τ,w. X is the local rotation rate over the turnover rate u_τ,w/d of the wall that owns the eddy. G replaces the Ri factor on that side. The form is the Result 29 collapse, made local (h → d, U_b/r_wall → U/r).
- **Fitting subset, stated in advance:** a and m only, fitted on Brethouwer Re_b = 5000 and 20000, all Ro > 0 (14 rows, both walls, least squares in ln τ_w). Then frozen.
- **Held out:** Brethouwer Re_b = 3000, 10000 and 30000–31600 (18 rows); all curved channels; annuli; Moser & Moin.
- **Caveat stated in advance:** β was fitted on Porpora R10, Re_b 40000, so the concave side of Porpora is not fully held out for β.
- **Comparison B0:** the Ri factor on both sides plus the cap (the Results 28/30 rule), with no new constant.

**One correction made during the evaluation.** In the first pass, and in Results 28 and 30, the cap was imposed even where |τ|/ν < 2|Ω_s|. Satisfying it there would need a negative eddy viscosity. The velocity gradient at the wall then exceeded τ_w/ν, so the reported wall stress disagreed with the profile. At high Ro this gave unstable walls far below the laminar value (−64% at Ro = 2.7). The cap is now limited to ν_t ≥ 0 (|g| ≤ |τ|/ν), for R38 and B0 alike. It changes nothing where the cap is met by turbulence, but it does change Result 28's high-Ro numbers. a and m were refitted on the same 14 rows: a = 2.90, m = 0.74 before, **a = 1.213, m = 1.166** after. No held-out set was used in either fit.

**Rotating channel** (τ_w error; Re_τ DNS → model):

| Re_b | Ro | Unstable R38 | Unstable B0 | Stable R38 | Stable B0 |
|---|---|---|---|---|---|
| *training* 20000 | 0.15 / 0.45 / 0.9 / 1.5 / 2.1 | +4.0 / +6.6 / −5.7 / −12.6 / −1.3% | +3 / +16 / +39 / +106 / +122% | −14.0 / −7.0 / +24.0 / −2.0 / +2.0% | +15 / +84 / +266 / +306 / +323% |
| *training* 5000 | 0.15 / 0.45 / 0.9 / 1.5 / 2.1 | +5.6 / −1.1 / −16.6 / −13.2 / −0.6% | +5 / +5 / 0 / +16 / +26% | +12.6 / +20.4 / +6.2 / +1.0 / +1.6% | +49 / +97 / +87 / +83 / +77% |
| held out 31600–30000 | 0.45 / 0.9 / 1.2 / 1.5 / 2.1 / 2.7 | +5.4 / −9.9 / −13.7 / −12.0 / +3.6 / −0.1% | +14 / +42 / +100 / +157 / +193 / +123% | −17.8 / −16.8 / +4.1 / −2.4 / −4.1 / +1.2% | +70 / +188 / +394 / +432 / +435 / +413% |
| held out 10000 | 0.45 / 0.9 / 1.2 / 1.5 / 2.1 | +5.3 / −12.2 / −16.8 / −11.3 / −1.2% | +13 / +16 / +29 / +52 / +59% | +14.6 / +13.2 / +3.1 / +0.6 / +1.3% | +110 / +158 / +161 / +169 / +163% |
| held out 3000 | 0.15 / 0.45 / 0.9 / 1.2 / 1.5 | +3.3 / −6.4 / −17.7 / −19.4 / −14.3% | +3 / −2 / −8 / −7 / +1% | +19.4 / +8.8 / +2.8 / −0.8 / −0.6% | +55 / +59 / +51 / +44 / +43% |

On the 18 held-out rows the median |error| is 8.1% on the unstable wall (max 19.4%, 10 within ±10%) and 3.6% on the stable wall (max 19.4%, 13 within ±10%). B0 gives 35% and 162%. The laminarised rows (Ro ≥ 2.1) come out at the laminar friction on both walls. The remaining error is an unstable wall that is 10–19% low at Ro = 0.9–1.5.

**Curved channels and annuli** (τ_w error, R38 / B0):

| Set | Convex (stabilised) wall | Concave (destabilised) wall |
|---|---|---|
| Porpora r_c/gap 20–40.5, Re_b ≥ 10000 (8) | −4.1% to +5.9% (B0 +4.6% to +11.2%) | −5.0% to +1.8% (B0 −6.1% to +0.7%) |
| Porpora r_c/gap 10, Re_b ≥ 20000 (3) | −11.0% to −8.4% (B0 +4.3% to +8.3%) | +3.0% to +3.7% |
| Porpora r_c/gap 3–6, Re_b ≥ 20000 (6) | −21.9% to −1.5% (B0 +5.1% to +35.8%) | +6.3% to +10.9% (B0 the same to 1%) |
| Porpora, Re_b = 5000 (all r_c) and Re_b = 10000 at r_c/gap 3–10 (8) | −0.2% to +41.3% (B0 +20.8% to +54.9%) | +1.9% to +12.9% |
| Soldati R40, Re_b ≥ 7500 (6) | +1.2% to +6.6% (B0 +5.9% to +11.7%) | −5.3% to +4.4% |
| Soldati R40, Re_b 3000–5000 (3) | +23.5% to +55.2% (B0 +29.8% to +63.3%) | −1.3% to +1.9% |
| Soldati R1, r_c = gap (9) | −39.4% to −22.0% (B0 −19.6% to +11.2%) | −21.0% to −5.3% (B0 −20.4% to +0.3%) |
| Moser & Moin (1) | +5.7% (B0 +11.2%) | −2.6% (B0 −3.4%) |
| Orlandi annuli, r_i/gap 40–95.5 (4) | +6.7% to +20.0% (B0 +9.2% to +26.1%) | +0.4% to +2.0% |
| Orlandi, r_i/gap 1.5–24.5 (6) | −8.0% to +37.3% (B0 +8.8% to +53.7%) | −7.4% to +5.1% |
| Orlandi, r_i/gap ≤ 1 (8) | −46.5% to −13.1% (B0 −46.5% to −0.1%) | −18.6% to +9.0% (B0 the same to 1%) |

Per-case values are in the log. Summary of median |error| (R38 | B0):
- Porpora: convex 8.9% | 11.2%, concave 5.0% | 5.1%.
- Soldati: convex 22.5% | 11.4%, concave 5.3% | 5.2%.
- Orlandi: convex 20.4% | 25.2%, concave 3.0% | 2.7%.

The grid gives the same values to 0.1% at n = 1500 and n = 3000.

**Rotating pipe: out of scope.** The rotation axis lies along the flow, perpendicular to the mean-shear vorticity, so Ω_s = 0 and the rule reduces to the plain principle. That predicts no drag reduction: +6% to +221% too much friction (Result 20, "no curvature term"). Its drag reduction acts through the swirl and the azimuthal stresses (Result 29c), which an isotropic eddy viscosity does not carry. The rule is stated for rotation aligned with the mean-shear vorticity: spanwise system rotation and streamwise curvature.

**Verdict.**
1. **Rotation: a success on held-out data.** One rule, with two constants fitted on 14 rows, predicts the 18 held-out rotating-channel rows on both walls. That includes laminarisation at Ro ≥ 2.1. The stable-wall error falls from +43% to +459% (B0) to −18% to +19%, and the friction-velocity ratio is now right. Most of the gain on the unstable wall at high Ro comes from making the cap consistent (ν_t ≥ 0).
2. **Curvature, mild (r_c/gap ≥ 20, or R40 at Re_b ≥ 7500, plus Moser & Moin): the factor transfers from rotation to curvature with no refit.** Convex −4% to +7%, better than the curvature-fitted Ri factor; concave unchanged.
3. **Curvature, strong (r_c/gap ≤ 10 at high Re, r_c = gap): the transfer fails in the opposite direction.** The convex wall is under-predicted by up to 22% at r_c/gap 3–10 and by 22–39% at r_c = gap, where B0 was better. Using the local U/r as the effective rotation over-states the stabilisation when U/r varies strongly across the gap. This is the same breakdown of Bradshaw's analogy that Result 29 saw above X ≈ 12, now inside the closure.
4. **Low Re on convex walls: still not fixed.** At Re_b ≤ 5000 with r_c/gap ≥ 6, and in the R_b ≈ 5000 annuli at r_i/gap 5.5–24.5, the convex wall is over-predicted by 14–55% (B0: 27–63%). Proximity to relaminarisation is not a function of X.
5. **The destabilised side is as in Results 28–30.** It is within ±13% wherever r_c ≥ 1.5 gap. The cap over-shoots by 14–21% at r_c = gap for Re_b ≤ 10000, and by 14–19% in the annuli with r_i/gap 0.125–0.75.

So the stabilised-side collapse is now a predictive local factor for rotation, and for weak curvature. It is not yet the single rule for all curvature: strong curvature needs an effective rotation rate other than the local U/r. Any change to that would be chosen after seeing these held-out curvature results, so it would need new held-out data.
## Result 36 (negative): a stress-region rule for the free-shear eddy length

**Question.** Result 18 bounds free-shear eddies by the two turbulent edges, and jets spread 19–65% too fast. Is there one rule, stated only with the principle's ingredients (bounding surfaces, zero-stress surfaces as stress-region boundaries, the stress factor), that predicts the plane jet, round jet, mixing layer, plane wake and wall-jet outer layer together?

**Data.** Measured spreading rates as in Result 18: plane jet 0.10–0.11, round jet 0.086–0.102, plane wake 0.075–0.103 (depends on the body), mixing layer 0.06–0.11 (0.069 at U2/U1 = 0.6, Bell & Mehta), wall jet 0.073–0.081 with y_m/y½ = 0.13–0.17. Script `validation/turbmom_freeshear_region.py`, log alongside. Solvers: `symmetric_rule` and `mixing_layer_rule` in `src/turbmom/freeshear.py`, and the `outer=` option of `src/turbmom/walljet.py`. These are new functions and options; the code used by earlier scripts is unchanged.

**Rule fixed before solving.** A *free stress region* is a region with one sign of shear stress that touches no wall. In a jet or wake it is each half, from the centre plane or axis (a zero-stress surface) to the edge. In a mixing layer it is the whole layer. In a wall jet it is the outer layer, from the zero-stress height y0 to the edge. W is its width. Edges sit at c × the 1% point, as before, and H(a,b) = d_a d_b/(d_a+d_b). Five readings:

| Rule | Length in a free stress region |
|---|---|
| edges (Result 18) | κ H(two turbulent edges) |
| region | κ H(the region's own boundaries): eddies do not cross a zero-stress surface |
| cap | κ min(H(edges), W/4): no eddy larger than the largest harmonic eddy its region holds |
| uniform (Prandtl) | (κ/4) W |
| stress | κ H(edges) (τ/τ_max,region)^p: the wall flows' stress factor, normalised by the region's own peak stress |

- **Zero new constants:** κ = 0.401, c = 1.118, p = 0.639 and q = 0.352 (round jet) are frozen from wall flows. The round jet is also shown without the axis factor.
- **One-constant variant:** each rule's overall factor is fitted on one designated case, the mixing layer at r = 0.6 (S = 0.069), chosen before any other case was solved. For the free flows S ∝ λ² exactly, so the fit rescales every S by the same number. The wall jet is re-marched with the fitted constant.
- **Wall jet:** below y0 the principle is unchanged. Rates are at dx = 0.005 y½ (dx = 0.01 agrees within 4%).

**Zero new constants (S predicted; error outside the measured range):**

| Flow | edges | region | cap | uniform | stress |
|---|---|---|---|---|---|
| Plane jet | 0.181 (+65%) | 0.030 (−70%) | **0.097 (−3%)** | 0.118 (+7%) | 0.079 (−21%) |
| Round jet, q = 0.352 | 0.124 (+22%) | 0.001 (−99%) | 0.056 (−35%) | 0.064 (−25%) | 0.048 (−45%) |
| Round jet, q = 0 | 0.216 (+112%) | 0.032 (−63%) | 0.118 (+16%) | 0.145 (+42%) | 0.085 (−2%) |
| Plane wake | 0.070 (−7%) | 0.011 (−85%) | 0.036 (−52%) | 0.043 (−42%) | 0.032 (−58%) |
| Mixing layer r = 0.6 | 0.066 (0%) | 0.066 (0%) | 0.066 (0%) | 0.147 (+34%) | 0.035 (−42%) |
| Wall jet | 0.097 (+20%) | 0.059 (−19%) | 0.097 (+20%) | march fails | 0.026 (−65%) |
| Wall jet y_m/y½ | 0.094 | **0.145** | 0.094 | – | 0.27 |

**One constant fitted on the mixing layer** (length factors: edges/region/cap 1.026, uniform 0.685, stress 1.414):

| Flow | edges | region | cap | uniform | stress |
|---|---|---|---|---|---|
| Plane jet | +74% | −69% | 0% | −45% | +44% |
| Round jet, q = 0.352 | +28% | −99% | −31% | −65% | 0% |
| Round jet, q = 0 | +123% | −61% | +22% | −21% | +65% |
| Plane wake | −2% | −84% | −50% | −73% | −16% |
| Wall jet | not run | −16% (y_m/y½ 0.140) | +24% | march fails | −54% |

**Length factor each flow needs** (√(S_meas,mid/S_pred), zero-constant rules). A single-constant rule can only work if a column is the same number for every flow:

| Flow | edges | region | cap | uniform | stress |
|---|---|---|---|---|---|
| Plane jet | 0.76 | 1.88 | 1.04 | 0.94 | 1.15 |
| Round jet (q = 0.352 / 0) | 0.87 / 0.66 | 11 / 1.71 | 1.29 / 0.89 | 1.21 / 0.81 | 1.41 / 1.06 |
| Plane wake | 1.13 | 2.82 | 1.58 | 1.43 | 1.68 |
| Mixing layer | 1.14 | 1.14 | 1.14 | 0.76 | 1.57 |
| Wall jet | 0.89 | 1.14 | 0.89 | – | 1.74 |

**What it shows.**
- **The cap fixes the plane jet with nothing fitted** (−3%) and leaves the mixing layer untouched, because there the whole layer is one region and the harmonic length never exceeds κW/4. The cap value κ/4 = 0.100 W also matches the measured peak eddy length a priori (Result 24): 0.088 W in the plane jet and 0.10 W in the round jet. But it does nothing for the wall jet (+20%): there the outer length is already bounded by the wall, and its peak is within 5% of κW/4. It also breaks the round jet (−35% with the axis factor, +16% without) and the wake (−52%).
- **The region reading** (eddies stop at a zero-stress surface) collapses jets and wakes by 63–99%. With a self-consistent edge the solution narrows, which pulls the edge in further. One exception is real: in the wall jet it puts the velocity maximum at y_m/y½ = 0.145, inside the measured 0.13–0.17, for the first time in this study (the principle gives 0.094). The price is a spreading rate 16–19% too low.
- **Uniform length (Prandtl)** is close for the plane jet (+7%), but over-predicts the mixing layer by 34%. Fitted on the mixing layer, it misses the plane jet by 45%. In the wall-jet march, a length that does not vanish at the edge drives the 1% edge outward without bound: momentum is not conserved and the march fails at both step sizes. This is a numerical ill-posedness, not a converged prediction.
- **The stress factor**, normalised by the region's peak stress, shrinks every flow: the mixing layer by 42% and the wall jet by 65%. Fitted on the mixing layer it hits the round jet with the axis factor (0%) and the wake (−16%), but over-predicts the plane jet by 44% and under-predicts the wall jet by 54%. The wall-flow constants do not transfer through the stress factor.
- **Two ratios do not depend on the rule.** Every rule tried predicts S_wake/S_plane-jet = 0.37–0.40; the measured ratio is 0.71–0.98. A jet half and a wake half have the same stress-region topology and nearly the same stress shape, so any local rule built from that geometry gives them almost the same length. Measurements need wake eddies about 1.4–1.6× larger relative to the region. Similarly, the round/plane-jet ratio is 0.55–0.68 with the pipe's axis factor and 1.07–1.23 without, against 0.82–1.0 measured. Every rule would need an axis exponent of roughly a third of the pipe's, and fitting that would mean tuning on a held-out case.

**Verdict.** Negative. No rule tried predicts all five flows with zero or one constant. The best zero-constant rule, the region cap κ min(H(edges), W/4), predicts the plane jet (−3%) and the mixing layer (0%), but misses the round jet (−35%/+16%), the wake (−52%) and the wall jet (+20%). That is no better overall than the edge-to-edge rule of Result 18, which already got the wake and mixing layer.

The structural finding is the wake/jet ratio, which is fixed at about 0.38 by the stress-region geometry, whatever the length shape, against 0.71–0.98 measured. A wake carries eddies that are large for its stress region, a jet eddies that are small for it. The difference is not visible in the bounding surfaces, the zero-stress surfaces or the stress shape. It points, as in Result 34, to an input the local principle does not have: the history or origin of the turbulence (body-generated and decaying in the wake, self-produced in the jet). The measured spread of wake rates with the body that made them (0.075–0.103) says the same thing.

The region reading's correct wall-jet y_m/y½ is worth keeping as a clue: the zero-stress surface does separate the wall-jet's inner and outer eddies. But it cannot be adopted while the same rule fails the free jets.

## Result 42: the supersonic low-Re error is an intrinsic-compressibility thickening of the stress-gradient buffer layer; a one-constant rule fixes channels and pipes, the blind duct test is mixed

**Data.** Modesti & Pirozzoli supersonic cold-wall channels (CH15A/B/C, CH3) and pipes (P15A/B/C, P3); the supersonic square ducts D15A, D15B, D3 (Modesti, Pirozzoli & Grasso). Incompressible references: Hoyas–Jiménez channels read on their own grid (Result 37), Pirozzoli pipes and open channels, and the Xiao et al. pipe at Re_τ 180 (N = 0). Script `validation/turbmom_compressible_lowre.py`, log alongside.

**1. Data audit, done first.** No misread like the incompressible Re180 channel was found.
- Columns are read correctly: ρT = 1 within 1.4%, and the van Driest column is reproduced by integrating √ρ dU⁺.
- **Pipes are self-consistent.** The profile reproduces the header C_f to 0.1%. P15B, P15C and P3 also reproduce the header Re_b; P15A's Re_b = 6000 is nominal, since profile and header C_f agree at 5897.
- **Channels have a mass-flux gap.** Their profile mass flux is 1.1–1.4% below the nominal Re_b at every Re. The near-wall total stress is also 2–3% below 1 − y/h, so the velocity column is slightly low. CH15A's y⁺ column also uses Re_τ = 216.9, against the header 215.6.
- **The channel header C_f is not used.** It is a different normalisation: 0.587 × 8(Re_τ/Re_b)² at both Mach numbers.
- **Effect.** Reading the channels with the header (Re_τ, Re_b) pair raises their drag error by about 2.4 points at every Re: CH15A +8.2% → +10.8%, CH15B +1.7% → +3.9%. So the low-Re gaps (CH15A − CH15B, P15A − P15B) do not come from data reading. The profile-consistent reading of the earlier scripts is kept, but the ±2.4-point reading uncertainty of the channel drag should be kept in mind.

**2. A priori: where the error is.**
- **Velocity transformation (rejected as a cause).** The semi-local principle is exactly Trettel–Larsson-consistent. With S* = μ̂ dU⁺/dy⁺ = dU_TL/dy* and l* = κy* D(y*√τ) τ^p, the balance (μ̂ + ρ̂ l⁺²|S|)S = τ becomes the incompressible law (1 + l*²|S*|)S* = τ. In TL units the model's buffer layer is nearly universal: U_TL(30) = 13.2–13.4 for all eight cases. The question is therefore where the DNS departs from TL, not which transformation to use.
- **Outer compensation (Result 37's lead was wrong).** It is present in semi-local form, not absent. The model's outer gain between y*/Re*_c = 0.2 and the centre is +1.3 in CH15A and CH3, against +1.05 in the channel at 186. What differs is the buffer-layer deficit at y*/Re*_c = 0.2: −1.2 to −1.4 in CH15A and CH3, against −0.5 in the channel at 186. The same outer gain no longer pays it back.
- **Buffer thickness (damping constant fitted to the DNS mixing length, y* 5–30).** The input that collapses it is p* = dτ/dy*, the stress gradient per semi-local length. This includes the property stretching, p* = −(1/Re_τ)/(dy*/dy⁺). Fitted on 18 incompressible profiles, A = 26.4/(1 + 26.4 p*) predicts CH15B, CH15C, P15B and P15C within 0.9, and CH15A within 1.2. Most of the supersonic thickening is therefore the ordinary stress-gradient effect at |p*| ≈ 1/143. Left over: CH3 +2.4, P15A +4.7, P3 +6.2 (incompressible pipe 180 +1.3, channel 186 −1.1).
- **Property-gradient input (rejected).** The growth rate of the local viscous length μ̂/√(ρ̂τ), the semi-local Re-gradient idea, predicts A = 40–70 or a singular law.

**3. The drag-relevant thickening.** The uniform A that zeroes each drag error, solved the same way for every case:

| | A needed | Excess over incompressible ref. | Excess / M_τ |
|---|---|---|---|
| Channel 186 / open channel 181 / channel 547 | 25.9 / 26.7 / 25.1 | | |
| Pipe 180 / pipe 496 | 28.2 / 25.3 | | |
| CH15A (Re* 143, M_τ 0.080) | 29.0 | +3.1 | 39 |
| CH3 (Re* 143, M_τ 0.113) | 30.3 | +4.4 | 39 |
| P15A (Re* 145, M_τ 0.084) | 31.7 | +3.6 | 42 |
| P3 (Re* 148, M_τ 0.117) | 32.7 | +4.6 | 39 |
| CH15B, CH15C, P15B, P15C (Re* 335–680) | 26.0, 25.6, 25.2, 23.8 | +0.9, +0.6, −0.1, −1.5 | 13, 9, −1, −21 |

- **The pipe/channel difference is not compressibility.** It is about +2.5 in both incompressible and supersonic flow; it is the incompressible pipe's own low-Re offset (pipe 180 is +5.8%).
- **At Re* ≈ 145 the supersonic excess is proportional to M_τ,** with the same coefficient in channel and pipe. CH15A and CH3 have the same Re* and p* but different excess, so a pure Re* or stress-gradient effect is ruled out.
- **The excess is near zero at Re* ≥ 335,** so an Re-independent M_τ shift is ruled out too.
- **The physical cause** is the product M_τ × |p*|: intrinsic compressibility amplifying the stress-gradient thickening of the buffer layer. The incompressible calibration of the principle already carries the incompressible part of that thickening, balanced by its outer layer; the compressible amplification is not.

**Rule fixed before solving.**
- **Form:** A_eff = A/(1 + B_M M_τ p*) for p* < 0 (A unchanged otherwise). p* is the local semi-local stress gradient above; M_τ = u_τ/c_w is the model's own friction Mach number (M_b/u_b⁺).
- **Constant:** one new constant, B_M, fixed by zero C_f error on **CH15A, step A** (DNS density and viscosity): **B_M = 233**. κ, A, p, q and ω are frozen.
- **Incompressible flows are unchanged by construction** (M_τ = 0); checked, maximum C_f change 0.
- **Zero-constant comparison, fixed in advance:** Hasan, Larsson, Pirozzoli & Pecnik (2023), A⁺ → A⁺ + 19.3 M_τ (their A⁺ = 17), transferred as the same relative thickening.
- **The form was chosen from sections 2–3,** which use all eight channels and pipes. Those eight are therefore not blind for the form, only for the coefficient. The three ducts were never solved with any variant before the rule was fixed: they are the blind test.
- **Options (off by default):** `const={"BM": 233.1}` in `compressible.py` (with `M_b=` for step A) and in `compressible_duct.py`.

**Held-out C_f error (step A: DNS properties / step B: temperature predicted):**

| Case | Re* | Principle | Rule (B_M = 233) | Hasan (no constant) |
|---|---|---|---|---|
| CH15A (designated) | 143 | +8.2 / +8.0% | 0.0 / +0.1% | +3.0 / +2.9% |
| CH3 | 143 | +11.4 / +10.0% | **−1.6 / −2.2%** | +3.6 / +2.6% |
| P15A | 145 | +12.8 / +12.3% | **+4.5 / +4.4%** | +7.3 / +7.0% |
| P3 | 148 | +15.7 / +13.6% | **+2.9 / +1.9%** | +7.6 / +6.1% |
| CH15B | 335 | +1.7 / +1.5% | −1.1 / −1.2% | −2.5 / −2.7% |
| CH15C | 680 | +0.9 / +0.6% | −0.3 / −0.5% | −2.7 / −3.0% |
| P15B | 337 | 0.0 / −0.4% | −2.8 / −3.1% | −4.3 / −4.7% |
| P15C | 669 | −2.8 / −3.3% | −4.0 / −4.4% | −6.4 / −6.9% |
| Duct D15A, blind | 146 | +9.3% | **−0.6%** | +4.3% |
| Duct D3, blind | 140 | +10.6% | −5.6% (n = 140: −5.7%) | +3.6% |
| Duct D15B, blind | 342 | −6.9% | −10.9% | −10.8% |
| Incompressible scorecard | | | unchanged (M_τ = 0) | unchanged |

The centreline temperature is unchanged to within 1% (T_c/T_w DNS / rule: CH3 2.570 / 2.584, P3 2.804 / 2.787). The duct is grid-independent (n = 100 and 140 agree to 0.1%).

**Verdict.**
1. **Cause.** The supersonic low-Re error is not a data-reading error and not a velocity-transformation inconsistency; the principle is exactly TL-consistent. It is a buffer layer thicker than the incompressible calibration carries, which the outer layer, compensating as it does in incompressible flow, cannot pay back. Two parts:
   - (a) the ordinary stress-gradient thickening at the larger semi-local gradient p* (|p*| ≈ 1/143 against 1/186 for the channel at 186);
   - (b) an intrinsic-compressibility amplification proportional to M_τ, with the same size in channels and pipes, that vanishes at Re* ≥ 335.

   The low-Re pipes carry, in addition, the incompressible pipe's own low-Re offset (about +4 points, as for pipe 180).
2. **Fix, channels and pipes.** The one-constant rule, fixed on CH15A, brings the held-out low-Re channel and pipes from +10.0% to +15.7% to between −2.2% and +4.5%, in both steps. P15A's +4.5% is the incompressible pipe offset. The price is at Re* ≥ 335: CH15B and CH15C improve, but P15B moves 0.0 → −2.8% and P15C −2.8 → −4.0%. Hasan et al.'s Re-independent shift, with no constant, does about half as much at low Re and costs twice as much at high Re (P15C −6.4%). In these DNS an M_τ shift belongs at low Re only.
3. **Blind duct test: mixed.**
   - D15A is fixed: +9.3% → −0.6%.
   - D3 is over-corrected: +10.6% → −5.6%.
   - D15B, at Re* 342, worsens: −6.9% → −10.9%, past the duct's −7% isotropic ceiling.

   The duct's forcing-set stress is the laminar stress field (Result 19). Along the wall bisector it falls about 1.5× faster than 1 − η, so the duct's p* is about 1.5× the channel's at the same Re* (−0.0045 against −0.0030 at D15B). A rule driven by the stress gradient inherits that error. The duct test therefore shows the rule's main weakness: the gradient p* must be right, and the duct's laminar stress field does not give it.
4. **Not adopted as default.**
   - The form was chosen with all eight channels and pipes in view.
   - The blind test passes on one duct of three.
   - The high-Re pipes lose 1–3 points.

   What stands is the diagnosis: TL-consistency of the principle, outer compensation present, p* collapsing the buffer layer, and the M_τ × |p*| excess. The incompressible scorecard is untouched.
5. **Next.** Test the rule with a better stress-gradient input in the duct: the stress field of the turbulent rather than the laminar solution, or the channel form 1 − η along each wall's normal. Then test it on supersonic boundary layers, where p* = 0 at zero pressure gradient, so the rule predicts no low-Re offset there.
## Result 41 (mostly negative): turbulence history fixes jets as a class, but not the wake/jet ratio

**Question.** Result 36 found that every local rule built from stress-region geometry predicts S_wake/S_plane-jet = 0.37–0.40, against 0.71–0.98 measured. The hypothesis was that the missing input is the turbulence's history: wake turbulence is made upstream and carried downstream, while jet turbulence is produced locally as ν_t grows. Can one history ingredient that is the principle exactly in parallel wall flows predict the plane jet, the round jet, the plane wake, the mixing layer and the wall-jet outer layer together?

**Data.** The measured spreading rates are those of Results 18 and 36:
- plane jet 0.10–0.11;
- round jet 0.086–0.102;
- plane wake 0.075–0.103 (depends on the body);
- mixing layer 0.06–0.11;
- wall jet 0.073–0.081, with y_m/y½ = 0.13–0.17.

Script `validation/turbmom_freeshear_history.py`, log alongside. The code is `symmetric_history` and `mixing_layer_history` in `src/turbmom/freeshear.py`, and the `history=` option of `walljet.march`. These are new functions and options: every default is unchanged.

**Rule fixed before solving** (commit 5a72c30). The equilibrium is the principle's free-shear reading (Result 18): l = κH(edges) and ν_eq = l²|∂U/∂y|. The round jet is run both with and without the pipe's axis factor. A carried quantity q relaxes toward its equilibrium **along the mean flow only**:

    U ∂q/∂x + V ∂q/∂y = (q_eq − q)/T,   T = λ l/u_T

There is no transverse diffusion, so every parallel flow (channel, pipe, Couette, open channel, Couette–Poiseuille) is the local principle to the last digit. Two readings of what is carried:
- **H-ν.** q = ν_t and u_T = √(ν_t|∂U/∂y|). This is Result 14's lag, with **λ = 9.61** fixed on one boundary-layer station.
- **H-σ.** q = σ, a stress-like intensity: Dσ/Dt = ν_t S² − σ^{3/2}/(λl), with ν_t = l√σ. The production is the principle's own ν_tS², and the dissipation is set so that the equilibrium is the principle. **λ = 1** is the energy-equation value.

With **zero new constants**, H-ν uses λ = 9.61 and H-σ uses λ = 1. In the **one-constant** variants, λ is refitted for each reading on **one designated case, the plane jet (S = 0.105)**, and then frozen. In similarity variables the advection becomes S λ Λ (n f q − b q′), where n is the downstream growth exponent of q and b is the inward entrainment velocity. For ν_t, n is +½ in the plane jet, 0 in the round jet and the wake, and +1 in the mixing layer. For σ, n is −1, −2, −1 and 0 in the same flows. The wall jet is marched over the whole layer with the principle unchanged as the equilibrium, at dx = 0.01 and 0.005 y½.

**Amendment, disclosed** (commit 8f5276e). On the designated plane jet, with u_T taken from q alone, entrained non-turbulent fluid (q = 0) is an absorbing state. The turbulent front is then not unique, and the fixed-point iteration cycles, with S wandering between 0.051 and 0.054. Result 14's literal form has τ = (ν + ν_t)|∂U/∂y|, so that molecular seed was kept: u_T² = (ν + ν_t)|∂U/∂y| for H-ν, and σ + ν|∂U/∂y| for H-σ, with Re = U_s y½/ν = 10⁴. Sensitivity runs move S by +3% to +19% at 10³ and by +2% to −8% at 10⁵ (table below). The largest shifts are for H-ν in the mixing layer; H-σ moves by 4% at most. No other case had been solved when this change was made.

**Post-hoc variant, disclosed** (commit bf002fc). The plane-jet calibration scan showed that H-σ with Result 14's λ = 9.61 gives S = 0.097. That variant has zero new constants and was added before any held-out case was solved. It was chosen by looking at the designated case, so it is equivalent to a one-constant fit there.

**Also tried, no solve needed.** Result 35's imported stress (C = 2.578) is the transport ingredient that already exists. In a jet or a wake the two halves are mirror images, and a mixing layer is a single region, so σ − σ_self ≡ 0. Checked numerically on the plane jet: 1.6×10⁻¹⁴. That ingredient therefore leaves every free flow at Result 18.

**Predicted S** (in brackets: the error outside the measured range; *cal* marks the designated case):

| Flow | Measured | Result 18 | H-ν, λ 9.61 | H-σ, λ 1 | H-ν fit, λ 1.68 | H-σ fit, λ 7.36 | H-σ, λ 9.61 (post hoc) |
|---|---|---|---|---|---|---|---|
| Plane jet | 0.100–0.110 | 0.181 (+65%) | 0.053 (−47%) | 0.150 (+36%) | 0.105 *cal* | 0.105 *cal* | 0.097 (−3%) |
| Round jet, q = 0.352 | 0.086–0.102 | 0.124 (+22%) | 0.054 (−37%) | 0.116 (+13%) | **0.090 (0%)** | **0.102 (0%)** | **0.096 (0%)** |
| Round jet, q = 0 | 0.086–0.102 | 0.216 (+112%) | 0.066 (−24%) | 0.185 (+82%) | 0.128 (+25%) | 0.132 (+29%) | 0.121 (+19%) |
| Plane wake | 0.075–0.103 | 0.070 (−7%) | 0.024 (−68%) | 0.060 (−20%) | 0.044 (−42%) | 0.047 (−38%) | 0.044 (−42%) |
| Mixing layer, r = 0 / 0.6 / 0.9 | 0.06–0.11 | 0.071 / 0.066 / 0.066 (0%) | 0.030–0.033 (−45% to −51%) | 0.062 / 0.059 / 0.060 (0%, −2%, 0%) | 0.047–0.050 (−16% to −21%) | 0.044–0.047 (−22% to −27%) | 0.041–0.045 (−25% to −31%) |
| Wall jet (dx = 0.005) | 0.073–0.081 | 0.097 (+20%) | 0.053 (−28%) | fails at dx 0.005 (0.071 at dx 0.01) | 0.066 (−9%) | **0.075 (0%)** | **0.074 (0%)** |
| Wall jet y_m/y½ | 0.13–0.17 | 0.094 | 0.148 | 0.115 (dx 0.01) | 0.123 | 0.114 | 0.117 |

**Ratios** (measured: wake/plane jet 0.71–0.98; round/plane jet 0.82–1.0):

| Variant | Wake/plane jet | Round/plane jet, q = 0.352 | Round/plane jet, q = 0 |
|---|---|---|---|
| Result 18 | 0.38 | 0.68 | 1.19 |
| H-ν, λ 9.61 | 0.46 | 1.02 | 1.23 |
| H-σ, λ 1 | 0.40 | 0.77 | 1.24 |
| H-ν fit | 0.42 | 0.86 | 1.22 |
| H-σ fit | 0.45 | 0.97 | 1.25 |
| H-σ, λ 9.61 | 0.45 | 0.99 | 1.25 |

**Molecular-seed sensitivity** (S at Re = 10³ / 10⁴ / 10⁵):
- H-ν: plane jet 0.058 / 0.053 / 0.052; wake 0.027 / 0.024 / 0.025; mixing layer 0.035 / 0.030 / 0.027.
- H-σ: plane jet 0.156 / 0.150 / 0.147; wake 0.062 / 0.060 / 0.059; mixing layer 0.061 / 0.059 / 0.058.

The ordering and every conclusion below hold at all three Re.

**Numerics.** For the symmetric flows, all runs met the stop test: relative change in S below 10⁻⁴ and change in R = ν_t/ν_eq below 1% in the core. The "S spread" in the log covers the last 30 iterations. In the H-σ runs, which stop after about 30–50 iterations, that window still includes the start-up transient. This is why one entry reads 230% (H-σ 9.61, round jet with q = 0). That run stopped after 29 iterations, so its 0.121 rests on a short iteration and is the least certain value in the table. The H-ν runs stopped after 90–190 iterations, with a final S drift of 0.1–0.4%. The solver reproduces Result 18 exactly at λ = 0. The H-σ (λ = 1) wall-jet march produced NaNs at dx = 0.005, so its dx = 0.01 value is not step-converged. Every other wall-jet march agrees within 1% between the two step sizes and conserves momentum.

**What it shows.**
- **History is the right kind of input for jets.** With λ fixed on the plane jet alone, the H-σ fit predicts the round jet with the pipe's axis factor (0.102) and the wall jet (0.075), both inside the measured ranges. The wall jet's y_m/y½ moves from 0.094 to 0.114. With the frozen axis factor, the round/plane ratio becomes 0.97, which fixes Result 18's over-correction (0.68). The post-hoc H-σ with Result 14's own λ does the same with zero new constants: plane jet −3%, round jet in range, wall jet in range. This is the first time the plane jet, the round jet and the wall jet have been predicted together. The ν reading with its fitted λ (1.68) does the same for the round jet but leaves the wall jet 9% low. Without the axis factor, every variant over-predicts the round jet by 19–29%, so the frozen pipe factor remains needed.
- **The memory constant does not transfer as one number.** Result 14's λ = 9.61, applied to ν_t, over-corrects every free flow by 24–68%. The plane jet needs λ = 1.68 for ν_t, but 7.4 for σ, which is close to the boundary layer's 9.6. Carried as an intensity, the memory is consistent between the boundary layer and the jets; carried as ν_t, it is not. With no constant fitted (λ = 1), the energy-equation form moves the plane jet only from +65% to +36%.
- **The decisive ratio barely moves.** S_wake/S_plane-jet goes from 0.38 to 0.40–0.46 in every variant, against 0.71–0.98 measured. Advection-only memory acts on every self-similar flow with the same parameter, λ times the spreading rate. Wherever ν_t grows downstream (plane jet, mixing layer), or σ decays downstream, the profiles respond in similar ways. Whatever lowers the jet's eddy viscosity enough lowers the wake by 38–42% and the mixing layer by 16–31%. Result 18 had both of these right. The H-σ centreline does carry remembered turbulence: R = ν_t/ν_eq is 8–12 near the axis, where the local law gives zero. But that changes the spreading rate little, because the stress there is small.
- **The hypothesis, in the form stated, is falsified.** A body-made, decaying turbulence is indistinguishable from a self-produced one once the wake is self-similar. In similarity variables the wake has the same advection structure as the round jet (n = 0 for ν_t) and is driven by the same production. The measured body dependence of the wake rate (0.075–0.103) is then evidence that far wakes are not in the self-similar state these equations describe. It is not evidence for a missing local or advective input.

**Verdict.**
- **Positive, with one constant fixed on the plane jet:** the transported stress intensity (H-σ, λ ≈ 7–10 turnovers, close to Result 14's 9.6) predicts the plane jet, the round jet with the frozen axis factor, and the wall-jet outer layer within their measured ranges. That is the jet class that Results 18, 24 and 36 could not do together. It is the principle exactly in every parallel flow, by construction.
- **Negative:** no history variant predicts the wake and the mixing layer at the same time. The best variant that keeps them (H-σ, λ = 1) leaves the plane jet +36% too fast. The variants that fix the jets lose the mixing layer by 22–31% and the wake by about 40%. The wake/jet ratio stays at 0.40–0.46. Advection-only history is therefore not the missing free-shear input, and the jet/wake split is still open.
- **Not tested:** whether H-σ with λ = 9.61 also preserves Result 14's boundary-layer agreement, since Result 14 carried ν_t, not σ. Before H-σ is adopted for jets, it should be re-marched on the Schlatter–Örlü boundary layer.

## Result 43: the zero-friction Couette–Poiseuille family over six decades of Reynolds number (held out, Cheng et al. 2023)

**Data.** Cheng, Pullin, Samtaney & Luo (2023, JFM 955 A4), Table 1 (`data/couette_poiseuille_cheng2023/`). The walls move at ±U_c; the pressure gradient is tuned so the bottom wall carries zero friction, at θ_c = atan(Re_M/Re_c). Re = √(Re_c² + Re_M²) runs from 4000 to 10¹⁰:
- DNS at Re 4000 and 6000;
- wall-resolved LES at 10⁴ and 2×10⁴;
- wall-modelled LES at 10⁵–10¹⁰. That is itself a model, a reference rather than data.

This is the frictionless-wall flow of Result 32 at 6 decades more Re, and no value from it was used before the test. Script `validation/turbmom_cp_cheng.py`.

**Rule (unchanged from Result 32).** The frictionless wall owns nothing, so the stressed wall owns the whole gap, with τ = 1 − y/2h. Constants frozen. For a given Re_τ,t the principle gives U⁺. Then Re_c = Re_τ,t ΔU⁺/2 and Re_M = −Re_c + ½∫U⁺dy⁺. Solve for Re_τ,t at each tabulated Re and compare Re_τ,t and θ_c. Grid-converged to 10⁻⁴.

| Re | Reference | Re_τ,t: ref / principle | θ_c (deg): ref / principle |
|---|---|---|---|
| 4000 | DNS | 304 / 299.4 (−1.5%) | 36.0 / 36.10 |
| 6000 | DNS | 433 / 428.6 (−1.0%) | 36.7 / 36.57 |
| 10⁴ | WRLES | 685 / 675.4 (−1.4%) | 37.0 / 37.06 |
| 2×10⁴ | WRLES | 1256 / 1258 (+0.1%) | 37.7 / 37.62 |
| 10⁵ | WMLES | 5420 / 5414 (−0.1%) | 39.9 / 38.65 |
| 10⁶ | WMLES | 4.55×10⁴ / 4.51×10⁴ (−1.0%) | 40.9 / 39.71 |
| 10⁷ | WMLES | 3.90×10⁵ / 3.85×10⁵ (−1.2%) | 41.5 / 40.48 |
| 10⁸ | WMLES | 3.41×10⁶ / 3.36×10⁶ (−1.5%) | 42.0 / 41.06 |
| 10⁹ | WMLES | 3.03×10⁷ / 2.98×10⁷ (−1.8%) | 42.4 / 41.51 |
| 10¹⁰ | WMLES | 2.72×10⁸ / 2.67×10⁸ (−1.9%) | 42.7 / 41.87 |

**The competing reading** (eddies bounded by the nearest solid wall, including the frictionless one) gives Re_τ,t −10% at Re 6000 and −18% at 10¹⁰. Its θ_c is 22.8° and 13.0°, against 36.7° and 42.7°.

**Verdict.**
- Against DNS and wall-resolved LES (Re ≤ 2×10⁴), the principle predicts the stressed-wall friction within 1.5% and the zero-friction angle within 0.13°. It does so with constants fixed on channel flow and no information from this family.
- Against the wall-modelled LES up to Re = 10¹⁰, the friction stays within 2%. θ_c sits 0.8–1.25° lower; the agreement cannot be judged more finely, since both are models.
- Both show θ_c rising slowly toward the 45° asymptote. The principle reaches 41.9° at 10¹⁰, against 42.7°.
- This is the widest Reynolds-number range on which the principle has been tested. It confirms Result 32's rule: a frictionless wall does not bound the momentum-carrying eddies, and the stress region does.

## Result 44: skewed (three-dimensional) Couette–Poiseuille flow, held out (Zhang, Pullin, Cheng & Luo 2024)

**Test.** Zhang et al. (2024, JFM 997 A76) ran DNS of plane Couette–Poiseuille flow at Re = 6000 in which the wall motion and the bulk flow are not aligned. θ sets the Couette/Poiseuille mix and φ the skew angle between them. The mean flow has two velocity components, which no earlier test here had. Their figure 2(b) tabulates only the maximum over θ of the friction Reynolds number on each wall, for φ = 0, 15, …, 90°. I transcribed these values to data/couette_poiseuille_zhang2024/ (the PDF itself is not redistributed).

**Rule, fixed before solving, nothing fitted.** The principle is applied to vectors (validation/turbmom_cp_skewed.py):
- The stress vector comes from the momentum balance, τ(y) = τ_b + G(y+h).
- ν_t = l²|S| is isotropic, and S is aligned with τ.
- l is the frozen channel formula, using |τ|/|τ_w| and the owning wall's friction velocity.
- Each wall owns the region up to the interior minimum of |τ|.

One part was added after the first run, and I report it as such. With pure Couette flow |τ| is uniform and has no interior minimum. The first version then let one wall own nothing, and those roots failed. The fix splits the gap at mid-gap, the convention the existing two-wall solver already used (Results 35/40). The solver also continues in 5° steps from Couette.

**Result.** Maximum over θ of the resultant Re_τ (the DNS value comes first):

| φ | top wall: DNS / model | bottom wall: DNS / model |
|---|---|---|
| 0 | 349.9 / 347.7 (−0.6%) | 441.2 / 433.7 (−1.7%) |
| 15 | 358.3 / 347.7 (−3.0%) | 440.3 / 430.6 (−2.2%) |
| 30 | 360.4 / 347.7 (−3.5%) | 433.4 / 421.4 (−2.8%) |
| 45 | 356.5 / 347.7 (−2.5%) | 414.8 / 406.2 (−2.1%) |
| 60 | 351.9 / 347.7 (−1.2%) | 388.1 / 385.1 (−0.8%) |
| 75 | 346.8 / 347.7 (+0.3%) | 360.3 / 361.4 (+0.3%) |
| 90 | 345.4 / 347.7 (+0.7%) | 345.8 / 347.7 (+0.5%) |

All 14 maxima fall within −3.5% to +0.7%. The model also gets the main trend right: the bottom-wall maximum falls from 441 to 346 as the skew grows.

**What it misses.**
- In the DNS the top-wall maximum rises with skew, peaking at 360 near φ = 30°. In the model the top-wall maximum always sits at the pure-Poiseuille end (θ = 90°) and stays flat at 347.7. So the model misses the extra friction the skew adds on the weakly stressed wall. That gap is the largest error, at 3.5%.
- In this frame the model treats the eddy viscosity as isotropic and aligned with the stress, so it cannot represent the lag between stress and strain directions that is known in 3-D boundary layers.
- One per-case root, at φ = 60° and θ = 30°, did not converge (residual above 1e-6). It is not a maximum, so it does not affect the table.
- Only the maxima are tabulated. The per-case wall stresses exist only as plots, which I did not digitise, so this test is weaker than Result 43.

**Verdict.** The principle extends to two-component mean flows without new constants, to within about 3.5% on the friction maxima. The one systematic miss is a skew-induced friction rise on the weakly stressed wall.

## Result 45: a fixed-before-solving stress-gradient input for the supersonic duct

**Data.** The three blind supersonic square ducts of Results 27 and 42 (Modesti, Pirozzoli & Grasso 2019: D15A, D15B, D3, `data/supduct_dns/`), solved at the DNS mass-flux Reynolds number and bulk Mach number exactly as in Result 42. Incompressible non-degradation check: the square ducts of Result 19 (Pirozzoli et al. 2018, Re*_τ 150–1055) and the rectangular ducts of Result 31 (Vinuesa et al., AR = 1 and 3). Script `validation/turbmom_duct_pstar.py`, log alongside.

**Question.** Result 42's rule, A_eff = A/(1 + B_M M_τ p*) with B_M = 233.1 fixed on CH15A, needs the wall stress gradient p* = dτ/dy*. In the duct it was taken from the laminar stress field |∇U_lam|, normalised at the foot point. A diagnostic run of that definition (done before anything below was fixed) gives p*·Re*_τ ≈ −1.6 to −2.2 through the buffer layer on the mid-wall normal of D15A, against −1 for the channel (dτ/dy⁺ = −1/Re_τ). Is there a definition, fixed before any duct is solved with it, that reduces exactly to the channel and pipe definition and reproduces all three ducts with B_M frozen?

**Rule fixed before solving** (this paragraph was written and committed before either candidate was run on any duct). Two candidates, no more. Everything else is as in Result 42: B_M = 233.1 frozen, M_τ = M_b/u_b⁺ of the previous iterate, p* in the global semi-local units of Result 42 (n* = n⁺√ρ̂/μ̂ along the normal of the owning wall, global wall units), the rule acting only where p* < 0, nearest-wall ownership. Only the stress gradient changes.
- **C1, half-section mean gradient (`pstar="mean"`).** Along the normal of each wall, the wall-normal shear-stress component τ_n = (μ̂ + μ_t)∂U/∂n falls from τ_w(foot) at the wall to exactly zero at the opposite symmetry plane of the duct, a distance h away. This holds for any closure and with secondary flow, by symmetry alone. The normalised mean gradient is therefore −1/h, i.e. dτ/dn⁺ = −1/Re*_τ in global wall units at every point, and p* = (−1/Re*_τ)/(dn*/dn⁺). Channel: τ = 1 − η falls to zero at the centreplane, −1/Re_τ; pipe: τ = r/R falls to zero on the axis, −1/Re_τ. Both exactly as in `compressible.py`. (Rectangle: h is replaced by each wall's own distance to its opposite symmetry plane.) No iteration and no singularity.
- **C2, local gradient of the solved turbulent stress (`pstar="solved"`).** τ̂_n = (μ̂ + μ_t)∂U/∂n / τ_w(foot) from the current iterate of the turbulent solution, with τ_w(foot) the solved wall stress at the foot point. Then p* = (∂τ̂_n/∂n⁺)/(∂n*/∂n⁺) pointwise, iterated with the solution to convergence. Channel and pipe: the solved total stress is exactly 1 − η and r/R, so this is −1/Re_τ. Near a duct wall it tends to the exact wall value −G/τ_w(foot) (the same as the laminar field's, since ∂τ_xz/∂z = 0 on the wall), so it differs from Result 42 only through the shape away from the wall and the turbulent foot stress. No floor is applied. If 1 + B_M M_τ p* ≤ 0 anywhere, that is reported as a failure of the candidate.

**Pass criterion, fixed in advance.** On n = 100 and 140: D15A and D3 within ±5% in C_f, and D15B no lower than −9.9%. That limit is its rule-off error −6.9% plus the 2.8-point shift the rule causes at Re* ≈ 335 in CH15B and P15B. The incompressible ducts must be unchanged. The rule is inactive at M_τ = 0, and `duct.py` is not touched, but this is still checked by re-running Results 19 and 31. Both candidates are reported whatever they give. Nothing is refitted on the ducts.

**Result.** C_f error at the DNS Re_b and M_b, B_M = 233.1 frozen. The n = 100 and n = 140 grids agree to 0.1 points.

| Duct | Re* | Rule off | Result 42 (laminar p*) | **C1 (half-section mean)** | C2 (solved turbulent) |
|---|---|---|---|---|---|
| D15A | 146 | +9.3% | −0.6% | **+1.7%** | diverges (NaN) |
| D3 | 140 | +10.6% | −5.6% | **−1.4%** | diverges (NaN) |
| D15B | 342 | −6.9% | −10.9% | **−9.5%** | diverges (NaN) |
| Pre-declared criterion | | | fail (D3, D15B) | **pass** (D15B at −9.5%, limit −9.9%) | fail |
| Incompressible square ducts, Re*_τ 150 / 227 / 519 / 1055 | | +5.0 / −2.9 / −9.2 / −9.1% | unchanged | unchanged | unchanged |
| Incompressible rectangular ducts AR 1 / 3 | | −2.0 / −2.9% | unchanged | unchanged | unchanged |

**Mid-wall p*·Re*_τ (D15A, n = 100).** For reference, the channel at the same properties gives −1/(dy*/dy⁺).

| η | 0.003 | 0.041 | 0.13 | 0.44 |
|---|---|---|---|---|
| laminar | −1.58 | −2.25 | −2.10 | −1.54 |
| C1 | −1.07 | −1.57 | −1.58 | −1.56 |

C1 is −1.00 at the wall all along each wall, and its rise away from the wall is only the semi-local property stretching. The laminar field is about 1.5× steeper through the buffer layer at mid-wall, and it goes singular towards the corner. There it changes sign, and 1 + B_M M_τ p* falls to 0.11 in D3.

**Why C2 fails.** τ_n normalised by the solved foot stress is singular where that foot stress goes to zero, which is at the corner. At the first rule iteration, 12 nodes within z/h < 0.005 of the corner already give 1 + B_M M_τ p* ≤ 0. Elsewhere the denominator falls to 0.001. The iteration then produces NaN on both grids for all three ducts. As declared, this counts as a failure. No floor was added after the fact, and no third candidate was tried. This is the same ill-posedness as Result 19: taking the stress input from the solved eddy viscosity feeds the solution back into its own closure. Near the wall it would in any case reduce to the exact value −G/τ_w(foot). That value is the steep one, about 2/Re*_τ at mid-wall, because ∂τ_xz/∂z = 0 on the wall.

**Verdict.**
1. **The definition the duct needed is the half-section mean gradient (C1):** dτ/dn⁺ = −1/Re*_τ along every wall normal, with semi-local stretching. Its justification is exact. The wall-normal stress falls from τ_w(foot) at the wall to zero at the opposite symmetry plane for any closure, with or without secondary flow. It is identical to the channel and pipe definition. With B_M = 233.1 frozen it brings the two low-Re* ducts from +9.3% and +10.6% to +1.7% and −1.4%. D3 moves from over-corrected to within 1.4%, and the D15A/D3 spread falls from 5.0 to 3.1 points. It passes the pre-declared criterion on both grids.
2. **D15B is a pass only on the margin I set.** It sits at −9.5% against a limit of −9.9%. The rule costs it 2.6 points beyond the duct's isotropic ceiling (−6.9%), the same size as its cost in CH15B and P15B (2.8 points). That is a property of the rule at Re* ≈ 340, not of the duct's p*. The high-Re cost is the rule's remaining weakness in all three geometries.
3. **The local turbulent-stress gradient (C2) is ill-posed and is rejected.**
4. **The incompressible ducts are unchanged** (M_τ = 0, `duct.py` untouched; re-run to the last digit of Results 19 and 31).
5. **Caveats.**
   - This is three ducts, and only two of them are at low Re*.
   - C1 is a mean-gradient definition. In the annulus it would differ from Result 37's per-wall wall gradient, and it was not tested there.
   - The option is `compressible_duct.solve(..., const={"BM": 233.1}, pstar="mean")`. The default stays `pstar="laminar"` with the rule off, and the rule itself remains an option (Result 42, point 4).

## Result 46: an effective rotation number for strong convex curvature (a, m frozen)

**Question.** Result 38's stabilised-side factor G = (1 + aX)^(−m), a = 1.213, m = 1.166 (fitted on 14 rotating-channel rows), uses X = 2|Ω_s| d/u_τ,w with Ω_s = U/r for curvature. It transfers to mild curvature with no refit, but under-predicts convex friction by up to 22% at r_c/gap 3–10 and by 22–39% at r_c = gap. Is there a definition of the effective rotation for curvature, fixed before solving, that (a) is exactly the rotating-channel X, (b) is Result 38 for mild curvature, and (c) fixes strong convex curvature with a and m frozen?

**Rule fixed before solving** (this section, the script docstring and `src/turbmom/rotcurv.py` were committed before any strong-curvature case was solved with the new definitions).

Not taken: **(i) a Rayleigh-discriminant / angular-momentum-gradient rate.** Locally it carries nothing new. Φ = (2U/r²) d(rU)/dr = 2Ω_s(g + 2Ω_s) with g = dU/dr − U/r, so Φ/g² = B(1 + B), Bradshaw's Ri exactly, and the rate Ω that solves Φ = 2Ω(g + 2Ω) is U/r again. Any other rate built from Φ alone (for example √Φ/2) depends on the shear in the rotating channel, so it fails requirement (a). Note also that d(U/r)/dr = g/r: the relative change of U/r across an eddy of size l is gl/U whatever r_c is, so the U/r field has the same structure at mild and strong curvature; only its level (X, B) differs.

Two candidates, both options in `turbmom.rotcurv.solve(x_mode=...)`; the default `x_mode="local"` is Result 38:
- **C1, `region` (type ii, non-local over the wall's ownership region):** X = 2|⟨Ω_s⟩_w| d/u_τ,w, where ⟨Ω_s⟩_w is the y-average of U/r over the stress region owned by wall w (wall to zero-stress surface, Result 32). It is exactly the rotating-channel X, where Ω_s is uniform. For curvature it weights differently from Result 38 at every r_c (larger near the wall, smaller near the zero-stress surface), so (b) holds only approximately; it is tested on the mild sets.
- **C2, `cap` (type iii):** X = min(X_local, 12) for streamline curvature only, X_local as in Result 38. 12 is where Result 29 saw the curved flows leave the rotating-channel curve (they recover friction while the rotating channel laminarises). System rotation is not capped, so (a) holds by construction; (b) holds exactly wherever X_local < 12, checked on the mild sets.

Everything else is Result 38 unchanged: β = 2.299, the marginal cap with ν_t ≥ 0, a = 1.213, m = 1.166, grid n = 1500, the same convergence test. No constant is fitted. Expectation written in advance: C2 can only act where X_local exceeds 12, which by order of magnitude (X ≈ 2(U_max/r)δ_w/u_τ) means r_c ≈ gap and the thinnest annuli, so it cannot by itself repair r_c/gap 3–10.

Script `validation/turbmom_convex_curvature.py`, log alongside. Data: Brethouwer (2017) rotating channel, 32 rows with Ro > 0; Porpora et al. (2026), 25; Soldati et al. (2025), 18; Moser & Moin (1987), 1; Orlandi et al. (2025) azimuthal annuli, 18.

**Check of the default.** `turbmom.rotcurv.solve` with `x_mode="local"` reproduces the Result 38 log on every row to within 0.1 percentage point. All 344 solves (96 rotating, 248 curved) converged.

**Rotating channel** (32 rows, both walls). C1 and C2 give the same wall stresses as Result 38 to 1.1 × 10⁻¹⁵ (unstable wall median |error| 6.3%, stable 4.1%, in all three modes). Requirement (a) holds for both.

**Curved channels and annuli** (τ_w error, model/DNS − 1; ranges over each group; "max X" is the largest local X on the stabilised side in Result 38):

| Set (cases) | max X | Convex: R38 | C1 region | C2 cap | B0 | Concave: R38 | C1 | C2 |
|---|---|---|---|---|---|---|---|---|
| Porpora r_c/gap 20–40.5, Re_b ≥ 10000 (8) | 1.0 | −4.1 to +5.9% | −4.6 to +5.7% | −4.1 to +5.9% | +4.6 to +11.2% | −5.0 to +1.8% | −5.3 to +1.3% | = R38 |
| Soldati R40, Re_b ≥ 7500 (6) | 0.6 | +1.2 to +6.6% | +0.9 to +6.3% | = R38 | +5.9 to +11.7% | −5.3 to +4.4% | −5.5 to +4.1% | = R38 |
| Moser & Moin (1) | 0.4 | +5.7% | +5.5% | = R38 | +11.2% | −2.6% | −2.9% | = R38 |
| Orlandi r_i/gap 40–95.5 (4) | 0.4 | +6.7 to +20.0% | +6.6 to +19.7% | = R38 | +9.2 to +26.1% | +0.4 to +2.0% | +0.2 to +1.9% | = R38 |
| Porpora r_c/gap 10, Re_b ≥ 20000 (3) | 1.9 | −11.0 to −8.4% | −11.8 to −9.1% | = R38 | +4.3 to +8.3% | +3.0 to +3.7% | +2.3 to +3.1% | = R38 |
| Porpora r_c/gap 3–6, Re_b ≥ 20000 (6) | 5.7 | −21.9 to −1.5% | −25.1 to −6.1% | = R38 | +5.1 to +35.8% | +6.3 to +10.9% | +4.9 to +9.6% | = R38 |
| Orlandi r_i/gap 1.5–24.5 (6) | 6.4 | −8.0 to +37.3% | −9.7 to +36.6% | = R38 | +8.8 to +53.7% | −7.4 to +5.1% | −7.8 to +4.5% | = R38 |
| Soldati R1, r_c = gap (9) | 24.6 | −39.4 to −22.0% | −48.3 to −22.5% | −39.0 to −22.0% | −19.6 to +11.2% | −21.0 to −5.3% | −21.1 to −7.3% | −21.0 to −5.4% |
| Orlandi r_i/gap ≤ 1 (8) | 26.4 | −46.5 to −13.1% | −46.5 to −14.4% | −46.5 to −13.1% | −46.5 to −0.1% | −18.6 to +9.0% | −18.7 to +9.0% | = R38 |
| Porpora low Re (Re_b 5000; 10000 at r_c/gap ≤ 10) (8) | 4.6 | −0.2 to +41.3% | −2.1 to +40.8% | = R38 | +20.8 to +54.9% | +1.9 to +12.9% | +1.6 to +12.3% | = R38 |
| Soldati R40, Re_b 3000–5000 (3) | 0.4 | +23.4 to +55.2% | +23.2 to +55.0% | = R38 | +29.8 to +63.3% | −1.3 to +1.9% | −1.6 to +1.6% | = R38 |

"= R38" means identical to 0.1 percentage point. Median |error| on the convex wall (R38 / C1 / C2 / B0): Porpora 8.9 / 9.1 / 8.9 / 11.2%; Soldati 22.5 / 23.0 / 22.5 / 11.4%; Orlandi 20.4 / 20.7 / 20.4 / 25.2%. Per-case values are in the log.

**Reading.**
- **C1 (ownership-region average) is mild-safe but goes the wrong way.** On the mild sets it moves the convex wall by 0.1–0.6 points, so requirement (b) holds in practice. On strong curvature it lowers the convex friction further: r_c/gap 3–6 to −25%, r_c = gap to −48% at Re_b = 87000. Averaging U/r over the region raises the rotation number in the near-wall part of the layer, where it was small, and that costs more friction than is gained near the zero-stress surface.
- **C2 (cap at X = 12) is exact on the mild sets but changes almost nothing.** It acts only where X_local exceeds 12: r_c = gap and the annuli with r_i/gap ≤ 1, as predicted in advance. There it moves the convex wall by at most 0.4 points (−39.4% → −39.0% at R1, Re_b 87000). At X = 12, G = (1 + 1.213·12)^(−1.166) = 0.041, so the outer convex layer is already effectively laminar; capping X there cannot recover friction. Below X ≈ 6 (r_c/gap 3–10), where most of the strong-curvature error lies, the cap never engages.
- **Where the error sits.** At r_c/gap 3–10 the convex wall is 8–22% low with local X no larger than 2–6. The rotating channel is predicted within ±24% (median 4.1%) on its stable wall at the same and much larger X. So at the same local rotation number a strongly curved convex layer keeps more turbulence than the stable layer of a rotating channel, and the error grows with Re_b at fixed r_c (R3: −0.2% → −21.9%; R1: −22% → −39%). A redefinition of the rate that is exact for uniform rotation cannot separate these flows by itself: the U/r field has the same structure at every r_c (d(U/r)/dr = g/r), and the Rayleigh form is Bradshaw's Ri identically. Result 38's explanation, that the local U/r overstates stabilisation because U/r varies across the gap, is not supported: the candidate that smooths that variation (C1) makes the error larger.

**Verdict (negative).** Neither predeclared definition fixes strong convex curvature with a and m frozen. Both reproduce the rotating channel exactly (to 10⁻¹⁵) and leave mild curvature within ±0.6 points of Result 38 (C2 exactly). C1 worsens the strong-curvature convex wall by up to 9 points. C2 changes it by at most 0.4 points. The definition of the effective rotation is not the missing ingredient. The likelier one, not tested here and to be predeclared on new data if pursued, is turbulence that the convex layer receives from the destabilised side (Taylor–Görtler rolls spanning the gap at strong curvature), i.e. a non-local supply rather than a non-local rate. Both options stay in `turbmom.rotcurv` (`x_mode="region"`, `"cap"`); the default (`"local"`, Result 38) is unchanged, and no other module default changed.

## Result 49: transitional roughness with a second geometry input (k_rms/k_s) and a sublayer-protrusion switch

**Question.** Result 39 left the transitional roughness function (5 ≲ k_s⁺ ≲ 70) as an input: no single-constant displaced-origin rule fits both Nikuradse's sand and the irregular G24 surface, so ΔU⁺ is not a function of k_s⁺ alone. Can one measurable geometry statistic plus a physical mechanism predict the transitional ΔU⁺ of several surfaces with one rule and one constant fixed on one surface?

**Data** (`data/rough_wall_transitional/`, sources in `README.md`). A surface is usable only if its source gives a fully rough k_s **and** height statistics **and** ΔU⁺ in the transitional range:
- **Grit-blasted** industrial surface: DNS, 8 points from k_s⁺ = 3.3 to 104 (Thakkar, Busse & Sandham 2018, JFM 837 R1; statistics from Thakkar et al. 2017, sample s8). k_s = 0.87 Sz, k_rms/k_s = 0.247, Sk = −0.52, ES = 0.23.
- **Graphite** surface: DNS, 7 points from k_s⁺ = 20 to 160 (Busse, Thakkar & Sandham 2017, JFM 810). k_s = (4/3) Sz, k_rms/k_s = 0.167, Sk = +0.28, ES = 0.28.
- **G24** Gaussian surface: DNS, 4 points from k_s⁺ = 26 to 105 (Yang et al. 2022, as in Result 39). k_rms/k_s = 0.190, Sk = 0, ES = 0.43.
- **Egg-carton sinusoid** with Λ = 0.18: DNS, k_s = 4.1k (Chan et al. 2015), one point at k_s⁺ = 41 (MacDonald et al. 2016, full-span channel). k_rms/k_s = 0.122, Sk = 0, ES = 0.36.
- **Three Gaussian power-law surfaces** (spectral slope P = −0.5, −1, −1.5): channel experiment, ΔU⁺ against k_s⁺ from 0.5 to 30 (Barros, Schultz & Flack 2018). Digitised from the figure, about ±0.15 in ΔU⁺. k_rms/k_s = 0.49, 0.93 and 1.92, Sk ≈ 0, ES = 0.14, 0.12 and 0.09.
- **Nikuradse** sand (the 324 rows of Result 39). The sand was never scanned, so its k_rms/k_s comes from an idealisation: a hexagonally close-packed monolayer of spheres with gaps down to the plate, giving k_rms/D = 0.267, Sk = −1.98 and ES = 1.33. As a sensitivity check, the value of the grit-blasted surrogate (0.247) is also run.
- **Collected but not usable** (no fully rough k_s, one Reynolds number each): the 17 industrial surfaces of Thakkar et al. 2017 (at k⁺ = 30), and the other MacDonald et al. 2016 sinusoids (Λ = 0.05–0.54 at k⁺ = 10). Both are tabulated for a later rule that does not need k_s.

**Rule fixed before solving** (written into this report and committed before any held-out case was solved). Result 39 rule 2 is kept as the fully rough limit: origin d0 = 0.0396 k_s in the length, damping removed up to the grain tops (dD = 1). Both shifts are multiplied by g, the fraction of roughness peaks that protrude through the viscous sublayer:

    l+ = κ (y+ + g d0 k_s+) (1 − e^(−(y+ + g k_s+)√τ/A)) τ^p (r/R)^q,   g = exp(−½ (c_v A / k_rms+)²)

Peak amplitudes of a random surface follow a Rayleigh distribution of scale k_rms, and P(amplitude > h) = exp(−h²/2k_rms²). So the protruding fraction is g, for a sublayer of height c_v·A (A = 25.2 is the principle's own damping length). The geometry enters only through k_rms⁺ = (k_rms/k_s)·k_s⁺; k_s still sets the fully rough limit. The model has one new constant, c_v, and g → 1 recovers Result 39 rule 2 exactly. The option is `principle.length(..., roughness=dict(ks_plus, d0, dD, krms_plus, cv))`; nothing changes without the two new keys.
- **Calibration surface (only one):** G24 at Re_τ = 250 (k_s⁺ = 26.25, ΔU⁺ = 3.30), the transitional point that Result 39 could not fit. c_v is solved so that the model ΔU⁺ matches it.
- **Held out:** everything else. That is 25 DNS points (grit 8, graphite 7, G24 3, sinusoid 1), the digitised Barros points, and all 323 Nikuradse rows.
- **Metrics:** ΔU⁺_model − ΔU⁺_data. Model ΔU⁺ is the smooth-principle minus rough-principle bulk velocity at the data's Re_τ (channel; pipe for Nikuradse, with λ as in Result 39). The Cf error is Cf_model/Cf_data − 1 at matched Re_τ, with Cf = 2/(U_b0⁺ − ΔU⁺)² and U_b0⁺ the source's smooth bulk velocity where it gives one, the smooth principle's otherwise. Barros Re_τ = k_s⁺ (H/2)/k_s, with H = 25 mm.
- **Success criterion, declared now:** in the transitional range 5 ≤ k_s⁺ < 70, the held-out mean |ΔU⁺ error| must be below 0.5, and below both Result 39 rule 2 and Colebrook on every surface group.
- **Disclosure:** the choice of statistic was not blind. Before fixing it, the ΔU⁺ values near k_s⁺ ≈ 26 had been seen: Barros 4.8, grit 4.4, graphite 3.9, G24 3.3, and the sinusoid 3.9 at k_s⁺ = 41. They fall with k_rms/k_s, and ES gives a similar ordering, while Sk gives none. So k_rms/k_s was picked partly because of the data. The test of the rule is its shape across k_s⁺ and its single constant on held-out surfaces, not the choice of statistic. ES and Sk are checked afterwards, on the residuals only, and labelled as exploratory.

**Calibration.** On G24 at Re_τ = 250, c_v = 0.260: the sublayer height is c_v·A = 6.5 wall units, and half the peaks protrude at k_rms⁺ = 5.6. Rule 2 alone gives 5.54 on this point. Script: `validation/turbmom_transitional_roughness.py` (log alongside, runtime about 3 s).

**A. Held-out surfaces, transitional range 5 ≤ k_s⁺ < 70.** Each cell is the mean |ΔU⁺ error| (mean signed error) and the mean |Cf error| at matched Re_τ. The "control" is a check added after the test: the same switch with every surface given G24's k_rms/k_s, so that g depends on k_s⁺ only.

| Group (n) | Switch rule (k_rms/k_s) | Control: no geometry | R39 rule 2 | Cebeci–Chang (2 sand constants) | Colebrook |
|---|---|---|---|---|---|
| Grit-blasted (5) | 0.69 (−0.35), 10% | 0.92 (−0.77), 13% | 1.17 (+1.17), 22% | 0.56 (−0.56), 9% | 1.24 (+1.24), 23% |
| Graphite (4) | 1.19 (−0.67), 20% | 1.06 (−0.30), 19% | 1.32 (+1.32), 32% | **0.31** (−0.31), 6% | 1.40 (+1.40), 34% |
| G24, k_s⁺ = 52.5 (1) | 0.42 (+0.42), 8% | 0.42, 8% | 0.97, 19% | 0.64, 10% | 0.49, 9% |
| Sinusoid Λ = 0.18 (1) | **0.40** (+0.40), 7% | 1.77, 37% | 2.71, 65% | 1.05, 20% | 2.54, 60% |
| Barros P = −0.5 (17) | 0.67 (+0.35), 7% | 1.49 (−1.49), 13% | 1.06, 12% | 0.59 (−0.59), 6% | 0.91, 10% |
| Barros P = −1.0 (14) | 0.73 (+0.73), 7% | 2.59 (−2.59), 21% | 1.05, 11% | 0.84 (−0.84), 8% | 1.10, 11% |
| Barros P = −1.5 (14) | 0.69 (+0.69), 7% | 1.71 (−1.71), 14% | 0.90, 9% | 1.12 (−1.12), 9% | 1.24, 12% |
| **All held out (56)** | **0.72 (+0.40), 8.2%** | 1.73 (−1.58), 16% | 1.07 (+1.07), 14% | 0.77 (−0.73), 7.7% | 1.13 (+1.13), 15% |

Over all k_s⁺ (92 points, hydraulically smooth to fully rough), the mean |ΔU⁺ error| is 0.55 for the switch, 0.69 for Cebeci–Chang, 0.86 for rule 2 and 0.98 for Colebrook.

**Individual DNS points** (ΔU⁺: data / switch / rule 2):
- Grit: k_s⁺ 13 → 2.12 / 0.63 / 3.60; 26 → 4.36 / 4.04 / 5.42; 52 → 6.52 / 7.13 / 7.46.
- Graphite: k_s⁺ 20 → 3.43 / 0.95 / 4.31; 40 → 5.01 / 5.27 / 6.57.
- Sinusoid: k_s⁺ 41 → 3.93 / 4.33 / 6.64.

**B. Nikuradse, 323 rows held out** (λ error mean [min, max]; ΔU⁺ mean |error|):

| Regime (n) | Switch, k_rms/k_s = 0.267 (monolayer) | Switch, 0.247 (grit surrogate) | Control, 0.19 (no geometry) | R39 rule 2 |
|---|---|---|---|---|
| k_s⁺ < 5 (49) | −0.1% [−6, +8]; 0.25 | same | same | +11.7%; 1.03 |
| 5 ≤ k_s⁺ < 70 (145) | −3.1% [−17, +14]; 0.84 | −4.5%; 0.91 | −9.5% [−26, +10]; 1.26 | +17.3%; 1.42 |
| k_s⁺ ≥ 70 (130) | +3.8% [−2, +13]; 0.33 | +3.7%; 0.32 | +3.4%; 0.30 | +4.2%; 0.36 |

The binned Nikuradse ΔU⁺ (data / switch) by k_s⁺ is:

| k_s⁺ | 5–8 | 8–12 | 12–20 | 20–35 | 35–70 | 70–150 |
|---|---|---|---|---|---|---|
| Data | 0.70 | 1.56 | 2.82 | 4.51 | 6.42 | 8.41 |
| Switch | 0.13 | 0.16 | 1.44 | 4.28 | 7.08 | 8.99 |

**C. Exploratory residual check** (after the test). The per-surface mean signed transitional error of the switch, against the statistics not used, gives r = +0.11 with Sk and r = −0.29 with ES (7 surfaces). Neither statistic accounts for what is left.

**Verdict.**
1. **The declared criterion is not met.** The held-out transitional mean |ΔU⁺ error| is 0.72, not below 0.5. The second part of the criterion does hold: the switch beats rule 2 and Colebrook on every surface group.
2. **The geometry input does real work. This is the positive part.** Ignoring k_rms/k_s (the control) more than doubles the error, from 0.72 to 1.73 overall.
   - On the sinusoid the error falls from 1.8 to 0.4.
   - On the three Barros surfaces it falls from 1.5–2.6 to 0.7.
   - On Nikuradse's transitional rows it falls from 1.26 to 0.84, and the λ error from −9.5% to −3%.
   - One constant fixed on G24 now orders surfaces whose ΔU⁺ at the same k_s⁺ differs by about 2 (the sinusoid at k_s⁺ = 41: 3.9, against about 6 for sand at the same k_s⁺). It also removes rule 2's +12% error on hydraulically smooth sand.
   - So, among the statistics tried, k_rms/k_s is the second input that carries most of the surface-to-surface difference, and Sk and ES do not explain the residual. This was not a blind choice; see the disclosure above.
3. **The mechanism's shape is wrong. This is the negative part.** The Rayleigh-protrusion switch turns on too abruptly. In the early transitional range it is far too low: the grit at k_s⁺ = 13 gets 0.6 against 2.1, the graphite at k_s⁺ = 20 gets 1.0 against 3.4, and Nikuradse at 8–20 gets 0.2–1.4 against 1.6–2.8. Just after the switch it overshoots by 0.4–0.7, at k_s⁺ ≈ 35–80. Part of that overshoot is rule 2's own fully rough excess on low-Re channel DNS (+0.3–0.5 at k_s⁺ ≈ 80–160), which the switch cannot remove.
   - The data show roughness drag starting at k_rms⁺ ≈ 1–3, well inside the sublayer. That is consistent with a viscous/form drag force on the elements and not with an all-or-nothing protrusion through a sublayer of height 6.5.
   - Cebeci–Chang, with two constants fitted to sand, gets a similar overall error (0.77). It is better on the two Busse/Thakkar DNS surfaces but 1–2.6 worse on the sinusoid and the Barros surfaces, which it cannot tell apart.
4. **Status.** The transitional roughness function is still not predicted within the declared 0.5. What is established: (a) a single k_s-only rule is ruled out more firmly than in Result 39, by four independent surface types; (b) k_rms/k_s is a usable second input; and (c) the remaining error is in the shape of the onset, not in the choice of statistic. The next step is a mechanism that acts below the sublayer edge, such as a distributed element drag in 0 < y < k whose viscous part scales with k_rms⁺. It needs data that were not obtained here: Flack et al. 2020 (skewed surfaces), Chan et al. 2015 (sinusoids at several k⁺), Jelly & Busse 2018. The 17 Thakkar et al. 2017 surfaces and the MacDonald et al. 2016 Λ-series are tabulated in the data directory for a rule that does not need k_s. Defaults and the scorecard are unchanged: the switch is used only when `krms_plus` and `cv` are passed.

## Result 48 (negative): H-σ with λ = 9.61 does not keep the boundary layer; history is not one ingredient across boundary layers and jets

**Question.** Result 41 found that a transported stress intensity σ (H-σ) predicts the plane jet, the round jet (with the frozen axis factor) and the wall-jet outer layer, with Result 14's λ = 9.61 and no new constants (post hoc). Result 14 carried ν_t, not σ. Does H-σ with λ = 9.61 also keep the boundary-layer agreement? If so, it would be one history ingredient for boundary layers and jets with no new constant.

**Data.**
- Zero pressure gradient: Schlatter–Örlü DNS (`data/bl_dns`), marched from Re_θ 677 and scored at the nine stations Re_θ 1007–4061, as in Results 9, 14 and 15.
- Adverse pressure gradient: the five Bobke et al. (2017) cases (`data/apg_bl_dns`). Each is marched from x = 347 with the LES U_e(x) and scored at x = 600–2300, as in Result 15. These are held out.

Script `validation/turbmom_history_bl.py`, with `.log` and `.json`. Post-hoc diagnostics are in `turbmom_history_bl_diag.log`. The code is a new `history=('sigma' | 'nu', λ)` option of `bl.march` for `closure="stress_length"`. Its update, `bl.history_update`, is Result 41's `walljet._history_update`, and the script checks that the two agree to the bit. The default (`history=None`) is unchanged and reproduces the scorecard's ZPG numbers exactly.

**Rule fixed before solving** (commit ff53324).
- **Equilibrium:** the working principle in the boundary layer, as in the scorecard: the capped stress length with κ 0.401, A 25.2, p 0.639, local-stress damping (s = ½) and the edge cap c = 1.118.
- **H-σ:** u∂σ/∂x + v∂σ/∂y = (σ_eq − σ)/T, with σ_eq = ν_eq|∂u/∂y|, T = λ l_eq/√(σ + ν|∂u/∂y|), ν_t = l_eq√σ and **λ = 9.61** frozen. σ starts from the inflow's own −uv.
- **Variants compared:**
  - P: the local principle, no history;
  - L14: Result 14's ν_t lag, on its own uncapped law;
  - **HS: H-σ on P (the test);**
  - HS14: H-σ on Result 14's uncapped law (diagnostic);
  - HN: H-ν on P (diagnostic).
- **Pass:**
  - ZPG |C_f error| ≤ 5% at every station; and
  - in every APG case, |error| ≤ 8% over x = 1500–2300, with a maximum no more than 3 points worse than P.
- **Disclosure:** while checking the implementation, one H-σ ZPG march at dx 0.02 was run before the rule was committed. It gave the numbers in the table. The thresholds were drafted before that run and were not changed.

**Zero pressure gradient** (C_f error at dx_frac 0.01; dx 0.02 and 0.04 change it by less than 0.05%):

| Re_θ | 1007 | 1421 | 2001 | 2537 | 3032 | 3274 | 3626 | 3969 | 4061 | U+ RMS |
|---|---|---|---|---|---|---|---|---|---|---|
| P, local principle | −5.2% | −4.0% | −2.0% | −0.7% | +0.0% | +0.6% | +0.8% | +1.3% | +1.4% | 0.32–0.51 |
| L14, Result 14's ν_t lag | −0.3% | −1.6% | +0.0% *cal* | +2.2% | +3.0% | +3.6% | +3.8% | +4.3% | +4.4% | 0.13–0.61 |
| **HS, H-σ λ 9.61 on P** | **−7.0%** | **−9.8%** | **−9.3%** | **−8.2%** | **−7.5%** | **−7.0%** | **−6.7%** | **−6.2%** | **−6.1%** | 0.64–0.95 |
| HS14, H-σ λ 9.61 on R14's law | +4.3% | +4.2% | +6.2% | +7.8% | +9.2% | +10.0% | +10.4% | +11.2% | +11.3% | 0.42–1.15 |
| HN, H-ν λ 9.61 on P | −8.8% | −13.0% | −14.6% | −14.0% | −13.5% | −13.0% | −12.9% | −12.4% | −12.3% | 0.81–1.54 |

Starting σ at σ_eq instead of at the inflow −uv changes HS only at Re_θ ≤ 1421, by up to 0.7 points.

**Adverse pressure gradient** (C_f error, dx_frac 0.02; HS at 0.01 agrees to 0.1 points). Each cell gives x = 600, then the range over x = 1500–2300:

| Case (β) | P | L14 | **HS** | HS14 | HN |
|---|---|---|---|---|---|
| b1n (β ≈ 1) | −14%; −2.2% to −4.7% | +4%; +20% to +21% | **−15%; −11.4% to −13.8%** | +21%; +33% to +34% | −22%; −24% to −26% |
| b2n (β ≈ 2) | −16%; −0.5% to −1.9% | +6%; +38% to +43% | **−17%; −12.8% to −14.8%** | +27%; +55% to +61% | −27%; −31% to −35% |
| m13n (β 1.6→0.8) | −15%; −3.4% to −4.1% | +10%; +22% to +27% | **−17%; −12.9% to −13.5%** | +32%; +35% to +40% | −27%; −26% to −27% |
| m16n (β to 2.8) | −17%; +0.2% to −2.1% | +13%; +39% to +53% | **−19%; −13.6% to −14.1%** | +40%; +55% to +72% | −32%; −33% to −37% |
| m18n (β to 4.5) | −17%; −1.0% to +6.5% | +11%; +53% to +82% | **−19%; −11.6% to −15.8%** | +37%; +70% to +111% | −31%; −40% to −50% |

U+ RMS (y+ up to δ99) at x = 1500/2300 is 1.2–2.6 for P, mostly a log-region offset that P already has, and 2.1–4.2 for HS.

**Rule check.** ZPG maximum |error| is 9.8% (limit 5%): **fail.** All five APG cases fail: HS maximum |error| is 13.5–15.8% over x = 1500–2300, against 1.9–6.5% for P. **Overall: fail.**

**Where it fails.** HS fails in the outer layer, and its error is a uniform low bias, not a pressure-gradient effect.
- In the ZPG layer, ν_t/ν_eq is 1.00 up to y/δ99 = 0.3, then 0.91 at 0.5, 0.70 at 0.7 and 0.26–0.33 at 0.9. This is the same at Re_θ 2001 and 4061.
- The layer grows into fluid with σ = 0. With the edge cap, σ_eq at a fixed height rises downstream as δ grows, and σ needs about λ turnovers to catch up. So the outer eddy viscosity is 30–70% too low, and C_f is 6–10% low.
- In the APG cases the same outer deficit (0.71–0.73 at y/δ99 = 0.7) comes with a 12–18% excess at y/δ99 = 0.3, where the stress was higher upstream. C_f is then 11–16% low in every case, with little dependence on β. The APG results add no new failure.

**Post-hoc diagnostics** (ZPG only, Result 14's station Re_θ 2001; not used for the verdict):
- **On the principle, any memory makes it worse.** H-σ on P gives −2.0, −2.8, −3.5, −4.6, −6.2 and −9.2% at Re_θ 2001 for λ = 0, 0.5, 1, 2, 4 and 9.61, worse at every step. The edge cap already accounts for what Result 14's lag compensated for (Result 15), so no λ > 0 helps.
- **σ and ν_t need different λ in the boundary layer as well.** On Result 14's own uncapped law, H-σ reproduces Result 14's fit station only at **λ_σ = 29.3 turnovers**. It then gives −0.2% to +3.1% over Re_θ 1007–4061, slightly better than Result 14's ν_t lag. ν_t = l_eq√σ responds to the equilibrium length at once, and only √σ lags, so per turnover the σ memory is weaker than the ν_t memory. In the plane jet the ratio is λ_σ/λ_ν = 7.36/1.68 = 4.4; in the boundary layer it is 29.3/9.61 = 3.0. The match Result 41 noted ("7.4, close to the boundary layer's 9.6") compared a σ-λ with a ν_t-λ. Like for like, the σ memory the jets need (7.4) is a quarter of what the uncapped boundary layer needs (29), and the capped boundary layer wants none.

**Verdict.**
- **Negative, by the rule fixed before solving.** H-σ with λ = 9.61 does not keep the boundary-layer agreement. With the principle as the equilibrium, C_f is 6–10% low in the ZPG layer, against −5.2% to +1.4% without history. It is 11–16% low in all five held-out APG layers (x = 1500–2300), against −4.7% to +6.5%. The error is an outer-layer eddy-viscosity deficit, of the same size with or without the pressure gradient.
- **H-σ with λ = 9.61 is therefore not a single history ingredient across boundary layers and jets.** In the boundary layer the edge cap already supplies the outer limit, and adding history only degrades it. In jets the same form helps (Result 41). On the uncapped law the σ memory needed is about 29 turnovers, not 7–10, so Result 41's apparent agreement in λ was a ν/σ mix-up.
- **What survives.**
  - The principle with the edge cap and no history remains the boundary-layer model (Result 15).
  - Result 41's jet result stands as a jet-only, one-constant fit (λ_σ ≈ 7.4 on the plane jet).
  - Adopting H-σ for jets would need it switched off in boundary layers, or a rule for when memory acts. That rule would be a new input, and none is proposed here.

## Result 47: does the plane wake remember its generator? Near-wake marching and the large-eddy reading

**Question.** Result 36 found that every local rule gives S_wake/S_plane-jet = 0.37–0.40, against 0.71–0.98 measured. Result 41's transported intensity (H-σ, λ = 7.36 fitted on the plane jet) fixed the jets but left the self-similar wake at 0.047 (−38% below the 0.075–0.103 range). Result 41 noted that the measured wake rate depends on the body, so the far wake may remember its generator. Two hypotheses were tested, both declared before any wake was solved (this section down to "Results" was committed first).

**Data.**
- **Weygandt & Mehta (1989)**, *Asymptotic behavior of a flat plate wake*, JIAA TR-95 / NASA-CR-185917, open on NASA NTRS. Digitised into `data/plane_wake_weygandt_mehta1989/` (README there).
  - **Generator:** a flat plate with both boundary layers tripped, U_e = 15 m/s.
  - **Trailing-edge boundary layer:** θ₀ = 0.09 cm, H = 1.46, c_f = 0.0048, Re_θ₀ ≈ 900.
  - **Wake:** θ = 0.178 cm, Re_θ = 1750.
  - **Mean-flow stations:** x/θ = 8.4, 123, 351, 464, 750, 1093, with (U_e/U₀)² and (b/θ)², where b is the full half-deficit width.
  - **Peak Reynolds stresses:** at x/θ = 94, 322, 436, 722, 1064. The peak u′v′/U₀² rises from 0.027 to 0.045 and is constant beyond x/θ ≈ 500.
  - **Spreading rate:** from consecutive stations, S = (U_e/U₀) dy½/dx = 0.079 (x/θ 351–464), 0.085 (464–750) and 0.085 (750–1093). It is the far-wake value for this body: the authors state that the mean flow is self-similar beyond x/θ ≈ 350 and the stresses beyond ≈ 500.
- **Wygnanski, Champagne & Marasli (1986)**, generator dependence: airfoil S = 0.103, solid strip S = 0.072. These are quoted through Hale et al. (2021, Proc. R. Soc. A, *Prandtl's extended mixing length model applied to the two-dimensional turbulent classical far wake*), whose figure 3 reproduces their data. No x-station data was available.
- **Plane jet:** Gutmark & Wygnanski (1976), AGARD SHL31 (`data/free_shear_agard/`), S = 0.10, with u′², v′², w′² and u′v′ profiles.
- **Target ratio:** for the flat plate, S_wake/S_plane-jet = 0.085/0.105 = 0.81.

**Rule fixed before solving.** Constants are frozen: κ = 0.401, c = 1.118, p = 0.639, and λ from Result 41.

*(a) The self-similar wake is not reached at the measured stations.* I march the full thin-layer equations, not the small-deficit form: u u_x + v u_y = ∂_y[(ν + ν_t) u_y], on a half plane with a symmetry line, at the experiment's Reynolds number (code: `src/turbmom/wake.py`, new).
- **Initial condition at the trailing edge:** the principle's own zero-pressure-gradient boundary layer at Re_θ₀ = 900. It is marched with `bl.march` from the Schlatter–Örlü DNS profile at Re_θ 677, with the principle's constants, the edge cap c = 1.118 and the s = ½ damping. It is mirrored about the plate, and its stress τ = ν_t|U′| is the initial carried intensity σ₀. No experimental wake value enters.
- **Length after the trailing edge:** Result 18's free-shear reading, l = κH(edges), with the edges at c × the 1%-deficit point. ν_eq = l²|u_y|.
- **Variants:**
  - Result 18, no history (λ = 0);
  - H-σ with λ = 1 (zero constants);
  - H-σ with λ = 7.36 (fitted on the plane jet in Result 41; the designated variant);
  - H-σ with λ = 9.61 (Result 41's post-hoc variant).
- **H-σ form:** exactly Result 41's wall-jet form. u σ_x + v σ_y = (σ_eq − σ)/T, T = λ l/u_T, u_T = √(σ + ν|u_y|) and ν_t = l√σ.
- **Compared with the data:** the local S between the same pairs of stations as above, (U_e/U₀)² and (b/θ)² at each station, and the peak u′v′/U₀² at the turbulence stations.
- **Consistency check:** each march is continued to x/θ = 2×10⁴. It must approach that variant's own similarity value from Result 41 (0.070, 0.060, 0.047, 0.044).
- **Sensitivity, declared as such and not used for the verdict:** σ₀ × 0 and σ₀ × 4 with λ = 7.36. This stands in for a body that sheds less or more turbulence than a flat plate.
- **Criterion:** (a) is *supported* if the H-σ λ = 7.36 march gives a local S ≥ 0.077 (within 10% of the measured 0.085) over x/θ 464–1093. It is *falsified* if that S is within 10% of the variant's similarity value, 0.047.

*(b) The wake/jet ratio is set by the turbulence intensity relative to the deficit.*
- **B1, Townsend's large-eddy equilibrium (a data diagnostic, no solve):**
  - In each flow, ν_T is taken at the stress peak, ν_T = τ_max/|U′|. For the wake this comes from the measured S on its Gaussian profile, which gives ν_T/(U₀y½) = S/(2 ln 2). For the plane jet it comes from the SHL31 profiles.
  - k_max = ½(u′²_max + v′²_max + w′²_max). This is an upper bound, because the peaks sit at different heights.
  - Large-eddy equilibrium says C_L = ν_T/(y½ √k_max) is the same in both flows.
  - B1 is *supported* if C_L(wake)/C_L(jet) lies within 0.85–1.15 while ν_T/(ΔU y½) differs by more than 1.5×. Then the ratio is carried by k/ΔU², the turbulence intensity relative to the velocity difference, and not by the length.
  - The model's own intensity ratio is also reported: σ_max/ΔU² from H-σ, wake against plane jet.
- **B2, "l scaled with the region's maximum stress" (zero constants, local):** ν_t = κH(edges) √τ_max,region. The eddy velocity is the stress region's peak stress velocity, as u_τ is for wall eddies, instead of l|U′|. τ is taken from the momentum balance.
  - It is run on the plane jet, the round jet (q = 0.352 and 0), the wake, the mixing layer (r = 0.6) and the wall-jet outer layer, where the inner layer is unchanged (`outer='maxstress'`, new option).
- **B3, the stress factor evaluated with the carried, centreline-inclusive stress (zero new constants):** H-σ with λ = 7.36, and l = κH(edges)(σ/σ_max,region)^p.
  - Result 36's stress factor used the momentum-balance τ, which vanishes on the centreline. The carried σ does not: in the wake it is 8–12 times the local value there (Result 41). The factor therefore sees the wake's centreline-relative stress.
  - Gated: B3 is run on the plane jet and the wake first, and carried to the other flows only if S_wake/S_plane-jet ≥ 0.7.
- **Criterion for B2/B3:** S_wake/S_plane-jet ≥ 0.7, with the plane jet, round jet, mixing layer and wall jet reported against Result 41.
- **Expectation, stated in advance:** B2 and B3 fail. Result 36's argument is that a jet half and a wake half share the stress-region topology and the stress shape, so a rule built from them gives the same length.

No wake constant is fitted anywhere. Every new code path is a new function or option, and all defaults are unchanged.

**Amendment, disclosed (committed before it was run).** It was made after the first boundary-layer-start marches had been seen, so it is not part of the original declaration.
- **What those marches showed:** all four variants over-spread already by x/θ = 123: (b/θ)² is 128–228, against 62 measured. At the measured far stations they are not self-similar: τ_max/U₀² is 0.09–0.12, against 0.045 measured.
- **The added test:** a second initial condition taken from the measured state at the first far station, x/θ = 351. It separates "the model cannot produce the near wake" from "the far wake carries memory".
  - Mean profile: the Gaussian deficit with the measured U₀ and b, f = exp(−ln2 (y/y½)²).
  - Initial carried intensity: σ₀ = τ, the momentum-balance stress of that Gaussian at the measured S between stations 351 and 464 (S = 0.079). Its peak is 0.040 U₀², against 0.0415 measured at x/θ = 322.
- **Variants and comparison:** the same variants as above. The comparison is the local S over 464–1093 and the stations' (U_e/U₀)² and (b/θ)², taken relative to the x/θ = 351 values.
- **Criterion:** (a) is supported if H-σ with λ = 7.36 keeps S ≥ 0.077 over 464–1093, starting from the measured state.

**Results** (`validation/turbmom_wake.py`, log alongside). The initial boundary layer from the principle has Re_θ = 900, H = 1.468 and c_f = 0.0042. The measured values are 900, 1.46 and 0.0048; the trip was only 15 cm upstream.

*(a) Started from the boundary layer at the trailing edge.* Table entries are (U_e/U₀)² / (b/θ)²:

| x/θ | Measured | Result 18 | H-σ λ 1 | H-σ λ 7.36 | H-σ λ 9.61 |
|---|---|---|---|---|---|
| 123 | 46 / 62 | 201 / 205 | 194 / 228 | 108 / 128 | 100 / 119 |
| 351 | 127 / 135 | 528 / 543 | 587 / 679 | 343 / 387 | 315 / 353 |
| 750 | 278 / 267 | 896 / 941 | 1055 / 1225 | 670 / 753 | 617 / 690 |
| 1093 | 410 / 380 | 1133 / 1205 | 1355 / 1578 | 905 / 1020 | 835 / 937 |

The local S between the measured station pairs (351–464 / 464–750 / 750–1093), against peak τ/U₀² at x/θ ≈ 1064:

| Variant | S at the measured stations | Similarity limit | τ_max/U₀² at x/θ 1064 |
|---|---|---|---|
| Measured | 0.079 / 0.085 / 0.085 | (self-similar) | 0.044 |
| Result 18 | 0.279 / 0.231 / 0.188 | 0.070 | 0.078 |
| H-σ λ 1 | 0.362 / 0.300 / 0.239 | 0.060 | 0.117 |
| H-σ λ 7.36 (designated) | 0.235 / 0.211 / 0.184 | 0.047 | 0.095 |
| H-σ λ 9.61 | 0.215 / 0.194 / 0.170 | 0.044 | 0.089 |

*(a′) Started from the measured state at x/θ = 351* (amendment):

| Variant | S at the measured stations | τ_max/U₀² at x/θ 464 / 750 / 1093 | (b/θ)² at 1093 (measured 380) |
|---|---|---|---|
| Result 18 | 0.222 / 0.123 / 0.089 | 0.063 / 0.043 / 0.040 | 533 |
| H-σ λ 1 | 0.214 / 0.173 / 0.103 | 0.075 / 0.054 / 0.042 | 618 |
| H-σ λ 7.36 | 0.189 / 0.185 / 0.133 | 0.069 / 0.060 / 0.050 | 665 |
| H-σ λ 9.61 | 0.188 / 0.185 / 0.134 | 0.068 / 0.060 / 0.050 | 665 |

**Numerics.**
- The step and grid sizes do not matter: dx = 0.01 and 0.005 agree within 0.5%, and n = 500 and 800 within 0.4%. Momentum is conserved within 0.1%.
- Started from its own similarity profile, the Result 18 march holds S = 0.073–0.075, against 0.0695, with τ/U₀² constant at 0.039. The march therefore sits about 7% above the similarity solver, which is consistent with the molecular viscosity at Re_θ = 1750 and with the finite deficit.
- The marches started from the boundary layer approach their similarity values only slowly. At x/θ = 10⁶, S is 0.079 (Result 18; similarity 0.070), 0.071 (λ 1; 0.060), 0.059 (λ 7.36; 0.047) and 0.056 (λ 9.61; 0.044).
- After allowing for the march's 7% offset, the H-σ marches are still 15–20% above their similarity values at 10⁶ θ. I did not resolve whether this is the low turbulent Reynolds number of the march (U₀y½/ν ≈ 800, against Re = 10⁴ in Result 41's seed) or an even slower relaxation. It does not affect the verdict, because every model value at the measured stations is 2–3 times the data.
- **Sensitivity**, not used for the verdict: σ₀ × 0 / 1 / 4 gives S over 750–1093 = 0.185 / 0.183 / 0.181. The initial turbulence level is forgotten by x/θ ≈ 300. What persists is the mean-flow transient.
- **B3 in the march** (information only): it collapses to S ≈ 0.004. The factor (σ/σ_max)^p, with σ_max at the old wall, kills the length everywhere else.

*(b) B1, large-eddy equilibrium, from the data:*

| | Plane jet (G&W) | Flat-plate wake (W&M, x/θ 1064) | Wake/jet |
|---|---|---|---|
| τ_max/ΔU² | 0.023 | 0.044 | 1.89 |
| ν_T/(ΔU y½), R_T | 0.033, 30.5 | 0.062, 16.3 | 1.88 |
| k_max/ΔU² (upper bound) | 0.088 | 0.150 | 1.71 |
| τ/k | 0.27 | 0.29 | 1.10 |
| C_L = ν_T/(y½√k_max) | 0.111 | 0.159 | **1.43** |

*B2 and B3* (measured ranges as above; Result 41's H-σ fit in brackets):

| Flow | B2: ν_t = κH√τ_max | B3: H-σ 7.36 with (σ/σ_max)^p |
|---|---|---|
| Plane jet | 0.502 (0.105) | 0.051 |
| Round jet, q = 0.352 / 0 | 0.430 / 0.870 (0.102 / 0.132) | not run (gate) |
| Plane wake | 0.149 (0.047) | 0.023 |
| Mixing layer, r = 0 / 0.6 / 0.9 | 0.189 / 0.147 / 0.146 (0.044–0.047) | not run (gate) |
| Wall jet (dx 0.005; y_m/y½) | 0.332, 0.036 (0.075, 0.114) | not run (gate) |
| **Wake/plane jet** | **0.30** | **0.46** |

B2's symmetric solves stopped at the 200-iteration cap without meeting the 10⁻⁵ test. On the plane jet the value moved by less than 0.1% between iterations 40 and 80, so the ratio is not in doubt. The B2 wall-jet march conserves momentum, but dx 0.01 and 0.005 differ by 11% (0.296 and 0.332).

**What it shows.**
- **The data contradict hypothesis (a) for this wake.** In Weygandt & Mehta's flat-plate wake, the peak stress τ/U₀² is constant at 0.044–0.047 from x/θ ≈ 440 to 1064, and the local S is 0.085 over two successive station pairs. That wake is in its self-similar state at the measured stations. Its spreading rate, 0.085, is the far-wake equilibrium of that body, not a transient on the way to the model's 0.047.
- **The model is the one that is not self-similar at the stations.** From the trailing edge, every variant over-spreads in the near wake: (b/θ)² is 108–228 at x/θ = 123, against 62.
  - The cause is Result 18's free-shear length, κH(edges) with the edges at c × the 1% point. Right after the trailing edge it gives eddies of size about 0.2 δ on the old wall line, where the shear is still that of the wall layer. The local ν_t is therefore enormous, and the inner wake fills almost at once. The measured inner wake takes about 25 θ to absorb the log layers (Ramaprian et al. 1982, as summarised by Weygandt & Mehta).
  - The transient then decays only algebraically: S is 2–3× the data at x/θ 351–1093, and still 15–25% above the similarity value at x/θ = 10⁶.
  - Memory (λ = 7.36 or 9.61) damps the near-wake overshoot but does not remove it. The initial turbulence level does not matter (σ₀ × 0 to × 4 changes S by 2%).
- **From the measured state at x/θ = 351, the same problem appears in another form.**
  - The measured profile is Gaussian, with its 1% point at ξ = 2.58. The model's self-consistent profile is compact, with its 1% point at ξ = 1.57.
  - Result 18's edge, placed from the measured profile, therefore gives an eddy length 1.64 times its own and ν_t about 2.7 times its own. The march over-spreads (S ≈ 0.19–0.22 just after x/θ = 351) until the tail has been rebuilt.
  - The local rule recovers fastest: S = 0.089 and τ/U₀² = 0.040 over 750–1093, close to the measured 0.085 and 0.044. But at x/θ 2000–10⁴ it settles at τ/U₀² = 0.039, its own 0.070 state, not at the measured 0.044.
  - H-σ λ = 7.36 is still at S = 0.133 over 750–1093 and drifts toward its 0.047.
- **On the amended criterion:** the λ = 7.36 march does keep "S ≥ 0.077", as literally written. But it does so at 1.6–2.4 times the measured value, and Result 18, which has no memory, does the same. So this is an overshoot of the mean profile, not the memory the hypothesis proposed.
- **B1 (Townsend's large-eddy equilibrium) is not supported.**
  - The wake's eddy viscosity relative to deficit × width is 1.88 times the jet's. Its turbulence intensity relative to the deficit, √k/ΔU, is 1.31 times the jet's, and τ/k is the same within 10% (0.27 and 0.29).
  - The intensity thus carries about 43% of the difference on a log scale (ln 1.31/ln 1.88). The remaining factor of 1.43 is in C_L, a length or efficiency per unit intensity. Large-eddy equilibrium with a common C_L would need C_L within 15%.
  - So the wake is both more intense relative to its deficit **and** more efficient per unit intensity.
- **B2 and B3 fail, as declared in advance.** Using the region's peak stress velocity (B2) multiplies every rate by 1.4–6.6 and gives a wake/jet ratio of 0.30. Evaluating the stress factor with the carried, centreline-inclusive intensity (B3) gives 0.46. Neither comes near 0.7. Result 36's topology argument holds for these readings too.
- **Trade-off for the other flows.** With defaults unchanged, the plane jet, round jet, mixing layer and wall jet keep their Result 41 values. B2 would break all of them, by +120% to +750%; B3 halves the plane jet. No new option is recommended.

**Verdict. Negative on both hypotheses. Nothing was tuned on the wake.**
- **(a) Falsified for the one wake with documented stations and a documented generator.** The measured flat-plate wake is self-similar from x/θ ≈ 450 at S = 0.085. Marched from a realistic trailing-edge state, the model is not: it over-spreads 2–3× at those stations, because of an edge-driven near-wake transient that persists far beyond 10³ θ. Its far limit (0.047 for the designated H-σ) is still 45% below the measured value. The generator dependence (0.072 strip, 0.085 plate, 0.103 airfoil) is therefore a set of distinct self-similar equilibria. This agrees with Moser, Rogers & Ewing's DNS and Ghosal & Rogers's LES of forced and unforced wakes, as described in the latter (open text; I did not extract their numbers). A local or advective closure has one equilibrium by construction.
- **(b) B1 is falsified as stated, since C_L differs by 1.43×.** But it locates the effect. Relative to the jet, the wake carries about 1.3× more turbulence velocity per unit deficit and about 1.4× more transport per unit of that turbulence. Both are properties of its large-scale structure: Wygnanski et al. and Marasli et al. attribute the body dependence to coherent, generator-imprinted structures that add Reynolds stress. The principle has neither factor: it sees only geometry and stress shape, which are the same in a jet half and a wake half.
- **The zero-constant readings B2 and B3 give 0.30 and 0.46** against the 0.7 criterion. Nothing changes in the defaults.
- **New, and worth fixing independently:** Result 18's 1%-point edge makes the free-shear length depend strongly on the profile tail. A Gaussian tail moves the edge out by 64% compared with the model's compact self-consistent profile, and a marched near wake inherits a long algebraic transient from that. Any future free-shear rule tested by marching, rather than in similarity form, should use a tail-insensitive edge, for example one based on the half-width or the stress.

**Papers I could not obtain** (paywalled, not openly hosted, or refused by the host):
- Wygnanski, Champagne & Marasli (1986, JFM 168): only the two S values were available, through Hale et al. (2021).
- Marasli, Champagne & Wygnanski (1989).
- Sreenivasan (1981, AIAA J.).
- Sreenivasan & Narasimha (1982, J. Fluids Eng.).
- Narasimha & Prabhu (1972, JFM 54).
- Townsend's (1956) cylinder far-wake stations: only the constant ν_T/(U₀b) = 0.032 was available, as quoted by Weygandt & Mehta.
- Pot (1979, NLR TR-79063).
- Ramaprian, Patel & Sastry (1982).
- Moser, Rogers & Ewing (1998).
- A 2022 JFM FENEP-wake paper: HTTP 403.

The AGARD AR-345 chapter-6 set contains no far plane wake; its only wake is Cantwell & Coles's cylinder near wake (x/d ≤ 8, CMP10), which has no far-field stations.

## Result 50: one transported stress intensity for walls, jets and wakes

**Question.** Can one law, with one constant set and one code path, predict wall flows, jets and wakes? The candidate is a transported stress intensity σ whose local equilibrium is exactly the stress-length principle, with transverse diffusion of σ itself as the only new physics.

**Rule fixed before solving** (this section, down to "Results", was committed before any free-shear case was solved; code `src/turbmom/sigma.py`, script `validation/turbmom_unify_sigma.py`).

*The σ equation, the same in every flow:*

    u ∂σ/∂x + v ∂σ/∂y = l √σ S² − σ^{3/2}/l + (1/m) ∂/∂y( m C l √σ ∂σ/∂y ),    ν_t = l √σ,   S = ∂u/∂y

- m = 1 in planar flows and the radius r in axisymmetric ones (pipe, round jet).
- Production l√σ S² = ν_t S²; dissipation σ^{3/2}/l. Their balance is σ = l²S², so ν_t = l²|S|: **without advection and diffusion this is the principle exactly.** The usual rate factor λ is not free: λ ≠ 1 would change the equilibrium, so λ = 1.
- Diffusion acts on σ, with diffusivity C ν_t (not on ν_t; Result 13). There is no molecular diffusion of σ (it would change the near-wall equilibrium σ ∝ y⁴).
- Boundary conditions: σ = 0 at walls and in free streams; zero flux at symmetry planes and axes. Wherever l = 0 (walls, outside the turbulent edges) the dissipation forces σ = 0.

*The length, one formula with and without walls:*

    l = D · κ · min( d_w τ̂^p (r/r_w)^q ,  H(b₋, b₊) (r/r_b)^q ),    H(a, b) = ab/(a + b)

- **Owning wall.** The wall whose stress the point carries. A layer with one wall belongs to it entirely (boundary layer, wall jet, pipe, open channel). Between two stress-carrying walls the flow is split at the zero-stress surface, or at mid-gap if the stress does not change sign (Couette); a wall without friction owns nothing (Result 32). d_w is the distance to the owning wall, τ̂ = |τ|/τ_w,own with τ the forcing-set (momentum-balance) total stress, D = 1 − exp(−d_w⁺ √τ̂ / A), r_w the radius of the owning wall.
- **No owning wall** (jets, wakes, mixing layers): the first argument is absent (∞) and D = 1. The stress factor and the damping are properties of the wall an eddy carries stress for; where no wall carries it they do not exist.
- **Bounds.** b₋ and b₊ are the distances to the nearest bound below and above the point. The bounds are the owning wall and the turbulent edges, and nothing else: other walls, free-slip surfaces, symmetry planes and zero-stress surfaces are not bounds (b = ∞ where a side has none). So a channel or pipe has H = d_w, a boundary layer or wall jet H(wall, edge), and a jet, wake or mixing layer H(edge, edge), the mirror edge across a symmetry plane counting as the lower bound.
- **Edges.** On each side of the layer that faces a free stream, the edge is at Y_e = y_r + c (y_1% − y_r). y_1% is the outermost point where |u − U_stream| has fallen to 1% of its maximum over the layer; y_r is the layer's reference: the wall if it has one, else its symmetry plane or axis, else (between two streams) the half-velocity point.
- **Curvature.** r/r_w for the owning wall; r/r_b with r_b the radius of the outer bound (the pipe wall, the round jet's edge). Planar flows: 1.
- Checks of the formula: channel, pipe, open channel, Couette and Couette–Poiseuille give l = D κ d_w τ̂^p (r/R)^q (the H term is never smaller there); the boundary layer and the wall jet give D κ d_w min(τ̂^p, 1 − d_w/Y_e), exactly the scorecard code; jets, wakes and mixing layers give Result 18 (κ H(edges), round jet with (r/r_e)^q).

*Constants.* κ 0.401, A 25.2, p 0.639, q 0.352, c 1.118, frozen. **One new constant, C, fixed on one designated case declared now: the self-similar plane jet, S = dy½/dx = 0.105** (the middle of the measured 0.10–0.11). If no C ≥ 0 reaches 0.105, the C closest to it is taken. C is then frozen for every other row.

*Code path.* One module. Parallel flows are the same equations with ∂/∂x = 0 (pseudo-time to the steady state, momentum (ν + ν_t)S = τ). Every non-parallel flow (boundary layers, jets, wake, mixing layer, wall jet) is marched by one parabolic solver, with only the boundary types (wall, symmetry, free stream), the metric and the initial profile differing. Free flows are marched to self-similarity in physical coordinates, not solved in similarity form.

*Comparison columns.* The current principle (local; Result 18 in free shear) and Wilcox's k–ω 2006 (published constants, cross-diffusion, stress limiter, round-jet f_β), solved by the same solvers.

*Unified scorecard (every row, same C):* channel Re_τ 186–4179 (Lee & Moser 5200 could not be fetched: the host refuses this environment's proxy), pipe 496–12055, open channel 181–6010, plane Couette 170–1975, Couette–Poiseuille (KKH, CP1–CP3), the ZPG boundary layer marched Re_θ 677–4061, the five Bobke APG layers, plane jet (calibration), round jet, plane wake (target S 0.07–0.10 and wake/jet 0.71–0.98), mixing layer, wall jet. Failures are reported with a diagnosis; no switch is added.

*Key observation to verify.* In the Couette core σ_eq ≈ |τ| is uniform, so diffusion of σ vanishes there (Result 13's failure of transport models should not occur). It does not vanish in general where |τ| is linear (channel interior), because the diffusivity C ν_t varies; and it does not vanish in the buffer layer, where σ rises from 0 to |τ|. At kinks of |τ| (jet axis, wake centre) local production is zero and diffusion supplies σ. At the channel and pipe centreline the stress factor sets l = 0, so σ = 0 there regardless.

**Data.** Every data set of the earlier rows, unchanged: Hoyas & Jiménez / Lozano-Durán & Jiménez channels (Re_τ 186 read on its own grid, 550–4179), Pirozzoli pipes and open channels, Pirozzoli et al. and Hoyas & Oberlack Couette, Kuroda–Kasagi–Hirata Couette–Poiseuille (CP1–CP3), Schlatter & Örlü ZPG boundary layer, Bobke et al. (2017) APG layers, and the measured free-shear spreading rates of Results 18, 36, 41 and 47. Lee & Moser's Re_τ 5200 channel could not be fetched (the host resets this environment's proxy connection), so the channel row stops at 4179. Script `validation/turbmom_unify_sigma.py`, log and json alongside; code `src/turbmom/sigma.py` (new module; no other module and no default changed).

**Amendments, disclosed** (all numerical; none changes the rule or C):
1. *Free jets solved in similarity form.* Marching a jet into still air in physical coordinates proved ill-conditioned: where u → 0 the implicit step loses its inertia and degenerates into steady molecular diffusion, which fills the far field with a spurious tail; the 1% edge then latches onto it. The plane and round jets and the wake are therefore solved as the exact self-similar reduction of the same equations (`sigma.similarity`, which calls the same length, σ-step and k–ω-step functions). Cross-check: the wake, which has a moving free stream, was also marched in physical coordinates: principle 0.068 against 0.0695 in similarity form, σ 0.057 against 0.061. The mixing layer (two moving streams), the wall jet and the boundary layers are marched.
2. *Marching fixes* found while validating the marcher against the principle: the face diffusivity is a harmonic mean (an arithmetic mean leaks ν_t half a cell into non-turbulent fluid each step); the edges are taken from the previous station; the step is set from an integral width, not from the edge; the start-up state is turbulent (τ̂ = 1 for the first length), because the self-referential start (ν + ν_t)S is laminar and its transient leaves a frozen far-field plateau. With these, the principle reproduces Result 18 (plane jet 0.1814, wake 0.0695) and the scorecard parallel rows to every digit.
3. *Non-unique self-similar solutions.* With the 1% edge, the free-shear equilibrium has more than one self-consistent solution (principle: plane jet 0.181 or 0.111, round jet 0.124, 0.105 or 0.072, wake 0.069 or 0.049, depending on the starting edge). Every free-shear run starts from a wide edge (3 y½), which gives the upper branch: that is Result 18's branch and the one the physical wake march selects. With C = 0 the σ equation's front is not unique either (the absorbing state of Result 41); any C ≥ 0.1 makes it unique.
4. *Two earlier numbers shift* with the cleaned-up numerics, and are reported here rather than hidden. (i) The scorecard ZPG march snaps δ99 to a grid node, which adds about +1 point; on a 3× finer grid it gives −5.9% to +0.5%, and the interpolated edge used here gives −6.3% to −0.1%. (ii) Result 18's principle wall jet (0.097, y_m/y½ 0.094) carried the far-field plateau artefact (edge at 40 y½); the clean march gives 0.070, y_m/y½ 0.118, edge at 3.0 y½. The marched mixing layer (r = 0.6) gives 0.058 against Result 18's similarity-solver 0.066 (step- and grid-converged: 0.0580/0.0582). In the APG layers this marcher puts the principle 2–6 points lower than Result 15/16's log (−2.9% to −8.8% over x 1500–2300).

**Results**

*Calibration (designated case, plane jet, target 0.105).* S at three settings (edge start 2/4, n 1001; start 3, n 3001):

| C | 0.01 | 0.03 | 0.1 | 0.3 | 1 | 3 | 10 |
|---|---|---|---|---|---|---|---|
| S | 0.149 (fine grid not converged) | 0.150 (fine grid not converged) | **0.152 / 0.151** | 0.160 | 0.185 | 0.223 | 0.253 |

Diffusion of σ makes the plane jet spread *faster*, monotonically. 0.105 cannot be reached; the infimum (C → 0) is about 0.149. By the declared rule the closest admissible C is taken: **C = 0.1**, the smallest value at which the solution is unique and grid-converged. It is frozen for every row below. Rows at C = 1 are shown as a sensitivity only.

*Unified scorecard* (same constants, same code, every row; drag or C_f error, or spreading rate S):

| Flow | Measured | Principle | **σ rule (C = 0.1)** | k–ω 2006 | σ, C = 1 |
|---|---|---|---|---|---|
| Channel Re_τ 186 / 550–4179 | DNS | +1.7% / −1.7% to +0.6% | **+1.7% / −1.7% to +0.6%** | +6.6% / −1.2% to +0.6% | same as C = 0.1 ±0.1 |
| Pipe 496–12055 | DNS | +0.1% to +1.9% | **+0.2% to +1.9%** | +0.3% to +2.9% | ±0.1 |
| Open channel 181 / 541–6010 | DNS | +3.5% / +0.4% to +1.5% | **+3.5% / +0.4% to +1.5%** | +8.6% / −0.3% to +2.3% | ±0.1 |
| Plane Couette 170–1975 | DNS | −2.7% to −7.0% | **−2.7% to −7.0%** | −8.9% to −13.3% | +0.1 |
| Couette–Poiseuille KKH, fixed-wall Re_τ | 148 / 152 / 154 | −0.1% / −0.3% / −1.1% | **0.0% / −0.3% / −1.1%** | −0.3% / −0.1% / −1.5% | |
| KKH moving-wall Re_τ | 79 / 49 / 17.7 | +0.1% / +11% / +55% | **0.0% / +11% / +53%** | +0.8% / +9% / +73% | |
| ZPG BL, Re_θ 1007–4061 (marched) | DNS | −6.3% to −0.1% | **−7.3% to −1.6%** | −2.8% to +4.6% | −6.6% to −0.5% |
| APG BL ×5, x 1500–2300 (held out) | LES | −2.9% to −8.8% | **−4.9% to −10.3%** | −4.0% to +23.4% | |
| APG BL ×5, x = 600 | LES | −16% to −22% | −17% to −22% | −10% to −12% | |
| Plane jet *(calibration)* | 0.100–0.110 | 0.181 (+65%) | **0.152 (+38%)** | 0.107 (in range) | 0.185 |
| Round jet | 0.086–0.102 | 0.124 (+22%) | **0.118 (+16%)** | 0.091 (in range) | 0.139 |
| Plane wake | 0.070–0.100 | 0.0695 (−1%) | **0.061 (−13%)** | 0.110 (+10%) | 0.073 |
| Mixing layer r = 0.6 (marched) | 0.069 (0.06–0.11) | 0.058 (−16% vs 0.069) | **0.049 (−29% vs 0.069; −19% below range)** | 0.046 | 0.056 |
| Wall jet (marched), S | 0.073–0.081 | 0.070 (−4%) | **0.072 (−2%)** | 0.098 (+21%) | 0.076 |
| Wall jet y_m/y½ | 0.13–0.17 | 0.118 | **0.116** | 0.101 | 0.113 |
| **Wake / plane jet** | **0.71–0.98** | 0.38 | **0.40** | 1.03 | 0.40 |
| Round / plane jet | 0.82–1.0 | 0.68 | **0.78** | 0.85 | 0.75 |

Numerics: σ free-shear rates change by less than 1.2% from n 1001 to 3001; the σ ZPG march is unchanged at dx/2; the σ wall jet is step-converged at dx 0.005 (0.0716; 0.0709 at 0.0025; dx 0.01 gives 0.083 and is not used). The k–ω similarity runs do not meet the strict stop test but S does not move over the last 200 iterations; k–ω 2006 gives the plane jet 0.107 and the round jet 0.091, close to Wilcox's published 0.108 and 0.094, which checks the implementation.

*The key observation, checked.* In the Couette core the diffusion term is 10⁻⁴–10⁻³ of production (σ/|τ| = 0.97–1.00), so Result 13's transport-model failure does not occur: σ reproduces the principle's Couette to 0.1 point, where k–ω 2006 is 9–13% low. In the channel interior, where |τ| is linear, diffusion is not zero but 7–8% of production (3–4% in the pipe), because the diffusivity C ν_t varies; in the buffer layer it is 0.8%. Its effect on drag at C = 0.1 is ≤ 0.1 point everywhere, and still ≤ 0.1 point at C = 1, because diffusion over an eddy length is weak against local production and dissipation in any wall layer (ratio ≈ C κ²). At the jet axis and wake centre diffusion does supply turbulence where local production is zero (σ on the axis 0.33 of its peak in the plane jet and 0.26 in the wake, against 0 in local equilibrium). At the channel and pipe centreline the stress factor sets l = 0, so σ = 0 there, as stated in advance.

**Verdict. Negative for the goal, by the rule fixed before solving.**
- **Wall flows: kept.** The rule is the principle to within 0.1 point in every parallel flow and in Couette–Poiseuille, for any C up to 1, and it keeps the Couette advantage over k–ω, as predicted. In the marched boundary layers the advection of σ costs 1–1.5 points (ZPG −7.3% to −1.6%, APG −4.9% to −10.3%), the same outer-layer lag Result 48 found, now at λ = 1.
- **Jets: not fixed.** The only new constant cannot do the job: diffusion of σ always *increases* jet spreading (it exports intensity from the shear peak to the edge, where it widens the layer), so the calibration falls to the smallest admissible C, and the plane jet stays 38% too fast, the round jet 16%. What lowers them from Result 18 is the advection (σ decays downstream in a jet), not the diffusion.
- **Wakes and mixing layers: made worse.** The wake drops from 0.0695 to 0.061, the mixing layer from 0.058 to 0.049. **The wake/jet ratio is 0.40** (principle 0.38; measured 0.71–0.98). Turbulence supplied to the wake centre by diffusion does not help, because the stress there is small. k–ω 2006 gets the jets and the ratio (1.03) but over-spreads the wake (+10%), misses Couette by 9–13% and over-predicts four of the five APG layers by up to 23%.
- **Wall jet, a side result:** with the far-field artefact removed, the plain principle and the σ rule both put the wall jet at 0.070–0.072, 2–4% below the measured 0.073–0.081, with y_m/y½ 0.116–0.118 against 0.13–0.17. Result 18's "+19% to +31%" wall-jet failure was numerical.
- **What physics is missing.** Every carried or diffused single intensity tried so far (Results 35, 41, 48 and now 50) leaves the wake/jet ratio at 0.38–0.46, because all of them use one length rule, and a jet half and a wake half have the same bounding-surface geometry. The ratio is a property of the *length*, or of the turbulence structure per unit intensity (Result 47: the wake's C_L is 1.43× the jet's), not of how intensity is transported. A single-intensity transport law with the principle's length cannot be the one principle for walls, jets and wakes; a second carried scale (as in k–ω, whose ω equation lets the length differ between jets and wakes) is the minimum that changes the ratio, and k–ω's own failures show that its particular length equation is not the answer either. No switch was added; all defaults are unchanged.

## Result 51: one invariant for the eddy length across wall flows, jets and wakes, searched in the data

**Question.** The owner's view is that one principle sets momentum transport in wall flows, jets and wakes, with no switches between flow classes and no validity windows. This result asks the data, not a model, whether one dimensionless relation collapses the measured eddy length l_m = √(−u′v′)/|dU/dy| (equivalently ν_t = −u′v′/(dU/dy)) across every class at once. All inputs must be defined identically in every flow.

**Data** (script `validation/turbmom_unify_invariant.py`, log and json alongside). All files were already in `data/`, and no new data were added: no open far-wake profile set with measured stresses could be found.

| Class | Cases | Source | Quality |
|---|---|---|---|
| Channel | Re_τ 547, 934, 2004, 4179 | Hoyas & Jiménez; Lozano-Durán & Jiménez | DNS |
| Open channel | Re_τ 541–6010 (5) | Pirozzoli 2023 | DNS |
| Pipe | Re_τ 496–12055 (6) | Pirozzoli 2024 | DNS |
| Couette | Re_τ 170–1975 (6) | Pirozzoli et al. 2014; Hoyas & Oberlack 2024 | DNS |
| ZPG boundary layer | Re_θ 1000, 2000, 3030, 4060 | Schlatter & Örlü 2010 | DNS |
| APG boundary layer | b1n, b2n, m13n, m16n, m18n; 3 stations each (50/70/90% of the domain), β 0.7–4.4 | Bobke et al. 2017 | well-resolved LES |
| Wall jet | x/b 40, 70, 100 | Eriksson, Karlsson & Persson 1998 (ERCOFTAC C55) | LDV. x/b 150 and 200 are not used: they stop before the turbulent edge (|uv| is still 30% of its peak at the last point). k uses w′² = v′² (w′ not measured). |
| Plane jet | 1 similarity profile | Gutmark & Wygnanski 1976 (AGARD SHL31) | hot wire, tabulated |
| Round jet | 1 similarity profile | Hussein, Capp & George 1994 (AGARD SHL30) | curve fits to the measurements |
| Mixing layer, U₂/U₁ = 0.6 | 7 stations pooled | Bell & Mehta 1990 (AGARD SHL01) | hot wire |
| Plane wake (flat plate) | 1 similarity profile | Weygandt & Mehta 1989 | **Derived, not measured.** The Gaussian mean profile is the measured shape. u′v′ comes from the momentum balance with the measured S = 0.085, −u′v′/U₀² = S ξ f. Its peak, 0.0438, matches the measured 0.044–0.047. Only peak k is measured (an upper bound). Sensitivity: strip S = 0.072, airfoil S = 0.103. |

**Method fixed before searching** (this block was committed before any fit was run).
- **Turbulent region.** It is bounded by walls (and the free-slip surface of the open channel), or by the turbulent/non-turbulent interface. The interface is placed at the outermost point where |u′v′| = 5% of the profile maximum. Symmetric flows are used on the full domain: a channel is wall to wall, a pipe is a full diameter, and a jet or wake is edge to edge.
- **Stress region.** It is a part of the turbulent region with one sign of u′v′, so it is bounded by zero-stress surfaces, walls or edges. Each stress region has:
  - τ_R, its peak |u′v′|;
  - W_τ = ∫|u′v′|dy/τ_R, its stress-weighted size;
  - W_R, its width;
  - ΔU_R, the velocity difference across it;
  - k_R, its peak k.
- **Scored points.** A point is scored where |u′v′| ≥ 0.15 τ_R (l_m is singular where u′v′ → 0, and edge values are noise), where ν_t > 0, and where ν_t/ν ≥ 20 if ν is known (the fully turbulent part; the viscous wall layer is a separate, known effect). Every class has equal weight, and every case within a class has equal weight.
- **Target.** log(l_m/W_τ).
- **Input library.** All lengths are divided by W_τ.
  - H_t, the harmonic distance to the two turbulent-region boundaries (walls and TNTI treated alike), and d_t, the nearer of the two;
  - H_s and d_s, the same for the stress-region boundaries;
  - W_R and W_t (the turbulent-region width);
  - τ/τ_R;
  - the stress-gradient length τ/|τ′| and the stress-curvature length √(τ/|τ″|);
  - √τ_R/ΔU_R and √τ_R/ΔU_t (stress velocity over the velocity difference across the region);
  - r/r_b (axisymmetric flows only: the local radius over the radius of the nearest boundary);
  - k_R/τ_R and, where measured, k/τ.
- **Laws.** Power-law products, log(l_m/W_τ) = c₀ + Σ aᵢ log πᵢ, searched exhaustively over every subset of up to four inputs. One nonlinear family is also fitted: the capped harmonic length l = A H (τ/τ_R)^c/(1 + (AH/(B W_τ))⁴)^¼.
- **Cross-validation.** Leave one class out: fit on 10 classes and score the 11th. The headline is the held-out RMS of log(l_pred/l_meas), as a percentage, per class. The ranking uses the mean over classes, and the worst class is also reported.
- **Minimal set.** Inputs are added while the best held-out mean improves by more than 10% (relative).
- **Wake/jet test.** For each law, the held-out bias of the wake minus that of the plane jet; a ratio of 1.00 means the law absorbs the difference.
- **Sensitivity.** Edge threshold 2% and 10%; score mask 0.10 and 0.30.
- **Rule.** No class that is reported as held out is used in its own fit.

**Results: the declared search.** Each cell is the held-out scatter in l_m, exp(RMS log error) − 1, with the bias in brackets. Every class is predicted by a fit made without it.

| Law (inputs) | Channel | Open ch. | Pipe | Couette | ZPG BL | APG BL | Wall jet | Plane jet | Round jet | Mix. layer | Wake | Mean / max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| l_m = C W_τ (1 constant) | 66 (−9) | 82 (−14) | 69 (+12) | 132 (+53) | 46 (+33) | 59 (+54) | 67 (+1) | 77 (−32) | 27 (−17) | 24 (+15) | 92 (−45) | 65 / 132 |
| κH_t, walls and TNTI alike (nothing fitted) | 25 (+21) | 59 (−28) | 48 (+43) | 72 (−36) | 18 (+1) | 32 (−2) | 82 (−2) | 188 (−24) | 125 (+3) | 53 (+3) | 123 (−25) | 69 / 188 |
| κH_s, stress-region boundaries (nothing fitted) | 49 | 59 | 31 | 72 | 18 | 32 | 109 | 286 | 105 | 53 | 135 | 76 / 286 |
| **Declared minimal set: W_t/W_τ**, l_m = 0.108 W_τ (W_t/W_τ)^0.47 | 68 (+15) | 92 (−25) | 89 (+46) | 106 (−1) | 30 (+10) | 31 (+23) | 65 (−6) | 67 (−25) | 18 (+10) | 18 (+2) | 49 (−25) | 55 / 106 |
| Best 2 inputs (H_t, τ/τ_R) | | | | | | | | | | | | 50 / 99 |
| Best 3 inputs (τ/τ_R, √(τ/\|τ″\|), √τ_R/ΔU_R) | | | | | | | | | | | | 46 / 106 |
| Best 4 inputs (the same, plus r/r_b) | 29 (+3) | 50 (−14) | 48 (−5) | 106 (−29) | 25 (+10) | 37 (+16) | 72 (+6) | 63 (−13) | 28 (+4) | 38 (+33) | 30 (−20) | 46 / 106 |
| Best by worst class (H_t, τ/\|τ′\|, √(τ/\|τ″\|), √τ_R/ΔU_R) | | | | | | | | | | | | 48 / 82 |
| Capped harmonic, nonlinear, H = H_t | 23 | 34 | 32 | 70 | 42 | 51 | 71 | 108 | 54 | 31 | 83 | 53 / 108 |

- **Energy inputs.** k_R/τ_R adds nothing: 66% / 127% alone, and 55% / 106% with W_t. The local k/τ was tried on the nine classes where it is measured: alone it gives 66% / 131%, and added to W_t it makes things worse (54% → 58% mean). The structure parameter is near-universal (k/τ ≈ 3.3–4.6 in every class), so it carries no class information.
- **Sensitivity of the definitions** (minimal set refitted, held-out mean / max):
  - edge threshold 2%: 68% / 213%;
  - edge threshold 10%: 55% / 106%;
  - score mask 0.10: 58% / 106%;
  - score mask 0.30: 50% / 106%.
  - No definition gives a collapse.

**The wake/jet test** (Result 47). The measured median l_m/W_τ is 0.257 in the wake and 0.189 in the plane jet, a ratio of 1.36. For the other wake bodies, assuming a Gaussian profile, it is 0.236 behind the strip and 0.282 behind the airfoil, so every body sits above the jet. The residual ratio, exp(bias_wake − bias_jet), is 1.00 when the law absorbs the difference:

| Input added | none | τ/τ_R | √τ_R/ΔU_R | √τ_R/ΔU_t | k_R/τ_R | W_t/W_τ | best 4 |
|---|---|---|---|---|---|---|---|
| Wake/jet residual ratio | 0.81 | 0.87 | 0.81 | 0.81 | 0.81 | **0.99** | 0.92 |

- **The only input that absorbs the difference is W_t/W_τ**: the width of the turbulent region over the stress-weighted size of the point's stress region. It stays absorbed at 0.91–1.02 under every definition sensitivity. The wake's turbulent region is about 5 W_τ wide, against 3 W_τ for the jet.
- **Three reservations:**
  - For the wake, that number rests on the momentum-balance stress of an assumed Gaussian profile, not on a measured u′v′ profile.
  - The same input makes the pipe worse (+46%).
  - It leaves 55% overall scatter.
- **The other candidates do not absorb it.** The intensity relative to the deficit (√τ_R/ΔU, wake 0.21 against jet 0.18), the energy ratio (k_R/τ_R: 3.3 against 3.6) and every local stress shape leave 0.81–0.87.

**Diagnostic, and a disclosed post-hoc law.** The binned scaled eddy viscosity ν_t/(√τ_R W_τ) has the same structure in every class (log section "POST HOC"):
- Near a no-slip wall it rises like κy (0.026–0.038 at H_s/W_τ < 0.1 in all six wall-flow classes).
- In the interior it reaches a plateau.
- In free flows it is flat from the centre plane to the TNTI: wake 0.21 everywhere, round jet 0.15–0.17, mixing layer 0.09–0.12.

So the data do **not** treat walls and turbulent edges alike. A wall limits the eddy viscosity; an interface or a zero-stress surface does not. That is the measured version of Result 24's finding that the eddy length stays finite at an edge. Read off the data, after the declared search had been run (disclosed), the law is:

    ν_t = √τ_R · min( κ d_w √(τ/τ_R),  C W_τ ),   κ = 0.401 frozen, d_w = distance to the nearest no-slip wall (∞ if none)

The min is a soft minimum (n = 4), and C is the only fitted constant (leave-one-class-out).

| Post-hoc law | Channel | Open ch. | Pipe | Couette | ZPG BL | APG BL | Wall jet | Plane jet | Round jet | Mix. layer | Wake | Mean / max | Wake/jet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two-branch, C = 0.136–0.149 over the folds | 10 (−5) | 19 (−11) | 18 (+14) | 43 (−22) | 43 (+29) | 58 (+35) | 82 (0) | 53 (−25) | 26 (−1) | 43 (+39) | 54 (−35) | **39 / 82** | 0.87 |
| × (τ/\|τ′\| / W_τ)^a | 7 | 17 | 18 | 40 | 40 | 52 | 76 | 69 | 24 | 35 | 62 | 38 / 76 | 0.85 |
| × (W_t/W_τ)^a | 8 | 28 | 28 | 80 | 34 | 47 | 79 | 50 | 31 | 33 | 38 | 40 / 80 | 0.93 |

**The plateau constant each class needs on its own** (C in ν_t = C √τ_R W_τ):

| Class | Plateau C |
|---|---|
| APG boundary layer | 0.097 |
| ZPG boundary layer | 0.106 |
| Mixing layer | 0.107 |
| Pipe | 0.124 |
| Wall jet | 0.131 |
| Round jet | 0.145 |
| Channel | 0.153 |
| Open channel | 0.171 |
| Plane jet | 0.185 |
| Wake | 0.209 |
| Couette | never reaches the plateau |

The spread is a factor 2.2, and it does not follow wall versus free. The largest gap between free flows is wake against mixing layer (2×), not wake against jet (1.13 here). The wall jet's 65–82% scatter comes from the band between U_max and the zero-stress height. There dU/dy → 0 while u′v′ is finite, which no eddy-viscosity relation can fit (Result 33).

**Verdict.**
1. **No invariant at the declared standard.** No relation built from inputs defined identically in every flow collapses the measured eddy length across the eleven classes. The best declared power law leaves 46% mean and 106% worst-class held-out scatter. The best law found at all, post hoc, leaves 38–39% mean and 76–82% worst-class. For comparison, the class-specific principle reproduces channel, pipe and boundary-layer drag within a few percent. The data do not support the claim that one local or region-integral relation, without class information, predicts momentum transport in wall flows, jets and wakes to engineering accuracy.
2. **What does unify, as a structure.** In every class the interior eddy viscosity is set by region-integral stress quantities, ν_t ≈ (0.10–0.21) √τ_R W_τ: the peak stress of the point's stress region times the stress-weighted size of that region. Only no-slip walls reduce it, with κ d √τ. Turbulent interfaces and zero-stress planes do not. This is the proposed unified form: **ν_t = √τ_R min(κ d_w √(τ/τ_R), 0.14 W_τ)**. It has one constant beyond κ and no switches, and it holds within a factor of about 1.5 (39% RMS) everywhere tested. It contradicts the "walls and TNTI alike" premise, and with it the edge cap that the principle uses in free flows (Results 15 and 18).
3. **The wake/jet difference is not absorbed robustly.** Only W_t/W_τ, the turbulent width over the stress-weighted region size, absorbs it (0.99). For the wake that value rests on an assumed Gaussian stress profile, and it costs the pipe and Couette. The intensity and energy inputs leave the 0.81–0.87 residual of Result 47. A measured far-wake u′v′ profile (below) is needed to decide whether the wake's broad turbulent margin is real.
4. **Nothing changes in the defaults.** No class reported as held out was used in its own fit. The post-hoc law and its diagnostics were added after the declared search and are labelled as such in the log.

**Data that are digitised, derived or missing.**
- The wake stress is derived from the momentum balance. Only its peak is checked against measurement.
- The round jet is curve fits to the measurements, not the raw data.
- Wall-jet k assumes w′² = v′².
- The wall-jet stations at x/b 150 and 200 are unusable, because the measurements stop before the edge.

**Papers and data I could not obtain** (for the owner to download):
- Moser, Rogers & Ewing (1998, JFM 367): plane-wake DNS profiles of u′v′ and k for three wakes.
- Moser & Rogers (1994, NASA TM-108815): open on NTRS but a scanned image with no text layer, so it needs OCR or digitising.
- Wygnanski, Champagne & Marasli (1986, JFM 168), and Marasli, Champagne & Wygnanski (1989): wake profiles behind different bodies.
- The u′v′(y) profile figures of Weygandt & Mehta (1989): open, not yet digitised.
- Ramaprian & Chandrasekhara (1985) or Bradbury (1965): a second plane jet with stresses.
- The raw tables of Hussein, Capp & George (1994).
- Rogers & Moser (1994), or a newer open mixing-layer DNS.
- Naqavi, Tyacke & Tucker (2018): wall-jet DNS profiles.
- Lee & Moser channel Re_τ 5200: the host is blocked by this environment's proxy.

## Result 52: walls and turbulent edges as one kind of boundary (one elliptic length rule for wall flows, jets and wakes)

**Question.** The principle treats walls specially: the eddy length grows from the wall that owns it, and the stress factor τ^p is taken relative to that wall's stress. Free shear gets a separate edge cap at c × the 1% point (Result 18). Are walls and turbulent/non-turbulent interfaces (TNTIs) two kinds of the same boundary of an eddy-bearing region, with zero-stress surfaces separating regions? Can one geometric rule, with the stress factor taken relative to the region's own stress scale, reduce to the principle in channel, pipe, Couette and boundary layers and also predict the plane jet, round jet, plane wake, mixing layer and wall jet, with one code path and one constant set? In particular, does an edge condition set by entrainment carry the one input that tells a wake half from a jet half: the velocity of the outer irrotational fluid relative to the interface?

### Data

- **Wall flows (DNS, as in the scorecard):** channel Re_τ 180–4179, open channel 181–6010, pipe 496–12055, Couette 170–1975. Channel Re_τ 5200 (Lee & Moser) is not in `data/`, because its host is blocked by the proxy; the identity shown below holds there too.
- **Boundary layers:** the Schlatter–Örlü zero-pressure-gradient boundary layer (Re_θ 1007–4061), and the five Bobke et al. (2017) adverse-pressure-gradient layers, held out.
- **Free shear, measured spreading rates (Results 18, 36, 41):**
  - plane jet 0.10–0.11;
  - round jet 0.086–0.102;
  - plane wake 0.07–0.10 (body-dependent; the range set for this test);
  - mixing layer 0.06–0.11;
  - wall jet 0.073–0.081, with y_m/y½ 0.13–0.17;
  - entrainment ratios v_E/u_m from data, for the expectation only: plane jet ≈ 0.38 (Gutmark & Wygnanski), flat-plate wake ≈ 0.71 (Weygandt & Mehta), estimated from the measured S and peak stress.
- **Script:** `validation/turbmom_unify_boundary.py`, log alongside. Code: `src/turbmom/unify.py` (new), plus options `r52_beta`/`track_entrainment` of `bl.march` and `r52_beta`/`ufloor` of `walljet.march`. Every default is unchanged.

### Rule fixed before solving (this subsection was committed before any free-shear case was solved with it)

**Regions and boundaries.**
- The eddy-bearing region Ω is bounded by **walls** (stressed no-slip surfaces) and **TNTIs**. A TNTI's front y_f is its 1% point, the δ99 analogue: the point where the velocity difference from the outer stream has fallen to 1% of the region's difference.
- **Zero-stress surfaces** split Ω into stress regions. These include channel centrelines, free-slip surfaces, frictionless walls, jet and wake centre planes, and the wall jet's y0. A zero-stress surface is not a boundary for the length, so eddies cross it. It decides ownership, and the stress factor vanishes on it.
- **Ownership:** a stress region that touches a stressed wall is owned by that wall. A stress region in a two-wall flow with no zero-stress surface (Couette) is split at mid-gap, as now. A free stress region is owned by its nearest TNTI.

**Boundary condition: one statement for both kinds of boundary.** Each boundary sits at a *virtual* position displaced outward by an extrapolation length λ_b, set by the normal velocity of fluid through it relative to the boundary:

    λ_b = β · v_b · W / u_m

- v_b is the normal velocity of the fluid relative to the boundary: v_E = U_e dy_f/dx − V_e, positive into Ω. This is the entrainment velocity, and it is frame-independent. It is where the outer fluid's velocity relative to the interface enters. For a jet in still fluid, U_e = 0 and v_E = −V_e (inflow). For a wake, V_e ≈ 0 and v_E = U_∞ dy_f/dx (the interface advances into fluid that streams along it).
- W is the width of the stress region normal to that boundary, and u_m = √τ_max is the region's peak stress velocity. W/u_m is the region's turnover time.
- **Wall:** v = 0, so λ = 0, and the wall is a Dirichlet boundary (l → 0, with viscous damping), exactly as now.
- **TNTI:** finite λ_E, so the eddy length at the front stays finite instead of vanishing there.

In words: the eddies at a TNTI reach β times as far beyond the front as the depth of fluid the front entrains during one turnover of its region.

**Elliptic length (harmonic-measure form).**

    l = κ · D · (r/r_o)^q · d_o · min( τ̂^p , ω )

- d_o is the distance to the owning boundary's virtual position. r/r_o is the radius at the eddy over the radius of that virtual position (axisymmetric flows only, as the pipe's factor). D = 1 − exp(−d_o⁺ √τ̂/A) is the existing damping in local-stress units; it tends to 1 away from walls and at infinite Re.
- **ω is the solution of Laplace's equation** ∇²ω = 0 over Ω, with:
  - ω = 1 on the owner;
  - ω = 0 at the virtual position of every other TNTI, and of every wall when the point is owned by a TNTI;
  - ∂ω/∂n = 0 on walls that do not own the point when the owner is a wall (Result 32: one wall's eddies do not see another wall);
  - zero-stress surfaces are interior, not boundaries.

  In one dimension, d_o ω is the harmonic length H = d₁d₂/(d₁+d₂) between the owner and the opposite bounding surface, and ω ≡ 1 when the opposite side is another wall or there is none.
- **Stress factor relative to the region's own scale:** τ̂ = |τ|/τ_o, where τ_o is the stress at the point of the stress region where the mean shear is largest, i.e. its production site. In every attached wall region the mean shear is largest at the wall, so τ_o = τ_w exactly, the existing definition. In a free region τ_o is the stress at its maximum-shear point, close to its peak stress. τ is the momentum-balance (forcing-set) stress, as now.
- ν_t = l²|∂U/∂y|.

**What reduces exactly, by construction.**
- **Channel, pipe, open channel, Couette, Couette–Poiseuille and annuli:** there is no TNTI, so ω ≡ 1, τ_o = τ_w and d_o = y. This is the principle bit for bit.
- **Boundary layer:** owner = wall, ω = 1 − y/(δ99 + λ_E). This is the existing cap with c replaced by c_eff = 1 + β v_E/u_m (W = δ99). The rule is the principle exactly where c_eff = 1.118, and departs from it only as far as v_E/u_m varies.

**The one constant.** β replaces c, so the count of constants does not change: κ, A, p (channel), q (one pipe case), β.
- **Designated case, declared now:** the zero-pressure-gradient boundary layer at Re_θ 2001, the station that fixed c. β is set so that λ_E = 0.118 δ99 there, using the principle's own marched solution (v_E = dQ/dx, Q = ∫₀^δ99 u dy; u_m = √τ_max), averaged over Re_θ 1800–2200.
- Every free-shear flow is therefore predicted with **zero** constants fitted on free shear.

**Disclosed design checks (wall flows only, made before this rule was written).** On the principle's own marched boundary layers:
- v_E/u_τ = 0.30 ± 0.01 over zero-pressure-gradient Re_θ 960–3660;
- in the adverse-gradient layers (b1n, b2n, m18n) it is 0.46–0.83 with u_τ, but 0.36–0.45 with u_m = √τ_max.

u_m was chosen for that reason. It is also the natural turnover velocity of a free region. No free-shear case was solved before this rule was committed.

**How each flow is solved (all with `src/turbmom/unify.py`, one length function).**
- **Similarity form, infinite Re:** plane jet, round jet, plane wake (small deficit), mixing layer (r = 0, 0.6, 0.9). v_E is exact from the similarity kinematics:
  - plane jet: U_c S F(ξ_f)/2;
  - round jet: U_c S G(ξ_f)/ξ_f;
  - wake: U_s S ξ_f;
  - mixing layer: |F(η_f)| on each side, with ψ = xF and F = 0 on the dividing streamline.
- **Marched:**
  - **ZPG boundary layer:** from Re_θ 677, as in the scorecard.
  - **Five Bobke APG layers:** from x = 347, scored at x = 600–2300, as in Result 15.
  - **Wall jet:** as in Result 18, dx = 0.01 and 0.005 y½. Its inner region is owned by the wall, and the outer region (above y0) by the TNTI.
  - In the marches, v_E = dQ/dx is taken from the solution and smoothed over about one δ of march.

**Scorecard and pass criteria (declared).**
- **Wall flows:** within 1% of the principle in C_f, every station.
- **Free shear:** inside the measured ranges:
  - plane jet 0.10–0.11;
  - round jet 0.086–0.102;
  - plane wake 0.07–0.10;
  - mixing layer 0.06–0.11 (Pope's S);
  - wall jet 0.073–0.081, with y_m/y½ 0.13–0.17.
- **Also reported:** S_wake/S_plane-jet (measured 0.71–0.98) and the round/plane ratio (0.82–1.0).
- **Expectation, stated in advance:** jets entrain about as much per unit eddy velocity as the boundary layer (measured v_E/u_m about 0.38 for the plane jet, against 0.30 for the BL), and wakes about twice as much (about 0.71, Weygandt & Mehta). The edge condition therefore enlarges wake eddies more than jet eddies, which is the right direction. The jets' core excess (Result 24) can only be removed by the region-referenced stress factor.

**Amendment, disclosed (committed before any free-shear result was taken).**
- **What went wrong:** the first iterations of the plane-jet solve showed that the stress scale as declared ("stress at the point of largest mean shear") is degenerate in free regions. The stress factor makes l vanish on the zero-stress centre plane, so |∂U/∂y| ∝ ξ^(½−p) becomes singular there. The "largest shear" point then sits on the centre plane, where τ = 0, and the iterate for τ_o jumps between 0.02 and 0.9 τ_max.
- **The change:** τ_o is now the stress at the point where **τ|∂U/∂y|** is largest, the region's mean-flow work rate.
  - In every attached wall region this point is the wall, so τ_o = τ_w and every wall-flow reduction is unchanged.
  - In free regions it is the production site.
- **What had been seen:** only those transient iterates (S = 0.26–0.38, not converged) had been seen when the change was made. The declared form is kept as a reported variant (`tau_ref='shear'`).

### Unified table (constants κ 0.401, A 25.2, p 0.639, q 0.352, β = 0.3906)

**Designated case.** On the principle's own zero-pressure-gradient march, v_E/u_m = 0.302 over Re_θ 1800–2200 (0.300 mean over Re_θ 950–4000, with step-to-step scatter of ±0.04 from the discrete δ99). β = 0.118/0.302 = 0.3906.

**Unified scorecard.** Same constants and the same length function in every row. "Principle" is the current principle on the same code path (Result 18 for free shear). Free-shear errors are measured outside the measured range.

| Flow | Principle | Result 52 | Result 52 vs principle |
|---|---|---|---|
| Channel Re_τ 180 / 550–4179 (drag) | +10.3% / −1.7% to +0.6% | identical | 0 (max 4×10⁻¹⁶) |
| Open channel 181–6010 | +0.4% to +3.5% | identical | 0 |
| Pipe 496–12055 | +0.1% to +1.9% | identical | 0 |
| Couette 170–1975 | −2.7% to −7.0% | identical | 0 |
| ZPG boundary layer, Re_θ 1007–4061 (C_f) | −5.2% to +1.4% | −5.6% to +1.1% | −0.42% to +0.03% (c_eff 1.097–1.124) |
| APG b1n (x = 1500–2300) | −2.2% to −4.7% | −0.9% to +0.6% | +2.9% to +4.0% |
| APG b2n | −0.5% to −1.9% | +5.0% to +5.8% | +5.7% to +7.3% |
| APG m13n | −3.4% to −4.1% | −1.5% to +0.4% | +2.8% to +4.5% |
| APG m16n | +0.2% to −2.1% | +3.6% to +8.5% | +5.8% to +8.3% |
| APG m18n | −1.0% to +6.5% | +7.3% to +18.6% | +8.4% to +12.0% |
| Plane jet, S | 0.181 (+65%) | **0.105 (in range)** | |
| Round jet, S (with the pipe's q) | 0.124 (+22%) | 0.053 (−38%) | |
| Plane wake, S | 0.0696 (−1%) | 0.0663 (−5%) | |
| Mixing layer r = 0 / 0.6 / 0.9 | 0.071 / 0.066 / 0.066 (in range) | 0.063 / 0.071 / 0.072 (in range) | |
| Wall jet, S (march with the shelf removed, see below) | 0.071 (−2%), y_m/y½ 0.115–0.118 | 0.065–0.075 (−11% to 0%; not step-converged), y_m/y½ 0.111–0.127 | |
| Wake/plane jet (measured 0.71–0.98) | 0.38 | **0.63** | |
| Round/plane jet (measured 0.82–1.0) | 0.68 | 0.51 | |

**APG, full march** (C_f error vs LES at x = 600 / 900 / 1200 / 1500 / 1800 / 2100 / 2300). c_eff rises to 1.14–1.21 because v_E/u_m is 0.36–0.45 under an adverse gradient, against 0.30 at zero gradient.

| Case | Principle | Result 52 |
|---|---|---|
| b1n | −13.7 / −8.9 / −6.2 / −4.7 / −3.3 / −2.8 / −2.2 | −11.8 / −5.1 / −2.1 / −0.9 / +0.2 / +0.3 / +0.6 |
| b2n | −15.9 / −9.3 / −6.0 / −1.9 / −1.0 / −1.2 / −0.5 | −13.1 / −3.0 / +1.2 / +5.3 / +5.8 / +5.0 / +5.1 |
| m13n | −15.2 / −7.3 / −4.9 / −4.0 / −3.8 / −3.4 / −4.1 | −12.0 / −2.1 / 0.0 / +0.4 / −0.2 / −0.2 / −1.5 |
| m16n | −17.0 / −7.5 / −1.2 / +0.2 / −0.1 / −0.7 / −2.1 | −12.8 / +0.8 / +7.7 / +8.5 / +7.4 / +5.9 / +3.6 |
| m18n | −16.8 / −6.6 / +4.8 / +5.9 / +6.5 / +6.3 / −1.0 | −13.1 / +3.3 / +17.4 / +18.6 / +18.2 / +16.7 / +7.3 |

**Free-shear internals** (λ_E/W, v_E/u_m, and τ_o/τ_max with ξ* its position):

| Flow | λ_E/W | v_E/u_m | τ_o/τ_max (ξ*) |
|---|---|---|---|
| Plane jet | 0.124 | 0.318 | 0.91 (1.00) |
| Round jet | 0.076 | 0.194 | 0.83 (1.40) |
| Wake | 0.208 | 0.533 | 0.95 (1.04) |
| Mixing layer r = 0.6 (high / low side) | 0.161 / 0.135 | 0.41 / 0.35 | – |

- The jets entrain like the boundary layer: v_E/u_m is 0.32 against 0.30, so their edges sit where Result 18 put them (λ_E/W 0.124 against 0.118).
- The wake entrains 1.8 times as much per unit eddy velocity (0.53; measured about 0.71), so its virtual edge sits 21% beyond its front.
- The eddy length relative to Result 18's form at the same front is 0.51 / 0.76 / 1.01 / 1.01 / 1.01 at ξ = 0.05 / 0.1 / 0.25 / 0.5 / 1 in the plane jet, and 0.48 / 0.73 / 1.08 / 1.10 / 1.17 in the wake.

**Numerics.**
- The plane jet and the mixing layers converged: relative S change below 10⁻⁶ in the jet, pseudo-time residual below 10⁻⁹ in the mixing layers.
- The wake met the S test (spread 5×10⁻⁶ over the last 10 iterates), but not the 10⁻⁶ test on the stress-scale iterate.
- **The round jet did not converge:** S cycles with a 1.7% spread over the last iterates. Its maximum-work point jumps between the inner and outer shear peaks (ξ* = 0.95 and 1.40 in the two runs). Its −38% is therefore uncertain by about ±2%, which changes nothing.
- The wall-jet R52 march is not step-converged: dx = 0.01 gives 0.075 and dx = 0.005 gives 0.065. The principle's march is step-converged (0.0714 at both steps).

**As declared, before the amendment** (τ_o at the largest shear):
- plane jet 0.227 (+107%), round jet 0.115 (+13%), wake 0.145 (+45%), mixing layer 0.148 (+35%);
- none converged (S cycles 1–4%).

The degenerate τ_o → 0 switches the stress factor off, which leaves Result 18 with entrainment-widened edges. This confirms the amendment was needed, and also that the edge condition alone over-spreads every free flow.

**Found on the way (pre-existing, affects earlier results): the wall-jet march of Results 18, 36 and 41 runs away.**
- **Cause:** with the inertia floor u ≥ 10⁻⁶ U_m, the start-up adjustment produces outward v in quiescent fluid that has no streamwise inertia. Upwind convection then lays a 2% velocity shelf out to y ≈ 2×10⁶ within the first 0.1 y½.
- **Effect:** the 1% front sits on the shelf (δ_e/y½ = 40–50 instead of about 2.5), so the principle's edge cap is effectively at infinity.
- **With the floor at 10⁻² U_m:** the shelf disappears (δ_e/y½ = 2.7). The principle's wall jet then gives S = 0.0714 (−2%, step-converged) with y_m/y½ = 0.115–0.118, against 0.0969 (+20%) and 0.094 before.
- **Consequence:** the wall-jet failures reported in Results 18, 36 and 41 ("+19% to +31%", "y_m too low") were largely this numerical artefact, not the closure. All wall-jet rows above use the shelf-free march; the old-march rows are in the log.

### Verdict

**Mixed: partly positive, and the rule fails two of its declared requirements.**

**Positive, with one constant that replaces c:**
- One length function, one constant set and one code path give channel, pipe, open channel and Couette exactly. The ZPG boundary layer is within 0.42% of the principle.
- The plane jet moves from +65% to inside its range (0.105), with nothing fitted on free shear.
- The mixing layer stays in range at r = 0, 0.6 and 0.9.
- The wake/jet ratio, fixed at 0.37–0.46 by every earlier rule (Results 36, 41, 47), rises to 0.63. This is the first time it has moved materially.
- The mechanism is the one hypothesised. The jets entrain like the boundary layer and keep its edge. The wake's interface advances into fluid that streams along it, which gives 1.8 times the entrainment per unit eddy velocity and an edge 21% further out. So the outer fluid's velocity relative to the interface does enter through v_E, as a definable, frame-independent input, and it does separate wakes from jets in the right direction.

**Failures (honest; no switch added):**
- **Adverse-gradient boundary layers: the 1% reduction requirement is not met.** C_f rises 3–12% above the principle (c_eff 1.14–1.21). The entrainment number v_E/u_m is not a constant of the boundary layer: it is 0.30 at zero gradient and 0.36–0.45 under adverse gradient, while Result 15's a-priori data say the outer cap in η is unchanged by the gradient. The rule improves b1n and m13n against the LES (within ±1.5% downstream) but worsens b2n, m16n and m18n (to +5%, +9% and +19%). An entrainment-set edge is therefore not a fixed c in the boundary layer, and the data favour a fixed c.
- **Round jet: −38%** (Result 18: +22%). The region-referenced stress factor removes the core eddies near the axis, as in the plane jet. The round jet entrains less per unit eddy velocity (0.19), and the pipe's axis factor still applies, so it ends far too slow. The round/plane ratio, 0.51, is worse than Result 18's 0.68. Without the axis factor it would rise, but q is part of the one constant set.
- **Plane wake: −5% below 0.07.** The edge gain (+21%) is outweighed by the stress factor's removal of the centreline eddies (0.48–0.73 of Result 18's length at ξ ≤ 0.1). The wake/jet ratio, 0.63, is still below the measured 0.71–0.98.
- **Wall jet:** not step-converged under the rule (0.065–0.075). The same wall jet without the rule is now −2% once the march artefact is fixed, so this row no longer separates the rules.

**What it means for the conviction.** Walls and TNTIs can be written as one kind of boundary, with v = 0 giving l → 0 and v = v_E giving a finite extrapolated edge, and the wall flows are then untouched by construction. The entrainment edge condition does carry the jet/wake distinction, about two-thirds of the way. But the same v_E/u_m that widens the wake also widens adverse-gradient boundary-layer edges, which the data do not want. And the region-referenced stress factor that fixes the plane jet over-shrinks the round jet and the wake. One law with one constant set does not yet hold: the rule trades the jet failure for round-jet and adverse-gradient failures. The two ingredients are kept as options only, with every default unchanged.

**Next, from this result.** The ratio v_E/u_m differs between the boundary layer at zero and adverse gradient by about the same factor (1.2–1.5) as between the plane jet and the wake (1.7). The hypothesis that the outer cap is set by entrainment therefore needs a velocity scale that is invariant under an adverse gradient but not between jets and wakes. The candidate is the turbulence intensity at the edge, not the peak stress. That needs an edge-intensity input the local principle does not have.

## Result 53: the eddy length as a carried field (one transport law for l, walls as the only limiter)

**Question.** Results 50–52 located the missing ingredient in the *length*: a jet half and a wake half have the same bounding geometry, so every rule that takes l from geometry leaves wake/jet near 0.4 (Result 50); the data put the interior eddy viscosity at (0.10–0.21) √τ_R W_τ, limited only by no-slip walls (Result 51); an entrainment-displaced edge moves the ratio to 0.63 but over-widens adverse-gradient edges (Result 52). Here the eddy length itself is carried. Can one transport equation for l, whose local equilibrium is the principle's wall length, with walls as the only places that force l → 0, predict wall flows, jets and wakes with one constant set and one code path?

### Data

Every data set of Results 50 and 52, unchanged: channels (Hoyas & Jiménez, Lozano-Durán & Jiménez; Re_τ 186 read on its own grid, 550–4179), pipes and open channels (Pirozzoli), plane Couette (Pirozzoli et al.; Hoyas & Oberlack), Couette–Poiseuille (Kuroda, Kasagi & Hirata, CP1–CP3), the Schlatter & Örlü ZPG boundary layer (Re_θ 677–4061), the five Bobke et al. (2017) APG layers (held out), and the measured free-shear spreading rates (plane jet 0.10–0.11, round jet 0.086–0.102, plane wake 0.07–0.10 with wake/jet 0.71–0.98, mixing layer 0.06–0.11, wall jet 0.073–0.081 with y_m/y½ 0.13–0.17). Lee & Moser's Re_τ 5200 channel is still unreachable through the proxy. Script `validation/turbmom_unify_length.py` (log and json alongside); code: option `closure="carried"` of `src/turbmom/sigma.py` (every default unchanged). The principle, Result 50 and k–ω 2006 columns are read from `validation/turbmom_unify_sigma.json`, the Result 52 column from `validation/turbmom_unify_boundary.log`.

### Rule fixed before solving (this subsection was committed before any free-shear or APG case was solved with it)

**Two carried fields, the same equations in every flow.** The intensity σ is Result 50's, unchanged; the eddy length l is new:

    u ∂σ/∂x + v ∂σ/∂y = l √σ S² − σ^{3/2}/l + (1/m) ∂/∂y( m C l √σ ∂σ/∂y )
    u ∂l/∂x + (v + v_σ) ∂l/∂y = α √σ (1 − l/l_w),        v_σ = F_σ/σ = −C l √σ (∂σ/∂y)/σ = −2 C l ∂√σ/∂y
    ν_t = l √σ,   S = ∂u/∂y,   m = 1 (planar) or r (axisymmetric)

- **Growth.** Eddies grow at a rate set by their own velocity, α√σ. This is the one new constant. It is the rate at which turbulence engulfs and enlarges (the interface advances at a speed of order u′), so it carries no geometry.
- **The only limiter is the wall length.**

      l_w = D κ d_w τ̂^p (r/r_w)^q,   D = 1 − exp(−d_w⁺ √τ̂ / A),   τ̂ = |τ|/τ_w,own

  with Result 50's ownership (one wall owns a layer that has one wall; two stressed walls split at the zero-stress surface, or mid-gap if the stress keeps its sign; a frictionless wall owns nothing) and τ the forcing-set (momentum-balance) stress. **Where no wall owns the point (jets, wakes, mixing layers) l_w = ∞ and the source is pure growth α√σ.** There is no edge term, no c and no H(b₋, b₊): turbulent/non-turbulent interfaces, symmetry planes and free streams are not bounds. τ̂^p is not capped at 1 (the cap at 1 in Result 50 came from its edge term). The round jet carries no axis factor (q belongs to walls).
- **Transport of l by the turbulent flux.** The σ that diffuses carries its eddy size: lσ is conserved with flux l F_σ, which gives the drift velocity v_σ = F_σ/σ in the l equation. No constant is added (it is Result 50's C). In a uniform-σ region (the Couette core) v_σ = 0, so l is not smoothed there; there is no diffusion of l itself (Result 13).
- **Local equilibrium.** Without advection and transport the σ balance gives σ = l²S² and the l balance gives l = l_w, so ν_t = l_w²|S|: **in every parallel wall flow the local equilibrium is the principle exactly** (no parallel flow has an edge, so the principle's edge term never acts there).
- **Boundary conditions.** Walls: σ = 0 and l = 0 (l_w = 0 there; damping as now). Symmetry planes and axes: zero flux of σ; l by upwind advection (v + v_σ = 0 on the plane). Free streams: σ = 0 and l = 0 (non-turbulent fluid carries no eddies; l is immaterial where σ = 0). Entrained fluid takes the eddy size at the front through v_σ: the front moves with the turbulent flux, and its speed is set by the intensity at the edge (−2Cl∂√σ/∂y), which is Result 52's suggested edge velocity scale, here without any geometric edge.

**How each term reduces.**
- *Channel, pipe, open channel, Couette, Couette–Poiseuille:* ∂/∂x = 0, v = 0, so 0 = α√σ(1 − l/l_w) − v_σ ∂l/∂y. l = l_w up to the drift term. Estimated drift correction (interior of a channel, where σ ≈ |τ| falls linearly): δl/l ≈ −Cκ²η(1 − η)^{2p−1}/α, about −7% of l at η = 0.5 for α = 0.1 (so ν_t about 13% low in the core, where it matters little for drag); **in the Couette core σ is uniform, v_σ = 0, and l = l_w with its mid-gap kink intact** (Result 13's constraint; to be verified). Near walls the relaxation rate α√σ/l_w = α|S| is much faster than any transport, so the buffer layer is the principle.
- *Boundary layers:* the inner layer is at equilibrium (α|S| ≫ u/x). In the outer layer l_w = κyτ̂^p is no longer limiting under an adverse gradient (τ̂ up to 2.5); l is limited by its history: fluid entrained at the edge carries young eddies, so l ≈ α∫√σ dt along the path, which falls toward the edge like the old cap 1 − y/(cδ). Rough estimate on the ZPG layer at Re_θ 2000 (δ/x ≈ 0.016, u_τ/U_e ≈ 0.041): l(η = 0.5) ≈ 0.9αδ against the principle's 0.10δ, so α ≈ 0.1 is expected. Under an adverse gradient both √σ and the entrainment rate rise, so l/δ ∝ α√σ/v_E is expected to be roughly invariant (Result 15's a-priori finding), unlike Result 52's v_E/u_m.
- *Free shear:* l_w = ∞, so Dl/Dt = α√σ plus the drift. In similarity variables (l = y½Λ, σ = U_s²Σ) S(e a Λ − bΛ') + v_σΛ' = α√Σ, with e = 1 for jets, ½ for the wake (the operator of `sigma.similarity`). Near the axis Λ ≈ α√Σ/S: the spreading rate enters the length, and S ∝ Λ² then gives S³ ∝ α²Σ. **Expectation, stated in advance:** the geometric wake/jet ratio 0.38 is compressed toward 0.38^{1/3} ≈ 0.72, times (Σ_wake/Σ_jet)^{1/3}; the plane jet's Λ ≈ 0.2 (Result 24) requires α ≈ 0.13 by the same estimate, close to the boundary-layer value.

**Constants.** κ 0.401, A 25.2, p 0.639, q 0.352 (unchanged), C = 0.1 (Result 50, frozen), and **α, the one new constant**. c is not used (its role, limiting the outer eddies, is taken by history). **Designated case, declared now: the ZPG boundary layer at Re_θ = 2001** (the station that fixed c), marched from Re_θ 677 with Result 50's marcher (dx = 0.02 of the integral width) from the DNS inflow (σ₀ = −u′v′, l₀ = √(−u′v′)/|dU/dy| where −u′v′ > 0, both zero beyond 1.3δ99 as in Result 50). α is set by bisection so that the marched C_f at Re_θ 2001 equals the DNS C_f. If no α in [0.01, 1] reaches it, the closest is taken. α is then frozen for every row.

**Code path and numerics (declared).** One module, `sigma.py`, option `closure="carried"`; Result 50's three drivers with one extra implicit upwind step for l after each σ step:
- `parallel()`: pseudo-time on σ and l from l = l_w;
- `march()`: boundary layers (ZPG, five APG layers from x = 347 with the LES U_e(x) and LES inflow, σ₀ and l₀ as for the ZPG layer), the mixing layers r = 0, 0.6, 0.9, the wake cross-check and the wall jet (with Result 52's shelf-free inertia floor, u ≥ 10⁻² U_m). Initial l for the free-shear marches: Result 50's length on the initial profile (initial condition only; the marches run to self-similarity);
- `similarity()`: plane jet, round jet, plane wake, with the Λ equation added (exponents above).
- The σ face diffusivity is the arithmetic mean in this option (Result 50 used the harmonic mean for every equation). Reason: with a carried length the front advances by the σ flux, and a harmonic mean gives a degenerate-diffusion front exactly zero speed on any grid; the arithmetic mean is the consistent discretization of degenerate diffusion. Momentum keeps the harmonic mean. Grid convergence of the free-shear rates (n 1001 vs 3001) is reported.
- The drift velocity is evaluated on faces from the σ flux divided by the donor-node σ (the conservative donor-cell form of the lσ flux), averaged to nodes, and upwinded with v.

**Scorecard and pass criteria (declared).** Columns: measured, principle, Result 50, Result 52, k–ω 2006, Result 53. Rows: channel Re_τ 186–4179, pipe, open channel, plane Couette, Couette–Poiseuille (KKH), ZPG layer Re_θ 1007–4061, five APG layers (x 600–2300), plane jet, round jet, plane wake, mixing layer (r = 0, 0.6, 0.9), wall jet; wake/jet and round/plane ratios.
- Parallel wall flows: drag within 1 point of the principle; Couette core l within 1% of l_w (not smoothed).
- Boundary layers: ZPG within ±2 points of the principle at every station; APG reported against the LES and against the principle.
- Free shear: inside the measured ranges; wake/plane jet in 0.71–0.98, round/plane in 0.82–1.0.
- Failing rows are reported and diagnosed; no switch is added.

### Amendments, disclosed (numerical; none changes the rule or α)

1. **Similarity iteration.** With Result 50's iteration (20 inner pseudo-time sub-steps per update of the velocity profile) the carried-length similarity solutions diverged (S ran to the bracket limit). The cause: with the shear frozen during the sub-steps, σ and l grow together wherever α|f′| > S e a, because free shear has no local equilibrium of the σ–l pair; their amplitude is fixed only through the momentum equation. The carried option therefore uses 2 sub-steps per velocity update and relaxation 0.2 (`SIM` in the script). Check: the wake solved this way agrees with the same equations marched in physical coordinates (0.053 against 0.055 at α = 0.29). The plane and round jets stay in similarity form, as in Result 50: a re-check of the physical jet march with the 10⁻² inertia floor still fails to reproduce the principle's plane jet (S drifts from 1.2 to 0.6), so it is not used.
2. **Denormal guard.** Lengths below 10⁻¹² of the profile maximum are set to zero after each l update and in the initial profile. Without it, denormal initial lengths at the mixing-layer edges overflowed σ^{3/2}/l. It was added after the other rows had run; only the mixing-layer rows were re-run, and it cannot change any other row beyond that level.
3. **A claim of the rule text is falsified.** "Near walls ... the buffer layer is the principle": the drift raises l in the buffer layer by up to 1.4% at the calibrated α (4% at α = 0.1), because σ rises steeply there and the σ flux carries eddies toward the wall. It is reported below and was not changed.

### Results (α = 0.2963, frozen)

*Designated case.* Marched ZPG C_f error at Re_θ 2001 against α: −19.1% (0.01), −16.4% (0.03), −9.0% (0.1), −3.5% (0.2), +0.1% (0.3), +4.0% (0.5), +7.7% (1). One regula-falsi step gives **α = 0.2963** (−0.02%). Side check, not a test: in freely decaying turbulence (no production, no wall) the two equations give σ ∝ t^(−n) with n = 2/(2α + 1) = 1.26, inside the measured range of grid-turbulence decay exponents (about 1.1–1.4).

*Unified scorecard* (same constants, same code, every row; drag or C_f error, or spreading rate S). Principle, Result 50 and k–ω 2006 are on the same solvers (`turbmom_unify_sigma.json`); Result 52 from its log (identical to the principle in parallel flows).

| Flow | Measured | Principle | Result 50 | Result 52 | k–ω 2006 | **Result 53** |
|---|---|---|---|---|---|---|
| Channel Re_τ 186 / 550–4179 | DNS | +1.7% / −1.7% to +0.6% | +1.7% / −1.7% to +0.6% | = principle | +6.6% / −1.2% to +0.6% | **+2.1% / −1.2% to +1.0%** |
| Pipe 496–12055 | DNS | +0.1% to +1.9% | +0.2% to +1.9% | = principle | +0.3% to +2.9% | **+0.7% to +2.4%** |
| Open channel 181 / 541–6010 | DNS | +3.5% / +0.4% to +1.5% | same | = principle | +8.6% / −0.3% to +2.3% | **+3.9% / +0.8% to +1.9%** |
| Plane Couette 170–1975 | DNS | −2.7% to −7.0% | −2.7% to −7.0% | = principle | −8.9% to −13.3% | **−2.0% to −6.2%** |
| KKH fixed-wall Re_τ (CP1/2/3) | 148 / 152 / 154 | −0.1 / −0.3 / −1.1% | 0.0 / −0.3 / −1.1% | = principle | −0.3 / −0.1 / −1.5% | **+0.1 / −0.2 / +1.3%** |
| KKH moving-wall Re_τ | 79 / 49 / 17.7 | +0.1 / +11 / +55% | 0.0 / +11 / +53% | = principle | +0.8 / +9 / +73% | **−0.4 / +10 / +11%** |
| ZPG BL, Re_θ 1007–4061 (marched) | DNS | −6.3% to −0.1% | −7.3% to −1.6% | −5.6% to +1.1% | −2.8% to +4.6% | **+2.5% to +3.1% (−0.5% at 1421)** |
| APG BL ×5, x 1500–2300 (held out) | LES | −2.9% to −8.8% | −4.9% to −10.3% | −1.5% to +18.6% | −4.0% to +23.4% | **+15% to +67%** |
| APG BL ×5, x = 600 | LES | −16% to −22% | −17% to −22% | −12% to −13% | −10% to −12% | **+13% to +27%** |
| Plane jet | 0.100–0.110 | 0.181 | 0.152 | 0.105 | 0.107 | **0.103 (n 1001); 0.088 (n 3001)** |
| Round jet | 0.086–0.102 | 0.124 | 0.118 | 0.053 | 0.091 | **0.114 (n 1001); 0.095 (n 3001)** |
| Plane wake | 0.070–0.100 | 0.0695 | 0.061 | 0.066 | 0.110 | **0.048 (n 1001); 0.041 (n 3001); marched 0.057** |
| Mixing layer r = 0 / 0.6 / 0.9 | 0.06–0.11 | 0.077 / 0.058 / 0.058 (marched) | – / 0.049 / – | 0.063 / 0.071 / 0.072 | – / 0.046 / – | **0.057 / 0.041 / 0.040** |
| Wall jet S (marched) | 0.073–0.081 | 0.069 | 0.072 | 0.065–0.075 | 0.098 | **0.105 (step-converged: 0.104 at dx/2)** |
| Wall jet y_m/y½ | 0.13–0.17 | 0.117 | 0.116 | 0.111–0.127 | 0.101 | **0.085** |
| **Wake / plane jet** | **0.71–0.98** | 0.38 | 0.40 | 0.63 | 1.03 | **0.47 (0.47 at n 3001)** |
| Round / plane jet | 0.82–1.0 | 0.68 | 0.78 | 0.51 | 0.85 | **1.11 (1.09)** |

APG detail, C_f error at x = 600 / 900 / 1200 / 1500 / 1800 / 2100 / 2300: b1n +13 / +18 / +16 / +15 / +16 / +15 / +15; b2n +18 / +33 / +32 / +33 / +32 / +30 / +28; m13n +21 / +28 / +23 / +21 / +18 / +18 / +16; m16n +27 / +43 / +44 / +41 / +38 / +33 / +28; m18n +26 / +58 / +70 / +67 / +61 / +55 / +37. The error grows with β (log, section 5).

*Checks.*
- **Couette core not smoothed** (Result 13's constraint): l/l_w = 1.0000 at the mid-gap kink and 1.000–1.004 over η 0.3–0.9 in every Couette case, because σ is uniform there and the drift vanishes. Channel and pipe cores: l/l_w 0.99 at η = 0.5, rising to 1.04–1.11 next to the centreline, where l_w → 0 and ν_t carries almost no momentum. Buffer layer: l/l_w up to 1.014. In total, Result 53 minus the principle is **+0.40 to +0.86 points** in every parallel flow: the declared 1-point criterion is met.
- Numerics: ZPG march dx/2 changes C_f by ≤ 0.1 point; the wall jet is step-converged (0.1050 / 0.1043). **The free-shear similarity rates are not grid-converged.** n 1001 to 3001 lowers every S by 15–17% (plane jet 0.103 to 0.088), because the length falls to zero at a sharp front that the coarse grid smears. The round jet and wake did not meet the stop test (drift 0.9% and 1.9% over the last 200 iterations). The ratios are grid-robust (wake/jet 0.47 and 0.47; round/plane 1.11 and 1.09). The wake march in physical coordinates gives 0.054–0.057.

*Profiles.* In every free flow l is largest inside and **falls to zero at the front**. Λ = l/y½ at ξ = 0 / 0.5 / 1 is 0.27 / 0.42 / 0.05 (plane jet), 0.39 / 0.43 / 0.04 (round jet) and 0.79 / 0.53 / 0.04 (wake, oldest fluid at the centre). The 1% velocity point sits at 1.03–1.06 y½ against about 2.3 measured in the plane jet. The wall jet's front is at 1.33 y½ (principle 2.9).

### Verdict

**Negative for the goal, by the rule fixed before solving.**
- **Parallel wall flows: kept.** Within 0.4–0.9 points of the principle everywhere, the Couette core is exactly unsmoothed, and the KKH CP3 moving-wall error drops from +55% to +11%. A carried length whose local equilibrium is the wall length, transported by the mean flow and by the σ flux, leaves the internal flows intact. The near-wall claim of the rule text was wrong at the 1.4% level (amendment 3), and this is visible in drag at under 1 point.
- **Boundary layers: the history length cannot replace the edge cap.** The ZPG layer is held to +2.5% to +3.1% (calibrated on the DNS, so +3 to +9 points above the principle; the declared ±2-point criterion is missed). The held-out APG layers fail by +15% to +67% downstream, getting worse with β. The expectation stated in advance, that l/δ ∝ α√σ/v_E would stay invariant because entrainment rises with the outer intensity, is falsified. Eddies that grow at α√σ in an outer layer with τ̂ up to 2.5 outgrow the layer's thickening. This is the failure of Result 15's "lag, no cap" (+20% to +80%) in a new form. The data's outer cap (Result 15: l/(κy) the same function of η at any β) is geometric, not historical.
- **Free shear: two of the three requirements are not met.** The plane jet lands in range on the coarse grid only (0.103; 0.088 on the fine grid). The wake (0.041–0.057) and the mixing layers at r = 0.6 and 0.9 (0.040–0.041) are 20–40% too slow. The wall jet is 30% too fast with y_m/y½ 0.085. **Wake/jet moves from 0.38 to 0.47**, not to the 0.72 expected from the S³ ∝ α²Σ argument, and the round/plane ratio overshoots to 1.1.
- **Diagnosis.** The decisive failure is at the turbulent front, the same in every free flow and in the APG outer layers. Fluid that is entrained carries no eddies and grows them from zero at α√σ. The σ-flux drift that was meant to hand it the front's eddy size moves at about 2Clu′ with C = 0.1, which is far too slow. So every TNTI acts in effect as an l → 0 boundary, which is exactly what Result 51's data rule out (ν_t flat to the interface). The profiles collapse to compact, sharp-fronted shapes whose spreading rates depend on the grid, and jets and wakes end up with similar edge-limited lengths (ratio 0.47). In the APG layer the opposite side of the same mechanism shows: with no geometric limit in the interior, history alone does not stop the outer eddies.
- **What it means for the conviction.** A carried length can carry the wall-flow principle exactly (it is a valid generalisation of the principle for internal flows, with one constant α ≈ 0.3 that is also consistent with grid-turbulence decay). But growth-and-history, with walls as the only limiter, is not the missing jet/wake ingredient, and it destroys the boundary-layer outer cap. Two things would be needed and are not present in this rule:
  1. engulfment that hands the interior eddy size to entrained fluid at a rate of order u′, not C u′. This is Result 51's "TNTIs do not limit";
  2. a non-historical outer limit in boundary layers that tracks δ independently of the outer stress. This is Result 15's cap.

  No switch was added, and every default is unchanged (option `closure="carried"` only).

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
