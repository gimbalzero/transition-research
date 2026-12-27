# Is the full system, memory moving, singular near energy 0.23 to 0.25? One test, on paper (Fitzwilliam, 2026-12-27, asked by Ada)
**Nothing here was run.** Numbers are from logs already pushed. A run needs its own plan, judge and row-guard check.

## In short
- **Cheap and clear (about 4 core hours):** was it the held memory that stopped net A? One 2 x 2 matrix at three kept states and two controls tells.
- **Not to be had from the kept states:** whether *form 1c* is singular there. From state 15 (energy 0.229) on they aren't states of possible averages, and the cap has no meaning for impossible ones. That needs new states between 0.18 and 0.25, so a new search. The same matrix, read at each of its states, then gives the answer.

## What "singular" has to mean
Take the whole balance N(R, q) = 0, the mean flow following R and the memory computed anew from R. Its derivative at fixed stirring is J:

    J d = [N(R + e d) - N(R - e d)] / 2e,     each N with its own memory, cap included

A round of net A uses J without the change of the memory. J is singular if some d other than 0 has J d = 0. Then the path turns back in q, or another path meets it.

**Counting negative values isn't enough** (my fault in [stall.md](stall.md)): a complex pair changes sign without J being singular. Along a path a true zero is, as a rule, one real value alone, and then the **determinant changes its sign**. So the determinant is what to read.

## The test
Take the two softest directions of the held system as C and what they move as B (two columns each, kept from the looks). Solve

    J V + B g = 0,     C' V = 1          (V: two fields,  g: a 2 x 2 matrix)

- **J is singular exactly where det g = 0**, as long as this larger system is regular. It should be easy to solve, because the two hard directions are taken out: with their waves held, the held system took 10 steps.
- If it is *not* easy, there is a third soft direction. Then the answer is "undecided", and it shows.
- g has the size of the smallest stretches, so it compares with 0.04 at state 15 and 0.0008 to 0.007 at 20 to 23.

| Where | Why |
|---|---|
| Control 1: the small flow of [joint.md](joint.md) at Re_tau 20, one state on each side of its largest stirring | J **must** be singular between them, the held system isn't. det g has to change sign, or the program is wrong |
| Control 2: state 14 (energy 0.183) | last state with averages possible within 4e-7; g should be far from zero |
| States 15, 16 and 20 | before the first change of the held system, after it, and where it is softest |

**Cost.** One J d is two memories and two sums. A sum takes 9 s on one core, a memory under 20 s, so about 1 minute. Two columns at 15 to 35 steps: 0.5 to 1.2 core hours a state; with the controls and the check of e about **4 core hours, 1 to 1.5 hours on one machine**. (Memory time read off the looks' start, not timed by itself.)

**Lines, to be judged first.** Both controls come out as said. e = 1e-3 and 1e-4 of R's size give the same g within 10%. The larger system is solved to 1e-3 in 35 steps, by what is really left. "Soft": smallest stretch of g under 0.01; "not soft": over 0.03; between them undecided.

## What each answer would mean
| Outcome | It means | It doesn't mean |
|---|---|---|
| Not soft at 15, 16 and 20 | The held memory stopped net A. A solve with the memory's own change should pass | that 1c has a steady state without stirring, or that these states are states of 1c |
| Soft at 16 or 20 | The full system too is almost singular at *these* averages. A better solver of the same kind would stall as well | that 1c is singular: these averages aren't possible ones |
| det g changes sign from 14 to 15 | A singular point of the full system on every smooth way between the two, on this net and with these ages. The first with a claim on 1c, as 14 is nearly clean; 15 isn't, so to be repeated in the new search | a turning or a branch by itself. If what J can't reach has a part along the stirring, the path turns back in q; if not, another path may cross |
| No change of sign | no *single* passage between those two states | none at all: two passages between them would cancel |
| e matters, or the larger system is hard | undecided | anything |

In no case: turbulence, stability in time, other nets, or the state without stirring.

## Why the possible averages matter most: a picture, not a result
Let r be the energy of the waves (4, 0) and (4, 4), s > 0 the little stirring they get, a their stiffness (falling with the streak's energy), c how they act back:

    a r + c r² = s

- **c > 0:** the positive root goes smoothly through a = 0; its own stiffness, sqrt(a² + 4 c s), never vanishes. **No singular point; the waves just grow quickly.** The other root is negative: impossible averages, past a = 0.
- **c < 0:** the positive root ends at a = 2 sqrt(|c| s), before zero. There q turns back.

Net A's wave (4, 0), half 1, holds 4.0e-6, 6e-7, -5e-9, -5e-7 and -6e-7 of the energy in states 15 to 19: it goes *down* through zero. That looks like the negative root for c > 0, reached because a step or a loose line let the solve slip across. **Against it:** at state 20 it is positive again (1.5e-5) and the held system is softer still; and there are several waves, not one.
If the picture is right, the search to make isn't "past the singular point". It is the same path from state 14 in small steps, memory moving in the solve, with a line per wave so that no average slips below zero. At 0.7 core hours a round, 3 to 5 rounds a state and about 8 states: roughly 20 core hours, det g read at each state on the way.

## Traps
- **Kinks.** The cap's cuts, and births by the border's rule: a motion that crosses 1e-6 of its block's largest gains or loses its memory at a stroke. There J doesn't exist; the check of e is there to show it. Births as a whole would take out the second kink, but that is another rule than net A's.
- The two directions come from the *held* system. If J is soft elsewhere, only a slow larger system tells.
- One net, one set of ages. By test 12 the held system isn't ruled by the ages; for J this isn't known.

**My advice:** the 4-hour test only if somebody wants to use the held rounds again. For the question about form 1c, go straight to the new path from state 14, with this matrix built in.
