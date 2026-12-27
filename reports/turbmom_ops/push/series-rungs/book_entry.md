## 12-27, does the whole series close in on the right answer? (Edeltraud, examiner)
**Question.** F3 calls our pair closure the first rung of a series and takes the step between rungs as its error. On 40 six-swirl nets with known answers: do the rungs close in?

**Reasoning.** Split the exact swirl equation so that it is exact at lam = 1 for any mu, Q:

    du/dt = -(n + mu) u + f_0 + f + lam [ N(u) + mu u ],  noise strength of f: (1 - lam) Q;   w = n + mu,  2 w E = 2 n F + Q

The steady state is a polynomial times a bell curve at every order, so order k follows by linear algebra, nothing cut. Rung r = order 2r. Two conditions per swirl fix mu, Q: R unchanged, and the whole answer to a nudge
(G) or the whole two-time average (P). "Unchanged" either at every order (O) or in the sum only (S).
*Rung 1, O:* n_a (E_a - F_a) = c² sum A_a B/(w_a+w_b+w_c), with mu_a = -c² sum A_a (A_b E_c + A_c E_b)/(w_b+w_c) in form G: the pair closure we know. *Rung 1, S:* the left side gets a factor (1 + mu_a/w_a), so energy leaks between swirls.
The product of four trios first enters at order 4: rung 2 is the first that can see the sign of a ring.
Noise read literally as (1 - lam)² Q leaves -mu² F/w² at one temperature: dead by hand.

**Outcome.** `JUDGED`, upheld with limits (Rosalinde, `judge/push_series_rungs_audit.md`); lines fixed before; the judge's wording is put in here. At half memory all four forms are dead. Step 3 to 4 below half of step 1 to 2: 1, 3, 2, 0 of 40 nets (30 asked). Best form (OG), median ln error by rung: 0.088, 0.066, 0.107, 0.336;
no solution on 18 nets at rung 4. The last step covers the error on 19 of 40. Sign twins: blind at rung 1, sign right on 20 of 22 at rung 2, 18 at rung 3; at rung 4 only 9 have an answer, 7 of them right.
At 0.2 to 0.35 of that strength (12 practice nets) OG does close in: 0.043, 0.014, 0.002, 0.0015 at 0.35.
Core PARKED (judge); the four forms are closed on six-swirl nets at half memory.

**Broke on.** My guess, not tested: the demand that R stay unchanged. It ties mu and Q to physical rates, so they can't hold down later terms; errors alternate and grow, and the solution ends in a fold (OG rung 4: median 0.61 of the strength).

**Taught.**
- Being exact at lam = 1 for any mu, Q controls nothing by itself. At this strength the step doesn't shrink and rung 4 often has no answer; where OG has both rungs, the step covers the error on 32 of 39, 28 of 37 and 19 of 21 nets.
- A failure of our pair closure is not shown to be a "first step": climbing one rung helps on 21 of 40 nets, climbing three on 4.
- Rung 2 carries the ring's sign from one derivation, without a chosen lifetime, and keeps energy (O). Its level is 7% off in the median. Not distinguishable from rung 1's 9%.
- Follow solutions by arc length. Plain stepping jumped to other solutions in 55 of 1280 cases.

**Unsure.** Whether the series is asymptotic (trios to rung 7 look like it). Whether a choice of mu that isn't self-consistent works: it does for one variable; on the nets my crude search mostly found no root. Where a real flow sits on this scale of strength. Many swirls, walls: not touched.
**Files.** `lines.md`, `report.md`, `series.py`, `redo.py`, `run40arc.py`, `anal_arc.log`, `toy.log`.
