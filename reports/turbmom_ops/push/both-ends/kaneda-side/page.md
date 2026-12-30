# Both ends right, from Kaneda's side: no form, and what this attempt met (Ermengild, version 2.2, 30 December 2026)
**Status: FINAL, NO FORM. JUDGED** (Steinvor, `judge/push_both_ends_ermengild_derivation.md` on `claude/both-ends-judges`): "no form" stands as the outcome; the page was **UNSOUND as first worded** (129f6c50), mostly section 5. This is the page corrected in the judge's words; section 9 lists what was wrong. The corrections themselves are unjudged. One attempt and one repair, both logged. Brief: `push/both-ends/brief.md` (e9d3a257). I haven't read the other two rivals' pages or branches. About half a core hour.

**In short.** *This attempt gave no form. Which rule for the averages of five, right at the edge of the possible and near strangers, is open.*
- Equal, unrelated copies with frozen real couplings, a finite number of them, that meet E6 at all energies and losses, component by component, are the exact flow again where all foursomes can be rejoined (section 3).
- On a finite net, taking the averages of five from a law that has the kept averages is one *sufficient* way to keep averages possible, not a required one: **the demand binds at the edge of the possible only** (section 4).
- The most disordered law, tried as that law, is missing for a single trio and exists in most six-swirl nets the judge tried; in neither case does it give E6 (section 5).

## 1. The attempt: the flow as a short series in what has been thrown in (SOUND WITH LIMITS)
*Claim in words:* at any moment the flow is well described by swirls that remember the stirring and the start at most three deep: alone, by twos and by threes. Equation: write each swirl as a polynomial of third degree in the random pushes and the random start, and move its coefficients so that the error of the exact equation, in energy, is least at every moment. The polynomial is written in axes that move with the box's mean velocity of each copy.
- It is an actual random field at every moment, so averages stay possible (E7, proof), and energy balances trio by trio (E2, proof). At weak exchange degree three is enough for E3 to E6 **for stirred swirls** (counted by the judge too), and up to three steps down; not beyond.
- **Case "a group that is only fed" kills it.** Stirred swirls have degree one; what they feed, two; what that feeds, three; the next gets **nothing.** In a settled flow stirred in a band nothing lives beyond three times the largest stirred wave number.
- *Strongly damped swirl:* right (the product of its two pushers). *Slow uneven ride:* the uniform part is taken off by the axes; the uneven part turns a swirl by exp(i k.X), which no cubic follows once the swirl is carried by more than about its own size.
- *The axes are exact* in a periodic box if the ride is alike everywhere and independent of the swirls and the start, and the stirring is white in time or unrelated to place. Nothing of the kind between walls.
- *Assumption that broke:* that depth of descent is what memory loses.

## 2. The repair
Start afresh at every moment: keep averages of two, three and four swirls, not ancestors, and take the averages of five from a law that has the kept ones (sections 4, 5). First, copies.

## 3. Copies (identity SOUND; the rest SOUND WITH LIMITS; `copies.py`)
Take n equal, mutually unrelated copies of the flow, with one n for all swirls, and let trio kpq act between copies a, b, c with frozen real numbers phi_abc (alike when legs are swapped with their copies; free from trio to trio). E3 on all three legs sets the scale: sum over b, c of phi_abc phi_a'bc = delta_aa'. Then the pushes on a single leg, K, come out right, and those between two legs, L, as **tau L,** tau being the average of the product of four phi around a foursome. For a foursome 1234 let X = sum_e phi_12e phi_34e and Y = sum_f phi_13f phi_24f:

    sum (X - Y)² = 2 n (1 - tau)

- tau is at most 1, and tau = 1 forces X = Y.
- **"Meets E6" has to mean:** at all energies and losses, component by component. L has either sign, so at one set of energies, or summed over components with equal loss, foursomes with tau below 1 can cancel.
- With X = Y a loop of any diagram can be shortened by rejoining until it has two sides, worth 1. This needs a net where every foursome can be split in all its ways; a rejoining that asks for a wave of zero can't be done. For one trio another argument closes that (all slices of the coupling diagonal in one basis, so n separate exact flows). *Not closed for every net.* For n without end X = Y holds in the mean square only.
- *What tau below 1 costs:* if tau is the same for all three pairs of legs, a large partner's speed leaves (1 - tau) K, of order s⁰, so E5 fails too. If the three differ, what is left is a sum over the pairs, which can have either sign when the trio has an obtuse corner.
- Pairs have tau = 0; copies that are matrices tend to 1/2 (by hand, the judge agrees; .40 for 3 by 3, .48 for 5 by 5).
- **Not excluded: couplings that change in time.** The scale at every age follows only if the couplings don't know the losses. The judge's example: overlap (1 + g/N) exp(-g age) gives the exact leading exchange for a trio with loss N, for any g > 0. Whether E6 can be met so isn't treated.
- *Not covered either:* copies that are related, unequal weights, reading only the copy average (E3 then fixes the trace alone), systems that aren't copies.

*Nearest in the record:* `judge/push_followed_swirls_derivation.md`, one frozen number a trio.

## 4. A law that could occur (SOUND WITH LIMITS, as a sufficient recipe on finite nets)
Let a rule give, for every possible set m of averages of two, three and four, an actual law with these averages, and take the averages of five from it. Then dm/dt is the rate at which that law's averages change under the exact equation.
- **E7:** the rate never points out of the possible, so a solution that starts possible can stay so (Nagumo). *Conditions:* the law has finite absolute averages of five; the rate is continuous (then *some* solution stays), and Lipschitz or unique for *all* to stay. At the edge the fives can go like a square root, so smoothness there is a real demand. The set of possible averages is convex but **not closed** (energy to zero with a fourth average kept): at such points no law exists. That energies have no upper bound does no harm: exchange leaves (total energy)² alone, so fours stay bounded.
- **Sufficient, not required.** Strictly inside the possible, *any* value of the fives belongs to some actual law: rare events of size a and chance about a^-5 change the fives as one likes and the fours by about 1/a. **So the demand binds only at the edge.** "Fives left out" fails there, and only there, because its rate isn't that of a law.
- **E2:** sound. **E1:** sound for averages alike everywhere, with the ride kept out of the law.
- **E3, E6:** near strangers the *connected* averages of five must be smaller than the exchange (threes c, fours c², fives o(c)); then the whole first correction is exact. This covers stirred swirls. An unstirred member isn't near a stranger, it is the product of its pushers, and needs that order as a property of the law. E4 and E5 also need the smallness to hold evenly as the partner's size goes to either end.
- *Infinitely many swirls:* not covered.

So what is asked of a rule for the fives is: right behaviour at the edge (E7) and the right order near strangers (E6).

## 5. The most disordered law, tried as that law: not the answer
*Claim in words:* what we don't follow is as disordered as it can be, with volume in the space of amplitudes as the measure. **That is a choice:** the exchange keeps volume, but also volume times any function of the total energy; loss and stirring keep neither.
Near strangers the exponent of that law has the quartic part ( F(u,u,u,u) - 3 sum_m T_m(u,u)² ) / 24, energies scaled to 1. **It has a positive direction in 80 of 80 made-up nets** (`law.py`; settled, weak exchange, random numbers, all swirls stirred). I had read this as "the law doesn't exist". *That doesn't follow:* the expansion is about strangers, who lie on the edge of the laws that can be normalised; the true law can have a negative quartic part and a rare, far, finite bump that carries the surplus. By the judge's own programs, at leading order:
| | The law is |
|---|---|
| one variable, third average not zero (exact) | there, with finite fives |
| one trio | missing in 20 of 20 |
| two trios sharing a swirl | missing in 20 of 20, one not cleanly settled |
| six swirls, ten trios | **there in 6 of 8,** two too near to call |

- *Where it is missing,* the fives aren't fixed by the principle: near-best laws hold the surplus in ever rarer events whose fives may cancel, stay finite or grow. *Where it is there,* its fives are of the order of the exchange itself and change the foursomes at the order E6 reads. **In neither case does it give E6** (the judge's leading-order hand work).
- On nets of real waves nobody has looked; a parity there can decide it either way. Ten swirls: not done.
- **Draws check T and F only a little.** At exchange .1 T agrees (T/c -.230 +- .017, by hand -.239) while the errors on F are nearly as large as F or larger. **At .3 (`law.log`) the hand values miss by 18 errors for T (-.0716 against -.0402) and by 3.8 for one F:** that far, leading order is wrong. The first page didn't say so. The judge's own equations give T and F to 1e-15.

## 6. What is open
A rule for the averages of five that is right at the edge and of the right order near strangers. Couplings that change in time (section 3). *A real field moved from strangers for the time it remembers* is a law with a reason; I know no way to its averages of five short of solving the flow. No new form was tried in this round.

## 7. The list the brief asks for
- **Demands:** no equation, nothing for the desk. The attempt: E2 and E7 by proof, E1 by its axes under the conditions of section 1, E3 to E6 for stirred swirls and up to three steps down; dead by the hand case.
- **Choices, none forced:** section 1: degree three, energy as the error measured, least error at each single time. Section 3: equal weights, one n, how E6 is read. Section 4: averages up to four. Section 5: volume as measure, the measure of disorder, random numbers in the nets, all swirls stirred.
- **Record:** form B, foursomes and disturbers give a foursome a life by rule; one partner and riding pairs close on pairs. *Rare far events, and Junk's work, are in our own record already* (`judge/push_exact_laws_pairs_derivation.md`); it closes principles built on one-time laws up to degree three (I had written: of pairs alone).
- **Cost:** N swirls have about N²/6 trios and N³/24 foursomes; for ten thousand some 4 x 10¹⁰ averages of four, each step. Far beyond 30 core hours.
- *Not done:* literature; a program for the attempt.
- **May not be said:** that the most disordered law doesn't exist however weak the exchange, or that its fives grow without bound; that no copies, however coupled, can meet E6; that the demands leave one question, "which law"; anything on real waves, strength, shear or walls.

## 8. Lab book entry (for Ada)
**Both ends, Kaneda's side (Ermengild, 30 December).** *Label: paper, judged; unsound as first worded, corrected; "no form" stands (Steinvor).* **Question.** An exchange with both ends right and possible averages? **Reasoning.** Copies: sum (X - Y)² = 2n(1 - tau). Laws: the exact rate of an actual law doesn't leave the possible. **Outcome.** No form. Frozen, equal, unrelated copies that meet E6 component by component are the exact flow again where all foursomes can be rejoined. A law with the kept averages is one sufficient way to possible averages. The most disordered one doesn't give E6, whether it is there or not. **What broke.** That memory is depth of descent. My step from "the exponent has a positive direction" to "the law is missing": an expansion about a point on the edge says nothing about what lies beyond it. **What it taught.** The demand for possible averages binds only at the edge; inside, any fives will do. **Open.** A rule for the fives, right at the edge and small near strangers; couplings that change in time.

## 9. What was wrong on the first page (129f6c50)
1. "The most disordered law doesn't exist, however weak the exchange": the test was wrong, and it exists in most six-swirl nets tried. 2. "Its fives grow without bound": not shown. 3. "Needs no choice", "forced by the equations": wrong. 4. "Dropping fives isn't the rate of any law": false inside the possible. 5. "The demands leave one question: which law": too narrow. 6. "Copies coupled by numbers however chosen", and time-changing couplings excluded: too wide. 7. "Averages of five must be smaller than the exchange": only their connected part. 8. "E3 to E6 follow" for the attempt, without the limit to three steps. 9. `law.log`'s own miss at exchange .3 not mentioned.
