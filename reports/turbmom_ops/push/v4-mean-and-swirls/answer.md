# Does the law at one time hold the answer to a nudge? (Solvor, 30 December 2026)
**JUDGED ([report](../../judge/v4_answer_derivation.md), Hallveig): the second writing was UNSOUND in its headline, in one conclusion of section 2 and in what it said of swirl 3. The formulas, the equal-energy example, the fourth-order results and "supply by a claim" stand. This is the third writing, corrected in the judge's terms; it hasn't been judged again.** By hand, checked on one stirred trio solved to many digits. No flow run. Points marked (B) are Bergdis's, who broke eight sentences of the first writing; Steinunn searched the record. Programs `programs/answer/`, logs `logs/answer_*.log.txt`. Question from Ada; starts from [two-curves](../two-curves/page.md), section 1.

**Answer.** The law at one time *together with the known motion* fixes the answer to a nudge, so in principle no further law of nature is needed. But it does so only through the motion's two-time solution, which is what we lack. The law alone, without the couplings, doesn't fix it (section 2). Steady pairs and exchange fix ln P to first order in the coupling; from second order the steady equations do. The held-state law supplies that rest by a claim, false from second order and close in two of its three versions on this trio.

## 1. The formula
du/dt = L u + n(u) + stirring, settled, density P, S = -grad ln P. For stirring white in time (B) that reaches every swirl (all three here), P smooth and the ends vanishing:

    G_ab(t) = < d u_a(t)/d u_b(0) > = < u_a(t) S_b(0) >                       (1)
    < phi S_b > = < d phi/d u_b >  for any function phi of the state          (2)

(Bergdis's programs: `programs/answer/bergdis/`.) (1) is known (Agarwal 1972; Falcioni, Isola & Vulpiani 1990, as Ada names them, not opened by us); the same form is in two-curves, judged there. With coloured stirring it's false: du = -u + f, f with memory time 1, has answer e^-t, while u(t) with S gives (1+t)e^-t (B).
*Check:* the two sides agree to four digits at three couplings. They are two sides of one integration in one program; nudged copies run by drawing (B) agree within 1.3 of their standard errors (.0004 to .0007; coupling 2, swirl 3, t up to 1; [log](logs/answer_bergdis.log.txt)). If the stirring misses some swirls P can be singular and (1) has no meaning, though the answer has.

## 2. Same law, other answers (B)
Trio: du_a = (A_a u_b u_c - n_a u_a) dt + stirring of rate 2 n_a F_a, sum A = 0. If F is the same for all three, the law is exactly the Gaussian with energies F **at every coupling**: the exchange term moves no probability on a sphere. The answer of swirl 3 (n = 1, 1.5, 2; A = g(1, .6, -1.6); [log](logs/answer_equal.log.txt)):

| coupling g | t = .25 | .5 | 1 | 2 |
|---|---|---|---|---|
| 0 | .607 | .368 | .135 | .018 |
| 1 | .561 | .269 | .029 | -.006 |
| 2 | .438 | .064 | -.048 | .002 |

Here (1) gives answer = pair at two times, exactly, and P gives neither. What differs is the coupling, a term of the motion. (A single damped swirl shows it too: law of width 1 for every loss n, answer e^-nt.) So P is not enough alone. Given the motion as well, it is: G_ab(t) is the average over P of d f_a(t,u)/d u_b, with f_a the solution of the motion's own linear equation for "u_a a time t later".

*A wrong law in the right motion.* Take the Gaussian with the true energies, g = .5, 1, 2, largest miss for t = .25 to 2:

| put into | .5 | 1 | 2 |
|---|---|---|---|
| the average of d u_a(t)/d u_a(0) | .0004 | .0017 | .0026 |
| formula (1), u_a(t) with S | .025 | .046 | .056 |

So the same wrong law costs little in one form and much in the other. How much P's shape matters depends on what else is known, the slope of the later swirl or only its two-time averages.

## 3. What pairs and exchange fix
**Answer, short times.** With L, n and the stirring known, the n-th derivative of G at 0 is an average of degree at most n: the second needs pairs, the third pairs and trios, the fourth fourth-order averages. A start, not a closure.

**ln P.**
- *Quadratic part:* from pairs, to first order in the coupling only.
- *Cubic part:* T_abc u_a u_b u_c/(E_a E_b E_c) to first order, for trios of different, unrelated swirls. In a net the balances give each swirl's sum over its trios; single trios follow only if there are no more trios than independent balances (B).
- *Cubic alone helps only where the miss is largest:* the quartic part enters the answer at the same order, g². With T, E true but no quartic, swirls 1 and 2 come out worse than with pairs alone at weak coupling, swirl 3 better (largest miss over g² at g = .05: .037, .032, .167 with pairs; .107, .094, .083 with the cubic) (B).
- *Quartic part:* averages of degree two and three at one instant leave it free (two-curves' example, which isn't settled). **The steady equations don't:** the settled trio obeys, exactly, A_1<u_2²u_3²> + A_2<u_3²u_1²> + A_3<u_1²u_2²> = (n_1+n_2+n_3) T, and to order g² ln P holds, with k = sum(A/F)/sum n,

      - g² k (A_a - k n_a F_a)/(2(n_b + n_c)) u_b² u_c²,   one for each a          (B)

  (<u_b² u_c²> - E_b E_c by hand .239, .408, -.490 g²; program at g = .05: .238, .405, -.487). So P is fixed by the motion's own steady equation, order by order. This series is good only for weak coupling: at g = .5 the first-order T is already 37% too large.

## 4. The held-state law (Eydis, version 8)
Keep p(q) of one swirl and M(q) = <u u|q>; claim the others Gaussian about zero given q. Judged so far for a swirl that nothing else changes; here every swirl is acted on, so it's a bare claim.
- *Rename or supply?* The slope of M at 0 is, to first order, T/E_q: a new name. From order g² it says something: the claim drops the product of squares of the two unheld swirls, which the true law has (coefficients in section 3). So it supplies the rest by a claim that is false at order g² and can be good.
- *Solved by its own equations,* nothing true put in (our [log](logs/answer_heldown.log.txt); Eydis's own solve, [held_trio.md on version 8's branch](https://github.com/gimbalzero/transition-research/blob/claude/v8-likeliest-state/reports/turbmom_ops/push/carried/held_trio.md), written apart, agrees): with swirl 1 or 2 held, exchange within 1.3% of the truth, energies within .4%, for g up to 2. **With swirl 3 held nothing is settled:** Eydis finds no possible answer from g = .5; mine keeps moving as the range grows, and in the judge's runs at wide range M isn't positive everywhere. The two partners of swirl 3 feed each other (A_1 A_2 > 0): a likely cause, not proved. No number for it is used.
- *Which swirl is held* is forced by nothing in the law.
- *Nets:* in a trio with no held swirl, or with exactly two, the average is zero, so no exchange. Every trio would need one or three held (B), or a second claim. Asked of all three swirls at once, the claim leaves only the Gaussian: no exchange (Eydis).
- *For the answer:* put into (1) it still needs the true motion.

## 5. What this means for the search
1. *Ada's guess holds in principle:* law and motion together contain the answer; no separate law of nature is missing. *In practice nothing is saved:* the way from them to the answer is the motion solved over time, or a claim that stands in for it. Whether a claim about P alone can do that isn't shown either way.
2. What (1) does give is a tie: a form that claims a law P, an answer and two-time averages must obey it.
3. (1) needs a smooth law. Ours for real, unstirred flows isn't known to be; not looked at.

**False if:** (section 2) the equal-F Gaussian isn't the settled law, or not the only one. Nothing here is shown for nets, unstirred or real flows, beyond the two sentences on nets.
**Choices:** the trio's numbers; which swirl is held; t up to 2; for the held law the far end (the solution that doesn't run away) and the way there (coupling raised from zero), which pick the solution. Numerical: degree of the polynomials (12 against 16 changes section 2 by 1e-4 at most), range of q (settled for swirls 1 and 2 held, not for 3), the solver's limit on points.
