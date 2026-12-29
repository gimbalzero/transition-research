# Which settled state counts? (Eydis, 29 December 2026; question from Ada)
**HINT: one hand, on paper, unjudged. Nothing was run.** Theorems marked [m] are quoted from memory.

**Answer in four lines.**
1. The molecules' own agitation, let go to zero, does rank states, with nothing chosen. **In a box of fixed size the ranking is wrong for real flows:** if turbulence can die by itself and laminar flow is stable, it always names laminar flow.
2. **Let the flow be endless first, then let the agitation go.** Then the agitation drops out: what counts is whether a wide patch of one state grows into the other.
3. **It does hang on what is held fixed,** but the direction settles that: patches side by side across the stream share the pressure gradient, patches one behind the other share the flow rate.
4. So the rule is a test on fronts, not a likeliest state: "the state that takes the ground" (F5 of `push/other-foundations/page.md`). **Lucasta had the heart of 2 before me** (`push/large-exact/lucasta/reply.md`, section 4: endless plan and long time first, weak noise last, and the noise drops out). Added here: why the box ranking fails, the argument for the limit, and 3. *(Credit corrected after the judge's commit.)*

## 1. A box of fixed size
Exact motion with agitation: du = b(u) dt + noise of strength 2 theta N, N the viscous losses (forced by the fluid at rest). As theta -> 0 [m: Freidlin & Wentzell] the settled chances go as exp(-V/theta) with

    b . grad V + grad V . N grad V = 0

and leaving a stable state takes a time exp(W/theta), W the least cost of a way out. *N counts:* where b isn't a pure descent, another shape of noise ranks otherwise. Molecules fix N, so no choice is left.

**Two states, by hand.** L (laminar, linearly stable) is left at rate a = exp(-W/theta). T (turbulent) is left at rate d. Share of time in T: a/(a + d).
- T never dies by itself: d = exp(-W'/theta), and the larger of W, W' wins. A true ranking.
- **T dies by its own motion** at a rate d0 > 0, however small: a/(a + d0) -> 0. *L wins at every speed.* For pipes, finite lifetimes are reported (Hof et al. 2006, search summary only); real pipes at high speed are turbulent. So this limit answers a question nobody asks.

**Size of the times.** Water, gap 1 cm, .5 m/s: a swirl of the gap's size with a thousandth of that speed holds about 1e-10 J; theta stands for k_B T = 4e-21 J. W/theta is then of order 1e10, and the waiting time exp(1e10). (The thousandth is only an example. A seed ten thousand times weaker in energy still gives exp(1e6).) *In a laboratory the start and outside disturbances decide, never the molecules.*

## 2. An endless flow first
Cut the plan into cells, each L or T: T dies at rate d, lights each neighbour at rate l, and L lights up by itself at rate a.
> For such a process, in which more T never makes less T, the settled share for a > 0 is at least that of the process with a = 0 started full of T. As a -> 0 it falls to a settled state of a = 0 that isn't below the fullest one, so it **is** the fullest one.

So the share of T as a -> 0 is positive if and only if T can live on by spreading. For nearest neighbours on a line that is the same as a positive speed of its edge (stated in print for this family, e.g. [1401.2570](https://arxiv.org/abs/1401.2570), search summary). *How strong the agitation is, and its shape, no longer matter.* A fixed box has the other order of limits: the same process always dies there.

*For equations of averages* (a closure): let the averages vary slowly along the plan. If both states are stable, take a front between them. T counts if the front runs into L. For one unknown, q_t = D q_zz + f(q), the sign is that of the integral of f between the states, one speed only. If L can't stand small swirls, T always advances and no test is needed.

## 3. What is held fixed
The mean flow is incompressible and pressure hardly varies across the stream.
- **Side by side (across):** both feel the same pressure gradient. The rival of a turbulent state at Re_tau is laminar flow *at the same Re_tau*, with a far larger flow rate.
- **One behind the other (along):** the same fluid passes through both. The rival is laminar flow *at the same flow rate*, with a smaller gradient.

A patch dies if it shrinks in either direction. So:

| T's edge gains across / along | patch of T in L | patch of L in T | counts |
|---|---|---|---|
| yes / yes | grows | dies | T |
| no / no | dies | grows | L |
| mixed | dies | dies | the start; or stripes and spots |

"Along" both ends drift downstream: what counts is whether the two ends move apart. With the total flow rate or total force of a finite plan held, a share of each can settle, as with ice and water. Plates that move: the speed difference is shared in both directions.

## 4. What it asks of a closure, and its gaps
- *Needs:* the closure in time, with averages varying slowly along the plan, transport by swirls included. No number. It costs a direction more than the settled equation.
- *Not covered:* (a) a flow confined on all sides, or a net of few waves: no room for fronts, so no answer. (b) Several unknowns: a front may lock, split or have several speeds; with three states the test may go in a circle. (c) Fluid turbulence isn't shown to obey "more T never makes less T"; near onset, turbulent patches are known to drain the flow behind them. (d) A closure's front needn't move like the fluid's.
- *Choices:* that the endless flow is meant (that is what a 1-D row says: alike along the plan); the order of the limits follows from it. Slow variation along the plan is an assumption.
- *Kills it:* a closure with one living state whose front answer changes with the way the front is started, while both states are stable.
- Far above onset I expect T to win both ways. Then the rule only says: *take the living state wherever its edge gains*; it earns its place at low speed, with strong rotation, and when a closure has two living states.

**Archive searched:** quasi-potential, Freidlin, contact process, directed percolation, front, takes the ground, which solution counts, bistable, metastable.
