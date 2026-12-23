# Ten foundations for version 2: a wide, cheap search

> **Judge, 2026-12-23 ([report](../judge/v2_ten_ideas.md)): upheld with limits.** None of the ten survives in the form tested, and idea 7's kill is sound. **Not upheld:** the common reason ("a law with only one strength can't get rotation right"; a counterexample exists) and "stress transport is the cheapest way in". The filter of section 4 is a warning, not a killer: published LRR models fail it. "14 to 24 times weaker", and I11 or Results 21 and 26 as evidence against idea 7, may not be quoted. These were not blind tests.

**Status:** finished 2026-12-23, paper only, not judged. No candidate solved on any flow, no row data read. The list in section 1 is unchanged since 0da8d176.
Algebra: [ten_checks.py](v2_ten_scripts/ten_checks.py) / [.out](v2_ten_scripts/ten_checks.out), 3 seconds.

## 0. Answer

1. **None of the ten survives.** There is no candidate to send to a judge.
2. **The closest was gain (7).** It has one free number, fixed by plain shear, and gives the right range of rotation rates. Its response to mild curvature is 14 to 24 times weaker than the 7 to 10 on the ledger, and the same plain-shear data forbid making it stronger.
3. **Rotation killed most of them:** five of the ten (1, 2, 3, 5, 7) fail on how the stress must change with rotation. A one-minute filter for later ideas follows from that (section 4).
4. **Nobody reached all three failing groups.** Only 7 would have reached more than one.

## 1. The list, fixed before any was worked out

Each line names what is taken as *basic*. The test and the line that kills it were written with the list, before the algebra was done on file.
*Said openly:* to choose ten different ones I thought each through roughly in my head, so I had a guess at several outcomes. The algebra, the numbers and the verdicts come after this list was committed.

| # | What is basic | From | First test, and the line that kills it |
|---|---|---|---|
| 1 | **Circulation** (absolute, carried and stretched by the eddies) is what gets mixed, not momentum | Kelvin's theorem; mean-field theory of magnetic fields | dead if a constant-stress layer has no log law, or if the stress is zero at zero absolute vorticity (conditions 10, 2) |
| 2 | **One compact eddy and its impulse,** a quantity its own nonlinear motion can't change | vortex dynamics | dead if the eddy still grows at R = +1/2, or can't live at R = -1 (3, 2) |
| 3 | **A self-sustained equilibrium that the mean flow only disturbs:** the stress is its linear response | statistical mechanics (Green-Kubo, Onsager) | dead if the response can't tell R = +1/2 from R = -1/2 (3) |
| 4 | **Pressure on wavy material surfaces:** the only way momentum crosses a surface that moves with the fluid | oceanography (form stress) | dead if motions uniform along the stream, the rolls, carry nothing (11, 12) |
| 5 | **Available energy:** the most that rearranging the fluid can release | meteorology (Lorenz), plasma physics (Gardner) | dead if it is zero in plain shear, or not zero at R = +1/2 (1, 3) |
| 6 | **Oriented vortex filaments:** the state is their length per volume and their direction | superfluids, polymers | dead if b_11 = 0.163, the low end of the sources, is out of reach (1) |
| 7 | **Gain:** an eddy's life ends when the mean flow has amplified it by a fixed factor, not after a fixed time | lasers, critical balance in plasmas | dead if the range of R misses -1 or reaches +1/2; or if its first-order response to mild curvature is under half of the 7 to 10 on the ledger (69) |
| 8 | **Selective decay:** turbulence drives the mean to the state of least energy for its conserved totals | plasma relaxation (Taylor) | dead if the relaxed swirl of the rotating pipe is outside r^1.4 to r^2.0 (6) |
| 9 | **Turbulence as a second phase:** the state is the fraction of space it fills, spreading by fronts | transition, excitable media | dead if exchange at zero stress still vanishes at high Reynolds number (ledger 144) |
| 10 | **Two kinds of motion:** vortical motion carries stress, irrotational motion only stirs and reaches across the layer | Phillips, Townsend, Bradshaw | dead if the split in a gap needs a surface that somebody has to choose |

**Relatives already on record,** from the scouts' lists of discarded ideas (not judged): Taylor's vorticity transfer (1, a special case), line density of a tangle without direction (6), two-state intermittency and front spreading (9), a fixed-time gain, I11 (7). In each I test something those notes didn't.

## 2. The ten, one by one

R > 0 is the stabilised side, R = -1 zero absolute vorticity, S the shear. "Condition" is the [map](../b1d/what_a_rule_needs.md), section 2. "Off the list" means that no calibration flow of SPEC fixes the constant.

### 1. Circulation is what gets mixed. Dead
- **Assumed:** eddies of short memory carry and stretch the absolute vorticity `W = 2Ω - U'` exactly.
- **Follows without a constant:** mean force = `-[v² W' + s (v²)' W]` times the eddies' memory. `s` is the share of the flow's spreading that goes across the span: 1 for eddies uniform along the stream, 0 for eddies uniform across it (both checked). s = 0 is Taylor's vorticity transfer.
- **Constants:** the memory (channel); s.
- **Could reach:** rotation, curvature. Not low Reynolds number.
- **Check:** at constant stress `U'` goes as `y^-s`. A log law needs s = 1. Then the stress is proportional to `U' - 2Ω`, that is to 1 + R, and is **zero at R = -1.** There turbulence was seen to grow, which needs a stress. Any other s loses the log law.
- **Broken:** that the eddies' memory is short. The leg it loses is Ω acting on the eddies' own u.

### 2. One compact eddy and its impulse. Dead
- **Assumed:** eddies are compact and small against the layer. Then the impulse p obeys a closed equation, `dp/dt = -Gᵀp + ½ p × W`, in which the eddy's own nonlinear motion drops out. The ½ is derived, not chosen.
- **Constants:** none for growth; one to turn growth into stress (channel).
- **Could reach:** rotation, curvature, swirl.
- **Check:** growth rate² = `S²(1 - R²)/4`. At R = +1/2 the eddy still grows at 0.43 S, against 0.50 S in plain shear. Measured turbulence decays there. Growth is also largest at R = 0, so rotation could never strengthen turbulence.
- **Known:** this is Levinski & Cohen's theory of localised disturbances ([1995](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/evolution-of-a-localized-vortex-disturbance-in-external-shear-flows-part-1-theoretical-considerations-and-preliminary-experimental-results/4CE78F6EBDBC29676B1D7AD3B45D8C29)). [Shukhman & Levinski](https://arxiv.org/abs/physics/0212101) later call the approach inconsistent. Both read as search summaries only.

### 3. Linear response of a self-sustained state. Dead
- **Assumed:** turbulence keeps itself going and the mean gradient only disturbs it. The viscosity is then a time integral of the equilibrium's own correlations.
- **Constants:** none in principle, but the equilibrium has to be supplied; nothing on the list does.
- **Could reach:** rotation; supply, because the viscosity doesn't need a local stress.
- **Check:** by symmetry about the rotation axis the shear stress is `ν(|Ω|) S`, **even in Ω.** So R = +1/2 and R = -1/2 give the same stress. Measured turbulence dies at +1/2 and lives on the other side.
- **Broken:** that the gradient is a small disturbance. In plain shear S k/ε is about 4 to 6.

### 4. Pressure on wavy material surfaces. Dead
- **Assumed:** nothing at first. Exactly, momentum crosses a surface that moves with the fluid only by pressure on its slope and by viscosity. The closure would be for pressure times slope.
- **Constants:** one correlation (channel).
- **Could reach:** curvature and moving walls, if it could see rolls.
- **Check:** a motion uniform along the stream doesn't tilt the surface along the stream, so its pressure flux is **exactly zero.** Rolls are such motions, and long near-wall streaks nearly so. Their transport would sit wholly in the viscous part, and closing that needs a mixing law again.

### 5. Available energy. Dead
- **Assumed:** eddies live on the energy that rearranging a layer can release, while each parcel keeps `u - 2Ωy`.
- **Constants:** thickness of the layer over wall distance, one efficiency (channel fixes the product only).
- **Could reach:** rotation, curvature, and density by the same argument.
- **Check, two versions, as a share of the layer's own energy:**

| R | -1 | -1/2 | 0 | +1/2 |
|---|---|---|---|---|
| parcels only change places: `-4R(1+R)` | 0 | 1 | **0** | 0 |
| parcels may also mix | **0** | 1 | 1 | **1** |

- The first gives no turbulence in plain shear. The second has no stabilised side. Both are zero at R = -1.
- **Broken:** that energy alone says what can happen. Plain shear lives on a transfer that reordering doesn't see.

### 6. Oriented vortex filaments. Dead
- **Assumed:** the velocity circles around tubes with directions t. Then `R_ij = q² (δ_ij - T_ij)/2` with T the mean of t t, for any tangle.
- **Constants:** production and loss of tube length (homogeneous shear, decay).
- **Could reach:** rotation in part.
- **Check:** b_11 is at most 1/6 = 0.167. *The line as I wrote it (0.163 out of reach) doesn't fire, by 0.004.* The same condition taken whole does: at b_11 = 0.163 the shear stress -b_12 is at most **0.036,** measured 0.146 to 0.166.
- **Broken:** that eddies only swirl. Plain shear is ruled by streaks, which are jets. Tubes *with* jets are the published structure-based model of Kassinos & Reynolds, already covered by P1.

### 7. Gain: a life ends at a fixed amplification. Dead, the closest
- **Assumed:** the stress is carried by eddies long in the stream direction, born isotropic. Each lives until the mean flow has multiplied its energy by g. All ages are equally common. The turnover time at the wall-distance size is proportional to the life.
- **Follows:** with X = S × life and B = R(1 + R), the exact linear equations give

      g - 1 = [1 - J₀(2√B X)] / (4B)          stress = κ²y²S² × (X₀/X)³          X₀ = 2√(g - 1) in plain shear

- **Constants:** κ (channel) and g (homogeneous shear without rotation). Nothing is added for rotation or curvature.
- **Could reach:** rotation, curvature; low Reynolds number and density, since viscosity lowers the gain. Not supply: at zero shear it has no turbulence, like version 1.
- **Check 1, passes.** The sources for b_11, b_22 and b_12 in plain shear allow X₀ 1.48 to 1.62. Turbulence then lives from R = -1.4 to between +0.39 and +0.44: it includes -1 and stops short of +1/2.
- **Check 2, fails.** For mild rotation or curvature the length is multiplied by 1 - βB with β = 3X₀²/16, **0.41 to 0.49.** The ledger has 7 to 10 for convex walls (69, secondary source); the line was 3.5. *[Marked 2026-12-23: nobody has read a source for 7 to 10, so this line leaned on an unread number and doesn't count. The kill stands on the [judge's](../judge/v2_ten_ideas.md) other grounds: the response is 5 to 10 times below standard stress models (a comparison with models, not a measurement), and the idea gives plain shear's stress at zero absolute vorticity, which simulation contradicts.]* Older fits here point the same way: 2.30 for rotation (Result 28).
- **No way out inside the idea:** β = 3.5 needs X₀ = 4.3, and then b_11 = 0.47 against 0.21 measured. Counting only the most amplified eddies instead of the mean gives β 0.55 to 0.65.
- *Also against it:* b_33 equals b_22 here, -0.12 to -0.13, against -0.04 to -0.09.
- **Broken:** that a life is ended by the eddy's own amplification. Then the feedback from a weak rotation is limited by how long an eddy lives in plain shear, and that is short.
- **Relatives:** Butler & Farrell's growth over one turnover time; [threshold transient growth](https://arxiv.org/abs/2206.09681) as a criterion for mean profiles; I11 here. Not found: life solved from a fixed gain. Three searches in all, no prior-art check.

### 8. Selective decay. Dead
- **Assumed:** turbulence drives the mean to least kinetic energy at fixed flow rate and angular momentum. The flux is proportional to the distance from that state.
- **Constants:** one rate per conserved quantity; the pipe without rotation fixes one of the two.
- **Could reach:** rotating pipe, curvature.
- **Check:** the least-energy swirl at fixed angular momentum is solid rotation, V as r^1. Simulated: r^2.0 falling to r^1.4. If helicity is held as well, its value becomes an input that nobody supplies.
- **Broken:** that the mean relaxes at all. The swirl is held by zero azimuthal stress, a balance and not a minimum.

### 9. Turbulence as a second phase. Dead
- **Assumed:** stress = filled fraction × stress in turbulent fluid. The fraction spreads by fronts and is lost where the local Reynolds number is too low.
- **Constants:** front speed and threshold (channel and pipe at low Reynolds number).
- **Could reach:** low Reynolds number, the laminar side of rotating channels.
- **Check:** at high Reynolds number the fraction is 1 everywhere, and what is left is the host law, with zero viscosity at zero stress (ledger 144). If strength spreads instead of the fraction, it is the usual k equation.
- **Limit:** dead as a foundation for more than one group. As a repair for low Reynolds number alone it isn't refuted here; that is another session's subject.

### 10. Vortical motion carries, irrotational motion stirs. Dead
- **Assumed:** irrotational motion carries no net force (exact), reaches far, and so stirs the zero-stress plane from both sides.
- **Constants:** how strongly vortical eddies radiate; off the list.
- **Could reach:** supply (annulus, moving walls).
- **Check:** in a gap an irrotational motion that respects both walls is a uniform stream and nothing else. To get more, one has to say where the "sending" region ends: a chosen surface, so the line fires.
- *One split needs no choice:* the free-space field of all vorticity, plus its wall image. But that image only blocks the wall and dies away from it. It is known (Hunt & Graham), and it carries nothing across the layer.

## 3. Table

| # | Basic | Constants besides κ | Groups in reach | Fails at | Verdict |
|---|---|---|---|---|---|
| 1 | circulation | s | rotation, curvature | 2 or 10: no stress at R = -1, or no log law | dead |
| 2 | impulse | 0 | rotation, curvature | 3: grows at +1/2 | dead; published |
| 3 | equilibrium response | an equilibrium | rotation, supply | 3: even in Ω | dead |
| 4 | pressure on material surfaces | 0 | curvature, moving walls | 11: blind to rolls | dead |
| 5 | available energy | 1 | rotation, curvature, density | 1, 2, 3 | dead, both versions |
| 6 | vortex filaments | 2 | rotation in part | 1: stress at most a quarter of the measured | dead |
| 7 | gain | 1 | rotation, curvature, low Re, density | ledger 69: β 0.4 to 0.5, needs 3.5 | dead, closest |
| 8 | selective decay | 1 or more | rotating pipe, curvature | 6: solid swirl | dead |
| 9 | second phase | 2 | low Re | ledger 144 | dead for more than one group |
| 10 | two kinds of motion | 1, off the list | supply | needs a chosen surface | dead |

## 4. What the deaths have in common

**Exact, pressure left out:** the shear stress of an eddy grows at the rate `S [(1 + R) v² - R u²]`. Rotation acts through two legs, one on v² and one on u².
- Law 1 keeps the first leg only. Laws 3 and 5 replace both by one number for the whole eddy. Law 7 keeps both exactly, and it is the one with the right range.
- **My reading, not a proof:** a law that knows only one strength for the turbulence can't get rotation right. It needs at least u² and v² apart, which is where stress transport begins. So these ten found no cheaper way in than the class whose refit was refused.
- **Law 7 adds a second demand:** the right range of R isn't enough. The response to *mild* rotation must be strong as well, and plain shear limits it.

**A filter for the next idea, one minute on paper.** The stress (or growth) as a function of R must be
1. above zero at R = 0 and at R = -1;
2. different at -1/2 and +1/2, and gone by +1/2;
3. steep at R = 0: β at least 3.5, half the ledger's low end.

*Weakness of the filter:* points 1 and 2 rest on one simulation paper at low Reynolds number. Point 3 rests on a secondary source, for curved walls. The 3.5 is my line.

**Supply failed for a different reason.** Ideas 3 and 10 give exchange at zero stress in principle, but each needs something from outside (an equilibrium, a surface) that no calibration flow provides.

## 5. Count, seen, not checked

- **For the register: 22** formulas or values times flows, against numbers already printed on the map or ledger. No data file was opened and nothing was solved.

| Idea | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9, 10 |
|---|---|---|---|---|---|---|---|---|---|
| Count | 2 | 1 | 1 | 1 | 4 (2 versions, 2 flows) | 1 | 11 (3 values on 3 flows; a variant, 2 values) | 1 | 0 |

- **Seen:** the pages named in the task, which include pass counts by family, SPEC section 9 (errors of the reference models and of version 1 on free-shear and some wall rows), and Results 21 and 28 in part. No scores file, sealed file, run folder, injection data or stationary-shear data was opened. None of it set a line, except that the lines of section 1 use the map's and the ledger's numbers.
- **Not checked:** transport and walls, in every idea. Idea 7 for eddies of finite length. The papers named, beyond search summaries. Each verdict covers the form tested, not everything the word could mean.

## 6. Two later checks, on idea 7 only (asked for by the coordinator after the page was finished)
With no survivor nothing depends on them. They matter if someone wants to revive the closest idea.
- **Same idea in other words, in our own record.** Searched: Results, derivations, ledger, backlog. Terms: transient or optimal growth or gain; amplif\*; lifetime, eddy life; horizon; relaminaris\*.
  - *Hit:* backlog I11, gain over a short time, was tried on 2026-12-11 and **killed at the channel test:** no single time and operator served both walls and free shear (screen-grade). Idea 7 solves for the time instead, but would have to pass the same test. I hadn't said that it was killed.
  - *Hit:* Results 21 and 26. No single local factor fits both curved channels and rotating pipes, and near relaminarisation on the convex side a local closure fails whatever its factor. Idea 7's factor depends on B alone, so both count against it.
  - The other hits were about different things.
- **Identifiability** (map, after condition 16). Idea 7 has no term or constant that vanishes in plain shear: g acts there and is set there. Its *form* away from plain shear is untested by the calibration list, as for any law.
