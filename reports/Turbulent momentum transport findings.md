# Turbulent momentum transport: findings

This is a short synthesis. The evidence trail, with every script and log, is in `reports/Turbulent momentum transport plan.md` (Results 1–49). Figure: `reports/figures/turbmom_reliability_map.png`.

## The principle

Turbulent eddies carry momentum like a mixing length, ν_t = l²|∂U/∂y|. The eddy size is set locally by four things:

    l = κ · d₁d₂/(d₁+d₂) · τ^p · (r/R)^q · (1 − e^(−y⁺√τ/A))

| Factor | Meaning |
|---|---|
| d₁, d₂ | Distances to the two surfaces that bound the eddies: walls or turbulent/non-turbulent edges (the edge at c × the 1%-velocity-difference height). With one wall and no edge, this is just κy. The wall is the one whose stress the eddy carries: the flow is split at the zero-stress surface. A wall with no friction does not count (Result 32). |
| τ | The shear stress set by the forcing, relative to the wall stress. For parallel flows it is the exact balance: 1−η in a channel, r/R in a pipe, 1 in Couette. In general it is the stress field of the laminar flow under the same forcing. It must not be computed from ν_t itself: that is ill-posed, since ν_t grows like ν_t^(2p) with 2p > 1. |
| (r/R)^q | Transverse curvature: the circumference at the eddy relative to that of its bounding wall. Below 1 inside a pipe, where eddies are squeezed; above 1 outside a convex cylinder (Result 25, annulus). |
| Damping | Near-wall viscous damping in local-stress units. |

Five constants, each fixed once:
- κ = 0.401, A = 25.2, p = 0.639 from channel flow;
- q = 0.352 from one pipe case;
- c = 1.118 from one boundary-layer station.

**The smallest set of inputs** is two pieces of geometry (the distances to the bounding surfaces, and the axis curvature) plus the forcing-set stress distribution. Leave-one-geometry-out selection (Result 11) shows that τ is the needed second input beyond the wall distance; without it Couette flow fails by 74%.

## Where it is reliable (constants frozen)

| Class | Flows | Error |
|---|---|---|
| Wall-bounded, no streamline curvature | Channel Re_τ 550–4179, open channel 541–6010, pipe 496–12055 | within ±2% (drag) |
| | Couette 170–1975 | −3% to −7% |
| | Boundary layers (zero and adverse pressure gradient, marched) | −6% to +7% |
| | Square duct | −3% to −9%, which is the limit of any isotropic eddy viscosity |
| | Rectangular duct, aspect ratio 3 (held out) | −2.9% (square duct at the same Re: −2.0%) |
| | Zero-friction Couette–Poiseuille family, Re 4000 to 10¹⁰ (held out, Cheng et al. 2023) | stressed-wall Re_τ within 1.5% and zero-friction angle within 0.13° vs DNS/wall-resolved LES; within 2% (angle −1°) vs wall-modelled LES up to Re 10¹⁰. Nearest-wall reading: −10% to −18%, angle off by 14–30° (Result 43) |
| | Skewed (3-D) Couette–Poiseuille, Re 6000, skew 0–90° (held out, Zhang et al. 2024) | maximum wall Re_τ within −3.5% to +0.7% on both walls (14 values); misses the skew-induced rise on the weakly stressed wall (Result 44) |
| | Couette–Poiseuille with a frictionless wall (held out, three DNS codes) | pressure gradient −0.9% to −5.4%. The "nearest solid wall" reading is −35% to −41%; Spalart–Allmaras is −17% to −20%; k–ω 1988 −3% to −6%, k–ω 2006 −7% to −10% |
| | Couette–Poiseuille with an interior zero-stress plane, friction on both walls (held out, KKH DNS, Re_τ ≈ 150) | fixed-wall Re_τ −0.3% to +1.0%; zero-stress plane within 0.04δ; moving wall exact in CP1 (tiny moving-wall stress in CP2/CP3 is ill-conditioned). The imported-stress correction (Result 35) makes it worse here (Result 40) |
| | Wall jet inner layer, given the measured zero-stress height (held out, LDV) | U⁺ at the zero-stress height +8% to +16% (Cf −15% to −27%). Exact for y⁺ < 25; beyond 0.2y0 the eddies are 1.5–2.8× too small. A zero-stress surface that borders a free shear layer does not limit the eddies (Result 33) |
| | Supersonic square duct (2-D section and variable properties at once) | −7% at Re_τ* 342; +9% to +11% at Re_τ* ≈ 145. These are the separate duct and low-Re errors, with nothing added by combining the two |
| | Curved channels, total drag | −2% to +5% |
| | Concentric annulus, inner radius ≥ ~50–100 wall units (20 cases, 16 held out) | inner/outer friction ratio within ±2%; absolute C_f +4–5% at Re_τ ≈ 160 (the low-Re offset) |
| Free shear with an external stream or a weak deficit | Mixing layer (any velocity ratio), small-deficit wake | inside the measured spreading-rate range, or 7% below it |
| Low Reynolds number | Re_τ ≈ 160–190 (channel read on its own grid, open channel, pipe, annulus) | +1.7% to +5.8% (the earlier +10% for the channel was a data-reading error, Result 37); supersonic Re_τ* ≈ 145: +8% to +16% |

On every flow it was tested on, the principle is as good as or better than Spalart–Allmaras and k–ω (Results 6, 10, 13, 15).

## Where it is not reliable, and why

1. **Self-driven jets** spread too fast: plane jet +65%, round jet +22% (with the frozen pipe factor, which does fix the round/plane ordering), wall jet +19% to +31%. In these flows the velocity maximum lies inside the turbulent layer. Measured profiles (Result 24) show why: the eddy length implied by the data is nearly uniform across a jet, about 0.2 y½, and in the core it is 0.45 (plane) to 0.75 (round) of the bounding-surface value. The length also stays finite at a turbulent edge instead of vanishing as at a wall. The mixing layer's spreading comes out right only because its core excess and edge deficit cancel.
2. **Streamline curvature and rotation** need a third input. The split of friction between convex and concave walls is wrong by up to 68% without one. Bradshaw's Richardson factor with one constant fixes mild curvature (δ/r_c ≲ 1/12) and weak swirl (N ≤ 0.5). But a two-constant fit shows that curved channels and rotating pipes need opposite laws, so no local function of Ri works for both (Result 21). On 18 held-out curved channels (Result 26) the one-constant factor predicts the concave wall within ±4%. The convex wall is over-predicted by up to 54% at low Reynolds number, where it is close to relaminarizing (local Re_τ ≈ 100), which no local closure represents. On 37 held-out spanwise-rotating channels (Result 28) the factor gives too little drag reduction (Re_τ +11% to +190% at Ro ≥ 0.9), the opposite of its error in the rotating pipe. Two non-local behaviours are missing. Destabilised sides drive the mean shear to zero absolute vorticity: imposing U′ ≥ 2Ω brings the unstable wall to within −6% to +19%. Stabilised sides decay toward laminar flow.
3. **Physics outside any isotropic eddy viscosity:**
   - the square duct's secondary flow (7–9% of the drag);
   - the true swirl profile in rotating pipes (an isotropic model implies solid-body rotation);
   - the displacement between zero stress and maximum velocity in wall jets.

## Open

- A free-shear length that stays finite at turbulent edges (intermittent edges are not walls), tested on jets and mixing layers together.
- **Result 41 (history).** An intensity carried along the mean flow, with no transverse diffusion (so it is exactly the principle in parallel flows), with λ fixed on the plane jet (7.4 turnovers, close to the boundary layer's 9.6), predicts the plane jet, the round jet with the frozen axis factor, and the wall-jet outer layer, all within measured ranges. But it shrinks the wake by about 40% and the mixing layer by 22–31%, and the wake/jet ratio stays at 0.40–0.46 against 0.71–0.98 measured. Advection-only history is not the missing jet/wake input. Result 35's imported stress is identically zero in jets, wakes and mixing layers. **Result 48:** the same H-σ with λ = 9.61 fails the boundary layer: C_f is 6–10% low in the zero-pressure-gradient layer and 11–16% low in all five held-out adverse-gradient layers, from an outer-layer eddy-viscosity deficit. On the capped principle any memory makes things worse. On Result 14's uncapped law the σ memory needed is about 29 turnovers. So history with one λ is not a shared boundary-layer/jet ingredient.
- **Result 47 (wake memory, negative).** The one wake with documented stations and a documented generator (Weygandt & Mehta 1989, flat plate) is self-similar from x/θ ≈ 450 at S = 0.085. The generator dependence is therefore a set of distinct equilibria, not an unfinished approach to one, and no local or advective closure can reproduce it. Marched from the trailing edge, the model over-spreads 2–3× at the measured stations: Result 18's 1%-point edge creates a long, tail-driven transient. The data show the wake to be both more intense relative to its deficit (√k/ΔU 1.3× the jet's) and more efficient per unit intensity (1.4×). Two zero-constant readings, the region's peak stress velocity and a carried stress factor, give wake/jet = 0.30 and 0.46.
- A non-local or anisotropic extension for curvature and rotation. Lead (Result 29): the friction on stabilised walls, convex or rotation-stable, collapses on one curve (±10%, 31 cases, three flows) against X = 2Ω_eff h/u_τ, the stabilising rate over the wall's eddy turnover rate, up to X ≈ 12, but only when the rotation is aligned with the mean-shear vorticity. The axially rotating pipe, where it is not, lies 40% off the curve (held out). Zero absolute vorticity, which fixes the destabilised side of the rotating channel, also fixes strongly curved channels (r_c = gap), but only at high Reynolds number. There both walls are within +6% for Re_b ≥ 20000 (Result 30, held out). At low Re, or weak curvature, it is not reached. **Result 38** makes the collapse a local closure factor on stabilised sides, G = (1 + 1.213X)^(−1.166) with X = 2|Ω_s|d/u_τ,w, fitted on 14 rotating-channel rows. It is combined with the Ri factor and the marginal cap (now limited to ν_t ≥ 0) on destabilised sides. Held out, it predicts both walls of the rotating channel (stable wall median 3.6%, max 19%, including laminarisation) and mildly curved convex walls (−4% to +7%). With the local U/r as the effective rotation it over-stabilises strongly curved convex walls (−8% to −39% at r_c/gap ≤ 10), and the low-Re convex over-prediction remains. The axially rotating pipe is out of scope (Ω_s = 0). **Result 46 (negative):** two effective-rotation definitions fixed in advance (U/r averaged over the wall's ownership region; X capped at 12 for curvature) reproduce the rotating channel exactly and leave mild curvature unchanged, but do not repair strong convex curvature (r_c = gap: −22% to −48% and −22% to −39%). At X = 12 the factor is already 0.04, and at r_c/gap 3–10 the error occurs at X ≤ 6, where the rotating channel is right; the missing ingredient is more likely turbulence supplied from the destabilised side than the definition of the rate.
- Very thin inner cylinders (r_i⁺ < 50): the near-wall damping does not see transverse curvature.
- Rough walls (Result 39): outer similarity holds and, with one roughness length fixed on one Nikuradse case (d0 ≈ k_s/25), fully rough friction is predicted within +4% (129 held-out rows, k/R up to 1/15). The transitional roughness function is not: single-constant origin rules miss Nikuradse's sand by −20% or +17%, and irregular DNS roughness differs from sand at the same k_s⁺, so it needs a second roughness-geometry input.
- Transitional roughness (Result 49, held out on 4 surface types plus Nikuradse): a second input, k_rms/k_s, used in a sublayer-protrusion switch with one constant fixed on G24, roughly halves the error compared with ignoring geometry (held-out transitional mean |ΔU⁺ error| 0.72 against 1.73; Nikuradse λ −3% against −9.5%). The declared 0.5 target is still missed: the onset is too abrupt (too low at k_s⁺ ≈ 10–20, overshoots at 35–80). Sk and ES do not explain the residual.
- The low-Re correction (Result 37): the incompressible remainder is a stress-gradient (dτ/dy⁺) thickening of the buffer layer, offset in the outer layer, so a damping-only rule gains little; the supersonic Re_τ* ≈ 145 error (Result 42) is the same stress-gradient thickening at the larger semi-local gradient dτ/dy*, amplified by intrinsic compressibility in proportion to M_τ. The principle is exactly Trettel–Larsson-consistent, and the outer compensation is present. A one-constant option (A/(1 + B_M M_τ dτ/dy*), fixed on CH15A) brings the held-out low-Re channel and pipes to −2% to +4.5%. Blind on the supersonic ducts it fixes D15A but over-corrects D3 (−5.6%) and worsens D15B (−10.9%), because the duct's laminar stress field overstates dτ/dy*. Not adopted as default. Result 45: with the duct's p* fixed in advance as the half-section mean gradient (−1/Re*_τ along every wall normal, exact by symmetry and identical to the channel/pipe definition), the frozen rule gives D15A +1.7%, D3 −1.4%, D15B −9.5% (rule-off ceiling −6.9%); the solved-turbulent-stress alternative is ill-posed at the corner and diverges.
