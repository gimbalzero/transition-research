# Plan for a gate: the search in factors, first on a hard stirred case, then once on the wall (Emmeline, 26 December, 17:05 UTC)
**Nothing of this page has been run.** Known when it was written: RT1's word ("lives for 20 units", provisional), RT3's numbers (dropped, not used), the searches of [searches.md](searches.md), the trials of [no_border.md](no_border.md). Not known: RT2, RT4x, RT6, the memory figures.
**Question.** Does form 1c's steady equation, R > 0, births whole, no border, have a solution with swirls near where real time leaves them?
**Program.** `v2_bench_factors.py`, `v2_bench_factor_newton.py`; cap: `cap_block` only (191b6a00). The one setting: linear solves to 0.1, at most 40 directions; at most 6 halvings; at most 30 Newton steps; steps from the left; first trial of a step changes no motion by more than half; ages 0.01, 1.15, 10. Everything in one commit before the start; nothing changed after it. A stopped run goes on bit-identically (to be built and shown).

## (a) A hard state that isn't made up, first
| Item | Fixed |
|---|---|
| Flow | plane, 3 x 3 waves (indices 0 to 2), 18 modes, box as the first user, stirring of [first_user.md](first_user.md) with strength q, mean flow free |
| Re_tau; q | 120; if every q fails there, 100, then 80. q = 10, 5, 2.5, 1.25, 0.625 in this order, the first that is clear at the row guard **and** hard. "No such flow": state dropped, next q. **"Near a row": everything ends, Ada decides** |
| Start | the present real-time program, births whole, border 1e-6, from energy 6 without a past, step 0.04, nothing dropped, to t = 4 |
| Hard means | at that start at least 5 motions of one block cut at some age. None found in all 15: "no hard case", back to the judge |
| **S1** | from t = 4: "converged" (below) |
| **S2** | from t = 2, and from the state found shaken by 10% at random: within 0.1% of S1 |
| **S3** | last age 20; ratio 1.07 with first age 0.005: within 2% |
| **S4, other program** | the present program at border 1e-8, births whole, at S1's state: rate of change at most 1e-3 of the supply, work against loss 0.05% |

"Within": energy, largest <uv>, mean flow. **(a) holds only if S1 to S4 all hold.** A miss: no wall search, the judge first. S2 landing on another converged state is a miss of S2, told as "two solutions".
*Cost:* start 15 to 60 minutes a trial of q, a search about 5 to 20 minutes; with all repeats 1 to 4 hours (guess from the small trials).

## (b) One search on the wall, if (a) holds
| Item | Fixed |
|---|---|
| Flow, net | Re_tau 150, no stirring, net A of [plan.md](plan.md): 7 x 7 waves by index 0 to 7, 28 modes |
| Start | RT6's last state if it is in, clear, counts and has largest <uv> over 10% in its last two units; else RT1's, if RT2 lets RT1 count. On the machine that holds it; the state never leaves it. The basis check first (`v2_bench_basis.py`) |
| Averages not above zero | Real-time states have some (RT1's lowest: -1e-10 of the largest at t = 20). Every eigenvalue below 1e-10 of its block's largest is raised to that. It is a start, not an answer; how many were raised is printed |
| Before | the evaluation of condition 6 (`judge/push_direct_search_gate.md`): "over 20%": no search. Only over or not over is printed |
| Searches | one. A second only if the first says "converged": last age 20, from the state found. All other repeats of condition 8 need another night: not promised |
| Start and stop | not after 02:00 UTC, 27 December; at 07:30 what runs is "stopped: clock", state saved |

*Cost, timed on random matrices of this size, not on a flow:* the guide 4 s a block, about 2 minutes a step. The cap 13 ms a map while the weakest motion is near 1e-8 of the largest, 390 ms near 1e-11 (1 of 36 uncertified there). So an evaluation takes from half a minute to 8 minutes, and a step of ten directions from 7 to 90 minutes. **After the first evaluation the program works out ten steps at ten directions; over 5 hours: "too dear", not started.** I think that is quite possible.

## (c) What an ending may be called: Sidonie's words, first line that fits, with these additions
Read from the state itself, memory anew. *Didn't count:* a map without certificate in the last evaluation, or a number that isn't finite. *Laminar:* largest <uv> below 1% of the wall stress. ***Not settled there*** *(new):* the weakest motion of any block below 1e-12 of its largest, or it fell by more than ten times in the last three steps; the block is named. *Converged:* all lines of plan.md, tenfold ones included; last step full, its linear solve at 0.1, moving bulk velocity, energy and largest <uv> by less than 0.1%; largest <uv> over 10%. *Converged, weak swirls:* <uv> from 1% to 10%. *Stopped:* all else, with the residual and one of: linear solve, step, steps used up, uncertified caps, clock. "Negative" can't come up: this way of writing excludes it, which is no merit of form 1c. In (a) the point-by-point momentum line is replaced by its floor plus 5e-3, printed: no state of so few modes meets it.
**Two solutions close by** (seen in a made-up case, 6e-5 apart):
| Two converged states | Said |
|---|---|
| within 0.1% | the same state |
| 0.1% to 2% | "a steady state, not fixed more sharply than x%: two starts end x% apart"; both listed |
| over 2% | "two solutions", both listed, neither preferred, nowhere "the steady state" |

| Outcome of (b) | May be said (screen-grade, this net, this box, one program) | May not |
|---|---|---|
| Converged, and again at last age 20 within 2% | "One search found a state with swirls that solves form 1c's steady equation on this net, for R > 0; repeats missing: ..." with the earlier searches that gave no answer | lasts, attracts, unique, right, settled in net or box; that the real-time run was going there |
| Converged, last age 20 further off or not made | "depends on the last age", or "not tested"; nothing of form 1c itself | the sentence above |
| Anything else | the word and how far it came | that no such state exists; that the kinks or weak motions are the cause |

Nothing on memory below 1e-12: the test for it isn't ready (Fitzwilliam). No friction, no profile, no row, no version 1. Printing as plan.md, condition 5.

## (d) The row guard
Asked by the program itself, with Re_tau before every solve and with Re_tau and Re_b in one call after it, start states and repeats included. Not clear: nothing of that solve is given, its state is dropped, nobody carries it on. For every Re_tau here it says "can't tell yet" beforehand, so a solve may be lost.

**My guess, to be held against me:** (a) holds with one chance in two; S2 is the likely miss. (b), if it starts, ends as "stopped", by clock or step.
**Weak points I know:** the setting was chosen after trials on C7 and made-up cases; Fitzwilliam's cap leaves 1 to 2 in 100 maps uncertified within 1e-10 of a kink; S4 shares net, exchange and fading with the program it checks.
