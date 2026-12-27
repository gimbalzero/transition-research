# Lines for a cheaper cap (Fitzwilliam, 2026-12-26; pushed before any number of a new method)
The map is not touched: M is the least of tr(S M) + tr(R M^-1) over 0 < M <= 1 (`pieces/exact_motion/walls.md`, section 2). Only the way to find it.
Seen beforehand: the bench's solver takes 45 ms (median), 121 ms (mean), 723 ms (worst) on 93 maps of a made-up state in the bench's basis (39 unknowns a block, border 1e-6, 19 to 30 motions kept, 1 to 16 cut); nearly all of it in some 1200 inner steps per map.

| # | Test, on maps the method wasn't built on | Holds | Fails |
|---|---|---|---|
| K1 | Certified, at the bench's tolerance (lowest eigenvalue of R - MSM and price times room, both 1e-3 of the border), checked by code that shares nothing with the solver | all | under 99% |
| K2 | Same map as the bench's solver, where that one is certified: energy of the survivors and M applied to R, relative | <= 1e-4 | > 1e-2 |
| K3 | Mean time per map, one core, same matrices | at least 3 times less | less than 1.5 times |
| K4 | Worst map against the mean | reported | - |
| K5 | Border 1e-8, and made-up random averages (hard case) | reported: certified share, time | - |
| C | *Control:* the solver stopped after 2 steps must not be certified | - | if it is, K1 tests nothing |
Fresh maps: other waves, ages, strengths and mean flows than those used while building.

**Then ten evaluations of form 1c** in the bench at Re_tau 180 on the advised net, a made-up state, times and errors only; the row guard is asked before and after.

## The slowdown with the cap (added 2026-12-26, before the runs that decide it)
**Suspect:** the border. A motion of R below 1e-6 of the largest is left out of G from birth on, so it gets no gain; just above, it does. Set-up: the made-up steady state between walls (`between_walls.py`), pushed off by 5.8%, only the memory held.
| If ... | then |
|---|---|
| the drift goes (off by <= 0.3% after 6 evaluations, falling) with the border at 1e-9 or 1e-12, and the number of kept motions changes between evaluations at 1e-6 | the border is the cause |
| it drifts alike at 1e-6, 1e-9 and 1e-12 | the border isn't the cause; the cap's answer to R is |
| it drifts with the cap's map computed from the steady state's R and held | neither; look at the fading |
**Found so far:** with the cap's maps held at the steady state's R the error shrinks as without a cap (5.8 to 0.11% in 5); with the cap free it drifts at borders 1e-6, 1e-9 and 1e-12 alike. So the border isn't the cause (my suspect was wrong). An error of 1e-6 becomes 3e-3 in one evaluation: not a growth rate but a square root, as a weak motion of energy r is cut like sqrt(r/s).
**Next test, line before the run:** the renewal's inner solve measures errors relative to each motion's own energy, R^-1/2 (.) R^-1/2, instead of in total energy, to 1e-2. *Cure:* from 5.8% off, <= 0.3% after 6 evaluations and falling, cap free, border 1e-9. *Not the cure:* no better than before, or it drifts once under 0.1%.
**Not the cure** (0.85, then up to 7%). But the errors sit in motions that the made-up state leaves almost empty, and its computed stirring takes energy out of them: no physical stirring does. So that state can't tell about form 1c.
**Next test, line before the run:** the positive part of that stirring; the steady state is not known beforehand. After 12 evaluations: *settles* if what is left of the balance (absolute rates of all blocks over the stirring) is <= 0.1% and falling; *crawls* if falling but above; *doesn't settle* if it stands or grows. With and without the cap; only the memory held, and F and S held.
**Found:** the computed stirring took out 82% of what it gave: that state was unphysical, and what it showed is dropped. With a stirring that only gives: without the cap the fast renewal converges (1e-4% after 12); F and S held crawls alike with and without the cap (46%, 48%); the fast renewal with the cap's maps held blows up; an exact wave-by-wave solve after it stops that, but crawls (28%).
**Next test, line before the run:** hold only the fading; the cap answers R inside the renewal (Newton with differences, steps halved until the balance improves). *Settles / crawls / doesn't settle* as above, within 12 evaluations, start energies 5 and 20.
**Found:** only the fading held doesn't move from a bad start and stalls at 5% from a better one: not the cure. Memory held, an exact wave-by-wave solve after it, and Anderson mixing of the last 8 rounds settles to 4e-8%, though only after 28 evaluations; without mixing the same rounds stall at 13%.
**Next test, line before the run:** mixing from the 7th or 10th round on; start energies 1, 5, 20. *Holds:* all below 0.1% within 30 evaluations. *Limits:* within 60. *Fails:* otherwise. One steady state or several: the end states of energies 1, 5, 20 under the same stirring are compared.
**The recipe fails its line:** none of four runs below 0.1% within 45 evaluations (11 to 43% left). It settled once, by luck of the path.

## Ada's three questions (lines before the runs)
On the one *physical* steady state with the cap that was reached (stirring only gives; mean flow fixed, made up; 81 waves, 8 modes). Z = that state.
| Question | Test | Yes | No |
|---|---|---|---|
| **Kink?** | balance B(Z + e d) - B(Z), d changes every motion by its own energy times a random hermitian matrix, e = 1e-1 to 1e-6, both signs | the change per e grows by more than 3 as e falls from 1e-2 to 1e-5, or the two signs differ by more than 30% at 1e-5 | constant within 10% from 1e-3 down |
| **Overshoot?** | dR/dt = B(R), the search's own time, explicit small steps, from Z pushed by 1%; steps h and h/2 | leaves with large steps and returns with small ones | leaves at every step size at one rate (repels) |
| **Repels in real time?** | the closure in real time with its memory carried (Emmeline's March), even steps, from Z pushed by 1%, 3 time units, two steps | distance grows at a rate that agrees between the steps | distance falls |
The ages of Z must be those of the march (even steps), so Z is settled again on them first.
**Safe start (line before the run):** settle without the cap from the made-up start, then switch the cap on: memory held, inner accuracy 0.01, exact wave-by-wave solve, no mixing. Start energies 1, 5, 20. *Holds:* all three below 0.1% within 30 evaluations in all, and the same end state to 0.1%. *Fails:* otherwise.
**Two corrections, lines before the runs.** (1) My march used the present R in the survivors; the equation says R at birth, S(t,t') = G R(t') G^H <= R(t). Rerun with that; same line as before: two steps that agree. (2) **The hold as a cause:** the three arrivals again with no hold (`inside` off; if a state turns impossible the run says so and stops), and with it on, the energy it adds each round. *The hold matters* if an arrival fails without it, or ends elsewhere, or if it still adds more than 1e-6 of the energy in the last three rounds.
