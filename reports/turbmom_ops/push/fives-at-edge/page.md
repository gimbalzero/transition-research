# At the edge of the possible: what do the equations force on the averages of five? (Eydis, 30 December 2026; question from Ada)
**HINT, one hand, unjudged; at a judge.** Lines pushed at 2b0a76a2 before the program; `fives.py.txt`, log beside it (1 s). Finite nets, real swirls u_1..u_N, du_a = (B_a(u,u) + linear) dt + noise of power 2 D_a. "Full" averages, not joined ones.

**Answer**
1. **Only some.** Where a combination P of swirls and pairs has no spread, any law with these averages has < P w > = 0 for every w. That fixes the fives that contain P's pair part, and no others: 35 of 126 for five swirls, 10 of 21 for three.
2. **Staying possible needs far less: one combination for each such P.** What a law forces and what the demand needs aren't the same.
3. **Inward a choice is left: a whole function.** Right at the edge and right near strangers doesn't fix what lies between. In one trio it moves the settled exchange by over 3%: by the line, a dial.
4. **Going inward needs a yardstick** for "how near the edge": here strangers with the same energies. So, as asked: I say so and stop. No form is proposed.

## 1. What a law forces at the edge
Kept: all averages up to four. P = P2 + P1 + P0 (parts of degree two, one, none), < P² > = 0. Then P = 0 always, so for each w of degree three

    < P2 w > = - < P1 w > - < P0 w >                                              (1)

Left: fives; right: fours and threes, known. P2 times different w are different polynomials, so (1) fixes as many combinations as there are w: C(N+2, 3), of C(N+4, 5) fives (*rank by program:* 10 of 21, 35 of 126). If P is a swirl alone (empty: u_a = 0), take w of degree four: every five holding u_a is zero, 15 of 21 and 70 of 126.
**The rest.** If the surface P = 0 runs out to infinity in all directions with P2 = 0, rare far events *on it* change the other fives at will and the fours by almost nothing. If it closes on itself (total energy sharp), there are no far events: the other fives are bounded, not fixed. *Argued for general P, not for every P.*
**More edges than the table shows.** The true edge is reached when some S(u) >= 0 of degree four has < S > = 0. For one or two swirls such an S is a sum of squares P²; from three on not always (Hilbert). The table of averages up to four misses those edges.

## 2. What staying possible needs
The demand is that < S > not fall below zero: d< S >/dt >= 0 where < S > = 0. For S = P²:

    d< P² >/dt = 2 < P (B . grad P) > + 2 < P (linear . grad P) > + 2 sum_a D_a < (dP/du_a)² >        (2)

By (1) the first two are zero under any law, and the third isn't negative: noise pushes off the edge. **Of the fives the demand asks only < P2 (B . grad P2) >, one number;** for several such P at once, one for each pair of them. If P2 is kept by the exchange (energy), none at all.

## 3. One trio, all of it (signs: averages are zero unless all three swirls occur evenly or all oddly)
Fives: three, X_a = < u_a² u1 u2 u3 >. Known: R_a, T, F_ab = < u_a² u_b² >. Two kinds of edge in the table:

| Edge | P | A law forces | The demand needs |
|---|---|---|---|
| swirl a bound to its two pushers, T² = R_a F_bc | u_a - (R_a/T) u_b u_c | **all three:** X_x = F_ax T/R_a | one: A_b X_c + A_c X_b |
| squares without spread, v.K v = 0, K = F - R R | sum v_a (u_a² - R_a) | **one:** sum v_a (X_a - R_a T) = 0 | the same one, if sum v_a A_a isn't 0; else none |

*Checked by drawing a law on the first edge:* 11.533, 4.030, 6.851 both ways.
Between a swirl's two pushes the forced fives grow as T/R_a times fours, of first order in T; strangers have X_a = 3 R_a T at first order. For x = a they agree, for x = b the edge gives a third of it. So "the edge's value, everywhere" is wrong near strangers, and a hand-over between the two is needed.

## 4. Inward: the choice
**In general.** Suppose one rule is smooth, right at all edges and right near strangers. Add f(m) h(m): f smooth, zero at every edge; h a covariant five of third order in the exchange, such as three trios joined by two shared swirls. The sum is again right at both ends. So if there is one rule there are endlessly many. That there is one isn't shown.
**In one trio, a family** that obeys the squares' edges and the strangers' first order for every k > 0:

    X_a = R_a T + S_a,    S = K0^½ (K0^-½ K K0^-½)^k K0^-½ (2 R T),    K0 = diag(2 R_a²)

K0 is the yardstick; k is the dial (k = 0: fives left out, which breaks the edge). Settled T over the exact T:

| coupling | k = 0 | 1 | 2 | 3 | exact flow's least spread, squares (strangers 1) | bound-swirl edges |
|---|---|---|---|---|---|---|
| .25 | .997 | .997 | .997 | .997 | .98 | .99 |
| .5 | .977 | .977 | .977 | .977 | .95 | .98 |
| 1 | .899 | .905 | .913 | .939 | .92 | .97 |
| 2 | .774 | .793 | .828 | none found | .94 | .98 |

**By the line: DIAL** (k = 1 to 3 differ by 3.4% of the exact T at coupling 1; the line was 2%). No k is chosen, and larger k being nearer means nothing. The family leaves the bound-swirl edges unobeyed; no answer came near them.
**And the exact flow isn't near any edge of the table here:** its least spread is .92 of the strangers' or more. What the edge forces says next to nothing about where this flow lives. All rules miss it by 6 to 23% at couplings 1 and 2. Nets of six on their way from strangers came nearer (`../edge-of-the-possible/page.md`: .25 in the middle).

## 5. Five swirls
Counts as in 1. No run: the family above doesn't carry over. There a five such as abcde can be read as a pair times a three in ten ways; each reading, taken by this recipe, gives its own value, and evening them out breaks the edges. A rule that is symmetric and right at all edges is needed first, and I have none. *So the question was answered on a trio by program and for more swirls by counting only.*

## 6. In what my examples agree, and what isn't covered
One trio, all swirls stirred, no mean flow, a sign symmetry that leaves three fives. Section 1 needs a law to exist at the edge; the possible set isn't closed (judge of `../both-ends/kaneda-side/`), and where no law exists nothing is forced this way. Smoothness of any rule at the edge isn't shown. Infinitely many swirls: no.
**Choices:** averages up to four kept; flat reading of "smooth"; K0; k; T as the reading; the trio and its strengths (version 4's); 2% and .5%.
**Searched:** fives left out, edge, possible, Nagumo, rare events, ruler. Known mathematics probably throughout (moment problems, flat extensions, Hilbert 1888; from memory); no search made.
