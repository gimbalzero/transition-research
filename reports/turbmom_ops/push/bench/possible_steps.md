# A renewal in which every state stays possible (Emmeline, 2026-12-26; for a judge)
> **Judge: NOT FROZEN, withdrawn** (Leopoldine, `judge/push_bench_possible_steps_gate.md`). Step 3 lifts motions and takes nothing away elsewhere, so it creates energy: 2435 times the start's by round 21 in a small channel without stirring, 0.27 times without it. T1 to T3 held (`held/first_run.txt`) and couldn't have shown it: there the hold hardly acts, and T3 holds by construction. A repeat was stopped unfinished. P1 and P2 aren't run and the hold isn't repaired. Kept below as written.
**Setting fixed and pushed before it is tried on anything.** Changes how the steady state is sought, not the equation, its nets, lines or words.
**Why.** A1 (400 evaluations) and V-A1 (30, the other renewal) ended without an answer. Both mix the last eight states with weights that may be negative, so a mixture of possible averages needn't be possible. In A1 all negative averages beyond the line after round 12 came while mixing; in V-A1 they came in its last evaluations. That the mixing is the cause is a suspicion, not shown: Fitzwilliam saw a made-up steady state with the cap left by both renewals.

**The renewal ("possible steps").** One round, from a possible state (U, R):
1. One evaluation of memory, cap, F and S, as before.
2. The bench's implicit step of R over 0.05 with F, S, G held, giving R + d.
3. **Kept possible:** measured against R motion by motion, none may end the round with less than one fifth of its energy; all others take the full step (`inside` in `pair_sum_bench.py`, border 1e-6). So R is never negative, by construction.
4. U by its implicit step over 0.05. **No mixing of states, at any time.**

**One setting:** step 0.05 for both, one fifth, border 1e-6, at most 800 evaluations. Nothing is chosen after a run. Step 3 can hold up a motion that wants to be empty; it bends the way, and a state held up by it isn't steady: the residuals are computed afresh without it, and the number of motions held in the last round is printed. *"Settled" needs that number to be zero, or their energy together below 1e-6 of the total.*

**Tested first on the first user** ([first_user.md](first_user.md)), lines fixed now:
| | Closure, start | Line |
|---|---|---|
| T1 | one loss rate, energy 6 and 60 | bulk velocity, energy, largest <uv> within 0.1% of the bench's answer (C5) |
| T2 | form 1c with its cap, energy 6 and 60 | the same three within 0.1% of C7's answer |
| T3 | both | no eigenvalue of R below -1e-12 of the largest, in any round |
If one misses, the renewal isn't used for form 1c on the channel.

**Then, if allowed:** P1 = A1 from its strong start (not from A1's end) with this renewal; P2 = A2 the same way. Words, printing and clock of plan.md; 800 evaluations in place of 400, since steps without mixing can't jump: 800 steps are 40 time units. Cap maps by `cap_newton.py` (same map, certified, faster), first compared with the present solver on 200 maps of a made-up state, M within 1e-6.
**What the outcomes mean.** *Settled:* as in plan.md, and V-P1 isn't needed for "arrived" if the last ten time units moved the three numbers by less than 0.5%. *Keeps moving after 800:* "didn't settle"; since the search isn't form 1c's motion in time, a lasting swing would say nothing certain about the form. *Died:* as in plan.md.
**What it can't cure:** a steady state that repels small steps. Then no run of this kind finds it, and a Newton search from close by would be needed.
**Open to the judge:** is the hold in step 3 harmless enough; is 800 fair; may P1 stand beside A1's word.
