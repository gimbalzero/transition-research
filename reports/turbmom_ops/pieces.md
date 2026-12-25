# Version 2 in pieces (owner, 2026-12-25)

Still 1-D, still one governing equation with nothing fitted or tuned. What we got stuck on is split into pieces, each with a team lead who tries to **solve** it, from scratch where the known tools fail: new methods are wanted, not only new uses of old ones.
The pieces then have to join into one equation. This page says what each piece is and what all of them must obey.

## The pieces
| # | Piece | Lead, branch | The question | Where we got stuck |
|---|---|---|---|---|
| 1 | **Memory** | Astrid, `claude/piece-memory` | What sets how long a swirl keeps the motion it was given, in every flow? | borrowed theories give Ko 1.72 to 2.26 or forget too fast; a fifth of k/eps fits walls and uniform shear and fails in mixing layers |
| 2 | **Main flow, rotation, and averages that stay possible** | Celeste, `claude/piece-exact-motion` | How can the exchange between swirls feel shear and rotation exactly and never make an energy negative? | three families, each fails one of the two or forgets too fast |
| 3 | **Next to a smooth wall** | Emeka, `claude/piece-wall` | What do a wall and viscosity do to the exchange, does a lasting turbulent state exist in the equation, and why is the shear near the wall higher in small channels? | no form has been solved between walls; several paper forms for the wall layer failed |
| 4 | **Rough walls** | Flora, `claude/piece-rough` | What does a rough wall do, from its geometry alone? | not started; 13 rows |
| 5 | **Supersonic flow with heat** | Gideon, `claude/piece-heat` | What changes when density and viscosity vary with height, and does the same exchange carry the heat? | not started; 7 rows |
| 6 | **Other shapes** | Henrike, `claude/piece-shapes` | Pipe, annulus, curved channel, open surface, jets, wakes, mixing layers: does one tensor equation give them with no extra term? | by argument only |
| - | **Joining** | Ada, `claude/upbeat-ptolemy-prz23u` | Do the pieces fit in one equation? | - |

Four sessions build a memory principle each ([own_principle.md](ideas/round_3/own_principle.md)); their cards go to Astrid for testing. Clara keeps the walls with unequal stress; that work is asleep.

## What every piece must obey, so that they join
1. **One object.** The unknowns are the mean flow U and the two-point average R of the velocity fluctuations (with density and temperature in piece 5). A piece may need more unknowns; it says so on its first page, because all others have to carry them.
2. **One form.** Change of R = exact linear motion (main flow, pressure, viscosity, rotation, walls) + exchange between swirls. A piece changes the exchange or its memory. It never adds a term for one flow.
3. **Energy.** The exchange moves energy and makes none.
4. **Averages stay possible.** No energy of any motion becomes negative.
5. **Every observer agrees.** Uniform carrying changes nothing; turning enters only as the exact Coriolis motion.
6. **Limits.** Viscosity alone gives the exact decay; no main flow gives box turbulence.
7. **No fitted or tuned number, no flow switch, no validity window.** Choices are listed and counted.
If a piece can't be solved under one of these, that is a finding: say which, prove it if you can, and tell Ada. The list can be changed, by Ada, for everybody at once. It isn't bent in one piece.

## How a lead works
1. **First page, before trying anything:** `pieces/<piece>/page.md`: the problem in one exact sentence; what is exactly known; which assumption broke in each earlier try; what would count as solved and what as proof that it can't be. Push it.
2. **Then try, several ways.** At least three routes that differ in their physical claim, at least one invented here. Search our archive and the literature before calling anything new. Predictions and pass marks are pushed before a program runs.
3. **Paper level:** checks of about a minute. No simulation, no long job, no solve of a benchmark flow, no scores.
4. **People.** You may start up to two sessions (layer 3, on the current Sonnet; one job, one branch each) or use the project's agents. You may call a fresh judge on your people's work with a neutral brief, never on your own idea: for that, ask Ada.
5. **Nobody rules on their own idea,** and a failed test kills the equation, not the physical claim.
6. **Report** when the first page stands, and then only for a success, a failure with its reason, a surprise, or something that touches another piece: at most 120 words and a path. Push at least every 30 minutes.
7. **Closed to all:** scores files, `run*/`, `b1d/distance.md`, `data/homogeneous_shear_stationary`, `data/channel_injection_suction`, anything sealed. **No scored flow may choose or adjust anything** (`b1d/SPEC.md` section 9 lists the open ones). Piece 4 also keeps shut the
   sources held for its later test: Ma, Alame & Mahesh; Flack et al. 2019; Flack, Schultz & Barros 2020; comparison figures of Meneveau et al. 2024; the KfK 2885 results.

## Order of joining
1 and 2 first, since they are two halves of one term; then 3; then 4, 5 and 6. Pieces 3 to 6 don't wait: they work out what is exact, and what they need from 1 and 2 whatever that turns out to be. A joined equation goes to a fresh judge before anything is solved with it.

## Decisions of the coordinator
**2026-12-25, mark for the Kolmogorov constant: 1.45 to 1.79** (Astrid's question). The older "1.5 to 1.7" on our pages had no source; a judge had said so too. Rule 8 asks for the source's own spread: C1 = 0.53 with a standard deviation of about 0.055 over many experiments
(Sreenivasan 1995, Phys. Fluids 7, 2778; value confirmed by a search, the paper itself not opened), times 55/18: 1.62 ± 0.17. It holds for every test from now on.
*What it changes, said openly because the results were known first:* Kaneda's theory (1.72, the seventh form without walls) moves from just outside to inside; so do single variants of the cards of Birgit (1.77) and Dragan (1.73), which stay choices among several and no
support. All forms that failed still fail: 1.21, 1.32, 1.41, 1.82, 2.03, 2.07, 2.26, 3.08. Earlier rulings and their wording stay as they are.

## Needs from one piece to another (unjudged, 2026-12-25)
- **From piece 3 (Emeka, `pieces/wall/page.md`), as [ruled](judge/version2_wall_first_page_derivation.md) 2026-12-25; the first wording here was too broad:**
  - Only a memory applied **to the force itself** breaks the exact wall behaviour (v growing as y²). A memory on the *other leg* of the pair, as in Kraichnan's and Kaneda's theories, keeps it and stays allowed.
  - Weak swirls must follow the exact **linear motion**, shear and pressure included, not viscosity alone. For laminar flow to be stable at low speed the exchange must vanish faster than R; a memory growing like 1/R breaks that.
  - Energy only has to balance in total across the layer; triad by triad is our choice. A steady form without a time step is practical, not a demand.
  - Swirls that don't vary along the stream can't live alone: exact **without rotation or curvature only**. With rotation they can grow by themselves.
  - Growth in uniform shear is a measured fact an equation must meet for *that* flow. It is neither necessary nor sufficient for lasting turbulence between walls; use it as a cheap warning.
- **From piece 3 to 1 and 2, added 02:20 UTC:** our mean flow is a plane average, so streaks sit in R and only the exchange can let them act. Triads of one streak and two waves that vary along the stream must be able to **feed** the waves, not only scatter them: in a published reduced model
  (Thomas et al. 2014) that is what keeps Couette flow turbulent (an inference from that model, not a proof). Emeka's route A (one driving swirl) waits for the exchange: its energy balance alone picks no size.
- **From piece 6 (Henrike, `pieces/shapes/page.md`), as [ruled](judge/version2_shapes_first_page_derivation.md) 2026-12-25; the first wording here was too strong:**
  - Exact, for constant density and no viscosity: two swirls make no vorticity where neither has any (with turning or mean flow: where the mean absolute vorticity is zero). It binds the **rate**, not a memory over a finite lag.
  - The seventh form breaks it, as a rate: under 1% of the inside value at the edge, falling off fast. Its effect on any flow is unknown, so this is a mark against it, not a kill.
  - A memory with its partner **can** keep the edge clean, if it depends on the stirrers. So possible averages and a clean edge don't exclude each other. The stretching fading does **not** have the right zeros; that line is withdrawn.
- **From piece 2 (Celeste, `pieces/exact_motion/page.md` on `claude/piece-exact-motion`):** *no correlation between now and then can exceed one.* Both failed forms break it. A route that holds every correlation at one or below is written down; its tests are fixed, not run.
  - *Test 2, 2026-12-25 (8857f3a, screen-grade, unjudged):* **the first rule built on it fails in the box.** It cures the case without main flow and does no harm with stretching or turning alone (one exception, coarse step). With both together averages go negative (to -3.7), some runs blow up, and in five cases it is worse than no rule at the finer step.
    Broken assumption: that limiting the *correlation* also limits the *response*; near empty directions the clip amplified pushes up to 23 times. The inequality stays exact. A second form that never amplifies (form 1b) has its marks fixed and is running; it was made after the hard cases were known. If it fails, somebody other than Celeste says what is closed.
- **From piece 4 to 3 (Flora, `pieces/rough/spectrum_inertia.md` on `claude/piece-rough`):** [ruled](judge/rough_symmetry_statement_derivation.md): over a wall even in all directions, mean shear and slow uniform cross-flow feel the same depth, inertia included; slow changes of the streamwise shear feel another. That it then acts as a smooth wall moved down, or when drag starts to rise, is **not** shown.
  Question to piece 3, once there is a first exchange near a wall: how does it answer when streamwise and cross-flow swirls feel walls at different depths?
- **Shared stirring, as [ruled](judge/version2_shared_stirring_derivation.md) 2026-12-25** (Astrid's route 1; Celeste's route 3; Anselm's card): *"what three swirls share can't end their grip"* is wrong. A **single** steady gradient already weakens what the three hand down, summed over directions; it isn't the averaging over flows that does it. Only plain carrying drops out.
  Large lasting swirls weaken the hand-down at first with strength 1.05 (straining) and 2.39 (turning), confirmed independently, *in a chosen start and with the small swirls kept round*; letting them be strained about doubles the first. Turning by the main flow and by large swirls act alike in this order.
  - **Reopened by the judge:** one time per trio, taken from the stirring's action on its source (Astrid's form b), isn't excluded: at three equal sizes it is 0/0 with a finite limit. Whether it is any good isn't known; it still needs a cut of the ladder. Written out in `pieces/memory/form_b.md` (5a8cedcf, unjudged). *Coordinator:* not computed until there is a physical reason for one cut; six cuts and six numbers would only invite a choice by the answer. It is a box form: across a layer it isn't defined.
- **From piece 5 (Gideon, `pieces/heat/`), as [ruled](judge/version2_heat_first_page_derivation.md) 2026-12-25; the first wording here was wrong:**
  - Right: with velocity and heat times the square root of density, carrying keeps both squares in the full gas equations, sound included.
  - **Wrong: that the exchange of pieces 1 and 2 takes over unchanged.** The new variables aren't quadratic. The forms need the mean density in place of the true one, which drops density fluctuations of about 10% (Mach 1.5) to 30% (Mach 3), and then carrying keeps either energy or blindness to uniform motion, not both. Open.
  - In round turbulence one memory for heat and momentum gives the measured temperature constant (0.76, mark 0.6 to 0.9) but too high a heat-flux spectrum; no rule tried passes both marks (unjudged).
  - Sound lowers a swirl's stress by about 1 to 4% at the rows' own Mach numbers (linear estimate; Gideon's 5.5% used too wide a range). It can't be argued away against limits of 1 and 2.3%; a declared omission, and so are the density fluctuations.
- **From Cosima's card** (parked): swirls get out of step more than ten times sooner than they become unpredictable. So most of the forgetting is orderly: known neighbours strain the three at different rates. Which rate, and whose, is open.
  - *Energy against uniform motion when density varies* (`pieces/heat/both_demands.md`): [ruled](judge/version2_density_demands_derivation.md) **unsound as a whole; demand 3 stays as it is.** Right: no rho^n u with the true density keeps both. Wrong: that plain velocity and enthalpy give up only a small known amount.
    The kept mean-flow pressure on a swirl does work that is in no account, the mean wall-normal drift that carries the heat does too, the total stress isn't guaranteed, and alone in a small box without viscosity the energy ran away (10^4 times). The judge names one escape: plain velocity with mean-density weight and div(rho_m u) = 0, whose price is a wrong divergence.
    *Coordinator:* one page comparing that escape, then this piece waits for a first joined form at constant density.
- **First two memory cards tested** (`pieces/memory/cards_1.md` on `claude/piece-memory`; the six deciding variants [repeated independently](judge/memory_cards_1_examine.md) with the same numbers): none of 16 variants is inside all four marks.
  **A finding that steers all of us:** the classical closure, with a sharp cut at the swirl's own size and exponential memory left unchanged by shear, can't meet Ko, skewness and the direction of weak shear together, *whatever its one number*. Shown for that number from 0.20 to 0.80. So another way to derive that number won't do;
  something else has to change: the cut, the shape of the memory curve, or how shear changes the memory.
  - **The ladder** (Anselm's card and Astrid's `pieces/memory/route_1_operators.md`, separately; unjudged): blind to carrying means the three and their stirrer share one time; that time needs four swirls, theirs five, and so on. No physical reason for a cut is known. Three cuts gave Ko 1.39, 1.53 and 2.21.
  - *Four ways past the ladder* (Folke, `ideas/round_3/ladder_candidates.md`, unjudged): sum it; **build up from the smallest swirls, each new size a weak outside wind on those below**; **stop where the least is thrown away**; bounds without a cut (not admitted before).
    *Coordinator, before any number:* the third is tested first, in its form F3 only (time per trio = pi/(2c), c from the exact stirring at one instant, weight one, stretching and turning included), once, against the marks in Astrid's tests. No other curve or norm is tried afterwards if it misses. The second goes to a grower. Neither was picked for a number: none was known.
  - **A stirrer that gives and never pays** (Astrid, by hand; with the judge): without viscosity weak swirls in a drawn stirrer never lose *total* size on the average. The bound is right for a finite set of swirls of equal energy; that such a memory can't settle does **not** follow (ruled). That Celeste's cap on each draw is the missing bill was proposed and **withdrawn** by its maker: the energy a stirrer loses bounds only the total, not each direction. Celeste's inequality for the average stands without it.
  - **Henrike's fading, form W** (`pieces/shapes/page.md` part 15): only what a stirrer does *unevenly* across a swirl costs it its grip. It meets the three demands by construction. [Tested by an examiner](judge/memory_form_w_examine.md), screen-grade, nothing put in: **box constant 1.56 (mark 1.45 to 1.79): holds. Skewness 0.668 (0.52 to 0.62): fails.
    Weak shear with the memory held: momentum 0.23 (0.44 to 0.76) and direction 0.09 (0.12 to 0.28): fail.** The next order of the form, an open choice on the page, has no finite answer. The change of memory by the shear was left out for every rule so far; it is computed next, with Kaneda's published values as the control.
  - **Large swirls as main flow** (Astrid, `pieces/memory/large_as_main_flow.md`, 69eed84f, unjudged): right in the limit, but no closure; the clock is set by swirls of nearly the same size, so it needs a border, a chosen number.
- **A consistency demand on every closure** (Astrid's; [tested on two exactly solvable cases](judge/counting_demand_examine.md) by Ebba: **stands with limits**, screen-grade): *it must make no difference whether a large swirl is counted as main flow or as turbulence.* Exact in both cases. Use only the corrected wording in the report: the formula printed on Astrid's page misses the direct work of the given swirls.
  - **The seventh form fails it for large random turning**, by hand: counted as main flow the turning changes nothing, counted as turbulence it cuts all transfer. The cause is that its memory leaves out the main flow, not that its loss is pressure alone. The equal strain that comes with such turning wasn't computed. Kaneda's theory and the eighth form: not checked.
  - *Building with it* (Astrid, `pieces/memory/build_from_counting.md`, 8ba9d4f1; with a judge): if the main flow moves the three-swirl correlation exactly, the demand fixes what **much larger** swirls do, with no number: they move the three together, **and** make them lopsided together, which feeds the correlation again (this second part was in no earlier form). For well separated sizes the ladder then ends by itself.
    For swirls of like size, where most of the strain is, it says nothing. Form W can then be at most a small extra. And the answer to weak shear and the wear by large swirls become one and the same quantity.
  - It tests consistency, not truth: a rule blind to turning on both sides passes with 0 = 0. A pass is no evidence. At lowest order it separates nothing. Unfair uses are listed in the report.
  - *For pieces 1, 2 and 6:* a memory rule that has large swirls but not the main flow in it is inconsistent by this measure. Form W is such a rule as it stands (Henrike says so); that is its next repair. Its origin (Henrike, part 16, d23838f8; with a judge): one exact term of six in the equation for a velocity's sources; that it alone ends the grip is assumed, selected by the demands.
- **State results as operators on fields, not per wave** (Henrike, part 14, unjudged): in round jets and spatial mixing layers, 4 of the 5 free-shear rows, waves with energy-conserving triads don't exist. Wakes fit the wave form.
- **The memory test program is ready** (`validation/turbmom_v2_memory_bench.py`, same branch): it gives back the three known theories. Cards are tested by somebody other than their maker.
- **Coordinator, corrected 2026-12-25:** I wrote that pieces 2, 3 and 6 all reject a memory on the receiving side. That was wrong. Piece 3 rejects it on the force only, piece 6's argument against it didn't hold, and piece 2 doesn't reject it. A three-swirl correlation that itself moves, fades and is limited stays the first shape to try, not the only one allowed.
- **From piece 4 to 1 and 2 (Flora, `pieces/rough/no_waves.md` on `claude/piece-rough`; unjudged): a common frame.** Mean flow and pairs exact; the three-swirl correlation T moves with the exact linear motion and is fed by its exact Gaussian source; **only its fading is not exact.** Then:
  - the exchange makes no energy for *any* fading, on any wall, as long as T is symmetric in its three members;
  - pipe, ring and smooth channel follow by symmetry. Not given by the frame: averages that stay possible.
  - Demands on the fading: written with operators (linear motion, pressure, R), never with "size of wave k" or "distance to the wall"; it respects every symmetry of the fluid region; it reads the shape only through these; T stays symmetric.
  - *Withdrawn by Flora:* that forms 7 and 8 give two answers for one steady flow. Averaged over time over one surface, the counting is unique. It is no proven defect.
- **Sand grains:** 8.5 is not an input for the five sand rows; it would be an output. The brief said otherwise and was wrong.
