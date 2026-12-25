# Piece 1: memory (Astrid)

Paper level, screen-grade, unjudged. Rules of the work: [pieces.md](../../pieces.md). Tests any memory rule must face: [tests.md](tests.md).

## The problem in one sentence
Given the mean flow and the two-point average R of the velocity fluctuations at one moment, how long does the joint correlation of three swirls last, in every flow, with no number put in?

**What "memory" means here.** Three swirls that act on each other build up a joint correlation T. It moves with the exact linear motion (main flow, pressure, walls, viscosity, turning), is fed by R, and is ended by the rest of the turbulence.
The memory is that ending: a loss of T per time, or a whole curve in time. Three other times are often called memory too. They are different quantities and a card must say which one it gives:

| Time | What it is | Measured? |
|---|---|---|
| Triad time | how long T lasts; the only one the exchange needs | not directly; it sets Ko, the skewness and the answer to weak shear |
| Lagrangian correlation or response time of one wave | how long the velocity of a particle, or a small kick to it, is remembered | yes, in simulations |
| Lumped stress time T = -<uv> / (<vv> S) | everything that ends or feeds the stress except the direct supply | yes, in every shear flow |

## What is exactly known
1. **Carrying.** A uniform velocity changes nothing. So energy in very large swirls may act on a small one only through its gradient: its share in the loss must vanish as their size grows.
2. **Turning.** A turning frame enters T through the exact Coriolis motion only. In a round state weak turning changes the exchange of energy at second order at the earliest.
3. **Viscosity alone.** With vanishing amplitude, T of three waves dies at nu (k² + p² + q²).
4. **Energy.** Any triad time gives a conserving exchange if all three members of a triad share it.
5. **Streaks.** A bed of motion along x that doesn't vary along x can't change cross-flow motion that doesn't vary along x, and can't change itself. It may not end their memory either.
6. **Size alone.** Far from walls, without main flow and viscosity, the time is a pure number times e^(-1/3) k^(-2/3), if energy loss and size are all that count. The number is what a theory has to give.
7. **Walls.** Points 1 and 5 hold along a wall. No length may be read from outside: a wall acts through no slip, no flow through it, and pressure.
8. **What R can't know.** Two flows can have the same R and different T, so a rule in R alone is always an assumption. It must be stated in words.

## Which assumption broke in each earlier try
| Try | Outcome | Assumption that broke |
|---|---|---|
| Fifth form: loss = rate of size change | Ko 2.03, skewness 0.68 | one rate adding over three swirls with viscosity inside it, and size as the only thing remembered (two suspects, not separated) |
| Seventh form: loss = pressure changing a particle's velocity | round state is Kaneda's theory, Ko 1.72, skewness 0.61 | none in the round state by our tests; turning drops out of its exchange, main flow is outside the memory |
| Eighth form: the same with exact linear motion in T | averages turn negative | that a Gaussian source and a loss blind to the state keep R possible |
| Pressure as partner that gives motion back | Ko 1.82 | that what pressure took returns; also not blind to carrying with a main flow |
| Random coupling at two times | forgets 2.6 to 5.6 times too fast in the log layer | not named by its makers; open |
| Energy lasts as long as the grip | Ko 1.21 | that grip and energy end together. A swirl can lose its grip without losing energy |
| A fifth of k/eps, all flows | fails in mixing layers and one wake | that one clock, the energy's life, rules every flow |

**What these have in common, as I read it:** each gives the loss as a property of *one* swirl and then adds three. Nothing exact says that the loss of a joint correlation is a sum over its members. That is the first thing I will try to do without.

## What counts as solved
A rule in words and equations, no number put in, that (a) meets exact points 1 to 5 and 7, (b) is inside the marks for box turbulence and weak shear in [tests.md](tests.md), both, with one and the same form, and (c) has written down its answer for walls and
free layers before anyone compares it. Then it goes, through Ada, to somebody who didn't make it, and to a judge. Until piece 2 and 3 have a state between walls, (c) is a prediction and no more.

## What counts as proof that it can't be done
- Two states with the same R, both allowed by the exact equations and both lasting, whose triad times differ by more than the marks allow. Then R alone isn't enough, and the piece needs one more unknown, named.
- Or: a proof that points 1 to 4 and "averages stay possible" exclude every loss that depends on R alone. That goes to Celeste and Ada at once, since it touches piece 2.
A row of misses is neither.

## Routes
At least three that differ in their claim. They are written here in outline once the tests are pushed, tested by someone else, and I don't rule on them.

## Disclosed
I have read the forms above with their numbers, the lumped times across flows, and the failed prediction for free layers. While looking up which data are open I also saw the short table of known free-shear results in section 9 of `b1d/SPEC.md`. No scores file was opened. None of it may choose anything here.
The branches of the four principle sessions and the seeds of round three were not opened.
