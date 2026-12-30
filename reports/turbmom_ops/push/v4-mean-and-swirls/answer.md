# Does the law at one time hold the answer to a nudge? (Solvor, 30 December 2026)
**DRAFT, unjudged; the record and a colleague's counterexamples come first.** By hand, checked on one stirred trio solved to many digits (`programs/answer/`; logs [trio](logs/answer_trio.log.txt), [held](logs/answer_held.log.txt), [early](logs/answer_early.log.txt)). No flow run. Question from Ada; starts from [two-curves](../two-curves/page.md), section 1 (judged, sound with limits).

**Answer.** Yes in print, for a stirred, settled system with a smooth law: the answer is an average with the slope of ln P. But that average is taken over the true motion, so it moves the unknown into the law P; it doesn't remove it. Steady pairs fix the Gaussian part of ln P, trio averages the next part at weak exchange, and nothing beyond. The held-state law supplies the rest *by a claim*, a good one in the trio looked at, and only for trios that hold the held swirl.

## 1. The formula
System: du/dt = L u + n(u) + stirring, settled, density P(u), S = -grad ln P. Nudge u_b at time 0: the mean answer of u_a at time t is

    G_ab(t) = < d u_a(t) / d u_b(0) > = < u_a(t) S_b(0) >                                    (1)

by parts, if P is smooth and falls off (Agarwal 1972; Falcioni, Isola & Vulpiani 1990, as Ada names them; not opened). For any function phi of the state <phi S_b> = <d phi/du_b> (2). Checked: agrees with the nudge to all four digits printed, at three couplings.

## 2. What pairs and exchange fix
**In time, exactly.** With the generator of the motion, the n-th time derivative of G at 0 is an average of a polynomial of degree at most n:

| derivative at 0 | needs averages of |
|---|---|
| first | none |
| second | pairs |
| third | pairs and trios |
| fourth, fifth, ... | four, five, ... swirls |

(Counted for the trio.) The two-time average C needs two degrees more at each step. So pairs fix the answer to second order in time, trio averages to third, and no more.
*Steady pairs fix less than the trios:* the balance gives only the sum over trios of what each swirl exchanges. In a single trio that is the trio average itself; in a net it isn't.

**In ln P.** Expand in products of swirls.
- Quadratic part: from pairs, S = R^-1 u.
- Cubic part, to first order in the trio averages T: ln P has + T_abc u_a u_b u_c / (E_a E_b E_c) for each trio.
- Quartic and beyond: free, as two-curves showed by example: a small pure fourth-order part leaves R and T as they are.

**In the trio, answer of the swirl the exchange brakes most** (t = .25; energies differ from the stirring's by up to 38%):

| coupling | true | pairs only (C/E) | with u_b u_c added, best share |
|---|---|---|---|
| .5 | .593 | .617 | .593 |
| 1 | .558 | .604 | .556 |
| 2 | .437 | .493 | .431 |

"Best share" uses <u_b² u_c²>, a four-swirl average. For the other two swirls at coupling 2 that cubic form is no better than pairs, or worse.

## 3. The held-state law
Eydis (version 8, judged with limits for one held swirl): keep the law p(q) of one swirl and M(q) = <u u | q>, and claim the others are Gaussian given q. Then ln P = ln p(q) - 1/2 u.M(q)^-1 u - 1/2 ln det M(q), all orders at once.
- *The cubic part* is the slope of M at q = 0: it is T, renamed.
- *The rest is not only a new name.* The quartic and higher parts follow from the shape of p(q) and M(q); these have their own equations. What closes them is the claim. So the law supplies the rest by a claim, not from the equations.
- *Test of the claim alone,* with the true p and M(q) put in. Largest error of the answer over t = .25 to 2:

| | coupling .5 | 1 | 2 |
|---|---|---|---|
| Gaussian | .025 | .046 | .056 |
| Gaussian given swirl 1 | .0003 | .0015 | .0030 |
| given swirl 2 | .0003 | .0015 | .0030 |
| given swirl 3 | .0023 | .0082 | .0166 |

- **Which swirl is held matters** by a factor of five and more, and nothing in the law says which. That is the border Eydis names.
- *Not tested:* the law solved by its own equations, without the true p and M.
**Trios without the held swirl get nothing.** Given q the others are Gaussian about zero, so <u_k u_p u_l | q> = 0 and the average is zero. Then these trios exchange nothing. In a net the claim fails outright unless every trio holds a held swirl.

## 4. Does it spare us a law for the answer?
1. (1) needs u(t) along the *true motion* from each start, not only P. With P given and the motion unsolved, the answer isn't known. What P gives for nothing is the start: the derivatives of section 2.
2. P itself is as hard as the answer: P obeys the steady equation of the whole law. Knowing P to degree n and G to order n in time are the same knowledge.
3. *What is gained:* one unknown in place of two. A closure that claims a law P gives answer and two-time average together, and (1) ties them. A closure that claims both apart can contradict (1): a test for our forms.
4. *Without stirring* P isn't smooth in a real flow at high speed and (1) fails as it stands; a wall flow isn't stirred. Molecular agitation makes it smooth in principle; whether that is of use isn't looked at.

*False if:* a steady identity ties the quartic part to pairs and trios (for all ensembles none does at one instant; for settled ones it isn't shown); the held law with several held swirls keeps one claim and serves all trios.

## Choices
One trio, couplings 1, .6, -1.6, losses 1, 1.5, 2, stirring 1.5, 1, .5; polynomials to degree 18 (degree 14 agrees to four digits); t up to 3.
