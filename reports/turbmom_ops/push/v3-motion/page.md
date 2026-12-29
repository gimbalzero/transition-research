# Version 3: the motion itself (Ealhswith)
**Status, 29 December 2026, 15:03 UTC.** *Question now:* how can cycles stack at higher speed, if not as stretched copies? *Judged* (Leoba, both against the author): the first form of the rule is UNSOUND, the first run plan NOT TESTABLE ([rule](../../judge/v3_selection_rule_derivation.md), [plan](../../judge/v3_first_runs_plan_gate.md)).
*Failed:* every rule tried here that picks one single motion; sections 2 and 3 are rewritten and wait for a new judge. *Running:* nothing; the first runs were stopped unread. *Next:* the judges on sections 2 and 3 and on [door 2](stretch_and_repeat.md), which seems to close for one motion in a box; then what sets how many patches of each size start.
The first page is in commit 05413cf.

## 1. What is known
Read in the papers' texts unless "memory" is said.

| Source | What was done | What it means here |
|---|---|---|
| Kawahara & Kida 2001, through the review [Kawahara, Kida & van Veen 2006](https://npg.copernicus.org/articles/13/499/2006/) (the 2001 paper itself wasn't read) | small Couette box. "We first perform direct numerical simulations", then search for a repeating motion with two symmetries imposed. Its swirl strengths fit the full run of that box; [the 2012 review](https://arxiv.org/abs/1108.0975) says the same of the mean flow. In 2001 they also found a gentler motion there, its profile "closer to the laminar" | the run came first and led to the motion. One box, two answers |
| [Viswanath 2007](https://arxiv.org/abs/physics/0604062) | same kind of box, Re 400, six repeating motions, first guesses from a turbulent run. Speed number over the gap 56.9 for the gentle one; 66.3, 66.9, 66.8, 68.4, 68.6 for the bursting five | the five differ by up to 7.1% in friction, in one box |
| [Waleffe 2003](https://chaosbook.org/library/WaleffePF03.pdf) | steady and travelling motions followed to the lowest speed at which they exist, over all boxes | the only candidate without a chosen box or branch: section 2, (a) |
| [Lucas & Kerswell 2015](https://arxiv.org/abs/1406.1820) | flat flow, 86 motions at Re 60: weights from theory no better than equal ones there; at Re 24 four motions gave the averages well, equal weights almost as well | theory's weights aren't refuted, and haven't paid off |
| [Page and others 2024](https://arxiv.org/abs/2212.11886) (abstract and introduction) | weights that work, learned from the run | no weights from theory |
| [Azimi & Schneider 2020](https://arxiv.org/abs/1912.04850), [Eckhardt & Zammert 2018](https://arxiv.org/abs/1710.00741) | single motions followed to high speed; the first keeps its size in wall units, in a box taken from spectra of turbulent simulations; the second shrinks with speed | a single motion can live at the wall at any speed |

**Our own record.** `ideas/scout_2026-12-16_wall_offset.md` charter 1: the choice of branch "is the whole content". `ideas/scout_2026-12-16_cross_field.md` charter 1: the wall layer's own averages, no motion picked; waited for a ruling. `ideas/scout_2026-12-12c.md` charter B: not assigned, no solver.
**Konrad, round four** (`ideas/round_4/konrad/`), which I had missed at first: weights from instability, parked for want of a rule where to cut the sum; a ladder of motions each at its lowest speed, given up by its author, because steady repeating patterns can't live in a flow that stretches (his Result E).

## 2. Which solution counts?
| Rule | Where it ends |
|---|---|
| (a) the one at the lowest speed, over all boxes | *Well defined, no box or branch chosen. Closed as a rule for the wall layer, on published numbers.* Wall to middle: 15 wall units in Couette flow, 44 in a channel; pattern 166 x 83 against 274 x 105. If the wall layer were this motion, it would have to be the same under both flows. The channel's appears at bulk number 860, "significantly lower" than where turbulence is first seen. And it exists at one speed: above it branch and box must be picked after all |
| (b) the least unstable | picks laminar flow, which is stable at every speed in Couette flow (stated in the 2006 review) |
| (c) the greatest friction among exact motions | no physical argument known to me; not tested |
| (d) the one a full run comes near | the run chooses |
| (e) all of them, weighted by theory | *Not usable as first written.* Shifts in time, x and z must be taken out of the weight; if turbulence can die, the plain sum settles on a wrong value (0.256 against 0.294 in the judge's example, repeated in `programs/check_numbers.py`), so the dying rate must be in it; and the order of the sum, the search for motions and the symmetries are choices. Done properly it is another way to compute what a simulation gives |
| (f) one very long motion | if averages over a long motion settle, any typical one does (idea: Kawasaki & Sasa 2005, through the 2006 review). Typical means drawn as a run draws it. Again a simulation |

**The choice does matter.** Five published bursting motions in one box differ by up to 7.1% in friction; the benchmark allows 1% on Couette friction.
**Answer to the first question of the brief:** no rule is known here that picks one motion for a physical reason and stands up to published facts. By the brief's own stop, the search for *one picked motion* ends. *Not shown:* that no such rule can exist.

**The first runs.** Planned to see whether the box changes the friction. Stopped at about 15:00 UTC, unread, never to be used: the judge found the lines not fixed, and the 7.1% above, known before, had already settled what they were to decide. I should have seen that before I started them.

## 3. Can cycles stack as stretched copies?
The simplest answer to "higher speed": a cycle stands on the wall, a stretched copy above it, and so on.

**Setting.** Flow over a plane wall, total stress u*² the same at all heights considered, steady averages < > over x, z, time (or over many flows). Mean U(y), departures u, density 1.
**Demand S (the stack).** Averages repeat when lengths and times are stretched by some factor s > 1: U(s y) = U(y) + D with D fixed, and averages of the departures' speeds and pressure (over density) are the same at y and s y. This holds for exact copies, for copies repeating in time, and for any crowd of them.

**Step 1, energy (exact).** For the whole flow between y and s y, per area of wall: work done by the stress at the top less at the bottom = heat made between + what the departures carry out.

    [ U u*² ] = H + [ J - nu dk/dy ],   J = <v (u.u/2 + p)>,  k = <u.u>/2,  [f] = f(s y) - f(y),
    H = nu * integral from y to s y of ( U'² + <grad u : grad u> )

**Step 2.** By S, [U] = D and [J] = 0. The term nu dk/dy is of order nu k/y and vanishes against D u*² as y+ = u* y/nu grows. So **H -> D u*²**.
**Step 3.** Stretched copies have gradients that fall as 1/y at fixed speed, so for them H = nu * (a fixed number) * u*²/y -> 0.
**Hence D = 0:** stretched copies carry no speed gain. With D > 0 the gradients can't be those of copies. Averaged over the layer from y to s y,

    y² <grad u : grad u> / u*²  is of the order of  (D/u*) y+ ,  growing without end.

**In words:** each cycle further out has the same share of energy to turn into heat, and viscosity only does that in fine motion. So a cycle at height y must hold ever finer motion of its own as y+ grows. It can't be the lower cycle enlarged.

**What this rests on.** Exact: step 1, momentum, no slip not even needed. Assumed: S; constant stress. No measured number enters. That heat balances the gain in such a layer is textbook; only its use here is ours.
**What it doesn't say.** Nothing against cycles whose *large* parts are copies while the fine parts differ, which is what everybody expects. Nothing on the wall layer itself, where y+ is small. Nothing against motions that get infinitely fine in the limit.

## 4. What is left, and what I would do next
| Door | Needs | My view |
|---|---|---|
| 1. Large parts copied, fine parts replaced by a rule for the heat they make | a closure: the very unknown of versions 1 and 2 | belongs to a combination; Ada's part |
| 2. **Motions that repeat under stretching in two ways at once:** outwards from the wall, and downwards into their own fine parts, with the heat made at the bottom of the second ladder | time-dependent (steady ones are barred by Konrad's Result E); whether such a motion exists at all is open | next. First a paper question: does the equation fix D for a given pair of ladders, or leave it free? If free, this door closes too |
| 3. The wall layer alone, all its motions | a simulation; numbers from our own simulations are barred from the equation | closed by the rules, not by physics |

## 5. Lab book entry (for Ada)
**29 December 2026, version 3, first day.** *Question:* which exact motion of the fluid is turbulence, and how do cycles stack? *Reasoning:* sections 2 and 3. *Outcome:* one picked motion: no rule stands (author's word, waits for a judge). Stretched copies can't stack (HINT, waits for a judge). The first form of "all motions, weighted" was judged unsound.
*Broke on:* weights without the shifts and without the dying rate; a plan whose question was already answered by a published table. *Taught:* before a run, ask whether a number already known settles the decision; search the record for the idea under its author's words, not only its technical names.
