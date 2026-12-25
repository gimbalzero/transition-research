**Part 2 ("no extra term"): SOUND WITH LIMITS.**
**Part 5: E1-E4 SOUND WITH LIMITS; the spreading-rate "Answer" UNSOUND as worded.**
**Part 10: theorem SOUND WITH LIMITS; its use against A with A^H UNSOUND.**
**Part 12: V and the seventh form SOUND WITH LIMITS; S UNSOUND.**
**Check 4: numbers reported fairly, verdict too mild (it failed).**

JUDGE REPORT, mode DERIVATION, `pieces/shapes/page.md`, commit 1269d039. The script reruns identically. My programs, beside this report: `own2.py` (8192 and 16384 points agree), `alg.py`.

## Findings
1. **decides (12). S makes vorticity in the vorticity-free region, before any square.** w_a·∇v + w_v·∇a has divergence tr(∇w_a ∇v) + tr(∇w_v ∇a), not zero, so it is no velocity's vorticity. Turning it into one needs a nonlocal projection. Mine: the raw term is zero outside, but the resulting velocity has vorticity at y = 2 of 4 to 9% of its largest value inside. "The rate yes", "fails only through the square" and "has the right zeros" are wrong, and with them the reason given for "Next".
2. **decides (10). The conclusion contradicts part 12.** "The construction that guarantees possible averages is the one that fails at an edge" is refuted by V, which has A and A^H (my check: relative vorticity outside about 1e-5, falling with the grid). The theorem excludes only an A that respects *every* region, whatever the state. E1 never asks that; the first loophole is the normal case. "A second reason why pieces 1 and 2 pull against each other" is not shown.
3. **decides (5, Answer).** "Fixed up to a separate set" is not derived. It needs every self-similar state to be isolated; nothing shows this, and q = p is itself a counterexample. Existence is assumed as well as attraction. The Answer omits q < p, where the background wins and no lasting S of the flow's own exists. The square law assumes a start uncorrelated with the layer's swirls, and no slower decaying disturbance. Jets are missing from the table.
4. **limits (E3, 10). E3 is exact for the rate, not for a memory over a finite lag.** In finite time exact motion carries vorticity into a fixed region and viscosity spreads it; even exact viscous decay breaks "keeps every region". The theorem therefore misses a loophole: a demand on the rate admits operators such as ∇², which treat sizes differently. "Both must do it" is sufficient; necessary is only that A^H B(Aa,Ab) stays vorticity-free.
5. **limits (E1).** Exact (checked by algebra) for constant density, no viscosity, conservative force. With mean flow or turning, the mean **absolute** vorticity must be zero there: in fluid at rest in a turning frame, Coriolis gives irrotational motion vorticity at rate 2 Omega·∇u.
6. **limits (E2).** Zero stress is exact only for averages that don't vary along the stream, in a region reaching still fluid; approximate in spatial jets. Distance^-4 is for a plane layer; a round one gives ^-5, spanwise rolls ^-3.
7. **limits (E4).** g^(-1/2) holds for alike patches, large against the swirls, with loss as R^(3/2). "R can't know this" holds at one instant; it doesn't show that a flow's solution is wrong.
8. **limits (check 3).** It measures the loss h v at zero lag, not the exchange. Mine for h v: 0.84, 0.56, 0.48 (other swirls). For the whole exchange, first order in the fading: 0.72, 0.21, 0.18, against 3e-7 without memory. So the seventh form does break E3, as a rate. But the ratio is to the *local* size: against the inside, the loss's vorticity is 0.4 to 0.8% at y = 2 and 1e-5 to 3e-5 at y = 4. In truly still fluid (a = v = 0) none is made. The check is in free space, the form between walls.
9. **limits (2).** Such an exchange respects the symmetries if force, turning and mean flow share them. But jets, wakes and layers rest on stretching, not a rigid motion; the open surface adds a boundary condition; part 4 changes Q for curved slip walls; E4 may need an extra unknown.
10. **limits (check 4).** Frozen: |h v| ~ k², no condition. It **failed**, slope 1.0, in the case relevant to sheared layers. The mirror case and <v, h v> are not in the frozen text. Slopes and relevance are stated openly, but part 5 still says "if h ~ k²". The repair is right by my derivation, not by a check.
11. **minor.** Theorem step 3 needs an unstated lemma (local and bounded implies pointwise; I verified it by hand); step 1 fails for ring-shaped regions, balls suffice. V's exact statement holds up to sign and a gradient. Phillips, Weber, Kuz'min are not in papers.md. The table's exponents are right.

**Table of part 12.** Seventh form and V: all entries right. S: first row wrong, the rest right only for the cases tested.

## May be claimed
- "At constant density and without viscosity, two swirls make no vorticity where neither has any. The seventh form does, as a rate; its effect on any flow is unknown."
- "A bounded memory, acting with its adjoint, that keeps every region vorticity-free regardless of the state is one number. A memory that depends on the stirrers escapes; V does, and fails two other demands."
- "Any exchange built from these operators can be written for every listed shape without a shape-specific term. Whether it is right is open."
- "If an isolated, attracting self-similar state exists, a random start fades from S at the tabulated powers, under the stated scaling."

## May not be claimed
That the equation fixes S; that possible averages conflict with a still edge; that S keeps still fluid still; that E3 is exact at finite lag; that the defect matters for S; that check 4 half passed.

## Not checked
Parts 3 and 4 beyond rerunning check 2; the cited papers; whether the program came after the predictions (commits two minutes apart, page first).
