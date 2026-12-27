# Is the full system, memory moving, singular near energy 0.23 to 0.25? One test, on paper (Fitzwilliam, 2026-12-27, asked by Ada)
**Nothing here was run.** Numbers are from logs already pushed, all at Re_tau 150 unless said. A run needs its own plan, judge and row-guard check. Fitted on 27 December to the audit of [stall.md](stall.md) (`judge/push_net_A_stall_audit.md`); what changed is at the end.

## In short
- **Known:** with the memory held, a round's guided system is almost singular at kept states 20 to 23. Why net A stalled isn't known, and nothing is known about the full system.
- **Cheap (about 4 core hours):** is the full system almost singular too at those averages? One 2 x 2 matrix at a few kept states and two controls tells. **It would not tell why net A stalled:** nearness to zero didn't explain the number of steps even in the held system.
- **Not to be had from the kept states:** whether *form 1c* is singular there. From state 15 (energy 0.229) on they aren't states of possible averages, and the cap has no meaning for impossible ones. That needs new states between 0.18 and 0.25, so a new search, with the same matrix read at each of them.

## What "singular" has to mean
Take the whole balance N(R, q) = 0, the mean flow following R and the memory computed anew from R. Its derivative at fixed stirring is J:

    J d = [N(R + e d) - N(R - e d)] / 2e,     each N with its own memory, cap included

A round of net A uses J without the change of the memory. J is singular if some d other than 0 has J d = 0. Then the path turns back in q, or another path meets it.

**Counting negative values isn't enough** (the fault for which my first answer in [stall.md](stall.md) was withdrawn): a complex pair changes sign without J being singular, the count depends on the guide, and an iteration shows only the values it reaches. Along a path a true zero is, as a rule, one real value alone, and then the **determinant changes its sign**. So the determinant is what to read.

## The test
Take the two softest directions of the held system as C and what they move as B (two columns each, kept from the looks). Solve

    J V + B g = 0,     C' V = 1          (V: two fields,  g: a 2 x 2 matrix)

- **J is singular exactly where det g = 0**, as long as this larger system is regular. It may be easier to solve, as the two softest directions are taken out. That is a hope: in the held system 10 steps were enough at state 23 with two whole waves held, which is more than two directions, and nearness to zero didn't settle the steps.
- If it is *not* solved within its line, the answer is "undecided". That may be a third soft direction or something else; slowness alone doesn't tell.
- g is of the size of the smallest stretches, if B and C are scaled as those were. It then compares with 0.04 at state 15 and about 0.001 to 0.007 at 20 to 23 (20's figure is unsure). Its rounding and solving errors have to be stated with it.

| Where | Why |
|---|---|
| Control 1: the small flow of [joint.md](joint.md) at Re_tau 20, one state on each side of its largest stirring | J **must** be singular between them, the held system isn't. det g has to change sign, or the program is wrong |
| Control 2: state 14 (energy 0.183) | last state with averages possible within 4e-7; g should be far from zero |
| States 15, 16 and 23 | easy in the held system; the first after it; almost singular, and its two-sided run is there (20 has none) |

**Cost.** One J d is two memories and two sums. A sum takes 9 s on one core, a memory under 20 s, so about 1 minute. Two columns at 15 to 35 steps: 0.5 to 1.2 core hours a state; with the controls and the check of e about **4 core hours, 1 to 1.5 hours on one machine**. (Memory time read off the looks' start, not timed by itself.)

**Lines, to be judged first.** Both controls come out as said. e = 1e-3 and 1e-4 of R's size give the same g within 10%. The larger system is solved to 1e-3 in 35 steps, by what is really left. "Soft": smallest stretch of g under 0.01; "not soft": over 0.03; between them undecided.

## What each answer would mean
| Outcome | It means | It doesn't mean |
|---|---|---|
| Not soft at 15, 16 and 23 | At these averages the near-singularity belongs to holding the memory, in the two directions tried | why net A stalled; that another solver would pass; that these states are states of 1c |
| Soft at 16 or 23 | The full system too is almost singular at *these* averages | that 1c is singular: these averages aren't possible ones; that this made net A stall |
| det g changes sign from 14 to 15 | A singular point of the full system on every smooth way between the two, on this net and with these ages. The first with a claim on 1c, as 14 is nearly clean; 15 isn't, so to be repeated in the new search | a turning or a branch by itself. If what J can't reach has a part along the stirring, the path turns back in q; if not, another path may cross |
| No change of sign | no *single* passage between those two states | none at all: two passages between them would cancel |
| e matters, or the larger system is hard | undecided | anything |

In no case: turbulence, stability in time, other nets, or the state without stirring.

## Why possible averages are a condition: a made-up equation, not form 1c
Let r >= 0 be the energy of some weak waves, s > 0 the little stirring they get, a their stiffness, c how they act back:

    a r + c r² = s

- c > 0: the positive root goes smoothly through a = 0, and its own stiffness, sqrt(a² + 4 c s), never vanishes. The other root is negative.
- c < 0: the positive root ends at a = 2 sqrt(|c| s), before zero.

So in one and the same equation the possible root can be regular where the impossible one, or the stiffness a alone, suggests a zero. That is all this shows: **a test at impossible averages can't stand in for one at possible ones.** Which case form 1c is, if either, isn't known, and net A's numbers don't say.

**What the new search would be:** the path again from state 14, small steps, memory moving in the solve, a line per wave so that no average slips below zero, det g read at each state. At about 0.7 core hours a round, 3 to 5 rounds a state and some 8 states: roughly 20 core hours, *if* the solve gets through. That isn't known, as the cause of the stall isn't.

## Traps
- **Kinks.** The cap's cuts, and births by the border's rule: a motion that crosses 1e-6 of its block's largest gains or loses its memory at a stroke. There J doesn't exist; the check of e is there to show it. Births as a whole would take out the second kink, but that is another rule than net A's.
- The two directions come from the *held* system. If J is soft elsewhere, this test can miss it.
- One net, one set of ages. For the held system the two looks at other ages disagree (stall.md, tests 10 and 12, one state); for J nothing is known.

**My advice:** the 4-hour test answers a question about averages that aren't possible, and not why net A stalled. So I wouldn't run it by itself. If form 1c is asked again, the matrix belongs into the new search. Before that search, one thing is worth more: the cause of the stall, looked for at the trial states where net A failed before state 20, which weren't kept.

## Changed after the audit (first version: commit 3ee0c842)
Withdrawn: that the test would tell whether the held memory stopped net A, or whether a better solver would pass; that net A's wave (4, 0) "looks like the negative root" of the made-up equation; the advice to go straight to the new search.
