# A source for the large rolls of moving-wall flow

**Status: judged at 622f407: budget and scaling argument sound; the test ROLL-W NOT TESTABLE as written and not run.** Corrected below on the judge's findings; sections 8 and 9 are later and not judged.

2026-12-22. Paper only: no flow solved, no simulation profile read, nothing compared. Algebra on made-up fields: [rolls_check.py](v2_rival_scripts/rolls_check.py) (B1 to B4).

## 0. Answer

- **Exact:** in a steady state the stresses must do *positive* work on the rolls, in the channel as in Couette flow. An eddy viscosity can only do negative work.
- **The simplest law with the right sign** makes the cross-plane normal stress *smaller along the gradient of the streamwise velocity* than across it. It feeds rolls without a flow switch.
- **The obstacle:** in a log layer such a law has no preferred size. Either no roll grows there, or rolls grow at every height, fastest at the smallest. Rolls in Couette flow without rolls in the channel's log layer need a
  coefficient inside a **window**. Committed results show that the window exists for one form of law (QCR, at 0.3). That D81 and the channel's own stresses lie above it is **not shown** (section 3).
- **So D81's channel run was voided by numerics, but its channel rolls are physics of its law,** as its own stability result shows.
- **One-dimensional amplitude:** possible as a truncation (one spanwise wavenumber), not exactly.
- **Rolls matter for about 8 of the 24 moving-wall rows, not 24** (section 9). So this route can't give the 24 rows by itself.
- **The law is old:** Speziale's quadratic stress law, or QCR. Its sign is taken from simulations and its constant is calibrated.

## 1. The exact budget

Average along the stream (and over time, if steady): `U(y) + u(y,z)`, rolls `v, w` with `v_y + w_z = 0`. The stresses `vv, ww, vw` are those of everything that varies along the stream.

    streamwise vorticity:  D(w_y - v_z)/Dt = d²(vv - ww)/dy dz + (d²/dz² - d²/dy²) vw + ν∇²(w_y - v_z)
    roll energy:           dE/dt = W - ν<(w_y - v_z)²>,     W = <(vv - ww) v_y + vw (v_z + w_y)>
    streak:                Du/Dt = -v U' + (stresses and viscosity)

- **The mean flow is absent from the roll budget.** It is the same in channel and Couette flow; they differ only in the streaks the rolls lift.
- **Required sign: `W > 0`,** equal to the viscous loss. This is exact for the average along the stream taken first and in time second. Rolls of finite length can also gain `v, w` through pressure, so the sign doesn't identify the source. Only the part of the stresses that varies across the span counts: `vv` must exceed `ww` where the roll stretches in `y`.
- An eddy viscosity gives `W = -ν_t <(w_y - v_z)²>`, always negative.

**What simulations say.** *Corrected the same day:* the first version said no value of `W` was published. One is, for Couette flow (Kawata & Tsukahara 2021, section 8): positive, about 5% of the energy the mean flow gives the uniform streaks. None found for the channel.
The other sources, as first read:

| Source | Finding | Bears on |
|---|---|---|
| Chiarini et al. 2021, Couette at low Re (parts read) | `w²` passes from small near-wall eddies to the large rolls (an inverse cascade); pressure also turns streak energy into cross-plane energy | small scales feed rolls |
| Kawata & Tsukahara, as cited there and in their 2022 paper (parts read) | for `u²` the inverse transfer seen across the span is absent along the stream, and survives in narrow boxes without outer structures; they suggest the self-sustaining cycle | large waves feed rolls |
| Rawat et al. 2015 (parts read) | large Couette motions survive when the small scales are replaced by a purely dissipative model | large waves feed rolls; small scales are not needed |
| Kawata & Alfredsson 2018 (summary only) | shear stress moves from small to large scales | feeds streaks |

Pressure can't feed a motion that is exactly uniform along the stream (`<p u_x> = 0`). So the pressure route means finite length: wavy streaks breaking down into rolls (Waleffe's cycle).

**Consequence** (taken further in section 8). `W > 0` is exact. If Rawat's reading holds, a law for *small-scale* stresses imitates the wrong donor. It could still give the right number, without being the right physics.

## 2. D81: numerics or physics?

**Rule and numbers.** The stress is the second-order rapid-distortion series on Baumert's k-ω closure. Fitted: none. Chosen: 14, among them the link that sets the time scale, the truncation and the closure's constants. In the
cross-plane it reduces to `b_ij = -(4/35) t² g_i g_j`, `g` the gradient of `u`, `t = 15/(4ω)` (B4). This is the law of section 3.

| Question | Answer | Evidence |
|---|---|---|
| Why was the channel row void? | **Numerics.** `k` was clipped at the first node off the wall by one global smoothing width; one job was also stopped early | diagnosis report; a row-wise width gives no clips |
| Are its channel rolls numerical? | **No, on the evidence there is.** The linear test K2a doesn't use that option. It gives growth of 1.26 and 1.25 `u_τ/h` on two grids, at a spanwise period of 0.31 h | D81 section 8 |
| What does the fitted quadratic law (coefficient 0.3) do? | grows in Couette, decays in the channel | the same table |
| Is Couette certified? | no: every job is inside its band, but K2c and K2d both ended with no verdict | D81 sections 10.5, 10.7 |

**What would settle the channel:** a rerun with the row-wise width and time-step refinement. Section 3 says what to expect: rolls at every height. I would not pay for it before the window test of section 5, which asks the same question in minutes.

## 3. The smallest law

**This is an old law:** the quadratic class of Speziale (1987), or QCR (Spalart 2000). Nothing in its form is new here.

**Form.** `vv, ww, vw` = isotropic part `- A g_i g_j`, `A > 0`. In plain shear this is `ww - vv = A U'² = Δ > 0`, the sign simulations have.

**Why it feeds rolls (B2).** A roll lifts a streak, the streak tilts `g`, and the tilted stress pushes the roll on. For a roll of height `H` between free-slip planes, uniform `ν_t`, `q = π/H`, spanwise wavenumber `β` (B3):

| Source | Rolls grow if | Best `β` |
|---|---|---|
| quadratic law, `A` fixed | `Δ/ν_t² > (β²+q²)²/β²`, at least `4q²` | `q` |
| QCR-like, `Δ` proportional to the size of `g` | `Δ/ν_t² > (β²+q²)³/β⁴`, at least `6.75 q²` | `1.41 q` |
| concave wall, `N = -2(U/r)(dU/dr + U/r)` | `N/ν_t² > (β²+q²)³/β²`, at least `6.75 q⁴` | `0.71 q` |

The quadratic and curvature sources add in one equation: `N + Δ(β²+q²)` against `ν_t²(β²+q²)³/β²`. No flow is named.
On curved walls this source adds roll growth on *both* sides, so it doesn't repair the convex-wall error that killed S-ROLL.

**Couette against channel.** With `Δ = aτ` the measure is `a τ H²/ν_t²`. A Couette roll has twice the height and constant `τ`; its `ν_t` in the core is larger too, so much of the advantage cancels. The separation is not strong by itself.

**No-go (scaling argument).** Let `ν_t` be proportional to `u_τ y` and `Δ = aτ` with constant `a`. In a log layer the linear problem then has no length of its own. If a roll grows at one height, its copies grow at every height at rate
`u_τ/y` times one number. So there is a critical `a_log`, set by κ and the form of the law:
- `a > a_log`: rolls everywhere in every log layer, channel and pipe included, smallest fastest;
- `a_C < a < a_log`: rolls in Couette flow only. `a_C` is Couette's own threshold;
- if `a_C ≥ a_log`, no constant works.

*Limits:* background without rolls, long log layer, `a` constant.

**Where known values lie.** QCR's 0.3 is inside its window: K2a found rolls growing in Couette flow and none in the channel. *Withdrawn:* that D81 and the channel's stresses lie above the window. D81 is of the quadratic form, which has another
threshold, so its value can't be placed on the QCR scale. On that scale the channel at Re_τ 2000 gives 0.53 at y⁺ 100 but 0.25 at y/h 0.3, median 0.32 (the judge's reading). So the channel doesn't kill the law on paper. But the coefficient varies
twofold across the layer: **it isn't a constant.**

*Another reading:* real log layers do hold self-sustaining motions at every height. Then `a > a_log` is right, and those rolls are already inside `ν_t`: the law would count them twice.

**Can the amplitude be solved in 1-D?** As a truncation, yes:
- `U(y)`, one streak `u(y)cos βz`, one roll `v(y)cos βz`: ODEs of order 2, 2 and 4. The mean carries `ν_t U' - uv/2`.
- *Amplitude:* the smallest for which no `β` grows about the resulting mean. *Wavenumber:* the `β` that is neutral there, so growth and its slope in `β` are both zero. That is a boundary-value problem of twice the size, with no scan left in it.
- Below threshold the amplitude is zero by the same rule: no switch.

*Status under the rules:* allowed by the letter of SPEC section 2 only if the truncated equations **are** the rule. If they stand in for a tensor law, they conflict with R11. The neutral-stability amplitude is a **second assumption**, not counted before, of a kind that has failed here.

*Not exact:* roll-on-roll terms and higher harmonics are dropped, the background `ν_t` is frozen, and D81's rolls were unsteady. SPEC section 2 needs a ruling. The state without rolls always solves the equations too, so the two-start test needs one as well.
*Against it:* marginal states have failed here before (ledger #105, #106; screen S-A: simulated curved means are far from neutral).

**New constants:** one (`a`), plus the amplitude assumption.

## 4. Closest published work

| Work | Relation |
|---|---|
| Spalart, Garbaruk & Strelets 2014; Coleman et al. 2014 | this source, fitted (0.3), full cross-plane solve. An algebraic stress model did *not* give rolls. The drag depends on a period chosen by hand. No channel test |
| D81, this repository | the same source with coefficients from theory |
| Rawat et al. 2015; Waleffe 1997 | the rival source: wavy streaks |
| Herring 1963 | one-wavenumber mean-field amplitude, for convection |

Not found in the earlier reports or two searches now: the window argument, or a roll amplitude solved by ODEs in y for Couette flow. Shallow; no novelty claimed.

## 5. The test ROLL-W: not testable as written, withdrawn

*The judge:* R3 depends on the height chosen; R1 doesn't test the no-go; the wavenumber range is missing (K2a stopped at 30, D81 peaked at 20); the thresholds depend on D81's host model; growth says nothing about drag. The text below is kept as the record.

**Question.** Is there one coefficient that gives rolls in Couette flow, none in a channel, and is it a value the channel's stresses allow?

**Computation.** D81's committed stability code and base flows (no simulation data), for both forms of law. Find by bisection the coefficient at which the largest growth rate over `β` is zero: `a_C` in Couette at Re_τ 700 and 1400,
`a_ch` in the channel at 1400 and 3000. Two grids. None of these is a row (checked by row name). The control repeats K2a at its own Reynolds numbers (Couette 500, channel 2000), which lie within 2% of rows; it adds no new comparison.

| Line | Fails if | Margin |
|---|---|---|
| R0 control | K2a's six signs of growth are not returned | exact |
| R1 one size-free limit | `a_ch` at 3000 differs from 1400 by more than 15% | tests the no-go itself |
| R2 window | `a_ch/a_C < 1.5` at Re_τ 1400 | a narrower window means tuning |
| R3 allowed value | the channel's coefficient, median over y⁺ 100 to y/h 0.3 from the committed channel simulation at 2000, lies outside the window, or within 10% of its edge | the only line that reads data |

- **Killed** if R2 or R3 fails for both forms. **No verdict** if R0 fails or the grids differ by more than 2%. If only R1 fails, the scaling argument is wrong and is withdrawn.
- **If it survives:** solve the one-wavenumber amplitude and compare it with this repository's own full solves (drag change within 1.5 points, roll strength within 25%) before any flow data.
- **Cost:** minutes of computing, perhaps an hour if the eigenvalue solves are slow; not timed. Screens to register: 8 (two forms, four flows).
- **My odds:** R1 holds 80%, R2 50%, R3 15%. All: about 8%.

**What it can't show:** the drag, or that small scales are the true donor. For the donor see section 8.

## 6. If it fails

The remaining source is the wavy-streak cycle: rolls fed by motions with a finite streamwise length. It needs at least one wavy mode besides streak and roll, so the 1-D form grows to about three coupled modes with two chosen wavenumbers. If that can't
be solved in 1-D either, the 24 rows are reported as misses, or as a limit of the class. The benchmark doesn't change.

## 7. Disclosures

- Row names (flow, quantity, nominal Reynolds number) were listed to keep the test off the rows; no row value was read.
- Values seen: D81's Couette and channel drag errors, in the derivation log I was asked to read. No row was opened. The papers were searched for rolls; their friction values were not looked for.
- Not checked: the window's edges for the quadratic form; the no-go near walls and in the wake region; the feedback of streaks on `ν_t`.

## 8. The donor: do Chiarini 2021 and Rawat 2015 contradict each other?

**Hardly.** They answer different questions, and "small" means different things. The paper that connects them is Kawata & Tsukahara 2021 (arXiv:2102.05233), read in the parts on this budget. `h` is the half gap here; that paper uses the full gap.

| | Chiarini 2021 | Rawat 2015 | Kawata & Tsukahara 2021 |
|---|---|---|---|
| Kind | full simulation | filtered simulation, Smagorinsky constant raised from 0.05 to 0.18 | full simulation, streamwise box cut to its minimum |
| Re_τ | 101; one check at 500 | 128 at the reference constant, 117 to 119 when over-damped | 126 |
| Box, length × span | 12π h × 4π h | 132 h × 19 h, and 11 h × 5.5 h | 192 h × 26 h; minimal length 3.2 h (400 wall units) |
| "Small" | near-wall eddies, by spanwise and wall-normal separation | what the raised constant removes: the near-wall cycle. The model can't return energy to larger scales | anything shorter than 3.2 h along the stream |
| Finds | part of the near-wall `w²` goes to the rolls | large motions survive without the near-wall cycle (up to a constant of 0.18; gone at 0.25) | the uniform mode gets its `w²` from motions shorter than 3.2 h; pressure passes about 35% of that on to `v²` |

- **Rawat shows the near-wall donor isn't *necessary*. Chiarini shows it *contributes*.** Both can be true.
- **Rawat doesn't show that small eddies in general aren't needed.** His filter still resolves waves of a few `h`. Those are the ones Kawata & Tsukahara find feeding the uniform mode.
- **All three fit one picture:** the roll's own streak goes unstable, breaks into waves one to three `h` long, and these feed the roll. Near-wall eddies add to it. *This is my synthesis; none of the papers shows it for the roll alone.*

**What it means for a stress law**
- The sign is confirmed: `W > 0`, from motions that vary along the stream.
- **The likely donors are about as large as the roll, and get their energy from its streak.** There is no separation of scales. A local algebraic law is then not excluded, but nothing justifies it, and its coefficient need not be the one read from the stresses of plain shear.
- Kawata & Tsukahara find the feed strongest near the wall, with turbulent transport carrying it to the centre. The law of section 3 feeds the roll where it is. That counts against it.
- They also find that `w²` is fed and `v²` slightly drained. Once a law states its isotropic part too, that is a sharp test of it.
- My odds that a local small-scale law is right *for the right reason*: about 10%. My odds for the rows stay at 3%.

**Still open**
1. Their budget sums over all spanwise wavelengths, near-wall streaks included. The roll's own share isn't separated.
2. At Re_τ 126, 400 wall units and 3.2 h are the same length. Whether the donor scales with the wall or with the gap can't be told.

**What would settle it:** `W` for the uniform mode *at the roll's spanwise wavelength*, split by the donor's streamwise wavelength and height, at two Reynolds numbers, one of them about 500.
- *Donor length fixed in wall units:* near-wall eddies; a wall-based source is right.
- *Donor length fixed in `h`:* the roll's own waves; a small-scale law imitates the wrong thing.

| Source | Has it? | Open to us? |
|---|---|---|
| Kawata & Tsukahara 2021 | the budget, at one Reynolds number, over all spans | figures only; no data link found in the text |
| Lee & Moser 2018, Re_τ 93, 220, 500 | the fields contain it | the statistics files are open (some are in `data/couette_dns_lee_moser2018`); those here are not split by wavelength. The site offers raw data **on request**, per a search summary. I couldn't open it: its certificate fails here. Asking is an outside contact, for the owner |
| Our own run, `src/turbmom/flow3d.py` | yes, in a 3.2 h box | yes. Re_τ 126 would only add point 1; point 2 needs about 500 as well. Cost not estimated |

Cheapest useful step: our own short-box run at Re_τ 126, for the roll's share and its donor's height. It needs its own plan and ruling.

## 9. The 18 Couette-Poiseuille rows

Rows by name and input only. **The deciding quantity is whether the shear stress keeps one sign across the gap.**

**What is published on rolls along the family**

| Case | Rolls? | Source |
|---|---|---|
| Couette to Poiseuille in steps, Re_τ about 130 | the long, wide structures disappear once the mean Reynolds stress changes sign anywhere in the gap | Gandía-Barberá et al. 2018, abstract via a search summary |
| one-signed stress, weaker wall at about 23% of the stronger one's stress | yes, from wall to wall, as in Couette flow | Coleman, Garbaruk & Spalart 2014, main parts read; the ratio is my arithmetic from its Table 1 |
| one wall at zero stress | none: "unlike in pure Couette flow", no evidence of large structures confined by the box; from flow pictures | Coleman et al. 2017, searched, not read in full |
| crossing zero stress at one wall | rolls weaken rapidly; the low-stress wall layer turns laminar, then turbulent again | Cheng et al. 2023, abstract |
| Couette-like flows, Re_τ about 250 | a second, large-scale mode; streaks are suppressed where the mean shear is near zero | Pirozzoli et al. 2011, abstract |

*Why, by argument:* a roll across the gap lifts one streak from the whole shear. If the shear changes sign, the two sides lift opposite streaks, and the roll loses its drive. **Strength:** I found no share of energy or stress for these flows in simulations.

**The rows**

| Rows | Number | Stress across the gap | Roll law needed? | What makes the case hard instead |
|---|---|---|---|---|
| KKH CP1 to CP3, fixed and moving wall | 6 | changes sign inside | **no** | zero shear away from zero stress; a weak moving wall at low Reynolds number, fed from the strong side |
| Corenflos, Poiseuille type | 2 | changes sign inside | **no** | the same; an experiment |
| CPQS, driven wall | 5 | falls to about zero at the other wall | **no** | no wall scale at the far wall: the pressure gradient sets the velocity there (Stratford's square-root layer) |
| Cheng, top wall | 2 | zero at the other wall | **no, weak at most** | the same, with a layer that may be laminar at the stress-free wall |
| Corenflos, intermediate | 1 | near zero at the moving wall | **undecided** | the same |
| Corenflos, Couette type | 2 | one sign | **probably** | short: the moving wall is about 40 gaps long, so the rolls may not be developed |

**Count, of 24 moving-wall rows** (6 plane Couette, 18 here):
- **Roll law:** 8 (6 Couette, 2 Corenflos), or 9 with the undecided row. The two Corenflos rows are uncertain.
- **A different ingredient:** 15.

**The different ingredient.** In all 15, turbulence made at the strong wall reaches a region where the local stress or shear is weak or zero. A length and stress set by the local wall can't describe that. It needs supply across the layer. The groups differ in detail: a
stress-free wall (7), and a stress that changes sign (8).

**Does one ingredient cover both?**
- *Supply across the layer* is needed in the 15 and doesn't give rolls: the rolls of plane Couette flow need `W > 0` as well (section 1).
- *A roll law* does nothing for the 15. It must stay **silent** there, which makes them a test: rolls at a stress ratio of 23%, none at zero.
- A two-point description across the layer could hold both in principle, but nobody here has a nonlinear part for it that survives.

**So: no.** Two ingredients.

**Is another roll idea worth it?** Not now. It could repair at most 8 or 9 rows, 6 of them one flow, and its physical basis is weak (section 8). **Supply across the layer comes first:** 15 rows here, and it is also what the annulus and channels with one rough wall ask for.

*Not checked:* whether our present rule actually misses these 15 rows (I read no scores), and the full texts of Gandía-Barberá, Cheng and Pirozzoli, which were not accessible.
*Seen by accident:* the friction Reynolds numbers of the KKH and CPQS rows, printed in the data READMEs while I looked for the flow set-up. Not used.
