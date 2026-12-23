GROWER REPORT  idea=all_round_room  commit=15a518590d796946ab09d3e6505b43060c363906  (version 2; version 1 stays beside it)

All numbers are screen-grade. Wall-flow solves in this round: 22 (smooth pipe only, all through the row guard, all clear); version 1 had 0. No scored flow, sealed file or score was opened.

# WHAT CHANGED SINCE VERSION 1

**A. The redo.** Version 1 used 17 superpipe profiles; five of them are not open. I saw values from them: the head of `profiles.csv` (Re_D 74345) and per-profile lines at Re_τ 1825 and 5108. No constant was set on any pipe data (κ and every A come from the channel). The dropped form F5 had a pipe fit that used them.
- With the 12 open conditions and the same method, κ_room in the pipe moves by 0.003 or less at every station.
- **A larger error of mine came to light.** My derivative method, applied to channel DNS sampled at the superpipe's points, overstates ℓ by 4% at y/R 0.5, 10% at 0.6 and 21% at 0.7-0.8. The rise of κ_room to 0.47-0.53 in version 1 was that artefact.
- With the corrected method, and a second one (monotone spline, within 2% on the DNS check), κ_room in the pipe is 0.44 at y/R 0.05-0.3, then 0.41, 0.39, 0.37, 0.38 at 0.4-0.7. Version 1's "flat within ±8%" becomes "falls outward, ±9% about its middle".
- Pipe over channel mixing length is now 0.96, 0.97, 0.96, 0.92, 0.88, 0.88, 0.84, 0.85 at y/h 0.05 to 0.7. The outer values agree with the simulation readings you quote (0.83-0.90). The inner ones are higher. The ν_t/v′ reading (0.75-0.80) stays unreconciled.

**B. New in this version.** A "shear curtain" form that gives homogeneous shear its missing length. It fails in wall flows once solved. The pipe solves of F1, F2 and F2s are new. So are the answers to C1-C4.

**Exposure.**
- The seed's author had read published annulus simulations, and their numbers stand in the seed. I read them, and the other seeds' text on rough, rotating and annular results. No form, constant or choice of mine was set by them. My thin-cylinder sign is opposite to the quoted log constant 0.28, and I changed nothing for it.
- The archive facts you sent are used only to report agreement or disagreement.
- The shear curtain was written after I had read the data pack's homogeneous-shear runs, which are a calibration flow.

---

# THE CARD

## Core
From a point, look in every direction Ω; s(Ω) is the distance to the first boundary. The closeness c is the average of 1/s over the sphere, and the room is L = 1/c. The velocity difference across a step, a fixed fraction of L, is a fixed multiple of √(stress there).

Nature would have to size the momentum-carrying eddies by every boundary in view, not by the nearest, with one drop per step everywhere.

**Picture.** A lamp in a room: every wall in sight takes part of the sky, and the more of the view is near wall, the shorter the stride.

**Given up:** nearest-wall distance, and the metre as ruler. **Carried:** a geometric field L(x); F2 also carries energy.

**Exact values** (closed form against sphere quadrature)
- Flat wall: c = 1/(4y).
- Plane channel, half-height h: L/4 = y(1 − y/2h).
- Pipe: c = R·E(m)/(2(R² − r²)), with m = r²/R² and E the complete elliptic integral of the second kind. On the axis c = π/(4R).
- Outside a cylinder of radius a: c = [a + r(E(m) − (1−m)K(m))]/(4(r² − a²)), with m = a²/r².

**Prior art.** As I recall (unverified), this integral length is Buleev's (1962). Treat it as probably not new.

## Forms
Common: y_r = 1/(4c_w), where c_w is the closeness of walls. u_l = √((ν+ν_t)|S|), |S| = √(2S_ijS_ij), τ_t/ρ = 2ν_tS_ij. κ = 0.41, from the channel log region (y/h 0.06-0.15) and conventional.

**F1, local.**
- ν_t = (κ y_r D)²|S|, D = 1 − exp(−y_r u_l/(νA)).
- A = 25.9, fitted a priori to −uv on channel Re_τ 2000, y+ 3-50.

**F2, carried energy.**
- ν_t = C^¼√k κ y_r f_μ.
- Dk/Dt = 2ν_tS_ijS_ij − ε + ∇·[(ν + ν_t/σ_k)∇k], k = 0 at walls.
- ε = k^{3/2}/(C_l y_r f_ε), C_l = κC^{−¾}.
- f = 1 − exp(−√k y_r/(νA_f)), with A_μ = 89 (channel fit) and A_ε = 2C_l (chosen).
- C = 0.073 (channel uv/k); σ_k = 1 (chosen).

**F3, finite step.**
- Take a ball of radius a = y_r.
- S_eff² = 15 × the volume average of [(U(x+r) − U(x))·r/|r|²]².
- ν_t = (κ₃y_rD)²S_eff, with κ₃ = κF^(−¼) = 0.3777 derived and A = 28.0 fitted as for F1.
- F^½ = 1.17864 is S_eff·y for U = ln y.
- **For planar flow there is an exact 1-D kernel, for coding:** S_eff² = (45/(8a³)) ∫₋ₐᵃ ΔU(z)² [ln(a²/z²) − 1 + z²/a²] dz, with ΔU(z) = U(y+z) − U(y).
- Inside solids U is the wall velocity.

**F3b.** As F3, but τ_t = 2ν_tG_ij with G the best-fit strain over the ball. In planar flow dU/dy = (45/(8a³))∫ΔU z [same bracket] dz. It can give negative production locally.

**F4, free flows only.**
- ℓ = κ/(4φ·min c) uniform over the stirred region, ν_t = ℓ²|S|.
- φ = 0.42, fitted on the round wake (0.33 and 0.53 from the two sources).
- It is a separate closing for free edges.

**F1c/F2c, rotation curtain.**
- c = c_w + βN/u, with N² = max(2Ω_ax·ω_a, 0).
- Ω_ax is the absolute rotation of the strain axes; ω_a is the absolute vorticity.
- u = u_l or C^¼√k.
- β = 1/(2·1.14) = 0.439: two sheets at distance v′/N, with v′ = 1.14u from boundary-layer vv. The geometry is chosen, not derived.
- N = 0 in plain shear.

**F2s, shear curtain (new).**
- c = c_w + β(|S| + N)/u_k, u_k = C^¼√k, ℓ = κ₀/(4c), κ₀ = κ + 4β = 2.164.
- κ₀ is fixed by requiring ℓ = κy in a flat-wall log layer, where S/u = 1/(κy).
- ν_t = u_kℓf_μ (A_μ = 66, channel fit).
- ε = u_k³/(κ₀y_rf_ε) + (4β/κ₀)u_k²|S|, with f_ε as in F2 and A_ε = 2κ₀C^(−¾).
- No constant is new: β is carried over from F1c.

In F1 the shear curtain changes nothing (exact): u/ℓ = |S| returns |S| = 4c_wu/κ.

## C4. One table for the tester
All constants were set on channel Re_τ 2000 or as stated. "A priori" puts the measured profile into the form.

**Near wall, channel: rms error of −uv+, y+ 3-50.** Two codes: the first uses Hoyas-Jiménez gradients and array quadrature, the second Lee-Moser gradients, splines and the 1-D kernel. The Re_τ 2000 values agree to 0.001.

| | F1 | F1b | F2 | F2s | F3 |
|---|---|---|---|---|---|
| Re_τ 2000 (fit) | 0.135 | 0.186 | 0.108 | 0.032 | 0.062 |
| Re_τ 550 | 0.145 | 0.184 | 0.154 | 0.123 | 0.085 |

**Channel, a priori ν_t model/measured, Re_τ 2000.** Second code; the first agrees within 6%.

| y/h | F1 | F1b | F2 | F2s | F3 |
|---|---|---|---|---|---|
| 0.1 | 1.13 | 1.03 | 1.11 | 1.13 | 1.08 |
| 0.2 | 1.30 | 1.23 | 1.19 | 1.10 | 1.22 |
| 0.3 | 1.46 | 1.41 | 1.25 | 1.09 | 1.35 |
| 0.5 | 1.88 | 1.82 | 1.41 | 1.12 | 1.67 |
| 0.7 | 2.09 | 2.02 | 1.58 | 1.25 | 1.82 |
| ν_t/(u_τh) at 0.95 (measured 0.061) | 0.034 | 0.032 | 0.099 | 0.210 | 0.072 |
| at the exact centre | 0 | 0 | 0.098 | 0.52 | 0.066 |

F3b is F3 times G/S: 1.09 at y/h 0.1 and 1.03 at 0.5.

**Pipe: model ℓ / measured ℓ.** Measured = mean of the two derivative methods, median of the 12 conditions. F1, F2 and F2s are solved (R+ 19637; R+ 3319 and 127035 agree to 0.01 out to y/R 0.2 for F1, and the outer values are the same). F3 is a priori, as an equivalent ℓ.

| y/R | 0.05 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 |
|---|---|---|---|---|---|---|---|---|
| F1 | 0.93 | 0.93 | 0.92 | 0.95 | 1.01 | 1.06 | 1.10 | 1.08 |
| F2 | 0.92 | 0.93 | 0.91 | 0.95 | 1.02 | 1.10 | 1.19 | 1.25 |
| F2s | 0.88 | 0.88 | 0.88 | 0.98 | 1.25 | 1.82 | 2.81 | 4.15 |
| F3 | 0.88 | 0.87 | 0.86 | 0.88 | 0.92 | 0.99 | 1.02 | 1.01 |

At R+ 3319, F2 and F2s are lower at y/R 0.05 (0.90, 0.82). F1b was not run in the pipe.

**Pipe: velocity differences inside the flow, U+** (no friction or bulk figure compared)

| R+ | interval in y/R | data | F1 | F2 | F2s |
|---|---|---|---|---|---|
| 3319 | 0.133 to 0.73 | 5.45 | 5.45 | 5.33 | 4.49 |
| 3319 | 0.0375 to 0.133 | 3.39 | 3.49 | 3.55 | 3.85 |
| 19637 | 0.133 to 0.73 | 5.26 | 5.46 | 5.34 | 4.48 |
| 19637 | 0.0375 to 0.133 | 3.08 | 3.51 | 3.53 | 3.70 |
| 127035 | 0.133 to 0.73 | 5.30 | 5.46 | 5.34 | 4.47 |
| 127035 | 0.0375 to 0.133 | 3.10 | 3.51 | 3.53 | 3.69 |

- Two resolutions (400 and 800 cells; F1 four times finer) agree to 0.1% in the differences and 1% in centre ν_t.
- A second solver (collocation) reproduces F2 and F2s at R+ 3319 and 19637, with k within 0.5%.
- **The pipe's inner log layer comes out about 13% steep in F1 and F2.** The room is already 12% shorter than wall distance at y/R 0.05 (2.5% in the channel).

**Other length, from your fact 1.** Against ν_t^{3/4}/ε^{1/4} the pipe overshoots by 33% at 0.7. My solved F2 overshoots the mixing length there by 25%, the same direction.

**Boundary layer, a priori** (unchanged; data pack, Re_τ 1271). With the view closed by the wall and an edge at δ99, ℓ model/measured is 0.93, 1.14, 1.23, 1.04, 0.43 at y/δ 0.1, 0.3, 0.5, 0.7, 0.9. With the wall only it is 1.04 to 4.27.

## C1. Room along the step, stress along the step
I took the step to be the F3 ball and replaced the point value by its average.

| y/h | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 |
|---|---|---|---|---|---|
| room averaged / local, channel (F7) | 0.991 | 0.982 | 0.975 | 0.963 | 0.955 |
| room averaged / local, pipe | 0.978 | 0.973 | 0.971 | 0.969 | 0.969 |
| pipe/channel room, local | 0.853 | 0.783 | 0.738 | 0.681 | 0.652 |
| pipe/channel room, step-averaged | 0.842 | 0.776 | 0.735 | 0.686 | 0.662 |
| ⟨√stress⟩ / local, channel (F8) | 1.000 | 0.999 | 0.997 | 0.985 | 0.889 |

- F7 was computed by quadrature and Monte Carlo, agreeing to 0.001.
- **A step crossing a changing room shortens it by 5% at most.** The channel needs about 27% at mid-height. The pipe/channel ratio moves by 0.01.
- Averaging closeness instead (F7b), with κ reset on a flat wall, lengthens the room by 12-45%, the wrong way.
- **The stress along the step** changes ℓ by under 2% to y/h 0.5. At 0.7 in the channel it goes the wrong way.
- Pipe and channel have the same stress against y/h, so stress cannot make their difference.
- **So the parked point is not an assumption of the forms.** "One room at one point" is worth a few percent. The linear average of 1/s, which is the core's own definition, fixes the ratio 1/E(m).
- A remark, not a form: in the channel the needed length is close to room × √(τ/τ_wall) up to y/h 0.5 (0.95, 0.90, 0.85, 0.73 against 0.95, 0.89, 0.84, 0.71). It fails at 0.7 (0.71 against 0.55), and the pipe, with the same stress, does not need it.

## C2. What bounds the view in an unbounded turbulent fluid
**Answer tried:** whatever turns a lump back. Mean shear does so after about u_k/|S| (F2s).

**Homogeneous shear** (exact for F2s; checked by numerical integration of the k equation)

| | F2s | data |
|---|---|---|
| P/ε | 1.52 | 1.28-1.84 (condition 1); data pack late times 1.43-2.18 |
| −uv/q² | 0.167 | 0.146-0.166 (data pack); 0.156 ± 0.010 (condition 1) |
| d ln k/d(St) | 0.114 | 0.14-0.145 (simulations); 0.092 (tunnel, S = 84) |
| Sq²/ε | 9.1 | 9.5-14 (low) |

- This is weaker than it looks. C came from channel uv/k. β from 0.25 to 1 gives P/ε from 1.99 to 1.22, so the test is loose.
- **It fails where the shear vanishes.** The channel centre gets ν_t 8 times high, because the curtain disappears there.
- **It fails outer wall flows once solved.** ℓ = (κ₀ − 4βX)/(4c_w), with X = −uv/(√C k). The length is a small difference, with d ln ℓ/d ln X = −4.3 at X = 1. So it looks good a priori, with measured S, and is 4 times long in the solved pipe.
- **F2sb** uses the ball's S_eff in place of local S. At the centre it gives 0.115, 1.9 times high. It was not solved.
- **Decaying turbulence: PARKED.** There is no wall, shear or rotation, so nothing bounds the view and nothing dissipates. What is missing is an equation by which the length is carried from the grid; a geometric field has no memory.

## C3. One statement for a wall and a free edge
"The view is ended by whatever turns a lump back: a wall by stopping it, shear and rotation by turning it. A free edge turns nothing back, so it does not count."
- In equations that is F2s, one closing for all boundaries, with no φ and no edge definition.
- On the round wake, a priori and assuming isotropic k, its ν_t is 1.6-2.2 times the disk data (e = r/d* from 0.5 to 2).
- Because it fails solved wall flows (C2), **F4's separate closing is not yet replaced. PARKED:** what turns a lump back where S = 0.
- The argument against wall-like free edges stands, and you report it is new to the record.
  - With stress ∝ e·f and ℓ ∝ (E − e), d√f/de = −√(Se)/(2ℓ) diverges at E. So f reaches zero at 0.36-0.65 E and the edge moves in.
  - With carried k, the turbulent flux vanishes at a surface where ℓ ∝ distance.
  - A fraction φ cures neither.

## Exact limits

| limit | F1 | F2, F2s | F3, F3b |
|---|---|---|---|
| wall | −uv ~ y⁴ | y⁴ | y⁴ |
| total stress at wall | wall stress | wall stress | wall stress |
| zero stress | ν_t = 0 | ν_t finite (F2s large); zero stress stays at zero gradient | ν_t finite; F3b separates them |
| no viscosity | log law, no intercept | same | same |
| Re → 0 | ν_t → 0, no transition | same | same |
| velocity shift, rotated axes | invariant | invariant | invariant |
| turning frame | none without the c-term | F2s: through N | none without the c-term |
| no boundary, no shear | undefined | undefined or k never decays | undefined |

## Flows off the list (nothing compared)

**Two walls with unequal stress**
- F1: zero stress and zero gradient coincide, and mixing vanishes there.
- F2, F3: they coincide, with finite mixing.
- F2s: they coincide, with very large mixing there and a flat core.
- F3b: they separate. The zero-stress plane is on the higher-stress side of the velocity maximum, by 0.014h and 0.019h at friction-velocity ratios 2 and 4 (test profile, not a solution).
- F4 does not apply. F7 and F8 shift magnitudes only.

**Thin cylinder, radius a, in a wide pipe of radius R**
- All wall forms: ℓ/(κd) = 1.15 at d = 0.1a, 2.13 at a, 6.2 at 5a, 11 at 10a.
- The cylinder stops mattering at r ≈ √(aR/π).
- The inner log profile is flatter than a flat plate's, and the inner friction is higher than with nearest-wall distance.
- F1: ν_t = 0 at the zero-stress radius. F2, F3: finite. F3b: the zero-stress radius leaves the velocity maximum.
- F3: the ball reaches into the cylinder.
- F2s: as F2 near the wall where X ≈ 1; very large mixing at the velocity maximum.

**Free flows.** By your fact 5, a closure built from one station's profile can barely separate a plane jet from a far wake. That applies to F3, F4 and F2s.

**Rotating homogeneous shear (F2s, R = 2Ω/S)**
- d ln k/d(St) = 0.114 for every −1 ≤ R ≤ 0, the same as without rotation. It is 0.013 at R = 0.04, −0.008 at 0.06 and −0.10 at 0.2. It is neutral at R* = 0.05 and −1.05.
- Linear theory would expect the fastest growth near R = −0.5, so a flat plateau is a clear thing to test. F2s is already dropped for wall flows.
- F2c gives the same R*, and no rate inside −1 ≤ R ≤ 0.
- N² is the gradient Richardson number times S². Your record has forms l/(1 + βRi) but none linear in √Ri.

## The one surprising prediction
**One cylinder radius above a thin cylinder in axial flow (deep stirred layer, a ≪ R), the mixing length is 2.1 ± 0.2 times κd.**
- The geometry is exact. ±0.2 is the scatter of κ_room in the pipe.
- In pipe against channel, geometry acts at about a third of the room's strength (ln 0.875 / ln 0.681). If that carries over, the value is near 1.3.
- A measurement below 1.5 kills the all-round room as stated.

## Conditions from the packet, section 2
- Met: 2; the "below +1/2" part of 3; 9; 10. F2s is within condition 1's shear-stress and P/ε ranges, and gives no normal stresses.
- Not met: the +0.35 screen line, 8 (zero), 11 (negative work), 15, 16.
- 14: the room makes the pipe 6-23% shorter at Re_τ 181, against 4-8% required.
- 4-7 are not supplied.

## Reach, and 2-D and 3-D
Attached wall flows in any cross-section, without a nearest-wall search and unbothered by thin wires. There are no secondary corner flows with an eddy viscosity. c = (1/4π)∮(n·r)/r⁴ dA over visible boundary is one code in all dimensions. F1, F2 and F2s are tensor forms. F3 needs a ball average per cell.

## What would kill
- F1, F2, F3: the channel's outer ℓ, 35-40% long (F2 25-58% in ν_t), already stands against them.
- F3b: a zero-stress plane on the low-stress side of the velocity maximum.
- F4: a free flow needing φ far from 0.42.
- F2s: already at odds with the pipe's outer region and the channel centre.
- Rotation curtain: sustained growth in rotating homogeneous shear at R = 0.2.
- Core: a thin-cylinder ℓ/(κd) below 1.5 at d = a, or measured eddy reach not keeping one ratio to room at a flat wall, a thin cylinder and mid-channel. Pipe/channel at 0.88 against 0.68 is already tension.

## Forms tried: 18

| # | form | state |
|---|---|---|
| 1 | F1 local | kept |
| 2 | F1b smallest step, ℓ = κ(y_r − 8.54ν/u_l) | dropped: no stress below y+ 8.5 |
| 3 | F2 carried k | kept; now solved in the pipe |
| 4 | F2v speed scale v′ | dropped: the ratio still falls outward |
| 5 | F3 ball | kept; closest in the pipe (a priori) |
| 6 | F3b ball direction | kept |
| 7 | edge at 1.2 δ99 | dropped: 20-48% long |
| 8 | F4 uniform free room | kept, φ flagged |
| 9 | wall + uniform edge term in the boundary layer | dropped: about 2 times long |
| 10 | F5 power-p closeness (new constant) | dropped: channel wants p = 0.54, pipe 0.86. Its pipe fit used the 17 profiles |
| 11 | angle-weighted directions | dropped: provably nothing changes in a plane channel |
| 12 | constant-curvature metric room (2-D strip map) | dropped: longer at mid-channel; swaps the core |
| 13 | F1c/F2c rotation curtain | kept as extension |
| 14 | F7 room averaged along the step | dropped: 5% at most |
| 15 | F7b closeness averaged along the step | dropped: wrong direction |
| 16 | F8 stress averaged along the step | dropped: under 2% to mid-height |
| 17 | F2s shear curtain | dropped as the single rule (solved pipe up to 4 times long, centre 8 times high); its homogeneous-shear numbers are on the card |
| 18 | F2sb shear curtain on the ball's S_eff | dropped: centre 1.9 times high |

Coding errors of mine, fixed: κ₃ set as κF^(−½) instead of κF^(−¼) (before version 1); the pipe differentiation bias (version 1, above).

## PARKED
1. The channel/pipe combination: needs a physical reason why two walls' views don't add as the average says. No form inside the core supplies it.
2. Decay: needs a carried length.
3. A free-edge closing where S = 0.

## QUESTIONS FOR THE LIBRARIAN
1. Has a length with an added u/|S| (shear-turning) closeness been solved in a pipe or channel here?
2. Were the pipe mixing lengths behind the 0.83-0.90 readings taken from the superpipe or from simulations only, and at which y/h are the inner values?
3. Has any ball-averaged longitudinal-difference strain (centre-point differences) been solved in a wall flow, and did it drift with Reynolds number as the standard-deviation form did?
4. Is there any record of a carried length for decay that starts from geometry alone?

## Files read in this round
- The same calibration data as version 1: Hoyas-Jiménez channel profiles (550, 2000), Lee-Moser (550, 2000), the data pack.
- `superpipe_mckeon2004/profiles.csv`, with rows outside the 12 conditions discarded by the loader and not printed.
- `tools/b1d_row_guard.py`: 12 lines this time. I still knew from version 1 that a pipe is declared by Re_b.
- The guard itself read the row inputs and printed, for each solve, the nearest pipe row's number and percentage distance.
- In version 1, also: the grower packet, the whole seed file, the guard to about line 175, the data READMEs, one boundary-layer file head, and the head of one channel budget file.

No web use in this round.

## Housekeeping
- I removed my own scratch directory only; the other directories in `grow/` are not mine and were not touched.
- Nothing was edited, committed or pushed in the repository.
- Forms tried: 18. Wall-flow solves: 22.
