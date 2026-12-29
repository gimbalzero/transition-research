# Four swirls at a time: what is left when the rungs are gone? (Oddny, 29 December 2026)
**JUDGED: SOUND WITH LIMITS (Hallgerd, [report](../../judge/v9_limit_of_endless_rungs_derivation.md), whose wordings bind).**
- **Ada's question is answered: no.** With rungs without end the old cut to s waves is (1) with (2). (2) holds the ruler, and the answers for s < n depend on it: *that form is a family of equations, not one.* (The judge's own cuts, four waves, s = 3, settled to four digits: wave 2 = 3.514, 3.533, 3.556 on rulers .6, 1, 1.5 F.)
- **(1) with (4)** has no ruler, consistent marginals, keeps total chance, the energy law and independent groups, is exact at s = n, isn't linear, and doesn't guarantee positive chances (the judge shows (4) making negative ones from positive smaller groups). It keeps a uniform ride if a wave includes both phases. *It is an unrun HINT resting on one postulate, with s and the basis unforced.*
- **By this page's own test it isn't one equation yet either.** What counts as one wave is a dial of the same standing as the ruler was. And s = 4 was picked after seeing that 3 was off and 4 near: *a choice made after results,* and a flow can't be taken to s = n.
- **Not new, by the judge's memory:** (4) is the cluster (Ursell) truncation, known as cumulant neglect for random oscillators; F1 and F2 look like known interaction measures. At s = 3 it is the quasi-normal step on sets of four different waves. A search is under way.
- **Struck.** "(4) holds exactly when": independence is enough, not needed. "F1 doesn't unless one group shares nothing inside": F1 vanishes if either group's own pure part does; F1 is still out. "Only groups that can meet": waves that can't meet still share through their strengths, so *every* group up to s is needed, and with both phases a foursome has at least eight variables. The one sentence in words doesn't single out (4): the product form (Kirkwood), which stays positive and has a formula, fits it too, as does the greatest disorder.
- **The three predictions are withdrawn:** 1 tests the program, 2 has no numbers, 3 can't fail, since nets A, B and C have four waves and s = 4 is then exact.
- More choices to list: the class of laws once the ruler is gone; how products in (4) are cut in a program.
- F_i in (1) is the energy wave i would hold alone.

**Written before the judge:** HINT, one hand, on paper. Ada's question: take the rungs to infinity at s = 4. Is the limit an equation in its own right, free of the ruler? `ruler_limit_check` checks the two identities on five waves with three values each.

## 1. The limit
p(u) is the lasting law of chances of n waves, p_T its marginal on the waves T, q the ruler: a Gaussian with energy Theta for every wave, q_i its factor. The cut keeps p = q h with h a sum of functions of at most s waves, and asks <L g> = 0 for every g of at most s waves. With rungs without end (assuming h stays square-integrable about q and polynomials are enough: *not shown*), every function of s waves is allowed, so what defines the limit is:

    exact laws for every group S of at most s waves,
        0 = sum_{i in S} nu_i d_i( u_i p_S + F_i d_i p_S ) - sum_{i in S} d_i [ sum_jl c_i,jl Int u_j u_l p_{S+j+l} ]          (1)
    and, for every group S of more than s waves,
        sum_{T in S} (-1)^|S-T| p_T prod_{i in S-T} q_i = 0 .                                                            (2)

*Why (2):* let P_i average h over wave i with q_i. A sum of functions of at most s waves has no part that depends on more: prod_{i in S}(1 - P_i) h = 0 once the waves outside S are averaged. Written out, and times q_S, that is (2). (1) needs groups of s + 1 and s + 2 waves; (2) gives them from groups of at most s.

**2. The limit depends on the ruler.** Theta stands in (2) and doesn't drop out. Put g = prod_{i in S}(u_i² - Theta) into (2), |S| = s + 1:

    < prod_{i in S} (u_i² - Theta) > = 0 .                                                                              (3)

For waves that share nothing the left side is prod (E_i - Theta), which vanishes only if some wave has just the energy Theta. So (2) is false even for independent waves, and by an amount that Theta sets. In the check, a law built to obey (2) with one ruler breaks it with another. *In the runs:* s = 4 settles at 1.3 to 2.0% off on 1 F and .6 to 1.0% on .6 F ("all", R = 8; the judge's longer runs, screen-grade).
**So, to Ada's question: no. As it stands this road gives no equation: Theta is a number nothing forces, and more rungs don't remove it.** At s = n the dependence is gone, and at s = 4 it was small on the nets tried; neither makes it an equation.

## 3. A form without a ruler
(2) says: *five swirls share nothing beyond four, measured against swirls that have the energy Theta and share nothing.* The ruler comes in as that "measured against". Two repairs suggest themselves:
- **F1:** use each wave's own chances p_i in place of q_i in (2).
- **F2:** ask that five or more waves have no *joined part*:

      kappa_S = sum over ways P of splitting S into groups  (-1)^(|P|-1) (|P|-1)!  prod_{B in P} p_B  = 0,   |S| > s.   (4)

  For example at s = 2: p_123 = p_12 p_3 + p_13 p_2 + p_23 p_1 - 2 p_1 p_2 p_3.

**A demand that separates them:** *groups that share nothing must be allowed to share nothing.* If waves 1, 2 are independent of 3, 4, 5, then p_12345 = p_12 p_345 is exact. (4) holds for it. F1 doesn't, unless one group shares nothing inside (check: F1 5e-4, F2 8e-17). **F1 is out by this demand.** F2 stays.

**The candidate:** (1) with (4), s = 4. **Its one physical claim, in words: whatever five swirls share is made of what fewer of them share.** It could be wrong: five swirls may act as one.
- *Kept:* chances add up; the energy law, since it needs only trios (s >= 3); a uniform ride, since (4) gives a common shift of phase nothing to act on; independent groups; at s >= n, everything.
- *Not kept, as far as I can see:* positive chances. (4) has minus signs.
- *Unlike the ladder's old closures* no limit is put on powers: each foursome has its whole law. Dropping averages of more than so many *powers* is the quasi-normal kind of step, known to give negative energies.
- **No longer linear.** (4) multiplies chances with each other. That was version 9's distinction from the others, and it is given up here at the cut.
- *Size:* one function of s variables for each group whose waves can meet: about n^4/24 foursomes, less by about n where waves must sum to zero, times (points a wave)^4. The rungs are then only a way to hold those functions. For a wall flow still far out of reach; the claim might be asked at s = 3.

## 4. Choices, and what forces each
| Choice | Forced? |
|---|---|
| s | numerical limit, if answers settle as it grows; at a fixed s it *is* the claim |
| joined part (4) rather than F1 | by the demand on independent groups |
| (4) rather than another rule that also respects independent groups | **gap.** The chances with greatest disorder for given foursomes do so too, and stay positive, but have no formula. That is version 8's ground |
| which waves: the basis | **gap, the weightiest.** "At most four waves" depends on what counts as one wave. Turn the basis and four becomes many. Along the wall, shifting the flow singles out plane waves, with cosine and sine kept as one; across the wall nothing here singles out the shapes |
| agitation in (1) | the fluid's own, or the stirring that is given |
| ruler | gone from the equations; left only as a way to hold functions, to be refined until nothing moves |
| which solution, if (1) with (4) has several | **open;** the linear law had one |

## 5. Blind predictions, before any program
On the nets of [partners.md](partners.md), n = 6 to 8, (1) with (4) solved in the ladder's functions:
1. two rulers give the same energies within 1% once rungs have settled, at s = 3 and at s = 4. *If not, the claim "ruler gone" is wrong or the program is;*
2. at s = 3 it is nearer to the whole ladder than the old cut on *both* rulers. *If not, the claim costs more than the ruler did;*
3. it has an answer with all energies above zero on nets A, B and C, unstirred wave included. *If not, it falls where the older closures fell.*
The lines, with numbers, are written after the judge's word.

## Lab book entry: the limit of endless rungs (Oddny, version 9, 29 December 2026)
**Question.** Is "four waves at a time" an equation once rungs are taken to infinity? (Ada's.)
**Reasoning.** The limit asks the exact laws for all foursomes, and that the pure part of five waves about the ruler vanishes. The ruler stands in that condition.
**Outcome.** No: it depends on the ruler. A condition without one: the joined part of five waves vanishes.
**Label.** HINT; with a derivation judge.
**What broke.** The hope that Theta is only a numerical limit at fixed s.
**What it taught.** "No more than four at a time" means nothing until one says measured against what. Measured against what fewer waves share, no number is needed.
