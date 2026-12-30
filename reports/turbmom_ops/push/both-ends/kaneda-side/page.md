# Both ends right, from Kaneda's side: no form, and what stops it (Ermengild, version 2.2, 30 December 2026)
**Status: FINAL for the round, NO FORM.** One attempt and one repair, both logged. Paper by one hand, two small programs, unjudged. Brief: `push/both-ends/brief.md` (e9d3a257). I haven't read the other two rivals' pages or branches since. About half a core hour used.

**In three sentences.** *One:* no set of real copies, coupled by numbers however chosen, meets E6 unless it is the exact flow over again (section 3); so "averages stay possible because a real system stands behind them" can't be had that way together with the whole first correction. *Two:* there is another way to keep averages possible, and it meets E1 to E4, E6 and E7 at one stroke: take the averages left out from **a law that could really occur** and has the averages kept (section 4). *Three:* it isn't an equation until somebody says which law, and the one candidate that needs no choice, the most disordered law, doesn't exist, however weak the exchange is (section 5).

## 1. The attempt: the flow as a short series in what has been thrown in
*Claim in words:* at any moment the flow is well described by swirls that remember the stirring and the start at most three deep: alone, by twos and by threes. Equation: write each swirl as a polynomial of third degree in the random pushes (and the random start), and move its coefficients so that the error of the exact equation, in energy, is least at every moment. Kaneda's side enters through the uniform ride: the polynomial is written in axes that move with the box's mean velocity of each copy.
- It is an actual random field at every moment, so averages stay possible (E7, proof), and since the field itself is among the allowed changes, energy balances exactly, trio by trio (E2, proof). At weak exchange the parts up to degree three give every average of two to the order of E6; so E3 to E6 follow by counting orders (*not checked by a program*).
- **Case "a group that is only fed" kills it.** Stirred swirls have degree one; what they feed, two; what that feeds, three; the next swirl down the line gets **nothing,** though the exact flow gives it energy. No swirl beyond three times the largest stirred wave number ever lives, and energy can't be handed down.
- *Strongly damped swirl:* right (it is the product of its two pushers). *Slow uneven ride:* the uniform part is taken off by the axes; the uneven part turns a swirl by exp(i k.X), which no cubic follows once the swirl is carried by more than about its own size.
- *Assumption that broke:* that depth of descent is what memory loses. A fed swirl whose pushers are forgotten is a new stranger; the series goes on counting its ancestors. (Series of this kind are old, Wiener and Hermite's; I know the trouble with their fixed starting field from memory only, not looked up.)

## 2. The repair the equations force
Start afresh at every moment: keep averages (of two, three and four swirls), not ancestors, and take the averages of five from a law that has the kept ones. Sections 4 and 5. Before that, the obvious short cut, copies, has to be ruled out.

## 3. Copies can't do it (exact, on paper; identity checked in `copies.py`)
Take n copies of the flow, copy numbers a, b, c, and let trio kpq act between copies with numbers phi_abc (alike when legs are swapped with their copies; free from trio to trio). Any such system is real, keeps energy, and its averages are possible. The scale is set by the leading order of weak exchange (E3): sum over b, c of phi_abc phi_a'bc = delta_aa'. Then the pushes on a single leg, K, come out right by themselves, and the pushes between two legs, L, come out as **tau L,** with tau the average of the product of four phi around a foursome.
For a foursome 1234 write X = sum_e phi_12e phi_34e and Y = sum_f phi_13f phi_24f: the same four copies joined in two ways. By the scale, X² and Y² both sum to n, and XY sums to tau n. So

    sum (X - Y)² = 2 n (1 - tau)

- **tau is at most 1, and tau = 1 forces X = Y:** it doesn't matter in which way four copies are joined.
- *With X = Y every higher term is exact too.* Any diagram of the series can be changed by such rejoinings until one of its loops has two sides, and a loop of two sides is worth 1 by the scale; repeat until nothing is left. So, on a net where every foursome can be split in all its ways, **a system of copies that meets E6 has the exact flow's averages at every order.** For numbers alike in all trios it is plainly n separate exact flows, seen in a turned basis.
- *Couplings that change in time:* the scale at every age needs phi to be the same at both times, so they are frozen, and the same follows.
- *What a tau below 1 costs:* the speed of a large partner drops out between K and L only at tau = 1. What is left is (1 - tau) of K, of order s⁰. **So such copies fail E5, and a slow ride as an ordinary swirl, by the same number by which they fail E6.** Pairs have tau = 0. Copies that are matrices have tau near one half (.40 for 3 by 3, .48 for 5 by 5; I expect 1/2 in the limit, by hand).

*Nearest in the record:* `judge/push_followed_swirls_derivation.md`, two of three demands for copies with one frozen number a trio. Here any numbers, and E6. *Not covered:* systems that aren't copies coupled by numbers.

## 4. What does keep averages possible: a law that could occur (paper)
Let the kept averages be m: of two, three and four. Let a rule give, for every possible m, **an actual law** (a probability of the whole field) with these averages, and take the averages of five from it. Then dm/dt is the rate at which this law's averages change under the *exact* equation.
- **E7:** move the law exactly for a short time: its averages are possible, and they differ from m + dt dm/dt by less than order dt. So the rate never points out of the possible, and a solution that starts possible stays so (Nagumo's theorem; needs averages of five that change smoothly with m, and a law up to the edge).
- **E2:** fours and below are exact, so energy balances trio by trio.
- **E3, E4, E6:** near strangers the averages of five must be smaller than the exchange itself; then everything up to the first correction is the exact flow's, foursomes dying at the sum of their own four losses included. E5 as far as the order of E6 reaches.
- **E1:** a ride alike everywhere turns phases that cancel in every kept average; the rule must treat turned fields alike and must not tie the ride to the swirls. Then nothing changes.
- *What it says about the record:* "fives left out" fails E7 because dropping fives isn't the rate of any law. (I say this of the reason, not as a new result: averages of four beside fives set to zero can be impossible together.)

**So the demands of this round leave one question: which law?** That is the missing physics in words: *given what two, three and four swirls do together, what does the flow do with everything else?* Like-sized partners are inside the fours and need no weight.

## 5. The law that needs no choice doesn't exist (hand, `law.py`)
The exact exchange moves the amplitudes without squeezing them together (Liouville), so "as disordered as the kept averages allow" has a measure forced by the equations. *Claim in words:* what we don't follow is as disordered as it can be. That law has a density exp(polynomial of fourth degree). Near strangers its quartic part is, in units of the energies,

    ( F(u,u,u,u) - 3 sum_m T_m(u,u)² ) / 24

with T and F the flow's own averages of three and four (cumulants) at leading order. The density can be normalised only if this is nowhere positive. In made-up nets, settled, weak exchange, **it is positive in some direction in all 80 of 80,** from a single trio to ten swirls with sixty trios; and both terms go as the exchange squared, so a weaker exchange doesn't help.
In words: where a foursome makes strong moments more frequent than for strangers, the most disordered law puts the surplus into ever rarer, ever stronger events. The averages of five, which we wanted, then grow without bound. There is no answer, and it isn't a matter of the solver. (Known mathematics for a single variable, as far as I remember: Junk 1998; not looked up.)
*Check of T and F by draws* (5 swirls, two trios): T/c by hand -.239, draws -.230 +- .017 at exchange .1; four F by hand within 2.3 errors at .1 and .2. At .2 T/c is -.174: higher orders are already large there.

## 6. What would reopen it
- **A reason for a law** other than most disorder, that exists up to the edge. *Ways I see, none forced:* disorder measured against the strangers instead of the plain measure doesn't help (the same polynomial); a bounded energy for each copy makes the law exist, but the bound is a cap; another measure of disorder makes it exist, but it is a choice.
- *A real field moved from strangers for the time it remembers* is a law with a reason. It is Kaneda's restart taken whole, and I know no way to its averages of five short of solving the flow.

## 7. The list the brief asks for
- **Demands:** no equation, so nothing for the desk to read. The attempt: E2 and E7 by proof, E1 by its axes, E3 to E6 by counting, dead by the hand case. The repair: E1 to E4, E6, E7 for any law with the properties named; no law found.
- **Choices in the repair:** averages up to four (forced from below by E6: with three the foursomes aren't followed; five would do as well); the law (open).
- **Record searched** (`theory_book/README.md` section 4, all branches' word search for most disorder, random coupling, series, copies): form B, foursomes and disturbers give a foursome a life by rule, not a law; "fives left out" has no law behind it; one partner and riding pairs close on pairs. "Least committed" principles are recorded as closed when built on one-time laws of *pairs* alone. *Not found there:* sections 3 and 4.
- **Cost,** counted for the repair had there been a law: N swirls have about N²/6 trios and N³/24 foursomes; for ten thousand, some 4 x 10¹⁰ averages of four, each step. Far beyond 30 core hours.
- *Not done:* no search of the literature; no program for the attempt; the orders in section 1 and the smoothness in section 4 are argued, not proved in detail.
- **May not be said:** that no form exists; anything on real strength, shear or walls; that copies are useless (pairs are copies).

## 8. Lab book entry (for Ada)
**Both ends, Kaneda's side (Ermengild, 30 December).** *Label: paper, one hand, unjudged.* **Question.** An exchange with both ends right and possible averages? **Reasoning.** Copies: sum (X - Y)² = 2n(1 - tau). Laws: the exact rate of an actual law never leaves the possible. **Outcome.** No form. Copies that meet E6 are the exact flow; a law with the kept averages would meet all demands, but the most disordered one doesn't exist, by F - 3 T T positive in some direction in 80 nets of 80. **What broke.** That memory is depth of descent; that most disorder is a law here. **What it taught.** Both ends, the middle and possible averages are one demand: a law behind the averages. **Open.** Which law.
