## 12-26, a plane channel held in full (Bertrand)

**Question.** No idea of ours was ever compared with a wall flow known in full. Can we have one, the same day, on 4 cores?

**Reasoning.** Constant push, so u_tau is given and the bulk speed is the outcome. With v and eta = du/dz - dw/dx the pressure goes and no divergence is left:

    d(lap v)/dt = h_v + nu lap² v,     d(eta)/dt = h_eta + nu lap eta,     h from u x omega
    dU/dt = 1 + nu U'' - d<uv>/dy      ->  steady:  nu U' - <uv> = 1 - y        exact line, mark M1
    rate = prod + turb + pdiff + pstrain + visc - loss                         each term from its own definition, mark M2

A replaceable u x omega with a weight for each class of trios keeps the energy exactly, if the weight doesn't depend on the order of the three.

**Outcome.** `TESTED`, marks computed by a judged script, result audited: upheld with limits (`push/truth-library/report.md`). 200 time units: stress line 0.14%, budgets 0.3%; 28 of 30 quantities within 2% of a published case, two undecided at y+ 5. Two resolutions disagree by 3 to 7% at y+ 5: **not converged** by our own line; twice the averaging time left the misses standing, so it isn't chance but the different settings of the two runs (waves, degree, step). The spectra of A itself fall only 84 times next to the wall, not the 100 I asked for. Usable from y+ 30 up, for a miss beyond bar plus A-to-B difference. A box twice as long and wide, 40 time units: undecided (22 of 30 averages not seen to matter, 8 undecided; 20 and 10 with slightly shorter blocks; none moved for certain). Small boxes differ much: a quarter box has rms v at y+ 5 17% lower.

**Broke on.** My table of the spectra: it read six heights and missed the wall, where the grid is worst; the audit found it. And the plan, four times. "The small box is honest near the wall": its v and w are most off just there. The coarse grid was too coarse next to the wall: v's spectrum falls only 20 times there. The finer run was too short to answer. The cost was off by almost two.

**Taught.**
- Work out the error bar of a check run before fixing its length. A run too short to pass or fail is no check.
- Choose the second resolution so that its spectra still fall 100 times; else a miss says only that it is poor.
- The bulk speed remembers itself for about 9 time units. Hundreds of snapshots are a handful of independent ones.
- A test must be able to fail on the fault it looks for. Mine for a forgotten start couldn't see a steady drift.
- Leaving the momentary cross-stream mean out of the production spoilt the ww budget by 2.8%. Budgets with nothing taken as a difference find such slips.
- Score a line at every height you have, not at the ones you print, and write the scoring program before the averages are seen.
- Trios (small, small, large) hold straining and plain carrying together. Switching them off removes both.

**Unsure.** Whether A itself is right below y+ 30, and how much of the small box's distance is the box and how much the grid. With another day: a run with half as many waves again, long enough for 2% bars.
