# No joined part beyond s waves, with very many partners: what is left? (Eydis, 29 December 2026; question from Ada, form of Oddny)
**JUDGED: SOUND WITH LIMITS for the limit and the table; two sentences were unsound and are gone ([Mildthryth](../../judge/likeliest_groups_wide_limit_derivation.md), whose wordings bind; quoted sentences are the judge's).** Form: version 9's, `push/v9-chances-in-motion/ruler_limit.md` (1) and (4). Program `wide.py.txt`, log beside it.

**Answer**
1. "With random or unshared couplings, very many partners, equal energies and losses, the version-9 form's answer to a small push on one trio lasts too long at s=3 (towards g/2 times the truth) and too short at s=4 (towards 2/g); the pair closure is exact there."
2. There s = 4 moves the fault up a rung and turns it round. Larger s cures it for g up to 4; at g = 8 and 16 nothing is cured by s = 10. No law for the s needed is established.
3. The exact flow doesn't have the fault in that case.
4. **It is a fault in how a settled state answers a push. No energy, stress or transfer is shown to be wrong:** in the example all energies are exact at every s.
5. "On six waves (two draws, g=4) s=3 and s=4 are within a few per cent of exact; that does not carry to many partners." (Judge's own runs.)

**May not be said:** that s = 3 or 4 fails for a fluid, a flow, shear or walls; that s must grow with the speed, as a law; that s = 4 is swamped for unequal energies.

## 1. Why so little is left
Setting: N partners, each trio's coupling ~ N^-½, exchange held; energies R, losses nu. The form keeps whole laws, but the energies need only averages of *different* waves, and those close among themselves:
- Joined averages with a wave taken twice (iijj, ijkll) are smaller by powers of N. So the shape of single laws, however far from Gaussian, doesn't enter at leading order. *Assumed:* the answer that starts from no exchange, and N large against g².
- **s = 3.** The trio's push by outsiders needs joined foursomes i, j, l, m. The form sets them to zero, through a shared wave *and in rings* alike:

      (nu_i + nu_j + nu_k) T = V_i R_j R_k + V_j R_i R_k + V_k R_i R_j

  "For any couplings, at s=3 no foursome of four different waves enters the trio's equation", rings included. *The equation as printed is the wide limit's only:* its right side takes < u_j² u_k² > = R_j R_k and leaves out averages like < u_x² u_j u_k >. The form keeps these as unknowns, and at few waves they matter (judge, n = 6, g = 4: .74 with whole laws, 1.74 without).
- **s = 4.** Foursomes obey their own law, fives are zero:

      (nu_i + nu_j + nu_l + nu_m) C4 = products of a coupling, an energy and a trio

  Put back, this drains the trio at about (exchange rate)²/(four losses). For equal energies it grows without bound as viscosity falls. With unequal ones a further part, fed by the outer trio, grows alike, and the drain has no fixed sign trio by trio.

This is not the form of [page.md](page.md): there each leg's loss cancelled, here it stays.

## 2. The numbers, random couplings
Equal energies, equal losses nu = 1. g = rate of exchange over loss. *Memory* = the settled answer of one trio to a small steady push on it. Exact here: C' = -C - g² ∫ C² C (Kraichnan's random coupling), a trio's memory is the area of C³. In the form a disturbed trio is three trees whose ends split and merge, cut at s ends.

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
**Little for many partners, and it is expected:** on six waves with every trio coupled s = 3 and 4 do well at g = 4 (judge).
- *Withdrawn:* my test with growing N ("about 2.5 and .5"). The road to the limit depends on the net. Judge, s = 3, g = 4, memory over the wide limit's exact value: trios that share no two waves, 2 to 32 trios a wave: 1.29, 1.71, 2.05, 2.24, 2.35. Every trio coupled, 6 to 18 waves: .72, .84, 1.00, 1.20, though a wave there has up to 136 trios.
- *So:* a small all-coupled net can't show the limit, and one that passes speaks for itself only. A test would have to name the net, the number read, the truth at that size and the line.

## 4. Does the exact flow have it too?
- *Random couplings, endless partners:* no. At large g its trios forget at the rate of exchange.
- *A fluid:* the exact answer in this limit isn't known. For s = 4 rings add terms as large as those kept, if they add in step; whether they could tame the drain isn't shown.
- *Fed swirl* (unanswered pushes): *this* form with s = 3 is right there (the one in `page.md` section 4 isn't), since its trios really forget by their own losses. So a pass on such a case can't show the fault.

## 5. In which my examples agree, and where that could mislead
Table: random couplings, equal energies, equal losses, every wave stirred (equal energies need it), no mean flow, no rings. Section 1's equations don't need equal energies or stirring. With unequal energies s = 4 has a fresh part beside the drain, not followed here. Not covered: shear, walls, a uniform ride, energies *solved for*, finite N, whether whole laws exist and stay positive.
Shared too: one trio pushed, about the equal-energy state; no two trios sharing two waves; white stirring that balances the losses. There the form is the old cut with the ruler at the waves' own energy, so the table is our record's "dropping rungs" (judge).
**Choices:** which solution counts; g held first, then N; the wide limit itself; N^-½; which waves count as different (k and -k as one); memory as the measure (nothing forces it).
**Searched:** fives left out, quasi-normal, rungs, ladder, drop (`push/rungs/page.md`, `push/disturbers/page.md`: dropping rungs gives too much and too little in turn; `judge/push_rival_whole_trio_derivation.md`: the set without fives is out on nets at strong exchange). New here only: the wide limit of the whole-law form, and the table.
