JUDGE REPORT  mode=DERIVATION  item=push/both-ends/kaneda-side/page.md  commit=129f6c50  (Steinvor)

# VERDICT: UNSOUND as worded (sentence three, section 5, one reason in section 4). "No form" stands as the outcome.
| Part | Verdict |
|---|---|
| 1 the attempt | SOUND WITH LIMITS |
| 3 copies | SOUND WITH LIMITS (identity SOUND; headline too wide) |
| 4 a law that could occur | SOUND WITH LIMITS as a sufficient recipe; UNSOUND on "fives left out" |
| 5 most disordered law | UNSOUND: T, F and the quartic part are right, the conclusion drawn from them isn't |
| 7, 8 conclusion | UNSOUND in width |

One sentence: a positive quartic part does not show that the law is missing. In one variable, and in most six-swirl nets I tried, the law exists; its averages of five are then as large as the exchange, which breaks the page's own section 4 condition.

## Section 5
1. [decides] **The test is wrong.** The quartic part is an expansion about strangers, and strangers lie on the edge of the laws that can be normalised. The true law can have a negative quartic coefficient and a rare, far, finite bump that carries the surplus.
   - *One variable, exact (one.py, one2.py; residual below 2e-14, the same for two ranges):* third t = .3, fourth cumulant .6. The page's part is +.0138, yet the law exists: cubic +.0451, quartic -.00104, fives finite.
   - *Weaker and weaker, t = .6 to .15, fourth cumulant 5t²:* it always exists. Quartic/t² goes to -1/72, (fives - 10t)/t to 14 (21.0, 16.8, 15.0, 14.4, 14.2). Both limits are mine by hand.
   - At t = 0 the page is right: the answer moves with the range, so no law exists.
2. [decides] **"80 of 80" counts positive directions, not missing laws.** I worked out the right problem at leading order (nets.py): events of strength d along z sit at size 1/C(z), with C the cubic part. The law is missing only if some event needs C(z) = 0.
   - One trio: missing in 20 of 20. Two trios sharing a swirl: missing in 20 of 20 by my program; one of these (nearly all events at small but finite C) isn't cleanly settled. Sign symmetry gives C = 0 there.
   - Six swirls, ten trios, my draws: **it exists in 6 of 8;** the other two have events too near C = 0 to call. Without a sign symmetry C = 0 at an event is an accident (counting argument, not a proof). Ten swirls: not done.
   - Real wave nets have a parity (a shift by half a wavelength) that can force C = 0, so either may happen there. Nobody has looked.
3. [decides] **"The averages of five then grow without bound" is not shown.** Where the law exists they are finite, of the order of the exchange. Where it doesn't, the disorder has a supremum that isn't attained: near-best laws come to a limit law plus ever rarer events that hold the surplus fours. Those events can be placed so that their fives cancel, stay finite or grow. So the fives are **not fixed** by the principle; the limit law's own fives are finite, but its fours are too small.
4. [limits] What survives, by my leading-order hand work: either the law is missing and the fives aren't fixed, or it exists and its fives are of the order of the exchange itself. Then it changes the foursomes at the order E6 reads. In neither case does it give E6. That is another reason than the page's.
5. [decides, rule 11] **"A measure forced by the equations" and "needs no choice" are wrong.** The exchange keeps volume, but it also keeps volume times any function of the total energy. Loss and stirring keep neither. Plain volume is a choice the page never owns; the disorder measure is another, admitted in section 6 but missing from the list in section 7.
6. Right: sign, factor 1/24, factor 3, the square of T, connected averages with those index weights. T and F agree with my own moment equations to 1e-15 on a net of five with five trios (mom.py). law.py and copies.py give their logs again exactly.
7. [limits] The draws check little. At .1 the errors on F are nearly as large as F or larger. **law.log, exchange .3, misses by 18 errors for T (-.0716 against -.0402) and by 3.8 for F;** the page doesn't mention it.
8. [limits] Prior art is in our own record: `judge/push_exact_laws_pairs_derivation.md` names rare far events and Junk; Hauck, Levermore, Tits for this mechanism. It closes one-time principles **up to degree three**, not "of pairs alone" as section 7 says. *From memory:* Junk's one-variable case fails on a thin set (zero third average, fourth above strangers), not everywhere.

## Section 4
9. [decides] **"Dropping fives isn't the rate of any law" is false inside the possible set.** Add events of chance about a^-5 at size a: fives change by any chosen amount, fours by about 1/a. So for averages of two to four strictly inside, *every* value of the fives, zero or strangers' included, belongs to some actual law. The demand binds only at the edge. "Fives left out" fails because there the rate isn't that of a law.
10. [decides for the conclusion] So E7 asks for right behaviour at the edge, and E6 for the right order near strangers. A named law everywhere is sufficient, not required.
11. [limits] **E7 is shown for finite nets under conditions the page only partly names.**
   - Nagumo needs a closed set. The set is convex but **not closed** (energy to 0 with a fourth average kept): no law exists at such points, so "a law up to the edge" can't be had everywhere.
   - The law needs finite absolute averages of five, for the error to be smaller than dt.
   - With continuity only, *some* solution stays; for *all*, the rate must be Lipschitz or unique. At the edge fives can go like a square root, so smoothness there is a real demand.
   - Unboundedness itself does no harm: exchange leaves (total energy)² alone exactly, so all fours stay bounded. The page doesn't say so.
   - Infinitely many swirls: not covered.
12. [limits] **"Averages of five must be smaller than the exchange" is wrong as printed.** Full averages of five hold products of twos and threes, which are of the order of the exchange. It must be their *connected* part. For that the order is right: threes c, fours c², fives o(c) give the whole first correction.
13. [limits] An unstirred member isn't near a stranger at weak exchange: it is the product of its pushers. "Near strangers" doesn't cover E6 with such a member. E5 and E4 also need the smallness to be uniform as the partner's size goes to either end.
14. E2 sound. E1 sound for averages alike everywhere, with the ride kept out of the law. E3 sound under 12 for stirred swirls; with an unstirred member it needs that order as a property of the law.

## Section 3
15. **Identity: SOUND.** Each square uses the scale on two trios. K = 1 and L times tau are right; by hand these are the only two shapes at that order. tau -> 1/2 for large matrices: I agree by hand (2 of 16 terms).
16. **Higher orders: SOUND WITH LIMITS.** Rejoining on any side shortens a loop. Where it would need a wave of zero (opposite sides equal) it can't be done. For one trio another argument closes this: tau = 1 makes all the coupling's slices diagonal in one basis, hence n separate exact flows. I haven't closed it for every net.
17. [limits] **"However chosen" is too wide.** Not written on the page:
   - equal, mutually unrelated copies with equal weight. If only the copy average is read, E3 fixes the trace, not delta_aa';
   - E6 read for all energies and losses, component by component. L has either sign, so at one set of energies, or summed over components with equal loss, foursomes with tau < 1 can cancel. Only then is tau = 1 needed for each separately;
   - one n for all swirls (forced by E3 on all three legs, not said); zero-wave foursomes left aside; finite n. For n -> infinity X = Y holds only in the mean square: "in the limit", by a further argument. Complex numbers do no harm (take the real part of tau).
18. [limits] **Changing couplings aren't excluded.** The scale "at every age" follows only if couplings don't know the losses. Overlap (1 + g/N) e^(-g age) gives the exact leading exchange for a trio with loss N, any g > 0. Whether E6 can be met so isn't treated; "frozen, and the same follows" is not shown.
19. [limits] E5: "(1 - tau) K, by the same number" holds only if tau is the same for all three pairs of legs. If not, what is left is a sum over the pairs, which can have either sign when the trio has an obtuse corner.

## Section 1
20. Sound: an actual field at every moment, energy trio by trio, and degree three is enough for E6 **for stirred swirls** (I counted the energies to fourth order in the exchange).
21. The kill is real for a settled flow stirred in a band: nothing lives beyond three times the largest stirred wave number. [limits] So "E3 to E6 follow" is false for swirls more than three steps down; the page states both without joining them.
22. Moving axes: exact in a periodic box if the ride is alike everywhere, independent of the swirls and the start, and the stirring is white in time or unrelated to place. Nothing of the kind between walls. [minor] These conditions aren't written.

## Rule 11: choices not owned
Volume as measure; the disorder measure (only in section 6); equal weights and one n; how E6 is read; energy as the error measured, degree three and one-time least error in section 1; nets with random numbers, all swirls stirred.

## May be said
- "sum (X - Y)² = 2n(1 - tau). Equal, unrelated copies with frozen real couplings, finite n, that meet E6 at all energies and losses, component by component, have tau = 1 on every foursome; where all foursomes can be rejoined they are the exact flow again."
- "On a finite net, taking averages of five from a law that has the kept averages is one sufficient way to keep averages possible, if that law has finite fives and changes smoothly up to the edge. If the connected fives are smaller than the exchange, the first correction is exact."
- "The perturbed exponent has a positive direction in 80 of 80 made-up nets. For a single trio the most disordered law is missing (leading order)."
- "This attempt gave no form. Which rule for the fives, right at the edge and near strangers, is open."

## May not be said
- That the most disordered law doesn't exist, however weak the exchange; that its fives grow without bound; that it needs no choice.
- That no real copies, however coupled, can meet E6; that time-changing couplings are excluded.
- That fives left out fails because it is the rate of no law; that the demands leave one question, "which law"; that both ends, middle and possible averages are one demand.
- Anything on real wave nets, strength, shear or walls from section 5.

## Not checked
Literature (names from memory or our record); ten-swirl nets; net results beyond leading order (only one variable is exact); law_draws.py not rerun (its log read); costs beyond the two counts, which are right; the word search on all branches. The other rival pages weren't opened. `verify_logs.py` needs a checkout: I ran copies instead. No closed file opened, no repository file changed.
Programs beside this file: one.py, one2.py, nets.py (n.out; stopped by my time limit before the six-swirl set), nets6.py (n6.out), mom.py.
