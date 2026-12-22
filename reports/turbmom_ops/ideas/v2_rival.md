# Rival foundation for version 2: start from the eddies' own nonlinear action

2026-12-22. Written without opening the other foundation's branch or page. **Paper and screen-grade work only: no scored row was
solved and nothing was fitted.** Scripts and outputs: [v2_rival_scripts](v2_rival_scripts).

## 0. Answer

- **No complete rule survives here.** The one statement about the nonlinear action I put forward (N, not new) is a **contradicted hypothesis**: blind tests already in this repository go against it (section 1).
- **Two exact findings are worth having whatever foundation is chosen.**
  1. The earlier linear test of the rotating pipe left out the swirl's own shear. With it, the pipe's core is a *stabilised* shear
     flow; without it, a neutral one. Its verdict "linear theory can't explain the pipe" holds for the flow it solved, not for the pipe.
  2. If all eddies live equally long and are reborn isotropic, the shear stress can't exceed 0.281 k in plane shear without rotation
     (0.226 k for the usual exponential lives). Calibration flows reach 0.28 to 0.33. The class misses its data before any rotation. N does too, by less (section 3).
- **My bet, as first written:** the response to rotation and curvature is linear and exact, provided the closure knows the *direction* of the eddies. The nonlinear
  part only has to end an eddy's life at the right rate, and that rate must depend on its direction.

## 1. What is exact, assumed, and a constant

Notation: `r, θ, z` radial, azimuthal, axial; `U'` axial shear; `Ω = V/r` local turning rate; `s = r dΩ/dr` swirl shear; `k` an eddy's
wavevector, `n = k/|k|`; `R` the Reynolds stress. A curved or rotating channel is the case `U' = 0`, with `s` the shear along the stream.

### Exact (E4 and E5 checked in `checks.py`, where E5 is labelled "E3"; E3 itself is not tested by script)

- **E1. What triads conserve.** The nonlinear term redistributes energy and helicity and creates neither. Rotation does no work and adds no term to the
  energy equation at any separation (von Karman-Howarth form). Without mean shear it can therefore change the loss only through third-order correlations.
- **E2. Only the velocity along `k` acts.** In wavevector form the nonlinear term is `i (k·u) u` plus pressure. Motion across `k` does not disturb the eddy.
  This includes sweeping by large eddies, which moves an eddy without ending it, so E2 **does not give the rate** at which lives end.
- **E3. Turning depends on direction.** Coriolis plus pressure turns an eddy's velocity at `2(Ω·n)n`. An eddy that doesn't vary along the rotation axis is not
  turned. The one-point source of `u_θu_z` is a set of fourth-rank moments, each with a factor `n_z`. Two states with the same `R` can have different sources.
- **E4. Pipe eddies aligned with the axis** (`k_z = 0`). Coriolis drops out completely. The formulas need linear evolution from an isotropic start and hold for these eddies only, not for the sum over all. The cross-plane motion is plane 2-D, and `u_z` is carried like a dye.
  From an isotropic start, at age `t` with `a = s t`:

      <u_r²> unchanged,   <u_r u_θ> = 0,   -<u_r u_z> = U' <u_r²> (2/s) arctan(a/2)
      <u_θ u_z> / <u_r u_z> = ½ ln(1 + a²/4) / arctan(a/2)

  Three things follow with no closure: the angular-momentum balance (`<u_r u_θ> = 0` at high Reynolds number) holds for any swirl;
  the axial flux falls with swirl *shear*; `u_θu_z` stays a fraction of `u_ru_z` for moderate `a`, where the published model makes it 1.6 to 4.3 times `u_ru_z`.
- **E5. One stability number for three flows.** Take the plane of the total shear, `S_t = √(U'² + s²)`. Eddies aligned with it and with `k_r = 0` oscillate
  at `ω² = 2Ω_n(2Ω_n + S_t)`, with `Ω_n = Ω s/S_t`. This is the rotating channel's number, the curved wall's (`U' = 0`) and the Leibovich-Stewartson
  vortex criterion. The pipe has `s > 0`, so `ω² > 0`: stable. With `s = 0`, as in `rdt.py`, `ω = 0`.
- **E6. Rolls have no supply of their own.** In plane shear without rotation, production feeds only `u²`. All of `v² + w²` comes from `<p ∂u/∂x>`,
  which is zero for motions that don't vary along the stream. Rolls are fed by shorter eddies or not at all.
- **E7. A scaling of stream-invariant motion.** With `B = 2Ω(S - 2Ω)`, the full nonlinear equations for such motion depend on shear and rotation only
  through `B`, apart from a rescaling of `u` (the convection analogy). Every closure must obey this in that limit.

### Assumed: statement N

> **An eddy obeys the exact linear equations of the mean flow until its life ends. Its life is ended by the velocities along its own wavevector.
> Its energy is then handed, isotropically, to eddies of its own size and smaller.**

**Its record in this repository** (added 2026-12-22; the first version of this page cited only the passes). In local form N is the law of LOOP4, LOOP11 and LOOP12.

| Test | Outcome | What it means for N |
|---|---|---|
| LOOP12, S-bend, blind | pass | mild curvature of both signs |
| LOOP11, curved shear, not blind | 5 of 6 cases within limits; frozen verdict FAIL on a grid check | the same |
| LOOP11 case E, strongest stabilising curvature; not blind, rate tied to the shear | **fails**: shear stress 51% too low | N over-suppresses where the layer is strongly stabilised; a threat to L4 and to the convex wall |
| HOM12b/d, contraction with rotation, blind, rate tied to dissipation | **fails**: rotation effect three times too large | N's nonlinear part (A2, A3 or the direction law) is wrong there, and the test can't say which. The strongest evidence against N |

| The whole blind battery (lineC) | **4 of 17 scored rows pass.** Also failing: HOM05 (plane strain), HOM14 (rotation and strain), HOM20 (transverse shear), HOM24 and HOM25 (simulated shear from isotropy) | the failures are not confined to rotation. HOM25 keeps its energy in streaks, against isotropic rebirth |

**N is a contradicted hypothesis, and closed** (section 4).

In local form the ending rate is `(3 n·R·n / R_ii) / T`: E2 with one time `T`. E2 suggests this form; it doesn't derive it. Assumptions, each able to fail:

| | Assumption | Supported by | Threatened by |
|---|---|---|---|
| A1 | random renewal in place of phase-coherent triads | - | coherent streak-roll cycle |
| A2 | rebirth is isotropic | it is the statistical equilibrium of the truncated inviscid equations, which rotation leaves unchanged | strong rotation, which drives transfer towards axis-aligned eddies. **It breaks two of my own exact statements:** E7 (at equal `B` = 0.16, Ω/S of 0.1 and 0.4 give `<u_r²>` 0.82 and 1.78, the judge's run) and E6 (it turns streak energy into rolls) |
| A3 | rotation does not change the life or the loss directly | - | E1: third-order correlations lose phase, so loss should fall |
| A4 | the size of an eddy enters only through its turnover time | inertial range | near walls |
| A5 | the rate is linear in `n·R·n` | it transfers energy, where pure sweeping gives a square root and transfers none | not derived |
| A6 | the one-point stress `R` stands for the spectrum of straining eddies, all sizes and directions weighted equally | - | the Lagrangian closure has a geometric weight here, dropped in N ([Q1](../first_principles/lineD_theory/Q1_replacement_rate.md)) |
| A7 | one scalar rate for both polarisations | - | the same closure gives a tensor |

### Form for a whole layer

The state is the two-point covariance across the layer, one steady linear problem in `y` for each pair of wall-parallel wavenumbers.
Walls enter only through no-slip, viscosity exactly, geometry through the operator. No wall distance, no owning wall, no edge. The stress is
an integral over the mean shear, not an eddy viscosity. **Not derived here:** convergence at large scale, uniqueness, and the hand-over between sizes across a wall layer.

### Constants

| Number | Meaning | Fitted on (none has rotation or curvature) |
|---|---|---|
| 1 | life over turnover time | homogeneous shear without rotation |
| 2 | share of a dying eddy's energy that goes to smaller sizes | smooth plane channel |

Two fitted, against six in version 1. The size step of the hand-over is a further *choice*.

## 2. Behaviour by flow class (argument, not results)

| Class | Expected | Confidence |
|---|---|---|
| Homogeneous shear | stress ratio 0.288 k at `S T` 1.25 with `rr`, `zz`, `tt` 0.37, 1.09, 0.54 (`along_k.out`). Beyond `S T` about 1.6 it falls into a streak-only state | computed; two grids within 0.5% up to 1.25, 3.5% in `rr` at 1.5 |
| Channel, pipe | too much `u²`, as in published linear models; log layer by scaling; its constant from number 2. A computed-memory relative of this closure gave κ 1.4 here (LRA-T), a serious warning | low |
| Plane Couette | rolls are fed because production persists to the centre (E6), then lift streaks from the whole velocity difference; in a channel production vanishes there. Right direction | medium for sign, low for size |
| Couette-Poiseuille, annulus, one rough wall | zero stress and velocity maximum separate by themselves, because the stress is an integral over a layer with different eddies on each side | medium for sign |
| Rotating channel, unstable side | stream-invariant modes must grow more slowly than they die: `2Ω(S - 2Ω) < 1/(2T)²` with equal lives. So `S` tends to `2Ω` from above as rotation rises | medium |
| Concave wall | the same bound with `U/r` for `Ω`. `U/r` is small, so the departure from uniform angular momentum is large: consistent with "neutrality doesn't transfer to curvature" | medium |
| Stable side, convex wall | gradual loss by oscillation at `ω`, instead of the published model's edge at `Ω/S = -0.076` | medium |
| Rotating pipe | small `u_θu_z`, reduced `u_ru_z`; the size is the open question (section 4) | see section 4 |
| Supersonic | property variation enters the operator; no compressible term derived | low |
| Free shear | defined, but intermittent edges are outside A1 | expect misses |
| **Rough walls (13 rows)** | **no form**: roughness must enter as a drag layer that is not derived | expect failure |
| Sink flow | defined; relaminarisation from exact viscosity | low |

**Cost to the project's rules.** In 1-D it is a family of linear problems in `y`, so SPEC section 2 ("ordinary differential equations in one
coordinate") needs a ruling. In 2-D and 3-D the full form is not affordable, so R11 is **not met** without a reduction nobody has.

## 3. The strongest no-go, and what is already published

**No-go 1 (class statement; `ceiling.py`).** *Let eddies be reborn isotropic, obey the linear inviscid equations in plane shear without rotation, and share
one distribution of lives. Then `-uv/k` ≤ 0.281, whatever that distribution, in steady or exponentially growing turbulence.*
Proof: the density of ages never increases with age, so it is a mixture of flat densities on `[0, t]`. The ratio is therefore at most the largest ratio of the running integrals
of `-uv` and `k`, which is 0.2806 at `S t` = 4.0 (0.2803 on the coarser grid). Exponential lives give 0.226.
Homogeneous-shear data already committed end at 0.278 (Tavoularis & Corrsin), 0.29 to 0.33 (Tavoularis & Karnik) and 0.32 (Rogers & Moin, C128U). The limit is marginal
for the first and exceeded by the others; exponential lives fail all. *What broke:* one life for all eddies, isotropic rebirth, or inviscid linear evolution. The statement can't say which; I first named only the first. Of the data, 0.278 does not break the limit, 0.292 is marginal, and 0.31 to 0.33 do.

**N misses the same data.** Its best plane-shear value is 0.290 with the corrected age step, and 0.272 when births grow with the turbulence (the judge's numbers), against 0.29 to 0.33. A direction-dependent life narrows the gap and does not close it.

This explains a shortfall seen earlier in the first-principles notes (LOOP2, 5, 8 and 13), where the cause was left open. Letting life depend on size alone gives 0.249 at best: no rescue.

**No-go 2 (from E3).** *No pressure closure that is a function of `R`, the mean gradient and scalar scales can be right for all states under rotation
along the stream.* It says that such states exist, not that a given flow visits them. In the pipe the pressure must cancel 92 to 108% of the Coriolis source of `u_θu_z`. That the published model fails for lack of
the eddies' direction is an inference. A scalar elongation factor is not enough, because the source is a set of different moments.

**No-go 3 (from E6; for the exact equations only, since isotropic rebirth does feed rolls).** No model whose rolls are stream-invariant only can sustain them in plane Couette flow (also in the inventor's report).

**Published already** (from memory, search summaries and the repository's reports; no new paper was read in full):

| Part | Name in the literature |
|---|---|
| eddies as particles with a direction, randomised by the nonlinear part | particle representation and structure-based models (Kassinos & Reynolds) |
| rate from `k·R·k` | direct-interaction and Lagrangian closures; used here as LOOP4, LOOP11 and LOOP12 (record in section 1) |
| layer form | stochastic linear response, statistical state dynamics (Farrell & Ioannou; Zare et al. 2017; Hwang & Cossu) |
| rotation dephasing triads | generalised EDQNM (Cambon & Jacquin 1989) |
| E5's plane of total shear | Emanuel 1984, for the Leibovich-Stewartson criterion |
| E4's loss of flux by shear | shear decorrelation in plasmas (Biglari, Diamond & Terry 1990) |
| E7 | Eckhardt, Doering & Whitehead 2020 |

E4's closed forms for the rotating pipe were not found in one shallow search; the ceiling 0.281 was not searched for. No novelty is claimed.

**Other starting points considered.** Extremum and marginal-stability principles stay hypotheses (ledger #105, #106); here marginality comes out as a limit, on unstable sides
only. Transport of angular momentum gives one exact constraint (`<u_r u_θ> = 0` in the pipe) but, by E4, the aligned eddies satisfy it for every swirl, so it doesn't select one.

## 4. The screen S-RENEW: run once, statement N is dead for the pipe

### Result (2026-12-22; run as frozen at b8ca828; [output, unedited](v2_rival_scripts/screen_renewal.out))

**Statement N fails and is closed for the rotating pipe.** By the text frozen at b8ca828, L3 applies "at any N up to 2" and the data include Re_τ0 500. There, at N = 1, `u_ru_θ` over `u_ru_z` is 0.295 to 0.296 on both grids and both ages, against 0.15. One failure is enough.
**The control fails too,** on L1 at N = 1 and on L3 at N = 0.5 and 1.

**My first reading, "undecided", was wrong, and how it came about must be on record.** Up to a3232b0 this page said "N = 4, Re_τ0 500 and the control are printed, not judged". My edit for the freeze, b8ca828, deleted that sentence. I didn't announce it in the freeze message and hadn't noticed it.
After the run I then used the deleted sentence to exempt Re_τ0 500, while judging the control that it exempted as well. The frozen text governs. The judge found this; I did not.

Fine grid, doubled age; Re_τ0 1140 / 2000. Re_τ0 500 is in the output; its deciding value is above. "?" marks no verdict.

| Line (allowed) | Law | N 0.25 | N 0.5 | N 1 | N 2 |
|---|---|---|---|---|---|
| L1, model over data (0.74 to 1.35) | N | 1.01 / 1.09 | 0.98 / 1.09 | 0.90 / 0.92 | 0.82? / 0.71? |
| | control | 0.92 / 1.00 | 0.82 / 0.92 | **0.66 / 0.68** | 0.46? / 0.40? |
| L2, size of u_θu_z over u_ru_z (to 0.5) | N | 0.28 / 0.24 | 0.35 / 0.26 | 0.28 / 0.25 | 0.55? / 0.38? |
| | control | 0.10 / 0.09 | 0.12 / 0.08 | 0.12 / 0.18 | 0.16? / 0.16? |
| L3, size of u_ru_θ over u_ru_z (to 0.15) | N | 0.11 / 0.09 | 0.08 / 0.04 | 0.13 / 0.11 | 0.77? / 0.76? |
| | control | 0.08 / 0.07 | **0.16 / 0.16** | **0.39 / 0.34** | 1.09? / 1.12? |

L4, convex wall, r_c/H 40.5 / 20: N 1.14 / 1.14, control 1.10 / 1.09 (allowed 0.8 to 1.25): both hold.

**Read with these four facts.**
1. *N = 2:* no verdict. All eight values of L3 for N are 0.67 to 0.77, over four times the line, and unconverged.
2. *N's better L1 comes largely from its lower start* (arithmetic after the run). Without rotation N is 17 to 20% below the simulated efficiency, and the control 4 to 5% above. In absolute terms N gives 0.72 and 0.76 of the simulated efficiency at N = 1,
   the control 0.69 and 0.71. At N = 0.5 the control is the closer one (0.86 and 0.96 against 0.79 and 0.91).
3. At Re_τ0 1140 and 2000 N holds at every point with a verdict. That doesn't outweigh the failure at 500.
4. The control's L3 misses at N = 0.5 are narrow (0.16 against 0.15); at N = 1 they are clear.

The run printed three divide-by-zero warnings from data points at the walls, outside the bands used. No input to the screen was affected.

**Reading.** Both fail: neither the simulated shear nor this life is enough; isotropic rebirth, a rotation-blind loss and locality stay open. L3 failed, so which assumption broke isn't known.
*The control's failure holds within limits:* median inputs, judged at two Reynolds numbers, local inviscid theory, isotropic rebirth, a life of 0.38 k/ε. At 0.30 its L1 at N = 1 would just pass and L3 would still fail (the judge's check). S-V2-1 didn't lack swirl shear, it had too much:
with the simulated shear its stress ratio at N = 1 goes from 0.36 to about 0.67. The wrong shear explains part of that miss, not all. No finer grid will be run.

### Plan, as frozen

**Question.** Is the response to rotation linear, once the mean flow is the right one and lives follow statement N?

**Data** (no row Reynolds number): rotating pipe at Re_τ0 500, 1140, 2000 with N 0 to 4 (`rotating_pipe_dns`); curved channel at Re_b 40000,
convex side, r_c/H 40.5 and 20; plane channel at Re_τ 950.

**Computation.** [`screen_renewal.py`](v2_rival_scripts/screen_renewal.py) `--run`; expected to take some minutes (it took about an hour). Medians of `U'`, `s` and `Ω` times `k/ε` from the simulation are the only
inputs (pipe r/R 0.3 to 0.7; convex wall 0.2 to 0.6 of its layer, with ε = production). `T/(k/ε)` is set once per series on the flow without rotation, by production = dissipation
on the short-life branch, then kept. Efficiency = shear stress / (`<u_r²>` × shear × `k/ε`), divided by its value without rotation. Two grids.

| Line | Statement N is dead if |
|---|---|
| L1 | model over simulated efficiency ratio is outside 0.74 to 1.35 at any of N 0.25, 0.5, 1, 2 for Re_τ0 1140 or 2000 (the earlier linear screen's line) |
| L2 | `|u_θu_z / u_ru_z|` > 0.5 at N 0.5 or 1 (simulated: 0.07 to 0.37) |
| L3 | `|u_ru_θ / u_ru_z|` > 0.15 at any N up to 2 (the exact mean balance requires nearly 0) |
| L4 | model over simulated efficiency ratio is outside 0.8 to 1.25 on the convex wall at either curvature |

No number may be changed afterwards. If there is no life with production = dissipation, that is also a kill.

**Averages over age (changed 2026-12-22, before any run; nothing else in the script's physics, inputs or lines changed).** The first version stopped at a fixed age and did not test it. Now the oldest age grows by 1.5 until every stress changes by
less than 0.1% of its normal stresses, and is then doubled. Both grids and both ages must agree within 2% of the larger of the value and its line. A non-finite average, one that does not converge, or a disagreement is **no verdict at that point**: never a pass, never a fail.
Statement N is dead if any judged point fails, and has passed only if every judged point holds. Tested on plane shear without rotation and on made-up gradients (`test_screen.py`).
*Corrected on the judge's ruling, before the run:* the first and last age now carry half weight in N's own law (its plane-shear stress was about 2% low); a stress of reversed sign now fails L1 and L4; N is passed as a number
(as text the script stopped at the first read); the efficiencies without rotation are printed.

**Read beside L1 and L4: the starting point is already off.** Without rotation N gives efficiencies of 0.125, 0.119 and 0.126 in the pipe (Re_τ0 500, 1140, 2000) where the simulations have 0.158, 0.146 and 0.148. In the plane channel
it is 8% low (the judge's numbers). L1 and L4 judge only the *change* with rotation or curvature.

**What each outcome says** (the judge's table). Any point without a verdict means no pass. None may be possible at N = 2.

| Control (equal lives) | N | Reading |
|---|---|---|
| holds | holds | the wrong shear explains S-V2-1's stress miss; direction is not needed |
| fails | holds | the life matters; whether its form or its length is unknown |
| holds | fails | N's life law is worse |
| fails | fails | neither the shear nor this life is enough; A2, A3 and locality stay open |

L2 or L3 fails: N is dead for the pipe; which assumption broke is not known.

**Expected, first version** (lowered after S-V2-1 to 35%, 25%, 35%, 20% and 4%; see [v2_two_foundations.md](v2_two_foundations.md)): L2 met (75%), L3 met (55%), L4 met (45%), L1 met (30%); all four about 15%. For aligned eddies alone E4 gives far too little suppression at N = 1
(about 0.9 against 0.51), so L1 rests on the inclined eddies and E5.

## 5. Disclosures and limits

- **To add to the register** (3; paper comparisons made after seeing the pipe numbers, none used to set anything): the pipe's extra loss rate against (i) dephasing over isotropic directions, arctan(x)/x, which gave 0.91, 0.80,
  0.56, 0.25, 0.12 against 0.86, 0.71, 0.51, 0.26, 0.21; (ii) swirl shear `s k/ε`, which orders all five N, N = 4 included, where `2Ω k/ε` does not; (iii) E4 at N = 1, too weak. S-RENEW would add 6: two life laws on
  pipe, convex wall and plane channel.
- **The screen is not blind.** Its simulated numbers are in earlier reports, which I read. Statement N's direction-dependent life was adopted after no-go 1 killed equal
  lives, on a calibration flow; it follows from E2 and adds no constant.
- **Seen in pages I had to read:** errors of older versions and reference models on free-shear and several wall rows (SPEC section 9), and simulated friction values of
  curved, rotating, pipe and Couette points. No closed file was opened.
- **Not checked:** E1, E2, E6 and E7 are standard and were not re-verified by script; the flow-class table is argument; the screen has no second code and no finer grid than the two it uses.
- **Local form.** The screen treats the turbulence as homogeneous and inviscid, with constant births. A pass would not make a version.
