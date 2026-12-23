# Ten more foundations for version 2: ideas 11 to 20

> **Read "dead" here as "this equation failed in its author's hands".** Written before the rule that the maker of an idea doesn't close it ([idea rounds](../idea_rounds.md), same day). The physical claims stay in the bank. Not judged, except the limit from 18: **[unsound as worded](../judge/v2_long_eddy_limit.md).** 1.07 holds only for equal birth energy along and across the stream; with half as much along it, 4.4. The idea itself isn't refuted.

**Status:** finished 2026-12-23, paper only, not judged. **Corrected the same day** to the [ruling](../judge/v2_ten_ideas.md) on the first ten, which came after this page was written (section 7). Continues [ideas 1 to 10](v2_ten_ideas.md), none of which survived. Sections 1 and 2 are unchanged since c969c86f.
Algebra: [ten_b_checks.py](v2_ten_scripts/ten_b_checks.py) / [.out](v2_ten_scripts/ten_b_checks.out), [width_repair.py](v2_ten_scripts/width_repair.py) / [.out](v2_ten_scripts/width_repair.out), a few seconds each. No row data read; near-wall lengths of off-row cases went through the row guard (section 6).

## 0. Answer

1. **None of the ten survives.** There is nothing for a judge as a version.
2. **Closest: 11, the local law averaged over slow motions.** It gives a finite viscosity at zero stress with no transport equation. But the pipe asks for about twice the slow motion that the channel does.
3. **The most useful outcome is a limit, from 18.** For *infinitely* long eddies, born isotropic across the stream, *no* distribution of lives gives a response to weak curvature above β = 1.07 once plain shear is matched, as long as lives follow the eddies' turnover. β is for the length and local. Local stress models give 2.3 to 4.0 (judge); convex walls 7 to 10 (ledger 69, a whole flow's response, so not like for like).
4. **My first page's common reason was wrong.** I had blamed "only one strength". 14 and 18 carry a second one, treat rotation exactly, and are still too weak. The judge had already shown by a counterexample that one strength can be enough.
5. **For the rows without rotation the pipe is the hard test.** 11, 12 and 20 each get something right in the channel and fail on the pipe beside it.

## 1. The list, fixed before any was worked out

Test, kill line and odds were written before the algebra was done on file. *Said openly:* I searched our record and thought each idea through roughly in my head first; three candidates were replaced that way (below). So some of the odds lean on guesses about the outcome.
"Odds" is my chance that the idea survives its first test and is worth a judge. "Two strengths" is what it carries besides one intensity and one length.

| # | What is basic | From | Two strengths? | Could reach | First test, and the line that kills it | Odds |
|---|---|---|---|---|---|---|
| 11 | **The local law holds at each instant; the mean is its average over slow, large motions** | gusty winds, glacier flow | small eddies; slow large ones | annulus, Couette-Poiseuille, a little Couette and low Re | one strength s of the slow motion, set at the channel's centre. Dead if the same s misses the pipe's viscosity at y/R 0.7 to 0.9 by over 15%, or moves the plain channel's friction by over 1% | 15% |
| 12 | **Long eddies around a cylinder are plane eddies in stretched coordinates** (conformal map) | potential theory, heat conduction | no | annulus, pipe | dead if the pipe-over-channel ratio of the needed length is off by over 5% at y/R 0.2 to 0.5 | 15% |
| 13 | **Eddies and waves share the energy:** where rotation or curvature stabilises, motion turns into waves that carry energy and no stress | oceans, rotating tanks | eddy energy; wave energy | stable walls, rotating pipe's core | dead if a constant acts only where waves exist (the list can't set it), or if mild curvature gets under half of β = 7 | 4% |
| 14 | **What the linear terms can't change:** besides energy, long eddies have a second exact invariant; only the nonlinear part moves it | conserved quantities in mechanics | energy; the invariant | rotation, curvature | dead if turbulence doesn't live at R = -1, or lives at +1/2, or β is under 3.5 | 12% |
| 15 | **Territory:** eddies grow from each wall at that wall's own speed, and the border is where they meet | crystal growth, plant competition | no | annulus, Couette-Poiseuille | dead if the border it gives can't change the inner wall's share in an annulus by 1%, or makes the viscosity jump by over 25% | 8% |
| 16 | **Compression stores energy:** part of the wall-normal motion's energy sits in pressure, as in a spring | acoustics | energy of motion; energy of compression | supersonic | dead if the effect goes as Mach number squared, or is under a third of the published shift at M_τ 0.05 to 0.1 | 5% |
| 17 | **Eddies have a common direction that resists bending** across the layer | liquid crystals | strength; direction, with its own stiffness | supply; rotation | dead if turning the frame leaves the law unchanged, or if stress and viscosity still vanish together at zero stress | 5% |
| 18 | **Few long-lived eddies among many short-lived ones:** the few give the sensitivity, the many carry the stress | glasses, relaxation spectra | two populations | rotation, curvature | dead if no mixture within the plain-shear limits gives β ≥ 3.5 and a stress at R = -1/2 of at most 3 times plain shear | 15% |
| 19 | **Eddies come in whole numbers** around a circumference | resonators, atoms | no | low-Re pipe, thin annuli | dead if the shift changes sign with Reynolds number; the pipe's eddies are always 4 to 8% shorter | 3% |
| 20 | **Width and height of an eddy are separate sizes,** and width is carried across the layer | growth of crystals and sand ripples | two sizes | low Re, annulus, Couette | dead if channel and Couette flow at Re_τ 109 to 150 don't differ by at least 0.1 in ln(length) at y⁺ 5 to 15, channel shorter (condition 16) | 8% |

β: length over its plain value = 1 - β R(1 + R) for weak rotation or curvature; the ledger has 7 to 10 for convex walls (69).

**Asked for, and met:** seven carry two strengths (11, 13, 14, 16, 17, 18, 20); three don't (12, 15, 19); six aim at rows without rotation (11, 12, 15, 16, 19, 20).

## 2. Search of our own record, done first
Files: Results, derivations, ledger, idea pages, prior-art reports, judge reports, first_principles. Whole text, not only titles.

| # | Terms | Hits, and why it isn't the same |
|---|---|---|
| 11 | quasi-steady, modulated, gust, instantaneous stress / friction, fluctuating stress, Mathis, Chernyshenko | one: a judge's estimate that uneven friction lengthens the near-wall length by 0.02 to 0.10 (`judge/v2_low_re_audit.md`). Used there as a possible error, never as a law. Prandtl's extended length ([supply law](../b1d/v2_supply_law.md), 11) has a similar formula, but keeps a zero length |
| 12 | conformal, ln(r/r0), Rao, circumference | Result 25: `(r/r_w)^q`, q fitted. Novelty audit, row 7: published `κ r₀ ln(r/r₀)` and `y (r/r₀)^½`, listed as relatives, never tested or derived here. **Close; kept because it would derive q** |
| 13 | inertial wave, internal wave, radiation | single modes that oscillate (`v2_nonlinear_part.md`, 2b); radiative transfer dropped as a kernel. No wave energy as a carried quantity |
| 14 | linear invariant, pseudo-energy, total turbulent energy, conserved by the linear | none |
| 15 | Voronoi, territory, race, ownership, mid-gap split | ownership by zero stress (version 1), nearest wall (Result 32a, ledger 147), neighbour's width (Result 34). None sets the border by growth |
| 16 | dilatation, acoustic, elastic energy, turbulent Mach | Result 42: fitted factor in M_τ, no mechanism; inventor (low Re), candidate 4: names the missing derivation |
| 17 | nematic, liquid crystal, director, bending | none. Relatives: eddy-axis models (one direction, no stiffness); viscoelastic stress, dropped by a scout as a lag |
| 18 | long-lived, distribution of lives, heavy tail | `v2_rival.md`: a ceiling on -uv/k for *isotropic* rebirth with any lives; `v2_requirements.md` names spread lives as an untested way out. No law tried |
| 19 | whole number, integer, quantised, azimuthal mode | none about eddies |
| 20 | spanwise size, eddy width, streak spacing, two lengths | optimal streak spacing as a wall distance (I12, killed); one size only |

**Replaced after a hit:** a model of streaks, rolls and waves (Galerkin models, rejected by a scout, and backlog I18); production band and cascade band (I19, killed); a law from crossing eddies and third moments (I26, two-stream forms).

## 3. The ten, one by one

"Vanishes in plain shear": then the calibration list can't set it, and it is a guess.

### 11. The local law at each instant. Dead, the closest
- **Assumed:** version 1's law holds at every instant. Slow, large motions add a stress `s ξ` to the mean (ξ normal, in units of the wall stress, the same at all heights). The mean shear is the average of the instant shears.
- **Follows:** at zero mean stress the viscosity is finite, as `s^1.14` in the channel. So ledger 144 can be met *without* transport.
- **Constants:** one new, s, from the channel. It acts in every flow, plain shear included.
- **Test.** s = 0.226 from the channel at Re_τ 5186, y/h 0.9:

| Viscosity over measured, less 1, at y/h | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|
| channel 5186 | +0.11 | +0.13 | +0.12 | +0.09 | set |
| pipe 1000, version 1's r/R factor kept | +0.09 | +0.06 | +0.01 | **-0.16** | **-0.38** |
| pipe 1000, repair | +0.06 | +0.02 | -0.02 | -0.14 | **-0.28** |

- **Repair tried:** in a pipe r/R *is* the stress ratio, so it fluctuates too. Better, not enough. The pipe would need s = 0.40 to 0.57. Pipes at 360 and 550 miss by 35 and 26% at 0.9.
- **Second line, also broken:** the channel's bulk velocity falls by about 0.28 u_τ, some 1.3%; a refit of A and κ could absorb that.
- **Elsewhere:** Couette's velocity falls by 0.11 to 0.19 u_τ, the right direction, about a fifth of what is missing. The length at y⁺ 60 to 100 rises by 0.5%, against 5 to 8% measured.
- **Broken:** that the slow motion is equally strong in every flow. A rule for its strength would be a supply law again.
- **Second way:** random draws give 0.0662 and 0.0342 against 0.0665 and 0.0345.
- **Relatives:** the quasi-steady theory of near-wall turbulence (Zhang & Chernyshenko, from memory).

### 12. Stretched coordinates around a cylinder. Dead
- **Assumed:** the eddies that matter are uniform along the stream. Steady transport by them is then *exactly* unchanged by a conformal map, so a cylinder of radius a is a plane wall with distance `a ln(r/a)`.
- **Follows:** `l = κ r |ln(r/a)|`. Near the wall that is `κy(1 - y/2R)` in a pipe and `κy(1 + y/2a)` outside a cylinder. It would replace the fitted q (0.352) by 1/2 and curve the sublayer too.
- **Constants:** none; it removes one.
- **Test,** pipe over channel, needed length at Re_τ 1000:

| y/R | 0.2 | 0.3 | 0.4 | 0.5 |
|---|---|---|---|---|
| measured | 0.910 | 0.852 | 0.843 | 0.829 |
| map | 0.893 | 0.832 | **0.766** | **0.693** |
| repair: mean circumference under the eddy, `1 - y/2R` | 0.900 | 0.850 | 0.800 | **0.750** |
| version 1, q fitted | 0.924 | 0.882 | 0.835 | 0.783 |

- Good to y/R 0.3 at Re_τ 1000. At 550 the map is already 5 and 9% off there. The stress factor had to be kept in its physical form; mapped as well, it is 15 to 46% off.
- **Broken:** that eddies in the core know only one wall. Near the axis the map has no size at all.
- *Left over:* the first-order coefficient 1/2 has a reason from the equations. It is close to a published form (`y √(r/a)`), so not new, and says nothing about the annulus rows, which I didn't read.

### 13. Eddies and waves. Dead
- **Assumed:** where B = R(1 + R) > 0, part of the motion oscillates at `√B S`. It carries energy across the layer, no net stress, and breaks at some rate.
- **Constants:** emission and breaking. **Both vanish in plain shear, where there are no waves: guesses.** The first line fires.
- **Second line too:** on a mild convex wall (B about 0.02) a wave turns by at most a quarter radian in one eddy life, so it changes nothing there.

### 14. A second exact invariant. Dead
- **Exact:** for eddies long in the stream, shear, rotation *and* pressure together leave `I = R u² + (1 + R)(v² + w²)` unchanged, besides exchanging energy with the mean. Not found in our record.
- **Assumed:** the nonlinear part drains I and energy at one rate and returns a share isotropically.
- **Constants:** that share, from the stresses in plain shear. Nothing vanishes there.
- **Test:** the stress at R = -1 is half the plain value, so turbulence lives. The range ends at +0.44 to +0.80, middle +0.58: too far. **β is 0.35 to 1.07.**
- **Repair tried:** return only into the cross-plane motion. Range +0.34 to +0.51, but no stress at R = -1, and β 0.7 to 1.4. Dead.
- *What would do it:* with pressure switched off β would be 2.6 to 6.1. The equations don't allow that. So in this law it is pressure that weakens the response.

### 15. Territory. Dead
- **Assumed:** eddies from a wall grow at that wall's friction speed. The border is where they meet: `d₁/d₂ = u_τ1/u_τ2`.
- **Constants:** none. It makes two of version 1's choices follow (mid-gap in Couette flow; a frictionless wall owns nothing) and removes its jump at zero wall stress.
- **Test:** for stress ratios 1.5 and 3, the annulus's range, the border moves by 5 and 12% of the gap, but the velocity difference only by 0.02 and 0.09 u_τ. I estimate that at 0.2 and 0.6% of the inner stress: **under 1%.** For walls with same-sign stress the viscosity jumps by **34%** at ratio 10 and 56% at 100. Both lines fire.
- *Left over:* a cleaner reason for the mid-gap choice. Not worth a version.

### 16. Compression stores energy. Dead
- **Constants:** none in form; the size of the pressure fluctuation is taken from memory (3 wall units).
- **Check:** stored over wall-normal energy is `p'²/(ρ a v')²`, so it goes as **M_τ squared.** The published shift, and Result 42, go as M_τ. The size isn't small (2 to 9% at M_τ 0.05, 9 to 36% at 0.1; shift 6 and 11%), so only the power kills it.
- **Broken:** that compression merely stores. A linear effect needs density and velocity to act together at first order.

### 17. A common direction that resists bending. Dead
- **Constants:** alignment and stiffness; the stiffness shows only where the direction varies, as in a channel's core.
- **Check, exact:** laws of this kind depend on turning *relative to the material*, so turning the frame changes nothing. They give no response in the rotating channel. The same holds for every law borrowed from rheology. And at zero shear such a medium carries no shear stress, while its viscosity still needs a strength, which is zero there.

### 18. Few long-lived eddies among many. Dead, with a result
- **Assumed:** long eddies, born isotropic, exact linear growth; some live much longer. The first-order response grows as life squared, so a few could carry it.
- **Constants:** share and the two lives, all from plain shear.
- **Test:** the best mixture is 3.5% of births with a life of 5.9/S beside 1.3/S. It gives **β = 1.05.** Its range (nothing left at +1/2, plain value at -1, 1.7 times at -1/2) is right.
- **Second way, and wider:** a linear programme over *all* distributions of lives gives at most **1.07,** with 2% of births at 7.2/S. Allowing lives up to 8, 30 or 60/S makes no difference.
- **Repair tried:** lives held fixed instead of following the turnover. Then β rises with the longest life allowed: 0.9, 1.4, 2.3, 4.2 for 8, 16, 30, 60/S. But the stress at R = -1/2 becomes 3.5, 500, 10⁷, 10²⁰ times plain shear, where at most 3 was allowed. Dead.
- **Why:** long lives raise the response as X³ but use up the allowed uu as X². Beyond X about 7 the extra energy they make cancels the gain.
- **Scope:** lives that scale with the turnover; eddies uniform along the stream; isotropic births; production equal to loss; b_11, b_22, b_12 inside the sources' spread; first order in B. Not a statement about shorter eddies or transport.

### 19. Whole numbers of eddies. Dead
- Streaks 100 wall units apart: 11.4 around a pipe at Re_τ 181 become 11, spacing +3.4%. At 250, 300, 361 and 550 it is -1.8, -0.8, -1.4, -1.3%. The sign changes and the size fades; the pipe's eddies are 4 to 8% shorter all along.

### 20. Width and height are separate. Dead, instructive
- **Assumed:** near the wall an eddy is flat, `l = κ y × (height/width)`. The width is set by viscosity near the wall and by height further out, and is carried across the layer with a reach `√C κy`.
- **Constants:** the additive constant fixes the width (3.4 y far out, if streaks are 100 units apart). C comes from the channel. Nothing vanishes in plain shear.
- **Test,** channel less Couette, ln(length) at y⁺ 5, 10, 15:

| | Re_τ | y⁺ 5 | 10 | 15 | pipe less channel, y⁺ 5 to 40 |
|---|---|---|---|---|---|
| measured | 109 to 150 | about -0.2 to -0.35 | | | -0.04 to -0.08 (at 181) |
| version 1 | 109 | -0.05 | -0.10 | -0.15 | -0.02 to -0.16 |
| not carried | 109 | -0.05 | -0.11 | -0.15 | the same |
| carried, C 4.2 | 109 | **-0.28** | **-0.36** | **-0.42** | **+0.25 to +0.31, wrong sign** |

- C near 4.2 is what the channel's energy budget asks for, and it gives the right fall, nearly even in height. *That looked like a hit. It isn't:*
  1. the pipe goes the wrong way;
  2. **exact:** a carried width² has a log layer only for C below 1/(6κ²) = 1.04. Above that the width near the wall is set by the gap at every Reynolds number;
  3. the source at the centre has no limit, so the size depends on the grid.
- **Repair tried:** the strength that sets the width is carried too, same C. The grid problem goes. With C = 0.5 the pipe has the right sign (-0.01 to -0.09), but the channel is back at version 1's values (-0.06, -0.12, -0.18). With C = 4.74 the pipe is wrong again. Carrying the *angle* instead of the width makes the pipe 3 to 5 times too short.
- **Second way:** a collocation solver agrees to five digits.
- **Broken:** that width spreads like energy. Which power of the width is carried decides everything, and nothing on the list fixes it.

## 4. Table

| # | Basic | New constants; from | Vanishes in plain shear? | Fails at | Verdict |
|---|---|---|---|---|---|
| 11 | instant law, averaged | 1; channel | no | pipe core -28% after repair | dead, closest |
| 12 | stretched coordinates | 0, removes q | no | pipe at y/R 0.4 to 0.5 | dead |
| 13 | eddies and waves | 2 | **yes, both** | a guess; no first-order effect | dead |
| 14 | second invariant | 1; plain shear | no | β about 1; range too wide | dead |
| 15 | territory | 0 | no | moves the annulus under 1%; jumps | dead |
| 16 | compression energy | 0 | yes (needs Mach number) | Mach squared, not linear | dead |
| 17 | stiff common direction | 2 | stiffness | blind to rotation; zero at zero stress | dead |
| 18 | spread of lives | 3; plain shear | no | β at most 1.07 | dead, gives a limit |
| 19 | whole numbers | 0 | no | sign alternates | dead |
| 20 | separate width | 1; channel | no | pipe's sign; no log layer above C 1.04 | dead |

## 5. What these deaths have in common

**Rotation and curvature.** Three laws with exact rotation (7, 14, 18) fit plain shear, get the range of R roughly right, and stop at β about 1. The limit in 18 covers every spread of lives that follow the turnover; lives that don't follow it blow up on the unstable side. So for infinitely long eddies a strong response to *mild* curvature isn't in the linear part or in memory. It has to come from
- eddies that aren't long, where pressure works differently;
- a return that itself depends on rotation. That part vanishes in plain shear, so the list can't set it;
- transport and the wall, which none of these has.

*My reading, not a proof,* and three cases I chose myself are weak evidence. Against local stress models (β 2.3 to 4.0) the laws are 2 to 4 times short, not 7.

**Rows without rotation.** Pipe beside channel, at equal stress, decides quickly. An idea for supply or low Reynolds number should face it *first*: same stress profile, no new constant possible, data on the calibration list.

**If one thing is kept,** I would keep the limit of 18, with its scope, after a judge has checked it. It tells later work where not to look.

## 6. Count, seen, not checked

- **For the register: 142** formulas or values times flows.

| Idea | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Count | 15 | 6 | 1 | 19 | 8 | 2 | 1 | 24 | 5 | 61 |

- *18:* each optimised mixture counted once per flow it is compared with; the optimisers tried thousands of mixtures against the plain-shear limits only. A first search had missed the best mixtures (it gave 1.01 for the repair); the programme replaced it before this page was committed.
- *20:* counts every off-row case, repeats on finer grids left out.
- **Data read:** simulated viscosity and lengths of the channel at Re_τ 1000 and 5186 and the pipe at 360, 550 and 1000, all calibration flows. The channel at 1000 is a twin of an open-channel row; it is printed and set nothing. Lengths at Re_τ 550 and 1000 came from an earlier log.
- **The row guard stopped three cases** of idea 20 after their solve, because the bulk Reynolds number that came out lay near a row's: channel at Re_τ 181 (1.9% from an open-channel row), 150 (0.8% from an annulus row) and 138 (1.8% from an open-channel row). They were dropped. No target was read or compared.
- **Seen besides:** Results 25, 32, 34, 35 and 42 in part, with errors of version 1 on annulus, Couette-Poiseuille and supersonic rows; three inventor pages; a judge's report on unequal walls. No scores file, sealed file, run folder or closed data.
- **Not checked:** papers named from memory; idea 15's share of the annulus is an estimate, not a solve; 18's limit beyond first order in B. No web search was made for this page, and no prior-art check.

## 7. After the ruling on the first ten

The [judge](../judge/v2_ten_ideas.md) found my rotation filter to be a warning, not a killer: published stress models fail parts of it. So each kill here that used β was checked again. Script: [after_ruling.py](v2_ten_scripts/after_ruling.py) / [.out](v2_ten_scripts/after_ruling.out).

**Which kill lines lean on the filter**

| # | Leans on it? | Without it |
|---|---|---|
| 13 | second line only | stands: both constants vanish in plain shear |
| 14 | β, and the range | **stands,** by the table below |
| 18 | β and R = -1/2 | **stands,** by the table below |
| others | no | unchanged |

**A test without β or a wall:** -b_12 over its plain-shear value. Simulation: Brethouwer 2005, two runs per rate, low Reynolds number, unsteady; a strong hint, not proof.

| R | -1 | -1/2 | +1/2 |
|---|---|---|---|
| simulated | 0.60 | 2.2 | about 0 |
| 14 | 0.71 | **1.00 to 1.11** | 0 to 0.72 |
| 18, best mixture | **1.00** | **1.20** | none |

- 14 gets R = -1 about right and misses the rise at -1/2. 18 must give plain shear's value at -1, exactly, for any spread of lives, because infinitely long eddies with these births are symmetric about R = -1/2.

**The general form of the ideas.** "Infinitely long" belongs to my version, not to the idea.
- *18 with eddies in all directions:* already closed on record for isotropic births. No spread of lives gets -uv/k above 0.281 (`v2_rival.md`), that is -b_12 above 0.141; plain shear needs 0.146 or more. Other births are open.
- *14 with shorter eddies:* the invariant itself is lost, since pressure then acts along the stream. That is the end of the idea, not only of the version.

**Idea 11: where the size of the slow motion comes from.** It was read once, from the channel's viscosity near the centre, and used for all flows: a fitted constant, not an input per flow. The pipe's own values (0.40 to 0.57) were read only to show the miss. Read per flow it would be an input, and no rule.

**Idea 12: limits in an annulus.** Asked for before the check; the check was already done, so these come after it. Only algebra, no annulus solved.

| r_i/r_o | Inner wall, `r ln(r/r_i)` over y, mid-gap | Version 1 | Outer wall, `r ln(r_o/r)` over y, mid-gap | Version 1 |
|---|---|---|---|---|
| to 1 | 1 | 1 | 1 | 1 |
| 0.5 | 1.22 | 1.15 | 0.86 | 0.90 |
| 0.1 | 2.08 | 1.82 | 0.73 | 0.81 |
| 0.02 | 3.37 | 3.13 | 0.70 | 0.79 |
| to 0 | grows as ln(r_o/2r_i), without bound | grows as (r_o/2r_i)^0.352 | 0.69 | 0.78 |

- Near either wall both forms start as `1 ± (coefficient) y/r_w`: 1/2 here, 0.352 in version 1.
- *The kill is for the pipe.* The map fails there beyond y/R 0.3. In an annulus the outer layer reaches y/r_o of about 0.5 when the inner cylinder is thin, where the map is as wrong, but only 0.25 at r_i/r_o 0.5, where it still held. So for mildly curved annuli it isn't refuted, and it differs from version 1 by a few percent in length there. One rule for all flows needs the pipe too, so it stays dead as a version.
- Relatives, no novelty claimed: Rao's law for thin cylinders (from memory), `κ r₀ ln(r/r₀)` and `y (r/r₀)^½` in our novelty audit.

**Row guard on the data read** (parameters, not names). Clear: channel 5186; pipe 360, 550, 1000. **Twins of rows:** channel 1000 (0.35% from an open-channel row) and channel 547 (channel row 1). The second I hadn't named above. Its lengths came from an earlier log and appear only in the script's "550" column for idea 12, not in a verdict. Neither set anything.

**Count:** 12 more (14 and 18: six values, each at rotating shear and plain shear). **New total for the register: 154.**

**Still open for the coordinator:** whether the near-wall lengths of idea 20 with a prescribed stress were within "no solve".
