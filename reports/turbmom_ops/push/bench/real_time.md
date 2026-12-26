# Form 1c's own motion in a channel, in real time (Emmeline, 2026-12-26; for a judge)
**No search.** Nothing is mixed, held or clipped. What lasts or dies here does so by the equation as solved, on this net, in this box, from these starts. **Nothing of this has been run on the channel;** one step was timed (times only).

## 1. What is solved
equation.md (1) to (6) between walls as in [bench.md](bench.md), **with its memory carried**: G(t, t') and R(t') are kept for every birth time t' back to 1.5 units; T = 0 at the start, as equation.md (2) says. Step: exact linear motion, exchange by the trapezoid (predictor, corrector), fading from the present R (choice 7), the cap on every age after every step, U by the trapezoid.
Program: `RealTime` in `src/turbmom/v2_bench_run.py`, run by `tools/v2_bench_channel.py`, words in `real_word`. Cap solver `cap_newton.py`. Net, box, border, starts, printing and row guard as in [plan.md](plan.md).

| Run | Start | Step | To | Expected time |
|---|---|---|---|---|
| RT1 | strong, energy 6 | 0.02 | t = 20 | 6 h |
| RT2 | strong | 0.01 | t = 3 | 3 to 4 h |
| RT3 | energy 1 (A2's) | 0.02 | t = 10 | 3 h |

Timed on A1's net: 7 s a step with 25 ages, so about 21 s with 75. In that order; a run that can't end by 27 December 07:30 UTC is saved and called "not finished".

## 2. Shown so far, on the stirred first user only (3 x 3 waves, 12 modes, Re_tau 20, energy 60 without a past, to t = 0.4)
| Step | 0.04 | 0.02 | 0.01 |
|---|---|---|---|
| Miss of the energy budget over the work of the driving | 4.7% | 1.2% | 0.30% |
| Lowest average over the largest | -2.5e-4 | -1.7e-4 | -9.5e-5 |
| Energy at the end | 18.978 | 18.943 | 18.951 |

Second order in energy; a resume is bit-identical; no map without certificate. Real time ends in the bench's steady state for the rate closure (C9); for form 1c that isn't shown.
**Does it keep averages possible by itself? No, not by construction.** Dips are small and shrink with the step, between once and twice as fast. That fits the judge's finding on 1c without walls; whether they stay small at a wall is part of the question.

## 3. Words, first line that fits
- **Didn't count:** a map without certificate; or the energy budget (change of all kinetic energy against work less loss) missed by over 1% of the work in any time unit, 2% in the first; or RT2 differs from RT1 by over 5% in energy or largest <uv> at t = 1, 2 or 3 (then RT1 and RT3 don't count either).
- **Died:** largest <uv> below 1% of the wall stress for 5 units while the energy falls from unit to unit. Then the run stops.
- **Averages went negative:** after t = 1, below -1e-4 of the largest, or below -1e-2 of their own wave's (waves with over 1e-4 of the energy), for over 0.2 units at a stretch. Said of form 1c only if RT2's lowest is at least half as deep over the same time.
- **Came to rest** (RT1): bulk velocity, energy and largest <uv> each within a band of 0.5% over the last 5 units.
- **Lives for 20 units** (RT1): largest <uv> above 10% of the wall stress throughout the last 10, and the mean energy of the last 5 within 20% of the 5 before.
- **No answer:** everything else. RT2 and RT3 otherwise "ran to its end".

## 4. What each may be read as
| Word | May be said | May not |
|---|---|---|
| died | "from this start, in this box, on this coarse net, form 1c's swirls die in real time" | that form 1c can't live; one start is one start |
| came to rest, lives | "swirls last for 20 units"; the state is the start of a Newton search, for its own gate | "steady for good": the slowest viscous time is about 60 units; "converged": one net |
| negative | as in section 3, with where it happens | that a finer net does the same |

All screen-grade: one net, one box, one program. Nothing on friction, version 1 or any row.
**Prediction, now:** RT1 lives; its energy swings for the first 5 to 10 units; dips below the line happen early and not after t = 5. RT3 dies or stays undecided at t = 10.

## 5. Why this and not following a stirred channel down
**(a) first,** for three reasons: its answer means something whatever it is, a search's silence doesn't; the program exists and is checked in part; the cost is known. **(b)** needs a Newton program for the coupled equations with a cap that has kinks, and a stirred state on this net: neither exists here. If RT1 lives, its last state is a better start for Newton than any stirred one. If RT1 dies, (b) is the next step: it can find a state that real time leaves.
**Open to the judge:** is a step of 0.02 fair near the wall, where shear times step is about 3 (the linear motion is exact there, the exchange isn't); is the window of 1.5 units long enough untested; are 5% and 20% sound.

---
*Sections 6 and 7 were added at 07:50 UTC, after ed186790 had gone to the judge. Lines, runs and equation are unchanged.*
## 6. One command per run, one machine each
From the root of a clean checkout of `claude/push-bench` (packages of `requirements-turbmom.txt`, a C++ compiler), with X = RT1, RT2 or RT3:

    export OPENBLAS_NUM_THREADS=1; mkdir -p ~/bench_states reports/turbmom_ops/push/bench/run_logs
    python tools/v2_bench_channel.py RTcheck /tmp/rtcheck                  # first, 15 s: must end with "energy 18.97781947"
    tools/run_resumable.sh ~/bench_states/X reports/turbmom_ops/push/bench/run_logs/X.log "$HOME/bench_states/X.state" -- python tools/v2_bench_channel.py X ~/bench_states

- **The same command again** after a stop goes on from the last step. State saved after every step, about 250 MB (500 for RT2). Tried from a clean checkout on the stirred first user: killed at step 4 of 10 and resumed, end state and output bit-identical. Between machines of another kind the last digits may differ.
- **Every 30 minutes** copy `~/bench_states/X.csv` to `run_logs/` and push it with the log: time, energy, largest <uv>, lowest averages, nothing closed. Not `runs/`: git ignores that name.
- **Never pushed or opened:** `X.state` (it holds the mean flow; hash and size only) and `X_guard.closed`.
- **At the end,** with RT1.csv and RT2.csv in one folder: `python tools/v2_bench_channel.py RTcompare FOLDER` gives the 5% line and the two lowest averages of section 3.
- All three may run at once; none needs another's state.

## 7. A control: my view
**Yes for "died", and before that word is used for more than this net.** With 7 x 7 waves the exact equations might not keep swirls alive either. Then "died" says something about the net, not about form 1c.
- *C-exact:* the exact equations on the same waves, box, modes, viscosity and driving, several draws from random fields with the start's averages, over 20 units. If they die in most draws, "died" is read as "no answer". If they live, "died" stands against form 1c on this net.
- *For "lives" it decides less.* If exact motion dies here and form 1c lives, that is a finding about form 1c on this net; if both live, "lives" says no more than before. Only the word is compared, "lives" or "dies", never energy, stress or friction.
- *C-dead:* a control that must die, so that "lives" can fail: the same program with the exchange off, from the same start. The linear motion can't keep swirls alive on a mean flow that is stable to them. Minutes to an hour, on any of the machines.
- **Both sides can be made without the other's answer.** Whoever runs C-exact should not see RT1's word first. Program: Bertrand's channel cut to these waves is the natural one, theirs to judge; mine doesn't follow single draws.
- *Not a reason to wait:* RT1 to RT3 are worth starting now, with the words limited as above until C-exact is in.
