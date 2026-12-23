# Conditions a 1-D rule can be checked against, and what each version 2 idea broke

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** paper, 2026-12-22, **Judge on 578852f0: UNSOUND AS WRITTEN;** algebra right, answers 1 to 3 claimed more than it gives. This is the corrected text, not judged again. No flow solved, no new reading of data, no score opened. Algebra: `validation/turbmom_v2_class_limit.py` / `.log`. R = 2 Omega/S; R > 0 is the stabilised side; R = -1 is zero absolute vorticity.
Grades: **X** exact, **M** measured, **O** our reading.

## Answer
1. **What the algebra shows.** For homogeneous pressure-strain models linear in b with fixed constants, g3 = 0.8 and the exact symmetries, no plain-shear state within the range of seven sources gives an equilibrium with finite eps/(S k) at zero absolute vorticity (R = -1). The formulas are exact; the search over the range is numerical.
2. **Separately:** in models linear in b, matching plain shear keeps the rapid term's share of the pipe's source at N = 1 below 0.655. The published elliptic pair, off the symmetry line, does reach R = -1, with a share of 0.20.
3. **What this does not show:** that a refit can't repair the rotating pipe. How large the share has to be is our own reading, with transport left out. Nothing follows for the pipe rows.
4. **For rotation, still open:** terms quadratic in the stress, and carrying more than the stress. Neither gives rolls. Letting P/eps vary with rotation doesn't change the 0.655.
5. **What is known and what isn't:** that such models have a closed-form window is published (1989, 1991), and our formula returns the published ends to four digits. Eliminating the constants with measured plain shear, and the pipe bound, were not found. The likeliest source for the pipe is unread: no open copy.
6. **By rows, supply across the layer is the largest single ingredient that has a form:** it decides 15 rows and is needed in up to 37 more (section 5). It is what transport equations do already, so it separates us from version 1, not from the standard models.
7. **Recommendation: none of the rotation ideas as version 2.** The limit in answer 1 can be reported with its scope. The pipe part must not be called new before Speziale, Younis & Berger 2000 has been read.

## 1. What each idea broke

| Idea | Assumption that broke, or is in doubt | Evidence | How strong (judge) |
|---|---|---|---|
| **S-V2-1:** exact linear operator, equal lives | one of: isotropic start or return, one lifetime blind to rotation, local homogeneity; and "zero azimuthal stress sets the swirl" | swirl exponent 2.5 to 3.4 against 2.0 to 1.9; stress 0.67 and 0.36 of the data at N 0.5 and 1 | UPHELD WITH LIMITS: this package only |
| **S-V2-3:** the same in a real pipe | none named. The pipe **without rotation** depends on an unexplained choice, how the forcing varies over the radius | u_r u_z over r must be constant. Its spread: uniform forcing 3.3 to 3.7, wall distance 1.39 to 1.56, local dissipation 1.28 to 1.42 (allowed 1.5). All three had to hold | closed, undecided; nothing said about rotation |
| **S-RENEW:** lives depend on direction | equal lives fail at N = 1 even with the simulated swirl. The direction law itself is contradicted by older blind tests (HOM12, strong curvature) | control 0.66 and 0.68; the law holds to N = 1, no verdict at N = 2 | undecided; lines judged beforehand |
| **S-ROLL:** rolls added on curved walls | that rolls repair both walls | the concave wall can be repaired; the convex error stays (8.1 to 8.2%, 3.3 to 3.8%) | killed by its line, narrowly. I found no judge report |
| **Triads:** slow term from history | none; not tested | the test could not decide | exact part SOUND WITH LIMITS; test NOT TESTABLE |
| **B, structure:** rapid pressure from the eddies' shape | that an exact closed expression in tensors exists | 27 numbers needed, 18 carried | stop earned; count SOUND WITH LIMITS. It is a published model |
| **A:** stress transport from the calibration list | that better-founded constants help rotation | no reason found | SOUND WITH LIMITS |
| **A with the size-dependent pair** | rapid term linear in b with exact symmetries, and the size term giving the rotation range | window -0.68 to +0.10; HOM14 +27% | UPHELD WITH LIMITS: closed for these data, not for the class |
| **C:** forced linear dynamics across the layer | that linear dynamics can say why Couette has stronger rolls | the rolls get nothing from the mean flow; k and eps were put in from data | NOT TESTABLE, don't run |

**Common to all nine:** the ones that keep the stress as the only state fail in rotation; the ones that carry direction fail or stall on the nonlinear part. None supplies rolls.

## 2. Necessary conditions
Each can be checked in minutes with the numbers given. Passing them all is not sufficient: walls and friction are not in them.

| # | Condition | Number | Grade |
|---|---|---|---|
| 1 | **Plain shear.** Steady b_11, b_22, b_12 | mean +0.212, -0.157, -0.156; between sources ±0.049, ±0.035, ±0.010; P/eps 1.28 to 1.84. Seven sources, `screen_route_a.md` | M |
| 2 | **Turbulence survives at R = -1** | rotating shear, simulated: energy 4.4 times its start at St 14 | growth to St 14: M (one paper, two runs, low Reynolds number). A lasting equilibrium: **O** |
| 3 | **Upper end of the window** | below R = +1/2: there the energy falls to 0.60 by St 8. "At least +0.35" was our screen's line, not a measurement | M for the first, O for +0.35 |
| 4 | **Rotating pipe, N = 1:** share of the source (2 Omega + A) u_r u_z that the pressure cancels | 0.95 to 1.05 for the **total** pressure term | O: from a local balance with transport left out. **Unproven, not refuted** ([judge](../judge/v2_p1_carrier.md), 2026-12-23): transport was never measured there. Integrated from axis to wall, with a Rotta-type slow term and estimated dissipation, the rapid share needed is 0.89 to 1.11 at Re_b 19000 and 0.74 to 1.26 at 5300 (screen-grade). No verdict may rest on the local form |
| 5 | the same: u_theta u_z over u_r u_z | 0.07 to 0.35 at N 0.5 and 1; 0.67 and 1.65 at N 3 (Re_b 19000 and 5300) | M. Corrected 2026-12-23: nothing was measured at N 0.25, 2 or 4. A homogeneous run can't be scored against it, transport is left out |
| 6 | **Swirl:** u_r u_theta over u_r u_z | near zero (viscous only) | X |
| 7 | **HOM14** (strain with rotation), rms error of the stresses over q² | better than 0.066, the published elliptic model | M; its files state no uncertainty |
| 8 | **Contraction with rotation** (HOM12) | exit effect +0.037, +0.039 in uu/q². **Exactly zero in any model whose only state is the stress, unless a coefficient depends on rotation** | M; the zero is X |
| 9 | **Pipe without rotation:** u_r u_z proportional to r, at the right level | exact; level within the simulation's | X; M |
| 10 | **Log layer:** stress and dissipation scale on y; no constant may carry a Reynolds number | pressure-strain -4/3, +2/3, +2/3 of eps | X under two stated assumptions; approached at Re_tau 2000 |
| 11 | **Rolls:** a streamwise-constant roll gets nothing from the mean flow. The stresses must do positive work on it | linear models: none. Eddy viscosity: always negative work | X (rolls page: `ideas/v2_rolls.md`, branch `claude/b1d-v2-rival`) |
| 12 | **Moving walls:** ww higher in Couette than in the channel at equal y/h | +0.8 u_tau² at y/h 0.1, three pairs. Identical streamwise-constant rolls can't give it | M. **Seen before it was written.** [v2_couette_bound.md](../ideas/v2_couette_bound.md) |
| 13 | **Equal lives and isotropic rebirth** can't be used | -uv/k at most 0.281; needed 0.28 to 0.33 | X for that class |
| 14 | **Pipe against channel at equal stress:** mixing length over y⁺ 5 to 40 near Re_τ 181 | 4 to 8% shorter in the pipe. A rule with one solution that uses only wall distance, viscosity, half-width, stress and wall-normal derivatives of U can't be exact in both | M, X for the consequence ([audit](../judge/v2_low_re_audit.md)); shown at that Re_τ only, and such a rule may still pass a row. The pipe's fall matches a channel's at a Re_τ about 1.1 to 1.35 times lower: more than the stress slope alone would give (one pair of nine disagrees), less than the pressure gradient alone. Which part of the geometry acts isn't shown; a rule using both slope and pressure gradient isn't excluded |
| 15 | **Constant-stress layer:** mixing length above κy at y⁺ 60 to 100 | by 5 to 8% with κ 0.401; the size depends on κ. No damping factor of at most 1 gives it | M (same audit) |
| 16 | **No low-Reynolds-number fall in plane Couette flow:** mixing length over y⁺ 5 to 15, Re_τ 93 to 260 | none (0.01 to 0.03 longer than the reference); about 0.2 to 0.35 shorter in ln for the channel at Re_τ 109 to 150. A factor of y⁺ and Re_τ, or y/h, used alone is excluded. A stress that falls across the layer, or what comes with it, is needed | M, three groups (same audit). Which part acts is not shown |

**A check on proposals, not a physical condition** ([judge](../judge/v2_identifiability_ratio.md), 2026-12-23; wording by the judge):
> *Identifiability (X; boundary layer and wake to thin-layer order, wake axis excepted).* Every sheared flow on the calibration list has the mean gradient of plain shear. A term, or a coefficient's departure from its plain-shear value, that vanishes for that gradient is not set by the list. Constants that act in plain shear are constrained by it, and with the form they predict rotation. The list does not test that form away from plain shear.

It doesn't reopen a refused fit or SPEC's second exception. Not new.

## 3. What plain shear fixes in models linear in the stress
**Class.** phi = -(g1 eps + g1\* P) b + k [(0.8 - g3\*|b|) S + g4 (bS + Sb - 2/3 tr) + g5 (bW^T + Wb^T)], constants the same in every flow, homogeneous turbulence, production over dissipation P/eps the same in every equilibrium. **Fixed: g3 = 0.8. Assumed: l > 0** (l defined below). S = 1 below.

**Steady stresses.** Write D = b_11 - b_22, E = b_11 + b_22, and

    l = [g1 + g1* P/eps + 2(P/eps - 1)] / (P/eps),   m = (2 - g5/2)(1 + R) - 1,   e = g4/2 - 1

The four balances then reduce to

    D = 2m/l,    E = -(2/3) e/l,    2 l b_12² = 4/15 + g3*|b|/2 - (2/l)(m² - e²/3)

**Window.** b_12 vanishes at m = ±M. With s the size of b there (s² = 2M²/l² + 3E²/2),

    M² = e²/3 + (l/2)(4/15 + g3* s/2),        ends at R = -1 + (1 ± M)/(2 - g5/2)

**So an equilibrium with finite eps/(S k) exists up to R = -1 if and only if M ≥ 1.** Outside the window there is none. *That is not the same as decay:* with a standard dissipation equation energy can still grow a little beyond it. Growth ends where P/eps = 1; for the published pair that is -1.07 to +0.18 instead of -1.04 to +0.15. (Holds for g5 < 4 and g3\* < 4√2; all cases below are inside.)

**Plain shear (R = 0) turned around.** Three measured numbers fix all but one:

    g5 = 2 - l D,    g4 = 2 - 3 l E,    g3* = (2/|b|)(l Q - 4/15),    Q = D²/2 - 3E²/2 + 2 b_12²

P/eps has dropped out. Every constant left in the class acts through the single number l.

**T1. With the exact symmetries** (g4 = 24/7 - 9/7 g5) even l is fixed: l = 8/(9D + 21E). The window then follows from plain shear alone.
- Mean of the sources: M = 0.43, window **-0.57 to +0.08**.
- **"The sources' range" means all three normal stresses,** b_33 included: -0.094 to -0.039. There **M ≤ 0.51,** so no end lies below -0.63 or above +0.13, and no state in it has admissible constants (g3\* ≥ 0).
- *Corrected after the judge's question.* The first version gave M ≤ 0.63. It had kept only b_33 ≤ 0 and didn't say so. With b_11 and b_22 in range and b_33 left free, M reaches 0.89.
- **What it takes to reach R = -1:** a smaller b_11 - b_22, a b_33 nearer zero or above, or both.
  - At the mean |b_12|: with b_33 = 0 it takes b_11 - b_22 ≤ 0.155; with b_33 = -0.020, ≤ 0.099. The sources have 0.285 to 0.544.
  - The nearest state is b_11 0.087, b_22 -0.083, b_12 -0.181, b_33 -0.004. No component is more than 2.6 standard deviations from the mean of the sources.
- With |b_12| raised to the most a real velocity field allows, M reaches 0.81 with b_33 in range and 1.06 with b_33 free.
- To reach R = -1 at the measured normal stresses, |b_12| would have to be 0.53. The most that real velocities allow there is 0.31. Over the range the need is at least 1.27 times what is possible.
- *So for normal stresses in the measured range no realisable |b_12| is enough* (numerical search).

**The judge's states** (exact symmetries, pair free; `validation/turbmom_v2_class_limit_states.py` / `.log`). Formula and full equations agree on all three:

| b_11, b_22, b_12 | b_33 (sources -0.055 ± 0.020) | M | window | pipe share |
|---|---|---|---|---|
| 0.154, -0.227, -0.156 | **+0.073,** 6.4 sd off | 1.04 | -1.02 to +0.13 | 0.32 |
| 0.089, -0.121, -0.167 | **+0.032,** 4.3 sd off | 1.30 | -1.17 to +0.36 | 0.36 |
| 0.088, -0.098, -0.172 | **+0.010,** 3.2 sd off | 1.07 | -1.05 to +0.37 | 0.41 |

*Same class, same equations.* In b_11, b_22, b_12 alone the first state looks close (0.27 sd). But b_33 = -(b_11 + b_22) is measured too and varies little between sources.
**So T1 rests on two measured facts:** b_33 is negative, and b_11 - b_22 is at least 0.285. *Withdrawn:* "it takes b_33 above zero" and "it rests on one measured fact". I had varied b_33 alone.
*"sd" is scatter between sources, not confidence:* three of the seven come from one paper.

**T2. Without the symmetries** (g4, g5 free, slow term linear in b), l is free:

| Keeping plain shear | Mean of the sources | Seven sources |
|---|---|---|
| R = -1 needs l of at least | 4.14 | 3.2 to 4.9 |
| upper end of the window at that l | +0.13 | +0.07 to +0.18 |
| upper end, best over all l with g5 ≥ 0 | +0.15 | +0.07 to +0.22; over their whole range up to +0.27 |
| upper end, any g5 | **+0.31** | +0.14 to +0.44 |

I know of no reason that forbids g5 < 0, so the last row is the limit. The published elliptic pair sits at l = 4.54, close to the least l that reaches R = -1.

**T3. The pipe.** At N = 1 the cancelled share is g5/4 + 0.31 g4/4, A included, with u_r u_theta = 0. In terms of plain shear:

    share = 0.655 - l (0.25 D + 0.23 E)

- **Below 0.655 for every member of the class,** since l > 0. *Not shown for published SSG,* whose slow term also has a part quadratic in b.
- **It falls as l grows, while the window needs l to grow.** With R = -1 kept it is at most 0.28 over the sources' range (0.33 with b_33 left free); 0.22 at the mean; 0.20 published.
- *Whether that is too little is open.* Condition 4, "about 1", is our reading with transport left out. If it holds, conditions 1, 2 and 4 exclude each other here. **T3 is no limit on the pipe rows.**

**What is proven and what is not.** The formulas are algebra; the maxima over the sources' range are numerical, from grids; the judge's continuous optimiser gives the same. Checks: the plain-shear balance closes to 1e-16; 48 of 48 time marches of an independent script keep turbulence just inside the predicted ends and lose it just outside; the published
model's recorded window, -1.04 to +0.15, comes back exactly.
**Published form.** Speziale & Mac Giolla Mhuiris 1989 (report ICASE 88-27, pages 14 to 18 read): for the simplified LRR model, equilibrium for Omega/S between -0.0904 and 0.3761. Our formula with their constants: **-0.0904 and 0.3761.** (Omega/S = -R/2, so R = -1 is their +0.5.)

| Statement | Status (prior-art check, 2026-12-22) |
|---|---|
| closed-form window for given constants | **known:** the same paper; Speziale, Sarkar & Gatski 1991, with SSG at -0.09 to 0.53 and LRR at -0.09 to 0.37 (*reported by the prior-art check, not read by me*) |
| M for arbitrary constants of this class | **known:** Speziale, Abid & Blaisdell 1996 (ICASE report, read), eq. 23, for strain with rotation. Its numerator squared is our 4M² (checked by hand). The term quadratic in b is dropped there too, "since it is small" |
| plain shear fixes the window: constants eliminated for the measured state, one number left | not found |
| T1: with exact symmetries no refit reaches R = -1 | **known for LRR's own constants** (the same report, p. 4: "premature restabilization" at Omega/S 0.38). As a limit on every refit: not found |
| T2: limits without the symmetries | not found. The same page says that SSG chose C5 = 0.40, which puts the end at 0.53 |
| T3, the pipe bound | **undecided.** Not in the 1996 report, which has no pipe. Speziale, Younis & Berger 2000 is **not read:** no open copy. Its abstract says that second-order closures describe the axial and the swirl velocity "fairly well", quadratic pressure models best. It gives no number for u_theta u_z. That sits uneasily with T3 and must be read |

**What the 1996 report adds:**
- *HOM14 (rotation twice the strain) is a known failure of all such models:* they lose the turbulence before that ratio, whereas exact linear theory is unstable at every finite ratio (p. 6). So condition 7 compares models that all fail in kind.
- *Shear with rotation:* linear theory is unstable for R between -1 and 0 (p. 8). The nonlinear range should be "somewhat broader" (p. 4). That supports condition 2 at the edge, and gives no support for +0.35.
- *A warning for structure tensors:* the authors doubt that any one-point closure can agree with linear theory in all flows (p. 10).

**Scope.** T1 to T3 hold for constant g's, with only two dependences: g1\* on P/eps and g3\* on |b|. The published pair of the elliptic model passes R = -1 *inside* this class: it is in T2, not T1. **Published SSG itself is outside:** its slow term has a part quadratic in b. Coefficients that depend on anything else are not covered.
**Correction to an earlier number.** The routine behind the "0 of 579" scan can miss equilibria with large |b|. T1 replaces that scan; within the sources' range it gives the same answer.

**Other exclusions on record:** eddy viscosity with rolls (11); an eddy viscosity where zero stress and zero gradient separate; equal lives with plain shear (13); stress as the only state, with coefficients blind to rotation, and HOM12's rotation effect (8).

## 4. Still open, by class

| Class | On paper today | Cheapest check | Cost | Odds: conditions 1 to 7 / full pass |
|---|---|---|---|---|
| **P/eps falling with rotation** | **no help for the pipe:** 0.655 comes from plain shear alone, whatever P/eps does under rotation. (The tighter 0.28 does assume one P/eps.) Window: on the symmetric line, at the mean, it *shrinks* as P/eps falls; for the published pair the upper end reaches +0.33 only at P/eps 0.25, where turbulence is dying | none needed for the pipe | - | 0 for condition 4 / 0 |
| **Terms quadratic in b** | the formulas above no longer hold; with symmetry and realisability kept, few numbers are free. Published forms come first: Fu, Launder & Tselepidakis; Craft & Launder; Ristorcelli, Lumley & Abid; Johansson & Hallbäck (*all from memory*) | the three numbers of T1 to T3 with their published constants | papers first (done 2026-12-23: Fu-Launder-Tselepidakis and Ristorcelli-Lumley-Abid are open in full; the first has growing turbulence at zero rotation and at a quarter, and decays at zero absolute vorticity; in the rotating pipe both did worse than SSG in swirl; the second was run in the rotating channel, but with a rotation term in the dissipation equation adjusted for that flow, [report](../prior_art_reports/nonlinear_pressure_strain_before.md)); computing in minutes | 12% / under 1%. HOM12 (8) stays out of reach unless a coefficient depends on rotation |
| **A second transported quantity** (structure tensors) | not touched by T1 to T3. Eddies long along the pipe cancel the source to within 4 to 16%. 9 of 27 numbers still have to be closed | the published structure model: conditions 1, 2, 3, 7 in homogeneous flow. Its pipe is on record: swirl 0.35 against 0.27, energy 20% high | a day, equations from the papers | 15% / under 2% |
| **A solved roll amplitude** | rolls only; does nothing for the pipe or the stable wall | ROLL-W, on the rolls page (`ideas/v2_rolls.md`, branch `claude/b1d-v2-rival`) | minutes to an hour | its author: 8% for the check, 3% for the 24 rows |

**No class covers all groups.** Rotation needs one of the middle two, moving walls the last, rough walls (13 rows) none of them. A full pass needs at least two new parts at once.

## 5. Coverage: which ingredient does each group of rows need?
**Edition 2 of the benchmark: 117 scored rows.** Counts from the labels in its `rows.json` and `rows_f7_f5t.json` (flow, quantity, case name). Against edition 1 two Corenflos rows of Couette type are set aside; they were counted under rolls. No target or score was looked at. **"Needs" is what the flow contains, not what our rule misses.** Each row stands once, under its deciding ingredient.

| Group | Rows | Deciding ingredient | Condition (section 2) | Also needs | Could an open class meet it? |
|---|---|---|---|---|---|
| channel 5, pipe 12 | 17 | plain wall flow | 1, 9, 10 | - | all, after calibration; none improves it |
| annulus | 12 | wall curvature | none on the map yet | **supply** in 10: unequal walls (radius ratio 0.024 to 0.5). The 2 at 0.99 are nearly a plane channel | not by T1-type changes. Exact in the geometry; the near-wall length is open |
| Couette-Poiseuille, stress falls to zero or changes sign | 15 | **supply across the layer** | none on the map yet | far wall without its own friction scale (7); weak moving wall (8) | **any class that transports energy or stress** (below) |
| plane Couette 6; Couette-Poiseuille, undecided 1 | 7 | rolls | 11, 12 | - | roll amplitude only |
| rotating plane channel | 12 | rotation response | 2, 3, 7 | supply: zero stress is off centre | linear class: as far as T2 allows. Quadratic; structure |
| rotating pipe | 5 | swirl with azimuthal shear | 4, 5, 6 | - | linear class: its share is limited (T3); whether that is enough is open. Structure: perhaps. Quadratic or cubic: two published cubic models (Fu-Launder-Tselepidakis; Ristorcelli-Lumley-Abid) were run and failed at Re 20000, with the wall treatment and dissipation model used there ([report](../prior_art_reports/nonlinear_pressure_strain_before.md)); other forms unknown |
| curved channel | 10 | streamline curvature | 2, 3 by analogy only | supply; rolls on the concave wall | as for rotation, but one local factor served neither both walls nor the pipe |
| injection and suction | 2 | stated elsewhere | - | - | - |
| rough walls: pipe 5, channel 8 | 13 | roughness | none on the map | - | **none** |
| supersonic channel 4, pipe 3 | 7 | mean density, heat flux | none on the map | - | none adds anything; carried over from the plain flow |
| open channel | 6 | free surface | none on the map | - | none. Stress models need a blocking term; eddy viscosity needs nothing if a symmetry plane is good enough |
| sink flow | 6 | acceleration | none on the map | laminar-like layer at the strongest acceleration | stress transport has the normal strain exactly |
| jets, wake, mixing layer | 5 | free shear | 1 | supply at the edges | none is aimed at it |
| **Sum** | **117** | | | | |

**Which one ingredient carries the most rows?**

| Ingredient | Deciding | Also needed in | Is there a form today? |
|---|---|---|---|
| **supply across the layer** | 15 | 10 annulus, 12 rotating, 10 curved, 5 free shear: **37 more** | **yes, published:** a transport equation for energy or stress carries it by diffusion |
| response to rotation and curvature, as one ingredient | 27 | - | **no.** Three mechanisms on the record (12, 5, 10), no single form has served two of them |
| roughness | 13 | - | separate line |
| rolls | 6 or 7 | 10 curved, in part | no |

- **Supply across the layer.** It is the only ingredient that is needed in more than one family *and* has a form. 25 rows have unequal walls without rotation or curvature of the stream (15 + 10).
- **It is not a new idea.** S-A, k-omega and SST transport something already, and so do all stress models. A rule with a length alone, like version 1, is the one without it. **So supply separates version 1 from the standard models, not a new rule from them.** Whether plain diffusion is *enough* in these rows, their scores will say; I haven't looked.
- **T1 to T3 don't touch it.** They speak of homogeneous turbulence, where diffusion vanishes. A model of that class can still carry these 25 rows.
- **It doesn't replace anything else:** no rolls, no swirl, no roughness.
- *A gap in this map:* supply has no necessary condition with a number yet. That is for `ideas/v2_supply.md`. A fair one would come from a layer without mean shear, or from one-sided stress, not from these rows.

*Not verified:* whether any rough-channel row has one smooth wall. No row is labelled so, and the files I searched don't say. The split of the 18 Couette-Poiseuille rows is the other helper's (`ideas/v2_rolls.md`, section 9). "Supply" for rotating, curved and free-shear rows is my reading from where the stress vanishes, not a measured need.

## 6. Recommendation
**For rotation: none as version 2.** For the 25 rows with unequal walls, wait for the supply page and the reference scores (section 5): that is where one ingredient carries the most rows.
- What can be reported is answer 1, with its scope, and answer 2 beside it. Not more.
- **Before T3 is called new:** Speziale, Younis & Berger 2000 must be read; it is on the wanted list. The window formula is known (section 3) and must be cited as such.
- **If one route has to be kept alive:** the second transported quantity, as the published model and as a yardstick, not as ours. It is the only class that is both open and has a mechanism for the pipe.

## Limits
- Homogeneous turbulence. Near walls the published models change the pressure term; T1 to T3 say nothing there.
- T3 depends on condition 4, which is our reading: transport is left out, and the 0.31 for A's share holds at N = 1.
- Condition 2 rests on one low-Reynolds-number paper, two runs to St 14. A longer run might show it decaying.
- An upper end of +0.35 is not a measured need, and T2 allows up to +0.31 at the mean. It doesn't explain the stable wall's -31%.
- **T1 is sensitive to b_33 and to b_11 - b_22 in plain shear.** The seven sources state no uncertainty, and three are one paper. A source with b_11 - b_22 near 0.15 and b_33 near zero would undo it.
- Plain shear is treated as steady; the stresses drift a little in some sources.
- Strengths in section 1 come from the pages and the coordinator's messages; the judge's files are on another branch.
- All data named here were seen before.
