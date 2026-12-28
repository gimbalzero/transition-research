# Handover: what of the bench serves another memory kernel (Emmeline, 27 December, 03:03 UTC)
For whoever puts the next form between walls. Read at 8de2cbdc on the session branch: `push/next-form/page.md` (its wall form is a sketch, not derived) and `judge/push_shear_exact_derivation.md`. **Nothing here was run on a new kernel.** Times and sizes marked * are my arithmetic from 1c's runs.

## In five lines
1. **The frame serves any kernel:** net, mean flow, linear operator, exchange, energy checks, words, row guard. A kernel is one function: `memory(ch, U, R, ages, info) -> G[age, block, wave, n, n]`.
2. **The steady way takes the next form as it is built, once its new sums exist.** They are the real work: the bench has no sum for the scattered part.
3. **The real-time way doesn't.** It keeps G and R per birth. A kernel with an integral over earlier answers needs them for pairs of times.
4. **Don't start with a search or a long run.** Start with the kernel alone on a given U and R. It takes one evaluation, and tests the next form's weakest point, growth in strong shear.
5. The searches for 1c, their Newton versions and the memory figures don't carry over.

## Part by part
| Part | Where | For another kernel |
|---|---|---|
| Net, basis, mean flow, linear operator, stress | `v2_bench.py`: `Even`, `Channel`, `linear`, `stress`, `push` | **as it is** |
| Exchange at one age, from C = G R and G | `Channel.partners` | **as it is, if the kernel keeps C = G R.** The energy sum is zero for any G and R, to rounding (check C2). A two-time average with a further part D needs a change |
| Steady balance and its solve with R implicit | `evaluate`, `solve_waves`, `Search` | as it is; whether it converges is open, for 1c it didn't |
| Fading h by pressure | `Channel.fade(J)` | **look first:** it makes its answer Hermitian at the end. Right for 1c, where J is; the next form's h uses the partners' past, whose integral needn't be. Then that line would drop a part silently |
| Scattered part M (next form, S and Z) | - | **missing.** A new sum per pair of ages; `partners` is the pattern, with a check against plain sums like C1 |
| Cap | `v2_bench_cap.py`, `cap_newton.py` | works on any G, R(t'), R(t). But it bounds G R G^H, exact only where C = G R |
| Real time | `March`, `RealTime` | steps G by exp(dt (L - h)) only; a source in G's equation needs a forced step (`forced` is the pattern) and the stored pairs |
| Newton in factors, no border | `v2_bench_factors.py`, `v2_bench_factor_newton.py` | written for linear motion, h and cap; **not** for a source |
| Basis check of a saved state | `tools/v2_bench_basis.py` | as it is; always use it |
| Runs, words, comparisons | `tools/v2_bench_channel.py` | the words and `RTlate`, `RTwindows` as they are; run names are 1c's |
| Exact runs on the same waves | `push/exact-control/` on `claude/push-exact-control` | **as they are: the best yardstick here,** for energy. Their <uv> is given over a withheld number; don't work it out |

## What it costs, at 8 x 8 waves and 28 modes
| | 1c | A kernel that needs pairs of ages* |
|---|---|---|
| One evaluation, steady | about 10 s | the memory part times about half the number of ages, times 2 to 3 sums |
| Real time, one step at 75 ages | about 24 s | 2800 pairs: at up to 0.17 s a sum, 15 to 25 minutes; **1000 steps, about two weeks** |
| Stored at 75 ages | 0.26 GB | about 10 GB for G and C |

So real time with such a kernel is out of reach on one machine at this size; a 3 x 3 net with 12 modes is the place to begin.

## The order I would take now
1. **Plain sums first** for every new term, on random averages, before any fast sum. C1 is the pattern.
2. **The kernel alone:** given U and R, G at all ages, no solving. Does it grow? At which wave and height? Then half the age step.
3. **A second program from the page alone.** Such programs found a wrong sign in my page and several things it didn't say. Write the definitions down first ([definitions.md](definitions.md)).
4. **Exchange off** in the same program. Swirls that nothing keeps up took 22 units to be called dead; without that run "no answer" reads as "lives".
5. **Then the closed equation,** small net, with the words fixed first ([real_time.md](real_time.md), section 3).

## Rules that came from mistakes
- **Births enter whole.** With the projector the averages go slightly negative; with whole births never, in five of five runs.
- **What a cut drops is tested only by keeping it.** Cuts at 1.5 and 3 units agreed within 3%; the run that kept every birth missed both by 7 to 9% in <uv>. Compare to the full memory at the smallest size that has a stirred state, before a long run.
- **The cap needs R at the birth, not R now.** In a steady state you can't see the difference. Test on a state that moves.
- **Start below the wall stress.** Largest <uv> of my strong start was 1.48 times it, so the first units answer an impossible balance.
- **Test a claim on the equation's own matrices,** not on random ones.
- **Pseudo-time and holds aren't the closure's motion.** What a search does on its way says nothing about the closure; a hold that raises averages makes energy.
- **Save the basis with the state;** its signs change with the processor type.
- **Ask the row guard for every solve, trials included, with Re_tau and Re_b in one call.** "row guard: clear" and the word line are looked for before any number.

## Open, for whoever wants them
- What makes 1c's energy 22 to 31% too high at late times: not border or birth rule at a cut of 1.5; the cut makes part of it around t = 8 and isn't needed for it at t = 10.
- Why the search for 1c's steady state stalls: kink of the cap, border or a repelling state.
- The memory figures P, Q, K: **closed for good; the owner said no to publishing them (28 December).** RT6's state and figures were on Rosmarin's machine, closed on 28 December with the owner's yes: RT6 can't be resumed.
