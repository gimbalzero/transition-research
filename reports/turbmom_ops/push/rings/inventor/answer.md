# Cordula's one answer to round 1 (2026-12-26, commit 2e452d1; unjudged, my numbers screen-grade)

**In five lines**
1. **g can't be derived by any closed set of this size.** Trios and four-swirl states leave the memory open between two limits; at vanishing loss the limits are zero and infinity.
2. With **one assumption in words** (*the step from four to five swirls is like the step from three to four*) g and the even sharing drop out and the couplings themselves take their place. That is the repaired form **F4**. It doesn't give g = 1 but about 1.5 in the middle, 1.2 to 4.5 over my nets and strengths.
3. Without exact answers I expect F4 to hand down **more** than F3 (median 1 to 6%), so to do **no better or worse** where F3 is already too high.
4. With next to no loss of its own, a net feels g only as c sqrt(g): F3's clock stays finite, and g then sets the level in full.
5. My closing reason was too wide as I wrote it. Section 4 has the narrower claim. It explains the missing *arrow*; the missing *size* (g) has a second reason.

## 1. The report: what I accept and what I dispute
- **Accept, F2.** With two feeding levels h is a sum of beta_t r_t, and my even split cancels the rings exactly there. I should have seen that. F2 stays parked by my word.
- **Accept, F1 (A3, E1).** My own kill was triggered. My possible-averages check looked at T² only and was too mild; its "0 of 2160" says less than it seems to.
- **Stricter than the report, F3 (B1).** Slaving T to E in time was the only time rule my card offered, so count it as a kill of F3 *in time*. "Falls only because g is chosen" is too kind: the missing proof that the clock exists stands too.
- **Dispute, small.** The plain cut set being nearer to exact than F1 is no reason to drop the completion: without it nothing is proved. I keep it, although it costs accuracy.
- **Agree with the caution.** ln h moved by 0.035 for g x 1.5, where a loss-free net at fixed energies would give 0.20. These nets hardly measure g, so F3's good score is no evidence for g = 1.

## 2. Can g and the sharing be derived?
**Exact.** Treat swirl-on-swirl as one antisymmetric operator between groups of 3, 4, 5, ... swirls (W: 3 to 4, V: 4 to 5). Then, one number per rung for clarity,

    1/th_3 = N3 + c² a1 th_4 ,   1/th_4 = N4 + c² a2 th_5 ,   1/th_5 = N5 + ...        a1 = |W r|²/|r|² ,  a2 = |V W r|²/|W r|²

- a1 and a2 follow from the net. th_5 does not: any positive value fits the same a1, a2.
- **With given losses** 0 < th_5 <= 1/N5, so  1/(N4 + c² a2/N5) <= th_4 <= 1/N4. F1 sits at the upper end. More rungs narrow the bracket.
- **With losses going to zero** the bracket opens to (0, infinity). Put a ratio g at any depth: th_3 then goes as g^(+1/2) or g^(-1/2), at *every* depth. Going deeper never makes the last step harmless; only given losses do.
- So g "from the equations of the net, for given losses" exists only as the limit of the whole ladder, which is the exact answer.

**What one assumption gives.** *Rungs alike:* th_5 = th_4, and the strength of the rung is the mean of its two neighbours, (a1 + a2)/2. Equal for all rungs, this is exact; for slowly changing rungs the first-order error cancels. In F3's terms g = (a1 + a2)/(2 a1).
*Hand check on ladders whose answer is known:* equal rungs exact; bell-curve memory -2.3%; sech -> +0.7%; sech³ -> -0.5%. Real rungs aren't alike (a2/a1 about 2), and nothing bounds the error there.

**F4 in full.** W, b, N3, N4, beta as on the card. V is built by the same rule one rung up: K loses member i to trio s and becomes the five-swirl state Q,

    V_QK = sum f (alpha^s_i - beta_s/2) ,   f = sqrt( m_i(K) m_b(Q) m_c(Q) )       (m = how often a swirl occurs; b, c the other two of s)
    S = W W' + V'V ,      X = N4/2 + ( N4²/4 + c² S/2 )^(1/2) ,      Theta = X^-1                 (matrices, positive root)
    Gam0 = N3 + c² [ W'Theta W + (b'Theta W - W'Theta b)/2 ] ,  G = b'Theta b/4 ,  L0 = Gam0^-1
    r = c L beta ,  L = L0 + c² L0' G L0 ,  T_t = sqrt(P_t) r_t ,  n_a (E_a - F_a) = c sum_t A^t_a T_t

- **No sharing is left:** Theta is a matrix between four-swirl states. X solves X² - (N4 X + X N4)/2 = c² S/2, which is "rungs alike" in matrix form.
- **Exact:** W, V, S (S is the true first curvature in time of the four-swirl states). **Assumption:** rungs alike. **Choices without a number:** the plain mean (a geometric mean fails, since W W' has no inverse), the order of N4 and X, N5 set equal to N4, the completion G, and which four-swirl states count (those reached from trios).
- **Order of choice:** the plain mean was taken because the geometric one has no matrix form; the hand check came afterwards. I knew round 1's scores. No exact answer entered.

| Demand | F4 |
|---|---|
| Energy | balance exact, proved |
| Possible | X >= N4 > 0 (the matrix root keeps order), so the card's lemma holds. Energies **and existence proved for every c**; no iteration, so F3's gap is gone. Four-swirl averages not proved: 0 of 1440 broken on 15 of my nets |
| Slow carrying | W r = 0 and V W r = 0 on the slow states. But one large slow swirl still moved E by up to 4e-5 (energy 1, falling to 7e-7 at 1000), where F1 gives 1e-16. *Likely cause, not shown:* the slow swirl adds four-swirl states to the list. A small, real flaw |
| No outside number | none in it; one assumption, not a derivation |

*Weak pushing, seeds 1001 to 1006:* error order 5.5 to 5.9; twin gap in h over exact 0.995 to 1.007 at 0.04. V against Gaussian integrals: 5e-15.
**Fluid cost:** worse than F3, since it needs a matrix between four-swirl states. Parked, too dear.

## 3. In time, and at strong pushing
**Rule in time:**  dE_a/dt = 2 n_a (F_a - E_a) + 2c sum_t A^t_a T_t ,    dr/dt = c beta - L^-1 r . Its steady states are those of F4.

    d/dt [ (1/2) sum ln E - (1/2) sum r² ] = sum n_a (F_a/E_a - 1) + r.L^-1 r  >=  - sum n

Total energy is bounded, so no energy reaches zero and r stays finite at any finite time: **proved**, from any start with E > 0. *Dropped:* the term -r_t times the change of ln sqrt(P_t), so transients aren't exact even at first order. A start with an exactly empty swirl isn't covered, and bounds on T² in time are not proved. Three runs from random starts reached the steady state to 6e-12 or better.

**Predictions, fixed now.** (a) F1 < F3 < F4 in h, in the median; F4 over F3 on my nets: +0.8%, 6%, 4%, 2%, 0.7% at 0.3, 1, 3, 10, 100 scales. (b) Twin sign as good as F3's. (c) As c grows all fed nets go to equal energies, with a distance falling as 1/c; the median h has reached 0.58 of its end value at 10 scales and 0.71 at 100. (d) One swirl fed, 10 scales: F4 is **not better than F3** where F3 is too high.
**Kill of F4:** larger median miss than F3's at both strengths, or a wrong twin sign on a quarter of the counted nets.

## 3b. F3 with many swirls and next to no loss of their own (your second addition)
- **Does the clock stay finite? Yes** while W r isn't zero. Without loss, lam_K goes as c sqrt(g) times root(|W r|²/|r|²): set by energies and couplings, not by the size of r. It fails only where W r = 0 (endless memory) or r = 0 (0/0).
- **What does g do? Exact at n = 0:** all of c T depends on c and g through **c sqrt(g)** only. So g is a rescaling of the pushing.
- **Few swirls:** the few fed and draining ones become the bottleneck, h fills up and *hides* g, while the differences in energy still carry it.
- **Many steps in a row:** the flux is given, flux ~ c sqrt(g) E^(3/2), so **E ~ g^(-1/3)** at every step. g x 1.5 moves the level by 13%, and by the lab book's kappa = kappa_1/theta the slope constant by about 18%. So g matters most just where a fluid lives.
- *Illustration, two nets of ten swirls (2 fed, 2 draining, 6 with loss 0.001; a third net was not reached, I stopped the slow run):*

| c | power of g in what is drained: net 1051; 1052 | power of g in the fed-to-drained energy gap: 1051; 1052 |
|---|---|---|
| 1 | 0.05; 0.21 | -0.001; -0.06 |
| 10 | 0.48; 0.09 | -0.06; -0.10 |
| 100 | 0.15; 0.07 | -0.30; -0.15 (paper: -0.5 at the end, not reached) |

- *At loss 0.00001* the solvers of F3 (one case, c = 100) and F4 (four cases) lost the branch; one F4 case solved at a looser tolerance, the others weren't tried again.
- **F4 has no g but the same structure:** an error of 10% in S gives 5% in the hand-down and about 3% in the level, at any speed. It isn't cured, only no longer chosen.

## 4. The closing reason, as a claim for a judge
**Setting.** Losses and feeding zero. m = a finite set of one-time averages; J flips the sign of the odd ones (trios). A closure gives the missing averages as a smooth function of m.
**Assumptions.** (A) That function has the parity of what it replaces, q(Jm) = J q(m). (B) Some smooth S(m), not constant on any open set, is kept by the closed equations. Least-told closures have this: S is their entropy.
**Steps, all exact.** (1) From A: if m(t) solves the equations, so does J m(-t). (2) So every steady state with trios T has a partner with -T, with all growth rates reversed; a state with T = 0 has rates in pairs +s, -s and attracts nothing. (3) From B: no steady state attracts a whole neighbourhood, since S would have to be constant there.
**It follows.** Under A nothing inside chooses the direction of hand-down. Under A and B nothing is forgotten.
**Correction of my card.** I said "no lifetime" from A alone. **That is wrong:** a reversible system may have an attracting state with T and a repelling partner with -T. A gives (1) and (2) only.
**Not excluded.** Averages at two times; infinite sets; given losses; closures that break A by hand; the exact motion of infinitely many swirls.
**Smallest thing that escapes.** One sign: a positive root. F3 and F4 both take +root where -root solves the same equation. The arrow is put in there, by assumption.
**Is g the same reason? No.** The *arrow* is lost by reversal. The *size* is lost by the cut: what the form reads off the net (E, T, a1, a2) fits any next rung. The net's couplings do fix that rung, but computing it only moves the open end one rung up. Even with the arrow given, g stays open.
**With F1** the claim agrees but doesn't prove its failure: that is the bracket of section 2 at vanishing loss.

## 5. Not checked, and the weakest point
Not checked: uniqueness of F4's steady state; the bracket for matrices (shown for one number per rung); my hand ladders by program; other ways to be "alike"; papers for F4 (no search made, so no claim of novelty); whether the two nets in 3b are typical; anything in a fluid.
**Weakest point.** "Rungs alike" is an assumption about precisely the unknown, and a2/a1 is about 2, so the rungs are not alike. F4 trades a chosen number for a chosen sentence. Whether that meets "nothing from outside" is for the judge, not for me. Under the coordinator's strict reading (from the net's equations, for given losses) **g is not derived**.
**Files** (same directory): `forms2.py` (`solve(A, trios, n, F, c) -> E, T`; `rhs` is the rule in time; needs `forms.py`, unchanged), `check5` to `check11`. After the checks I added one retry at a looser solver tolerance (1e-9) for tiny losses; the form is the same.
