# Averages that are possible because something real has them: the question, as put to the team (Serafina, 2026-12-26)

**Why it matters.** Form 1c needs a cap: after each step, what is left of the old swirls is cut back so that averages stay possible. No equation of motion asks for it. Without it, averages between walls go negative and stay so; with it, steady states are hard to find.
If a closure is the exact average of a random process, no cap is ever needed. If no such closure can meet our other demands, we want to know which demand has to go.

## The question
U the mean flow, R = <u u^H> the pair average (one time, or two), N = swirls acting on swirls:

    dR/dt = L[U] R + R L[U]^H + N          L holds shear, viscosity, pressure, rotation, no slip

*Is there an N that meets D0 to D5 together? If not, prove the clash and name the premise that can be given up at the least price.*

| | Demand | To be made sharp by the team |
|---|---|---|
| **D0** | Possible by construction: a random process exists, for every possible start, and the closure is the exact equation of its pair averages. Many copies, random couplings, noise whose law depends on the averages: all allowed | say what is random, and in which limit (if any) the averages are exact |
| **D1** | Linear motion exact, with walls, shear and pressure. L isn't normal: energy can grow for a while (streaks from rolls) | **(a)** in the equation for R only, or **(b)** also while three swirls remember each other |
| **D2** | Energy traded trio by trio adds to zero | (a) on average, or (b) in every draw |
| **D3** | Slow uniform carrying changes nothing | (a) one steady velocity; (b) a uniform velocity drawn anew for each draw; (c) the effect of very large swirls on small ones fades (`marks.md` 1.3: at least tenfold from 30 to 300 times larger) |
| **D4** | No free number. Any number is exact, or a solution of the equations, or it is named as a choice | also hidden ones: a size ratio, a filter, a colour of noise |
| **D5** | Sound in round steady turbulence | box constant 1.45 to 1.79 (kill outside 1.28 to 1.96); skewness asked near 0.5 to 0.57. Kaneda's theory, without shear equal to 1c: 1.72 and 0.61 |

## Known (labels as in the theory book; "stored report" = one of our prior-art pages, read there, not again in the source)
1. *Many copies with random couplings* (Kraichnan's direct interaction) have walls, shear, exact linear motion in the memory, trio-wise energy and an exact two-time pair equation, at the level of counting (JUDGED, `judge/no_go_pair_averages_derivation.md`; written out in `push/no-go/lysander/counterexamples.md` item 3). They are disturbed by slow carrying.
2. *Couplings that are white in time* (same page, 3b): one-time pair equation, squares only, with a strength per trio that the model doesn't fix.
3. *Realizable Markovian closure* (Bowman, Krommes & Ottaviani 1993; stored report `lra_t_rmc_before.md`): positive because damping is clipped; with several fields the condition is on the symmetric part of the normalised damping, which transient growth is likely to break (a reader's inference).
4. *Lagrangian closures* (Kaneda and others) handle slow carrying; the stored reviews say they aren't guaranteed possible.
5. A swirl's memory: one number per size can't turn at first order in weak shear (JUDGED, `judge/memory_under_shear_derivation.md`).
6. At age zero the loss of one swirl's response is exact and comes from pair averages, one factor for round and lopsided (JUDGED, `judge/lopsided_memory_derivation.md`).
7. Putting signs on whole trios that keep the fluid's renaming rule only renames waves (JUDGED, same no-go report).
8. The cap of 1c is a known least-change projection. It isn't the average of a process that anybody has written down here.

## Rules
Physics and mathematics only. Paper, small nets, box turbulence, at the very end a small stirred flow between walls through `tools/b1d_row_guard.py`. No benchmark row, no closed file (`push_12_26.md`, rule 5), nothing fitted, our own simulations included. Branches `claude/push-rt*` and `claude/push-exact-control` aren't opened, not even searched.
**No patch on form 1c.** Each premise is numbered and written so that somebody can attack it alone. "They clash, for this reason, and this premise is the cheap one to drop" is a full result.
Each script ends in about a minute; whatever needs longer saves its progress.

## Who
| Name | Role |
|---|---|
| **Valerian** | inventor: the closure, or the clash |
| **Melisande** | examiner, lines: writes tests and lines without seeing the card |
| **Euphemia** | examiner: tests the clash proof by the committed lines, set B |
| **Ambrosia** | examiner: tests the construction by the committed lines, set A |
| **Crispin** | prior art: which published relative breaks which demand; is a clash theorem known? |
| **Zenobia** | judge, on what survives |

Order: card, lines and prior art were written apart, at the same time. Then the tests, one reply, the judge ([claims](claims.md)).
