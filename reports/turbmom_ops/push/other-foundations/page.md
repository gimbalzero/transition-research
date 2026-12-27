# If second order fails, what next? (Notburga, 27 December 2026)
**JUDGED (Ludmilla, `judge/push_exact_laws_pairs_derivation.md`, 27 December 2026): UNSOUND as a set. A and C sound with limits; B and the pair-law result of F2 must be read as rewritten here. The planned test of F2 with trio laws would test nothing new.** These words replace the text below:
- **A.** "On a finite net, any R > 0 that obeys the mean balance and the balance of each quadratic invariant of that net (usually energy alone) meets all steady one-time pair laws with some trio averages; rare strong events supply them. If volume is kept and there is no cubic invariant, the trio laws can be met too, with R changed as little as we like. Such states aren't stationary. For infinitely many waves this isn't shown."
- **B.** "A principle over pair averages in which c doesn't appear gives one answer for every c, so it can be right for at most one, and can't say why. If its ranking also stays the same under u' -> s u' at fixed U, it has no finite log slope, provided slope and viscous and outer layers are independent."
- **C.** "Where swirl on swirl keeps energy and volume on a finite net, a polynomial V can bound a quantity of degree two only if its top part is an invariant. Without a cubic invariant degree three adds nothing. With the mean flow in the state, E² + cubic + quadratic is the lowest polynomial that can."
- **F2.** "Greatest plain disorder (no thermal reference) at fixed uniform stress in a box without walls, under the energy and mean balances, gives (tau - sigma*)/2 < -<uv> < tau/2, so U' -> tau/(2 nu) at high speed. With thermal rest as reference it gives laminar flow. Trio laws change neither."
- Strike "*Without walls also helicity*"; write "also helicity in the full equations, walls or not; empty for mirror-symmetric averages".

**May not be said:** "no optimum over pairs can have a log slope"; "pair averages can't work"; "exact laws leave everything free"; "F2 waits for its trio laws"; that this explains the published bounds.

**HINT: one hand, unjudged; paper and small algebra (`laws.py`, `laws.log`, 3 s). No flow solved, no foundation tested.** Read at db288363.

1. No small number is known at a wall. Exact laws exist but choose nothing. An optimum can choose, but only if its laws contain the strength of swirl on swirl.
2. **New, by hand:** beside the mean balance, the exact laws for pair averages demand a single number, the total energy balance. So no principle built on pairs alone can give a log slope or feel rotation.
3. **Try first: the whole series, sampled.** Our candidate becomes rung one, and the question is whether the rungs close in. No wall needed, under an hour.
4. None of the five below is shown to be both controlled and within 30 core hours.

## 1. Small, exact, extremal: which exists at a wall?
**Small: not in the strength of swirls** (judged: size y, speed U'y, time 1/U' leave order one). Elsewhere, at a price:
- *Long streaks* (k_x y small): the flow sets that length, not we. Single states of that limit carry only a fixed multiple of viscous stress (Konrad, result D).
- *Distance along the wall over height:* far patches should forget each other. That justifies a finite box and closes nothing.
- *The step from one rung to the next:* not small beforehand, but the theory can **measure it itself**.

**Exact: exists, chooses nothing.** Laminar flow and all mixtures obey every steady identity (judged). For pairs it can be sharpened:
> **A.** On a finite net take any possible R > 0 and any trio averages T. Some random state has both to any accuracy: add very rare, very strong events (size a, chance ~ a^-3); they set T and leave R. So the exchange N can be anything that spends no quadratic invariant. *Steady pair laws demand the mean balance and one number, total energy; not one per wave.* (Without walls also helicity.)

*Check:* nets of 6, 8, 10 swirls: one law left, two if a second invariant is built in.
> **B.** With c before swirl-on-swirl in the swirl equation the true slope constant is kappa/c (judged, with its condition). The laws in A don't contain c. *So an optimum over them gives 0, infinity or no log law, never a finite slope.*

This may be why the published bounds have no log law. Rotation is out of sight too: the Coriolis force does no work.

**Extremal: can exist at a wall, from trios up.**
> **C.** Swirl on swirl keeps the volume on each energy sphere. So at top degree the gain of any polynomial V averages to zero there, and can't have one sign unless V's top part is an invariant.

A V of degree three adds nothing to the pair bound. *The first that can is E² + cubic + quadratic terms;* c and rotation first appear there. Probably known to people who compute bounds; I didn't search.

## 2. Five foundations
### F1. The bracket: what do the laws allow?
**Sentence.** Don't guess the state; find the most and the least momentum that possible averages may carry.

    least and greatest <-uv> over averages up to degree 2n with <L_e phi> = 0 and <p²> >= 0 for all polynomials phi, p
    L_e = exact motion + molecular agitation (set by k_B T/rho, a fluid property)

**Principle:** possibility. On a finite net agitation leaves one steady state, so the ends should meet as n grows.
- *Laminar:* always inside; the only point below the energy-stability speed, which is right. *Slope, rotation:* none at n = 1 (B); at n = 2 not known.
- **Cost:** n = 1 minutes; n = 2 needs four-swirl averages, out of reach at 180. A jury for small systems, not the equation.
- **Kill:** sheared model of 4 to 9 waves, n = 2, 3, 4, against a long run (a small solver must be written). A least end stuck at laminar where the run is turbulent: empty.
- *Weakest:* weak agitation leaves stable laminar flow exponentially rarely; low n may never see it.
- *Ours before:* `round_3/ladder_candidates.md` no. 4 and I14, set aside because bounds miss friction. Only pair-level bounds stand behind that; A to C say why those had to miss.

### F2. The least committed state
**Sentence.** Turbulence is as disordered as the exact laws allow, *trio laws included*.

    greatest -∫ p ln(p/p_th) with <L phi_i> = 0 for products phi_i of two and three swirls;  p_th: thermal rest
    ->  p = p_th exp( -sum_i a_i L phi_i )/Z,   the a_i fixed by the laws

**Principle:** strictly concave, so at most one answer; the next laws show the error. Laminar flow alone is infinitely ordered, so turbulence is taken where it is allowed.
- **With pair laws only the form is dead by hand.** Countless small swirls take the energy and carry no stress, so production goes to its greatest: **-<uv> = tau/2, U' = tau/(2 nu)**, half the laminar slope at any high speed; no log law, as B demands. *Check, waves without walls:* 0.410, 0.490, 0.499 at nu/(u_tau box) = 0.3, 0.1, 0.03.
- *Laminar:* right below the energy-stability speed, too eager for turbulence above. *Slope, rotation:* enter with trio laws; no value by hand.
- **Cost:** as many unknowns as trios, once and not per age (an age is 10 TB in the trio form): over the line.
- **Kill:** the 40 six-swirl nets with known answers: hand-down off by over 5% in the median, or sign twins not told apart.
- *Weakest:* the flood of small swirls may return with trio laws, and the answer then counts modes.
- *Ours before:* maximum entropy with given *moments*, which returns a Gaussian (scout 2026-12-13). Here laws are given.

### F3. The whole series, sampled
**Sentence.** An average sums all ways in which swirls can have met. Our candidate is the first term; add the next, and let the steps say how wrong we are.

    du/dt = (L_U - mu) u + f + c [ N(u) + mu u - f ],   <f f^H> = Q;   exact at c = 1 for any mu, Q
    mu_n, Q_n chosen so that orders up to n leave R and the answer to a nudge unchanged

**In place of a small number:** the step between rungs, and the drift when mu, Q move. Both must shrink. Rung 1 is a pair closure of our family. Rung 2 brings rings *and* the life of four-swirl states from one derivation, the gap that parked the rings.
- *Laminar:* R = 0 solves every rung; the turbulent branch is reached by taking stirring away. *Slope:* each rung obeys kappa/c with its own kappa_n; no value by hand. *Rotation:* exact in L_U.
- **Cost:** rung 1: 0.6 to 15 core hours (ours). Rung 2 by random sampling of meetings: my guess 15 a round, 150 for ten, five times too much.
- **Kill:** the same 40 nets, rungs 1 to 4. No control if the step 3 to 4 isn't below half the step 1 to 2 in 30 of 40, or if it settles over 5% off (lines are my choice).
- *Weakest:* such series can settle on a **wrong** answer, as shown in [many-body theory](https://arxiv.org/abs/1504.08320). Carrying must cancel between terms; possible averages aren't guaranteed.
- *Ours before:* rings with lifetimes put in; the summed ladder. Published: [self-consistent expansion](https://arxiv.org/abs/0711.2795), [convergent in a toy case](https://arxiv.org/abs/1803.06631); not found for walls.

### F4. Follow only the swirls that others don't dictate
**Sentence.** Many small swirls have no freedom: the others settle them. Only the free ones must be followed.

    dq/dt = [F(q+p) + <cc>]_q,   dp/dt = [F(q+p) + <cc>]_rest,   dC/dt = L[q+p] C + C L[q+p]^H + (trios of the spread)
    p, C: mean and spread of the rest, given the history of q.   q: the smallest set for which C dies out, growth lambda(q) < 0

**The criterion is a sign, not a size.** Where lambda < 0, C = 0 solves and attracts, and the dropped trios vanish: nothing is closed. Second form: follow the growing *directions* of C, not waves.
- *Laminar:* nothing to follow while it is stable. *Slope:* the exact flow's; no value by hand. The restricted model's slope isn't inherited, since p is kept. *Rotation:* exact.
- **Cost:** p must still be computed, so nothing is saved yet: a full simulation, about 70 core hours by Leontine's count, plus lambda; growth about Re² or more. It pays only if C may stay small but not zero, and that error has no bound.
- **Kill:** the 4 to 9 wave model: lambda < 0 only with nearly every wave followed.
- *Known:* [Couette flow](https://arxiv.org/abs/2103.14854), border near 130 wall units along the stream. To be computed, never put in.
- *Ours before:* `push/large-exact`, `outside_wind`, Tancred, Leontine: borders by size. None asked whether the rest is free.

### F5. The state that takes the ground (an addition to any closure)
**Sentence.** Of two lasting states side by side, the real one spreads into the other.
**Equation.** Let U and R vary slowly along z in the closure and solve for the front's speed s. **Principle:** the sign of s.
- *Laminar* wins where s < 0, which gives an onset speed. *Slope:* silent. *Rotation:* only through the closure. **Cost:** one more direction.
- **Kill:** a toy with two states: s depends on how the front starts. *Weakest:* needs a closure that has a turbulent state. *Ours before:* one remark (scout 2026-12-11).

## 3. How likely is it?
A short equation right to a few per cent on every flow: well under 1 in 100. That is judgement, not a result; I know no theorem against it. The strength c enters friction at order one, and rotation, curvature and moving walls each test another part. A lucky closure could do one flow, not show why. **Weaker, still worth having:**
1. *One equation with its own error bar:* two rungs, no number put in, their difference stated for each flow, even if it is 10%.
2. *What can't work:* A and B, if a judge upholds them, close pair-level principles.
3. *A computation defined by the exact equations,* with what must be followed and what it costs.

"Short" and "right everywhere" pull apart. I'd keep the second and let the equation be long.

## 4. Order
1. **F3 on the 40 nets.** It tells whether a failure of the candidate is a first step or a dead end. If the rungs don't close in, a better memory has no error bar either.
2. **F2 on the same nets,** same answers. The only one that might stay short.
3. **A to C to a judge:** cheap, and spares others the pair-level principles.
4. **F4's lambda** in the small model if 1 and 2 fail; **F1** as jury there; **F5** once a closure has a turbulent state.

**Not checked:** A to C by a second hand; A with infinitely many waves; F2's half slope between walls; every cost guess; the papers (search summaries only). *Archive searched for:* bounds, sum of squares, maximum entropy, Malkus, periodic orbits, slaved, synchronisation, nudging, resummation, Edwards, thermal noise, instanton, front, Maxwell.

**Status (coordinator, 27 December 2026):** hints, stored word for word. A to C and F2 judged (top); F1, F3 to F5 unjudged; no foundation is chosen.
