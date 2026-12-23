GROWER REPORT  idea=all_round_room  commit=15a518590d796946ab09d3e6505b43060c363906

All numbers are screen-grade. Wall-flow solves: 0 (everything on walls is a priori: measured profile put into the form). No scored flow, sealed file or score was opened.

**Exposure.** The seed's author read published annulus simulations, and their numbers stand in the seed (inner-wall friction, shift of the velocity maximum, a log constant of 0.28 at radius ratio 0.1, zero stress against zero gradient). I read them with the seed file. I also read the other seeds' text in that file, which describes rough-wall, rotating and annular results. No form, constant or choice of mine was set by any of them. My thin-cylinder result points the opposite way to the quoted 0.28, and I changed nothing for it.

**Four things the tester should know first**
- The all-round room gets the pipe's mixing-length shape well.
- With the same constant it makes the plane channel's mixing length 35-40% too long at mid-height. No angular weighting of the views can change that.
- Measured pipe and channel mixing lengths differ by about 10%. The room predicts 32%.
- A free edge that closes the view like a wall can't work in a mixing-length or carried-energy rule. Walls let no turbulent flux through, so such an edge lets none through either.

---

# THE CARD

## Core, in my words
At any point, look in every direction Ω. Let s(Ω) be the distance to the first boundary. The closeness is c = average over the sphere of 1/s, and the room is L = 1/c. The velocity difference across one step, a fixed fraction of L, is a fixed multiple of √(stress there).

What must be true in nature:
- The size of the momentum-carrying eddies is set by every boundary in view, weighted by solid angle and inverse distance, not by the nearest one.
- The ratio of eddy size to room, and of drop to √stress, is one number at a flat wall, a curved wall, between two walls and in the open.

**Everyday picture.** A lamp in a room: every wall you can see takes part of the sky. The more of the view that is wall, and the nearer it is, the shorter the eddy's stride.

**Carried or given up.** Given up: nearest-wall distance, and the metre as ruler. Carried: a geometric field L(x). F2 also carries turbulent energy.

**Exact values of c (closed form against full-sphere quadrature, agreeing to 1e-4 or better, 2e-2 far from the cylinder)**
- Flat wall at distance y: c = 1/(4y), so L = 4y.
- Plane channel of half-height h: c = 1/(4y) + 1/(4(2h−y)), so L/4 = y(1 − y/2h).
- Pipe of radius R: c = R·E(m) / (2(R² − r²)), with m = r²/R² and E the complete elliptic integral of the second kind. On the axis c = π/(4R).
- Outside a cylinder of radius a: c = [a + r(E(m) − (1−m)K(m))] / (4(r² − a²)), with m = a²/r². Far away c → a/(4r²).

**Prior art (partly from memory, unverified).** An integral length scale of this kind is, as I recall, Buleev's (1962), used in rod bundles and non-circular ducts. A search confirmed that Buleev's mixing length is used there, but I did not see the formula. Treat "mixing length = integral room" as probably not new.

## Common pieces
- y_r = 1/(4c), the flat-wall-equivalent distance.
- u_l = √(|total stress there|/ρ) = √((ν+ν_t)·|S|), with |S| = √(2 S_ij S_ij).
- κ = 0.41. Set on the channel log region (y/h 0.06-0.15, y+ ≥ 50, ratios 0.37-0.42). It is also the conventional value.
- The stress is τ_t/ρ = 2 ν_t S_ij.
- At zero stress u_l = 0.

## Forms

**F1, local algebraic.**
ν_t = (κ y_r D)² |S|, with D = 1 − exp(−y_r u_l / (ν A)).
- A = 25.9, fitted a priori to −uv on channel Re_τ 2000, y+ 3-50 (least squares).
- Inputs: geometry, ν, the flow's own S.
- A acts in plain shear near walls. c has no term that vanishes in plain shear, because it uses no flow quantity.
- At zero stress: ν_t = 0.
- A turning frame has no effect.

**F2, carried quantity (energy k).**
- ν_t = C^¼ √k κ y_r f_μ.
- Dk/Dt = 2ν_t S_ij S_ij − ε + ∇·[(ν + ν_t/σ_k)∇k].
- ε = k^{3/2} / (C_l y_r f_ε), with C_l = κ C^{−¾} = 2.92.
- f_μ = 1 − exp(−√k y_r/(ν A_μ)); f_ε = 1 − exp(−√k y_r/(ν A_ε)). The wall condition is k = 0.
- C = 0.073, from channel uv/k of 0.25-0.29 at y/h 0.15-0.3.
- A_μ = 89, fitted a priori on channel Re_τ 2000, y+ 3-50.
- A_ε = 2C_l = 5.8 (two-layer convention, chosen).
- σ_k = 1 (chosen; no diffusion fit made).
- The k equation has not been solved. σ_k and A_ε are untested.

**F3, finite step (integral over a neighbourhood).**
- Take a ball of radius a = y_r = L/4. At a flat wall it just touches the wall.
- S_eff² = 15 · average over points x+r in the ball, uniform in volume, of [(U(x+r) − U(x))·r / |r|²]².
- ν_t = (κ₃ y_r D)² S_eff, with D as in F1.
- Inside a solid, U is the wall velocity.
- 15 is exact: it gives S_eff = |S| in a linear flow.
- κ₃ = κ·F^(−¼) = 0.378 is derived, not fitted. F = 1.3892 is (S_eff·y)² for U = ln y. A Monte Carlo cross-check gives 1.3881, and the log law then holds with κ (stress = 1.000000).
- A = 28.0, fitted as for F1.
- The ball reaches across a zero-stress place, so ν_t stays finite there.
- On convex domains the ball always fits inside the fluid, because c ≥ 1/(4·nearest distance).

**F3b, direction from the neighbourhood too.**
- As F3, but τ_t/ρ = 2ν_t G_ij, with G_ij = (15/2) · average of [ΔU·r/|r|²] r̂_i r̂_j (the best-fit strain over the ball).
- It is exact in linear flow.
- It can give locally negative production: momentum is carried across the step. That needs a stated acceptance under R6.
- Stability of the momentum equation with it is not checked.

**F4, free flows only (flows with no solid boundary).**
- The room is taken uniform across a connected stirred region, at its most open point: ℓ = κ/(4 φ · min c).
- ν_t = ℓ²|S|.
- The edge is where the solution's shear ends, so it is self-consistent.
- Round wake of radius E: min c = π/(4E), so ℓ = κE/(πφ). The deficit is Schlichting's (1 − (r/E)^{3/2})², and E = 2.79 d*.
- Spreading (U∞/U0)·dd*/dx = 3.23 (ℓ/E)².
- φ = 0.42 is a new fitted constant, the boundary "fraction" the seed allows. It comes from the round wake: the two data-pack sources give 0.33 (disk) and 0.53 (simulation), a factor 1.6 apart. With φ = 1 the spreading is 3.5-9 times too small.
- F4 is a different closing for free edges than for walls. That is a switch on boundary type, and I have not removed it.

**F1c / F2c, spin and curvature (extension, "soft curtain").**
- c = c_walls + β N/u_*, with N² = max(2 Ω_ax · ω_a, 0).
- Ω_ax is the absolute rotation rate of the strain principal axes. ω_a is the absolute vorticity. Both are frame-independent.
- u_* is u_l (F1c) or C^¼√k (F2c).
- β = 0.44: two curtain sheets at distance v′/N, with v′ = 1.14 u_* (boundary-layer vv in the log layer).
- In plain shear without rotation N = 0, so the calibration list cannot set or test this term. The geometry is my choice, not a derivation.
- Ω_ax is undefined where two strain eigenvalues coincide.

## Comparison with calibration data (a priori)

**Channel** (Hoyas-Jiménez 550, 950, 2000; Lee-Moser 2000 as a second source). Measured ℓ / (L/4):

| y/h | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 | 0.8 |
|---|---|---|---|---|---|---|
| Re_τ 2000 | 0.39 | 0.37 | 0.35 | 0.30 | 0.29 | 0.32 |

A constant κ would give a flat row. Against κ = 0.41 the room is 35-40% too long at mid-height. Wall distance alone is worse (ℓ/y = 0.23 at mid-height).

Model ν_t / measured ν_t at Re_τ 2000:

| y/h | 0.1 | 0.2 | 0.5 | 0.7 | centre ν_t/(u_τ h) |
|---|---|---|---|---|---|
| F1 | 1.13 | 1.26 | 1.84 | 1.98 | 0 |
| F3 | 1.07 | 1.19 | 1.62 | 1.72 | 0.066 (measured near centre 0.064 at y/h 0.95) |

- F3 at Re_τ 550 and 950 gives 0.068 and 0.069 at the centre, against about 0.060 and 0.058.
- For F2, model/measured −uv at y/h 0.2, 0.5, 0.8 is 1.17, 1.40, 1.55. Its centre value is 0.098, about 1.5 times high.
- F3's finite centre value needs no constant of its own. It is the one zero-stress success.

**Near wall.** rms error in −uv+ over y+ 3-50 at Re_τ 2000: F3 0.062, F2 0.108, F1 0.135, F1b 0.187.

**Pipe** (superpipe, 17 profiles, Re_τ 3300-530000; ℓ from a local fit in ln y). Median measured ℓ / (L/4):

| y/R | 0.05 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |
|---|---|---|---|---|---|---|---|---|---|
| ratio | 0.45 | 0.46 | 0.46 | 0.44 | 0.42 | 0.40 | 0.41 | 0.47 | 0.53 |

Over this range ℓ/y falls from 0.40 to 0.19 while the room ratio stays within about ±8% up to y/R 0.7. With κ = 0.41 the room is 0-11% short there.

**Pipe against channel at the same y/h = y/R.** The room predicts ℓ_pipe/ℓ_channel = 1/E(m): 0.85 at 0.1, 0.74 at 0.3, **0.68 at 0.5**, 0.64 at the axis. Measured (superpipe Re_τ 3300-8500 over channel 2000): about 0.95 at 0.1, 0.91-0.94 at 0.3, 0.87-0.92 at 0.5. **The calibration data contradict this.**

A single κ cannot serve both: the best fits are 0.439 (pipe, rms in ln ℓ 0.054) and 0.342 (channel, rms 0.121).

**Flat-plate boundary layer** (data pack, Re_τ 1271; model ℓ / measured, κ = 0.41):

| y/δ99 | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| view closed by wall and edge at δ99 | 0.93 | 1.14 | 1.23 | 1.04 | 0.43 |
| wall only | 1.04 | 1.63 | 2.46 | 3.46 | 4.27 |

Re_τ 1990 is the same to a few percent. This is strong support that the edge closes the view inside the layer, with no outer constant. It is a priori only: see the collapse below.

## Exact limits

| limit | F1 | F2 | F3 / F3b |
|---|---|---|---|
| wall | D ~ y², so −uv ~ y⁴ | k ~ y², f_μ ~ y², so y⁴ | S_eff finite, D ~ y, so y⁴ |
| total stress at wall | wall stress | wall stress | wall stress |
| zero stress | ν_t = 0; zero stress is at zero gradient | ν_t finite; still coincide | ν_t finite. F3 coincide; F3b separate |
| no shear | no stress | no production; with a finite room k decays | S_eff = 0 only if uniform in the whole ball |
| no viscosity | D = 1; log law with no intercept | same | same |
| Re → 0 | ν_t → 0 as D², smoothly; no transition | same | same |
| shift of velocity, rigid rotation of axes | invariant | invariant | invariant (longitudinal differences only) |
| turning frame | no response (unless c-term) | no response | no response |
| no boundary at all | ℓ infinite, undefined | ε = 0: k never decays | ball infinite, undefined |

**Where it fails on the calibration list itself**
- **Decaying turbulence.** With no boundary nothing dissipates, against a measured decay exponent of about 1.2. Counting the grid bars as boundaries downstream gives a room growing with distance, which I don't expect to give a power law (not computed).
- **Homogeneous shear.** It has no length. Qualitatively the eddies grow without limit (L_x rises 0.10 to 0.5 in the data-pack runs), but nothing quantitative follows.

**Free edges, exact**
- *F1/F3 with a wall-like edge.* In the wake, stress ∝ e·f, so d√f/de = −√(S e)/(2ℓ). With ℓ ∝ (E − e) the integral diverges at E. So f reaches zero inside E for any amplitude, the edge moves in, and nothing is left. Numerically f vanishes at 0.36-0.65 E (E = 2-6 d*).
- *F2.* The turbulent flux ν_t ∂k/∂n vanishes at a surface where ℓ ∝ distance, so the stirred region cannot spread by diffusion.
- *Any fixed fraction φ of a wall* still gives ℓ ∝ distance, so it cures neither. That is why F4 moves the room to the most open point.
- *A boundary layer closed at a mean-flow edge m·δ99* escapes the argument. m is then a chosen number: m = 1 gives the table above, m = 1.2 is 20-48% long.

## Predictions for flows off the list (no data compared)

**Two walls with unequal stress**
- The room is symmetric whatever the stresses, and each wall's log layer scales with its own friction velocity.
- F1: zero stress and zero gradient fall at exactly the same place, and mixing vanishes there.
- F2 and F3: they coincide too, but mixing stays finite.
- F3b: they separate. The zero-stress plane lies on the higher-stress side of the velocity maximum, by about 0.014 h and 0.019 h for friction-velocity ratios 2 and 4 (test profile U = ln y + q·ln(2h−y), not a solution).
- F1c, F4: nothing new.

**Thin cylinder in a wide pipe** (cylinder radius a ≪ pipe radius R)
- All wall forms: near the cylinder the room opens fast. ℓ/(κd) at distance d from the surface is 1.15 at d = 0.1a, 2.13 at d = a, 6.2 at 5a, 11 at 10a.
- The cylinder's influence on the room ends where a/(4r²) = π/(4R), at r ≈ √(aR/π).
- The inner-wall log profile in its own units is **flatter** than a flat plate's, and the inner friction is higher than nearest-wall mixing length gives.
- F1: ν_t → 0 at the zero-stress radius. F2 and F3 keep it finite. F3b shifts the zero-stress radius off the velocity maximum.
- F3: the ball radius exceeds d, so it reaches into the cylinder and uses wall velocity there.

**Homogeneous shear with rotation** (F2c, R = 2Ω/S)
- d ln k/d(St) = √C·[1/(γr) − γr], with r = √(R(R+1)) and γ = 4β/κ = 4.3.
- Energy decays for R > **0.05** (range 0.04-0.18 for v′/u_* between 2.3 and 1) or R < −1.05.
- In −1 ≤ R ≤ 0 the room is unbounded and the rate is undefined, including R = 0. This is a serious defect.

## The one surprising prediction
**One cylinder radius above a thin cylinder in axial flow (thick stirred layer, a ≪ R), the mixing length is 2.1 ± 0.2 times the flat-wall κd.** The geometry is exact. The ±0.2 is the ±10% scatter of κ_room seen in the pipe.

Honest second number: in pipe against channel, geometry acts at only about a quarter of the room's strength (ln 0.92 / ln 0.70). If that carries over, the value is near 1.2. A measurement below 1.5 kills the all-round room as stated.

## Conditions from the packet, section 2
- Met: 2 (F2c, N = 0 at R = −1), the "below +1/2" part of 3 (F2c), 9 (momentum balance), 10 (log layer).
- Not met: the screen line "+0.35" in 3.
- Not supplied: normal stresses (1) and 4-6. These forms are eddy-viscosity forms.
- Zero, so failed: 8.
- Negative work: 11 (except possibly F3b, not checked).
- 14: at Re_τ 181, y+ 5-40, the room makes the pipe 6-23% shorter, against 4-8% required.
- 15: fails, since the room gives ℓ below κy between two walls.
- 16: fails. The local-stress damping gives about 0.04 in ln ℓ, against 0.2-0.35 needed.

## Reach, and 2-D and 3-D
- **Could reach:** attached wall flows in any cross-section (ducts, rod bundles, corners) as a length that needs no nearest-wall search and isn't upset by thin wires. Secondary corner flows are out of reach with an eddy viscosity.
- **Free flows:** only through F4.
- **2-D and 3-D:** c is a surface integral over visible boundaries, c = (1/4π)∮ (n·r)/r⁴ dA, one code for every dimension, with shadow tests in non-convex domains. F1 and F2 are already tensor forms. F3 needs a ball average per cell, which is costly but explicit.

## What would kill
- **F1:** its mid-channel a priori overshoot (ℓ 35-40% long) is already against it. Also any finite mixing measured where the gradient is zero.
- **F2:** the same overshoot, and a solved channel whose centre ν_t stays about 1.5 times high.
- **F3:** the same overshoot. A zero-stress place where measured ν_t differs greatly from the ball value.
- **F3b:** a measured zero-stress plane on the low-stress side of the velocity maximum.
- **F4:** a plane wake or jet spreading that needs a φ unlike 0.42.
- **F1c/F2c:** sustained growth in rotating homogeneous shear at R = 0.2.
- **Core:** (i) pipe/channel ℓ near 0.9 is already in tension with it at 0.68 predicted. (ii) Thin-cylinder ℓ/(κd) below 1.5 at d = a. (iii) The measured eddy reach not keeping one ratio to room at a flat wall, a thin cylinder and mid-channel.

**PARKED on one point.** What is missing is a derivation of why the drop per step, or the combination of two walls' views, differs between channel and pipe by what is measured. The core's linear average fixes it, so no form inside the core that I found can.

## Forms tried: 13

| # | form | state |
|---|---|---|
| 1 | F1 local, damping on room and local stress | kept |
| 2 | F1b smallest step, ℓ = κ(y_r − Bν/u_l), B = 8.5 fitted | dropped: no stress below y+ 8.5, rms 0.187 |
| 3 | F2 carried k | kept |
| 4 | F2v speed scale from wall-normal intensity (a priori) | dropped: ratio still falls, 0.33 to 0.20 |
| 5 | F3 finite-step ball | kept |
| 6 | F3b ball direction | kept |
| 7 | edge closing at 1.2 δ99 | dropped: 20-48% long |
| 8 | F4 uniform free room | kept, with φ flagged |
| 9 | wall local + uniform edge term 1/(4δ) in the boundary layer | dropped: ℓ about 2 times long outside; would need φ about 3-4 against 0.42 in the wake |
| 10 | F5 power-p closeness, ⟨s^−p⟩^(1/p) (new constant, departs from "average closeness") | dropped: channel wants p = 0.54 (κ 0.53), pipe 0.86; at p = 0.7 the κ values are 0.42 and 0.58 |
| 11 | angle-weighted directions | dropped: provably no change in a plane channel, since each wall's share stays ∝ 1/distance |
| 12 | bent space as a constant-curvature metric (2-D strip map, not coded) | dropped: L ∝ (2h/π)·sin(πy/2h), longer at mid-channel (0.64 h against 0.5 h); it also swaps the core |
| 13 | F1c/F2c curtain | kept as extension |

One coding error of mine was found and fixed before these numbers: κ₃ had been set to κF^(−½) instead of κF^(−¼).

## QUESTIONS FOR THE LIBRARIAN
1. Has an integral or solid-angle wall length (Buleev, Gessner-Emery, mean-distance or "room" forms) been tried here, and on which rows?
2. Is there a recorded result on pipe against channel outer mixing length at matched y/h, beyond condition 14's low-Re statement?
3. Has any rule here closed a free edge with a distance-like length and met the collapse or zero-flux argument above?
4. Is a length taken from a neighbourhood average of velocity differences already on record?
5. Has a rotation length built from strain-axis rotation and absolute vorticity been screened?

## Files read
- The grower packet and the seed file (whole, other seeds included).
- `round_1/datapack.txt`.
- `tools/b1d_row_guard.py`: I read to about line 175, past the 25 the packet points to. That includes the row-kind and twin tables (flow names, no targets). `frozen_inputs.json` was not opened.
- `data/channel_dns`: `.prof` for 550, 950, 2000, and the head of the Re2000 `kbal` file.
- `data/channel_dns_lm2015`: README and the 2000 profile.
- `data/superpipe_mckeon2004/profiles.csv`.
- `data/bl_zpg_sillero2013`: README and the head of one profile.
- Directory listings of the allowed data folders.
- `CLAUDE.md` was loaded into my context automatically.

**Web.** Searches on Buleev, Fares-Schröder and Gessner-Emery; one Springer fetch that only redirected; one MIT thesis download that returned a non-PDF page. I saw no measured results of closed flows there. Sources: [MIT rod-bundle thesis](https://dspace.mit.edu/bitstream/handle/1721.1/27399/02116662-MIT.pdf?sequence=1), [mixing length in constant cross-section ducts](https://link.springer.com/article/10.1007/BF01682705), [CFD-online on wall-distance equations](https://cfd-online.com/Wiki/Transport_equation_based_wall_distance_calculation), [Gessner-Emery listing](https://www.osti.gov/biblio/100653).

## Housekeeping
- I removed my own scratch directory and nothing else, so the scripts are gone. The card holds the equations needed to recode every form.
- I edited, committed and pushed nothing in the repository.
- `git status` shows `ideas/round_1/chooser.md` and `log.md` modified. That is not my work, and I did not open them.
- Forms tried: 13. Wall-flow solves: 0. The wake edge check was a similarity integration, not a wall flow.
