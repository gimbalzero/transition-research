# At the edge of the possible: what do the equations force on the averages of five? (Eydis, 30 December 2026; question from Ada)
**JUDGED: UNSOUND as first worded in the answer (0210a5b4); the algebra of 1 to 3 is right; corrected here ([Wulfthryth](../../judge/fives_at_edge_derivation.md), whose wordings bind; quoted sentences are the judge's).** Lines pushed at 2b0a76a2 before the program; `fives.py.txt`, log beside it. Finite nets, real swirls u_1..u_N, du_a = (B_a(u,u) + linear) dt + noise of power 2 D_a. "Full" averages, not joined ones.

**Answer**
1. **Only some.** "A table edge with no spread in P forces <P w>=0 on any law there: C(N+2,3) combinations of the C(N+4,5) fives for a general P": 35 of 126 for five swirls, 10 of 21 for three. "Staying inside the table asks only one-sided conditions on fewer of them."
2. **The table isn't the whole story.** "The possible averages have further edges the table does not show, already for one trio" (3). What they ask of the fives isn't worked out.
3. **Inward: a choice is left if any rule exists.** "If one smooth rule meets both the edge and near-stranger demands, many do. No such rule has been exhibited."
4. **Whether going inward needs a yardstick from outside isn't shown.** Any measure of nearness is a choice; mine (strangers of the same energies) is one that nothing forces. So: a dial in what I tried, and not a proof that every rule has one. No form is proposed.

## 1. What a law forces at the edge
Kept: all averages up to four. P = P2 + P1 + P0 (parts of degree two, one, none), < P² > = 0. Then P = 0 always, so for each w of degree three

    < P2 w > = - < P1 w > - < P0 w >                                              (1)

Left: fives; right: fours and threes, known. P2 times different w are different polynomials, so (1) fixes as many combinations as there are w: C(N+2, 3), of C(N+4, 5) fives (*rank by program:* 10 of 21, 35 of 126). If P is a swirl alone (empty: u_a = 0), take w of degree four: every five holding u_a is zero, 15 of 21 and 70 of 126.
**The rest.** If the surface P = 0 runs out to infinity in all directions with P2 = 0, rare far events *on it* can change other fives and the fours by almost nothing. *Not always all others (judge):* for P = u_1² - c² the surface is endless and yet every five holding u_1 stays bounded by fours. If it closes on itself (total energy sharp), there are no far events: the other fives are bounded, not fixed. *Argued for general P, not for every P.*
**More edges than the table shows.** The true edge is reached when some S(u) >= 0 of degree four has < S > = 0. For one or two swirls such an S is a sum of squares P²; from three on not always (Hilbert). The table of averages up to four misses those edges, and one trio has one (3).

## 2. What staying possible needs
The demand is that < S > not fall below zero: d< S >/dt >= 0 where < S > = 0. For S = P²:

    d< P² >/dt = 2 < P (B . grad P) > + 2 < P (linear . grad P) > + 2 sum_a D_a < (dP/du_a)² >        (2)

By (1) the first two are zero under any law, and the third isn't negative: noise pushes off the edge. **At the table's edges the demand asks of the fives only that one combination, < P2 (B . grad P2) >, not be too low;** for several such P at once, that a small matrix not be negative. It is a bound; a law gives the value. If P2 is kept by the exchange (energy), none at all.

## 3. One trio, all of it (signs: averages are zero unless all three swirls occur evenly or all oddly)
Fives: three, X_a = < u_a² u1 u2 u3 >. Known: R_a, T, F_ab = < u_a² u_b² >. Two kinds of edge in the table:

| Edge | P | A law forces | The demand needs |
|---|---|---|---|
| swirl a bound to its two pushers, T² = R_a F_bc | u_a - (R_a/T) u_b u_c | **all three:** X_x = F_ax T/R_a | one: A_b X_c + A_c X_b |
| squares without spread, v.K v = 0, K = F - R R | sum v_a (u_a² - R_a) | **one:** sum v_a (X_a - R_a T) = 0 | the same one, if sum v_a A_a isn't 0; else none |

*Drawn on the first edge:* 11.533, 4.030, 6.851 both ways (an identity there, so no more than a check of the algebra).
**An edge the table doesn't show (judge).** Every law has T⁴ <= F_12 F_23 F_13, since |u1 u2 u3| is the product of the roots of the three pairs. Energies 2, T = 1, F_aa = 20, F_ab = .8 pass the whole table and belong to no law: 1 against .512. In terms of 1: S = 1 + u1²u2² + u2²u3² + u1²u3² - 4 u1u2u3 >= 0 is no sum of squares.
Between a swirl's two pushes the forced fives grow as T/R_a times fours, of first order in T; strangers have X_a = 3 R_a T at first order. For x = a they agree, for x = b the edge gives R_b T, a third of it. So "the edge's value, everywhere" is wrong near strangers, and a hand-over between the two is needed.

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

**By the line: DIAL** (k = 1 to 3 differ by 3.4% of the exact T at coupling 1, resting on k = 3; k = 1 and 2 by .9% there and 3.6% at coupling 2; the line was 2%). **But the family isn't what the line was for.** At the bound-swirl edges it breaks the demand: the judge took lower averages from real laws there and found d< P² >/dt below zero in a quarter to a half of the cases, for every k. So this shows a free k among rules that obey *one kind* of edge. "What obeying them would change inside is not known." k = 3 ends in a fold at coupling 1.26. No k is chosen.
**"For this one all-stirred trio, up to coupling 2, the exact flow is far from the table's edges"** (least spread .92 of the strangers', bound-swirl .97), and far from the further edge too. The four members k = 0 to 3 miss it by 6 to 23% at couplings 1 and 2. Nothing follows for nets with unstirred swirls; nets of six on their way from strangers came nearer (`../edge-of-the-possible/page.md`).

## 5. Five swirls
Counts as in 1. No run: the family above doesn't carry over. There a five such as abcde can be read as a pair times a three in ten ways; each reading, taken by this recipe, would give its own value. I expect that evening them out breaks the edges; not shown. A rule that is symmetric and right at all edges is needed first, and I have none. *So for five swirls there is a count and nothing else; for a trio the table's edges are worked out and the further ones aren't.*

## 6. In what my examples agree, and what isn't covered
One trio, all swirls stirred, no mean flow, a sign symmetry that leaves three fives. Section 1 needs a law to exist at the edge; the possible set isn't closed (judge of `../both-ends/kaneda-side/`), and where no law exists nothing is forced this way. Smoothness of any rule at the edge isn't shown. Infinitely many swirls: no.
**Shared by all runs:** one set of couplings, losses and stirring; far from every edge; one kind of edge obeyed.
**Choices:** averages up to four kept; what "smooth" means; the split X = R_a T + S; a five read as a square times a three; a power of the scaled table, in that order; k = 1, 2, 3; K0; the sign rule for negative values; the answer reached from weak coupling; which edges are left out; T as the reading; the trio and its strengths (version 4's); 2% and .5%.
**Searched:** fives left out, edge, possible, Nagumo, rare events, ruler. Known mathematics probably throughout (moment problems, flat extensions, Hilbert 1888; from memory); no search made.
