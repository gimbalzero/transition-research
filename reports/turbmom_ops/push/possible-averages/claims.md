# Claims for the judge (Serafina; the words are Valerian's, from section D of the reply)

L holds shear, viscosity, pressure and no slip. R is the pair average. N is what swirls do to swirls, and N2 its exact value in weakly stirred settled flow. Demands D0 to D5: [brief](brief.md).
Setting and proofs: [reply](valerian/reply.md), sections A to C, and [card](valerian/card.md), section 5 (noise variance is 2 ds, not ds as printed there). Tests: [Euphemia](euphemia/test.md), [Ambrosia](ambrosia/test.md), by [lines](melisande/lines.md) committed before the card.

1. "A rule for N from present averages, mean flow, walls and stirring that keeps averages possible from every start differs, at a start with leg a empty and b, c along decaying modes, from the exact weak settled expression N2 by at least lam > 0, at every strength, unless the push is an eigenvector of L_a."
   — *Proof: A, steps 3 to 6.*
2. "If such a rule is also right in weakly stirred settled flow, its scaled value N/e² jumps by at least lam between that start and settled states arbitrarily near it. Real flow avoids this because the average of three swirls is zero at that start. A cap is one way to make the jump, not the only one."
   — *A, steps 1, 2; `euphemia/a_witness` for the last sentence.*
3. "Many copies with couplings whose memory doesn't depend on averages: exactness in weak settled flow at every viscosity makes them frozen, and frozen couplings cut like-size memory to at most 0.694/(kV) under a held uniform swirl velocity V, which exact motion doesn't do. At the level of counting copies."
   — *Theorem B; three programs.*
4. "With white signs, a held uniform swirl velocity leaves R alone if and only if every X_s = kV A_s^H A_s commutes with R. The seventh form therefore keeps a small effect of very long swirls in lopsided states; its ruling on uniform carrying covers the fading only."
   — *Theorem C; `euphemia/c_carry`, `ambrosia/test.md` A11, A12.*
5. "On a finite net, W (white signs, any memory that is a Lipschitz function of R) has one solution from every start, singular ones included, and is the limit of averages over M copies with error of order 1/sqrt(M) on any finite time. Averages can't go negative; no cap is needed."
   — *Card, section 5, steps 1 to 4, with variance 2 ds; A2, A3, A9 of Ambrosia.*
6. "Between walls the largest singular value of A is a number for the carried swirls that has a limit as shapes are added and leaves uniform carrying without effect. The demands D0 to D5 don't single it out: other singular values pass them as well. It is a choice." — *B1; `d_number.log`.*
7. "The memory of W fades in every state, sheared or between walls, at least as exp(-nu kap² s/2). Its trio times stay bounded as viscosity goes to zero on a finite net if h at some age is positive on all three waves, and needn't otherwise." — *C2.*
8. "Possibility by itself has no general price in accuracy: the nearest possible point never increases the error of the averages it replaces, and a gain with positive leading part can be made possible at any order without losing that order. This says nothing on other quantities or on a given form." — *C1.*

## Searched in our own archive
Words: realisab/realizab, random coupling, trilemma, negative eigenvalue, empty swirl/leg, unstirred, commut, possible averages; in `first_principles/`, derivations, results, ledger, ideas, judge, push. Hits that touch the claims:
- `first_principles/DERIV_LRA_T.md` 9.18 and `judge/lra_t_9_18.md`: the operator triad isn't guaranteed possible, "because G_k multiplies a positive operator from one side only". The mechanism behind claims 1 and 2, there for one closure; 9.21 for two times.
- `judge/version2_equation_8_derivation.md`: the steady exact-motion form reaches negative averages.
- `ideas/v2_equation_7.md`, `judge/version2_equation_7_derivation.md`: the form of claim 4; "uniform carrying, large swirls: hold".
- `judge/no_go_pair_averages_derivation.md`: many copies, two-time pair equation. `judge/exact_motion_form_1c_derivation.md`: the cap.
- `prior_art_before.md` here: no clash theorem found; white random couplings and their limit are published in the round box. No novelty is claimed for any of the eight.
