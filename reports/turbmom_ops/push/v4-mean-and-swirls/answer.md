# Does the law at one time hold the answer to a nudge? (Solvor, 30 December 2026)
**Unjudged. Second writing:** a colleague (Bergdis) broke eight sentences of the first; the points marked (B) are Bergdis's. The record was searched (Steinunn). By hand, checked on one stirred trio solved to many digits. No flow run. Programs `programs/answer/`, logs `logs/answer_*.log.txt`. Question from Ada; starts from [two-curves](../two-curves/page.md), section 1.

**Answer: no. The law at one time doesn't fix the answer.** Two stirred trios can have exactly the same law, Gaussian, with the same pairs and the same (zero) exchange, and answer a nudge differently (section 2). The printed formula is right, but it averages over the *true motion* from each start; the unknown is that motion. The held-state law does supply what pairs and exchange leave open in P, by a claim. That still isn't the answer.

## 1. The formula
du/dt = L u + n(u) + stirring, settled, density P, S = -grad ln P. If the stirring is white in time (B), P is smooth and the ends vanish:

    G_ab(t) = < d u_a(t)/d u_b(0) > = < u_a(t) S_b(0) >                       (1)
    < phi S_b > = < d phi/d u_b >  for any function phi of the state          (2)

(Bergdis's programs: `programs/answer/bergdis/`.) (1) is known (Agarwal 1972; Falcioni, Isola & Vulpiani 1990, as Ada names them, not opened by us); the same form is in two-curves, judged there. With coloured stirring it's false: du = -u + f, f with memory time 1, has answer e^-t, while u(t) with S gives (1+t)e^-t (B).
*Check:* the two sides agree to four digits at three couplings. They are two sides of one integration in one program; nudged copies run by drawing (B) agree within their scatter (.0007).

## 2. Same law, other answers (B)
Trio: du_a = (A_a u_b u_c - n_a u_a) dt + stirring of rate 2 n_a F_a, sum A = 0. If F is the same for all three, the law is exactly the Gaussian with energies F **at every coupling**: the exchange term moves no probability on a sphere. The answer of swirl 3 (n = 1, 1.5, 2; A = g(1, .6, -1.6); [log](logs/answer_equal.log.txt)):

| coupling g | t = .25 | .5 | 1 | 2 |
|---|---|---|---|---|
| 0 | .607 | .368 | .135 | .018 |
| 1 | .561 | .269 | .029 | -.006 |
| 2 | .438 | .064 | -.048 | .002 |

Here (1) gives answer = pair at two times, exactly, and neither is known. What differs is the motion, not the law.

*The other way round:* in the uneven trio (F = 1.5, 1, .5), take the true motion and a **wrong** law, the Gaussian with the true energies. The average of du_a(t)/du_a(0) over it misses by at most .0004, .0017 and .0026 at g = .5, 1, 2 (t = .25 to 2). So in this trio the law's finer shape hardly matters to the answer once the motion is known. (Shown for this trio only.)

## 3. What pairs and exchange fix
**Answer, short times.** With L, n and the stirring known, the n-th derivative of G at 0 is an average of degree at most n: the second needs pairs, the third pairs and trios, the fourth fourth-order averages. A start, not a closure.

**ln P.**
- *Quadratic part:* from pairs, to first order in the coupling only.
- *Cubic part:* T_abc u_a u_b u_c/(E_a E_b E_c) to first order, for trios of different, unrelated swirls. In a net the balances give each swirl's sum over its trios; single trios follow only if there are no more trios than independent balances (B).
- *Cubic alone doesn't help:* the quartic part enters the answer at the same order, g². With T, E true but no quartic, swirls 1 and 2 come out worse than with pairs alone (B).
- *Quartic part:* averages of degree two and three at one instant leave it free (two-curves' example, which isn't settled). **The steady equations don't:** the settled trio obeys, exactly, A_1<u_2²u_3²> + A_2<u_3²u_1²> + A_3<u_1²u_2²> = (n_1+n_2+n_3) T, and to order g² ln P holds, with k = sum(A/F)/sum n,

      - g² k (A_a - k n_a F_a)/(2(n_b + n_c)) u_b² u_c²,   one for each a          (B)

  (fourth-order averages by hand .239, .408, -.490 g²; program at g = .05: .238, .405, -.487). So P is fixed by the motion's own steady equation, order by order. This series is good only for weak coupling: at g = .5 the first-order T is already 37% too large.

## 4. The held-state law (Eydis, version 8)
Keep p(q) of one swirl and M(q) = <u u|q>; claim the others Gaussian about zero given q. Judged so far for a swirl that nothing else changes; here every swirl is acted on, so it's a bare claim.
- *Rename or supply?* The slope of M at 0 is, to first order, T/E_q: a new name. From order g² it says something: the claim drops the product of squares of the two unheld swirls, which the true law has (coefficients in section 3). So it supplies the rest by a claim that is false at order g² and can be good.
- *Solved by its own equations,* nothing true put in (our [log](logs/answer_heldown.log.txt); Eydis's own solve, [held_trio.md on version 8's branch](https://github.com/gimbalzero/transition-research/blob/claude/v8-likeliest-state/reports/turbmom_ops/push/carried/held_trio.md), written apart, agrees): with swirl 1 or 2 held, exchange within 1.3% of the truth, energies within .4%, for g up to 2. With swirl 3 held: 14% off at g = .5 in mine, where Eydis finds no possible answer; past .6 it fails in mine too when the range is widened. The two partners of swirl 3 feed each other (A_1 A_2 > 0): likely the cause, not proved.
- *Which swirl is held* is forced by nothing in the law. That one choice leaves it without an answer is an argument, not a rule.
- *Nets:* in a trio with no held swirl, or with exactly two, the average is zero, so no exchange. Every trio would need one or three held (B), or a second claim. Asked of all three swirls at once, the claim leaves only the Gaussian: no exchange (Eydis).
- *For the answer:* put into (1) it still needs the true motion.

## 5. What this means for the search
1. A law for P, however good, leaves the answer open. A theory needs the motion's own part: how fast a swirl's state is mixed by the others. In section 2 all the rest is the same.
2. What (1) does give is a tie: a form that claims a law P, an answer and two-time averages must obey it.
3. (1) needs a smooth law. Ours for real, unstirred flows isn't known to be; not looked at.

**False if:** (section 2) the equal-F Gaussian isn't the settled law, or not the only one; (section 4) an answer with swirl 3 held exists that both solves miss.
**Choices:** the trio's numbers; which swirl is held; t up to 2; degree of the polynomials (12 against 16 changes section 2 by 1e-4 at most) and the range of q are numerical.
