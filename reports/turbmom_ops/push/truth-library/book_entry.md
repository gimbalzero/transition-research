## 12-26, a plane channel held in full (Bertrand) - DRAFT until A and B are extended

**Question.** No idea of ours was ever compared with a wall flow known in full. Can we have one, the same day, on 4 cores?

**Reasoning.** Constant push, so u_tau is given and the bulk speed is the outcome. With v and eta = du/dz - dw/dx the pressure goes and no divergence is left:

    d(lap v)/dt = h_v + nu lap² v,     d(eta)/dt = h_eta + nu lap eta,     h from u x omega
    dU/dt = 1 + nu U'' - d<uv>/dy      ->  steady:  nu U' - <uv> = 1 - y        exact line, mark M1
    rate = prod + turb + pdiff + pstrain + visc - loss                         each term from its own definition, mark M2

A replaceable u x omega with a weight for each class of trios keeps the energy exactly, if the weight doesn't depend on the order of the three.

**Outcome.** `TESTED`, marks computed by a judged script, result not judged (`push/truth-library/report.md`). Stress line 0.28%, budgets 0.33%; 28 of 30 quantities within 2% of a published case, two undecided at y+ 5. Two resolutions disagree by 6 to 7% at y+ 5: **not converged** by our own line. Usable from y+ 30 up.

**Broke on.** The plan, three times. The coarse grid was too coarse next to the wall: v's spectrum falls only 20 times there. The finer run was too short to answer. The cost was off by almost two.

**Taught.**
- Work out the error bar of a check run before fixing its length. A run too short to pass or fail is no check.
- Choose the second resolution so that its spectra still fall 100 times; else a miss says only that it is poor.
- The bulk speed remembers itself for about 9 time units. Hundreds of snapshots are a handful of independent ones.
- A test must be able to fail on the fault it looks for. Mine for a forgotten start couldn't see a steady drift.
- Leaving the momentary cross-stream mean out of the production spoilt the ww budget by 2.8%. Budgets with nothing taken as a difference find such slips.
- Trios (small, small, large) hold straining and plain carrying together. Switching them off removes both.

**Unsure.** Whether A itself is right below y+ 30. With another day: a run with half as many waves again, long enough for 2% bars.
