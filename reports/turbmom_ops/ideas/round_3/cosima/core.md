# Cosima: three cores on memory, from information

**Order of events, stated because the brief asks for commit and push first.** The text below the line was composed before I opened any page of `reports/turbmom_ops` but the brief (the one-page map is shown to every session at its start).
The command that should have saved, committed and pushed it was refused as a whole by the push check (a shallow clone made an old log look stale). The commands sent along with it did run, and printed five pages: order of work,
requirements, equation 8, nothing to give, memory across flows. I noticed afterwards. The text is as composed, not changed in the light of those pages, but no commit proves it. Not edited from here on.

---

## What I mean by memory (a definition that can be measured)
Take one swirl: a wave packet or a mode with velocity `u`. Let an observer know the whole flow at time 0. At time `t` the observer predicts `u(t)` as well as anyone can.
`C` is the covariance of `u(t)`, `P(t)` the covariance of what is left unpredicted. Then
- remembered fraction `R(t) = 1 - P/C` (a matrix if `u` has components); memory time `= integral of R dt`;
- information about the past: `I(t) = 1/2 ln(det C / det P)` when `u` is Gaussian.

`I` doesn't change if `u(0)` and `u(t)` are each put through any known invertible change. So a moving, turning or even tumbling observer finds the same `I`, as long as the motion is known. The usual two-time correlation lacks this: carrying a swirl past a fixed point spoils it, though nothing was forgotten.
It can be measured in a simulation: run many copies that differ only in the smallest scales, and see when they part.

## Core 1. Only news destroys memory
**Claim.** A swirl forgets at the rate at which news enters it, compared with the motion it already has. News is the part of the push from other swirls that couldn't have been predicted from the past. Everything predictable moves, turns, stretches or weakens the swirl, and destroys nothing.

**Why it should hold.** For `du = L u dt + kicks`, kicks of strength `F` and any known `L(t)`: `dP/dt = L P + P L^T + F`, and the same for `C`. Then exactly
`dI/dt = -1/2 trace[ F (P^-1 - C^-1) ]`.
`L` has dropped out. Mean shear, rotation, uniform carrying and viscosity sit in `L`; they can't appear in the rate of forgetting except through `F` and `C`. With one component and a steady state, `R = exp(-F t / C)`: the memory time is **motion squared over news per time**.
What isn't exact: that the pushes act as kicks, linear in between, and who supplies `F`. That has to come from the other swirls' own motion and memory, so that the loop closes without a number.

**What it says**
- *Near a wall.* The wall itself brings no news: its effect on a swirl is fixed by the swirl. It limits which swirls exist, and so who can send news. In the viscous layer motion fades but isn't forgotten; what forgets there does so because of news from above.
- *Uniform shear.* Shear forgets nothing. It carries a swirl to smaller scales, where more news arrives. Memory shortens by the journey, not by the shear itself.
- *Free layer.* Quiet outside fluid sends no news. Memory at the edge is long compared with a guess from local motion.
- *Rotation.* No forgetting by turning. But turning scrambles the pushes that would have added up, so less news is delivered: memory should lengthen.
- *Viscosity alone.* `I` stays constant for ever. A dying flow remembers.

## Core 2. Ignorance climbs
**Claim.** All news begins as ignorance of the smallest motions. A swirl's memory is the time that ignorance needs to climb to its size, handed from swirl to larger swirl. It is finite even when the first ignorance is infinitely small.

**Why it should hold.** If the observer knows everything at time 0 there is no other source. Each step takes about a turnover time of its size; turnover times shrink quickly enough toward small sizes that the sum converges and is ruled by its last, largest steps. (The climb is Lorenz's 1969 picture of predictability. What I haven't seen is its use as the *definition* of the memory that sets the stress; to be checked in step 2.)

**How it differs from core 1.** Core 1 gives a rate now. Core 2 gives a delay: a large swirl forgets nearly nothing at first, then quickly. `R(t)` is flat at the start, not a falling exponential. And uniform carrying by known larger swirls drops out by itself, because the observer knows them.

**What it says**
- *Near a wall.* The ladder of sizes below a swirl is short, and ends at sizes viscosity rules. Ignorance needs a seed there, so memory in the wall layer is longer than its turnover time, and grows as Reynolds number falls.
- *Uniform shear.* Shear can stretch ignorance as it stretches motion; both `P` and `C` feel the same `L`, so their ratio doesn't notice.
- *Free layer.* News climbs from inside the layer only.
- *Rotation.* The climb is slowed where turning is faster than the turnover, so for the large swirls first.

## Core 3. Forgetting is export
**Claim.** The flow's equations without viscosity destroy no information at all (volume in the space of all modes is conserved). A swirl forgets by handing what it knows to links between many others, where no one can read it. So memory time = information held / information handed out, and one can keep a budget of it as one does for energy.

**What it says.** Two swirls that exchange only with each other never forget; forgetting needs many partners. Few partners (near a wall, at low Reynolds number, in thin or flattened motion, under strong rotation) means long memory. Mixing between equal partners exports nothing: it is a move inside the set. This is the weakest of the three: "where no one can read it" needs a reader, and choosing one is where a hidden number could slip in.

## What would count against them
1. Core 1: a flow where known, steady turning or straining lowers `I` with the pushes held the same.
2. Core 2: copies of a flow that differ only at the smallest scales and part first at the largest.
3. Cores 1 and 2: the news needed to close the loop can't be computed without a chosen cut between "known" and "news".
4. All: the memory of information is not the memory the momentum stress needs. This is my main doubt. A stress can fade because swirls dephase in a perfectly known way: forgetting isn't needed. If so, my definition is right and still the wrong quantity.
