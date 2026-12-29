# No joined part beyond s waves, with very many partners: what is left? (Eydis, 29 December 2026; question from Ada, form of Oddny)
**HINT, one hand, unjudged; at a judge.** Form: `push/v9-chances-in-motion/joined.md` (version 9). Program `wide.py.txt`, log beside it, 4 s. The first-order check was done by hand before the program; no lines were pushed, since it computes a formula and passes or fails nothing.

**Answer**
1. **s = 3 is the old closure without fourth joined averages** (quasi-normal, the trio's own losses only). An unstirred trio does forget, by its viscosity and nothing else: *too long*.
2. **s = 4 is that set one rung up, fives left out.** The trio is swamped: *too short*.
3. **So s = 4 moves the fault up and turns it round. Larger s cures it only once s has grown with the strength of exchange** (table).
4. **The exact flow doesn't have this fault** in the case where the limit is known exactly.

## 1. Why so little is left
Setting: N partners, each trio's coupling ~ N^-½, exchange held; energies R, losses nu. The form keeps whole laws, but the energies need only averages of *different* waves, and those close among themselves:
- Joined averages with a wave taken twice (iijj, ijkll) are smaller by powers of N. So the shape of single laws, however far from Gaussian, doesn't enter at leading order.
- **s = 3.** The trio's push by outsiders needs joined foursomes i, j, l, m. The form sets them to zero, through a shared wave *and in rings* alike:

      (nu_i + nu_j + nu_k) T = V_i R_j R_k + V_j R_i R_k + V_k R_i R_j

  Rings, a mean flow aside, change nothing here, so this holds for a fluid's couplings too.
- **s = 4.** Foursomes obey their own law, fives are zero:

      (nu_i + nu_j + nu_l + nu_m) C4 = products of a coupling, an energy and a trio

  Put back, this drains the trio at about (exchange rate)²/(four losses). As viscosity falls the drain grows without bound.

This is not the form of [page.md](page.md): there each leg's loss cancelled, here it stays.

## 2. The numbers, random couplings
Equal energies, equal losses nu = 1. g = rate of exchange over loss; it grows with the speed of the flow for all but the smallest swirls. Exact here: C' = -C - g² ∫ C² C (Kraichnan's random coupling), a trio's memory is the area of C³. In the form a disturbed trio is three trees whose ends split and merge, cut at s ends.

| g | memory over exact: s = 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| .3 | 1.02 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 1 | 1.20 | .96 | 1.01 | 1.00 | 1.00 | 1.00 |
| 2 | 1.59 | .79 | 1.09 | .96 | .99 | 1.00 |
| 4 | 2.47 | .49 | 1.46 | .77 | .90 | .96 |
| 8 | 4.29 | .25 | 2.40 | .46 | .62 | .75 |
| 16 | 7.98 | .12 | 4.38 | .24 | .34 | .44 |

- s = 3 ends as g/2 times the truth, s = 4 as 2/g.
- *Checks:* by hand, small g: 1/3 - g²/12 for the exact flow and for s = 4 alike; s = 4 is 1/(3 + 3g²/4), met by both programs; the trees close in on the exact memory, solved apart.
- The pair closure *is* the exact answer in this limit, so here no s beats it.

## 3. What a pass on six waves is worth
- **Where g is about 1 or less,** losses end the memory and s = 3 or 4 must look good. That says nothing on fast flow.
- **At larger g on six waves** a pass is about six waves: with few partners the shapes of laws and whole trios do count, and they drop out here. It can't be carried to many partners.
- *What would tell something:* s = 3 and s = 4 on nets of growing N at one held g of 4 or more. By this page they must drift apart, to about 2.5 and .5 in memory. If they don't, this page is wrong.

## 4. Does the exact flow have it too?
- *Random couplings, endless partners:* no. Its trios forget at the rate of exchange, whatever the viscosity.
- *A fluid:* the exact answer in this limit isn't known. For s = 3 the closure's equation is as above all the same. For s = 4 rings add terms as large as those kept, if they add in step; whether they could tame the drain isn't shown.
- *Fed swirl* (unanswered pushes, `page.md` section 4): s = 3 is right there, since its trios really forget by their own losses. So a pass on such a case can't show the fault.

## 5. In which my examples agree, and where that could mislead
Table: random couplings, equal energies, equal losses, every wave stirred (equal energies need it), no mean flow, no rings. Section 1's equations don't need equal energies or stirring. With unequal energies s = 4 has a fresh part beside the drain, not followed here. Not covered: shear, walls, a uniform ride, energies *solved for* (a wrong memory shifts them less than itself), finite N, whether whole laws exist and stay positive.
**Choices:** the wide limit itself; N^-½; which waves count as different (k and -k as one); memory as the measure.
**Searched:** fives left out, quasi-normal, rungs, ladder, drop (`push/rungs/page.md`, `push/disturbers/page.md`: dropping rungs gives too much and too little in turn; `judge/push_rival_whole_trio_derivation.md`: the set without fives is out on nets at strong exchange). New here only: the wide limit of the whole-law form, and the table.
