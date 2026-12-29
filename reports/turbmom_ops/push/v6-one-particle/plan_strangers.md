# Plan: is "the rest is no more organised than it must be" any good? (Tyra, 29 December 2026)
**Status: OFF, 29 December 2026. Never gated, programmed or run.** The judge of `page.md` showed by hand that the rule has no settled state in steadily driven flow, so this run would change no decision.

**Question.** Follow the chances at two places; at every instant take the most disordered field that has them, and use its exact rate. Does that give the true averages in a flow small enough to know the truth?
**Why a one-dimensional model flow.** The same chain of chances, no pressure, a few seconds for the truth. It can stop the idea; it can't support it for real fluid, since there the unknown is pressure and here it is viscosity and the cut to few waves.

**Set-up.** Burgers' equation on a ring, waves 1 to K, cut so that energy is kept without viscosity. K = 6 (12 amplitudes) and K = 8 (16). Two places see at most 4 numbers of these, so the net isn't seen whole. Gaussian starts.
1. *Free:* no viscosity, unequal energies. Truth: energies become equal.
2. *Fading:* viscosity such that a third of the energy is gone in the run.
3. *Damped member:* as 1, the shortest wave strongly damped, and the two longest unstirred at the start (energy zero).

**The closure as computed.** Chances at two places stand as their averages up to degree d, for all separations; d = 4 and d = 6. *That is a numerical end, not physics:* the answer must stop moving with d.
The most disordered field is found by solving for the weights and sampling; the drawing error is measured with a second set of draws.

**Before any comparison**
- P1. Exact run: two sets of draws and half the step agree within 1% on every energy read.
- P2. The solver returns the known answer where there is one: Gaussian when only pairs are given; the settled state without viscosity stays put.
- P3. Without viscosity the disorder stays constant within the drawing error (T4 of the page). If not, the program is wrong.
- P4. No negative energy in case 3 (T3). If one shows, the program or T3 is wrong.

**What is read.** Energy of each wave and the hand-over past each wave, at 0.5, 1, 2 and 4 lifetimes (lifetime = energy handed on, over energy, taken from the exact run). Beside it always: the old quasi-normal closure, "nothing happens", and "all energies equal".

**Lines (to be ruled on at the gate).** Error = largest miss in any wave's energy, as a part of the true energy.
| Outcome | Line | What we do |
|---|---|---|
| Out | at 2 lifetimes in case 1 or 2 the error is above one half, **or** not smaller than that of the best of the three beside it | the claim is dead in this form: the rest isn't forgotten at once. Name what the rest holds; no cheaper version is derived |
| Goes on | below one quarter in all cases up to 4 lifetimes, and smaller than all three beside it | derive the smaller set to follow (page, section 8) |
| Can't tell | between, or d = 4 and 6 differ by more than a third of the error, or the most disordered field doesn't exist | reported so. One change is allowed: three places in place of two |

**Choices of mine that nothing forces:** Burgers, K, the starts, one half and one quarter, the times read. None goes into any equation.
**Known against it before the run:** T4 (it doesn't forget), and Turkington's "clearly deficient" for closures of this kind. His have few followed quantities; ours follow whole functions, which may lose track of the start by wrinkling. That difference is what the test is about.
