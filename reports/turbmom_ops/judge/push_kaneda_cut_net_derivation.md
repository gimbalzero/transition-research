JUDGE REPORT  mode=DERIVATION  item=memory of cut equations (repeat item)  commits=e6556737 and 68d6eefe (page 1, Ermengild), 14d4f63e (page 2, Ealhswith), base push/next-form, judge page 2f42d4e4   Judge: Osthild
**VERDICT: page 1 at 68d6eefe SOUND WITH LIMITS. Page 1 at e6556737: algebra sound, "forced" UNSOUND. Page 2 SOUND WITH LIMITS for "both dropped" and for "two readings"; its rule for one kept, one dropped and its column B are UNSOUND.**
**DECIDE: runs with `net = 3` may be set beside exact draws as a test of THIS closure, after the four text changes below. They say nothing yet about Kaneda's step in a fluid.**
Two readings, A (true paths, net 3) and B (cut carrying, net 2), are each exact for one swirl's answer at second order. Nothing shown forces either; the new reason for A holds in a limit and fails for most trio-partner couples on the nets used.
How checked: H = by hand, O = own program, R = theirs rerun, L = log or code read.

## Claims of the brief
**1. Keeping h for partners that lead out is wrong at second order. SOUND (H, O, R) [decides].** Own direct solve of the cut equations, one partner complex, k+q kept, k-q dropped. Miss with h kept, over the second-order answer:
| Shear, viscosity | read B | read A |
|---|---|---|
| 0, 0 | .90 | .63 |
| 1, .1 | 1.9 | .48 |
| 3, .1 | 4.9 | .49 |
So sections 3 and 3b tested a closure that isn't that of the cut equations, in either reading.

**2. Reading by the cut equations' own carrying (B). Legitimate, and page 1's kernel is right (H, O); "force a third" NOT SOUND [decides].**
- H: K is antihermitian because k.u_(k-m) = m.u_(k-m), also while the net changes; carrying drops out exactly at every order.
- O: own kernel, typed from (3)-(8) with the corrected (7), against own direct solve, 17 cases: shear 0, 1, 3; both kept; either one dropped; bent waves that leave and come in; partner that leaves. **Miss 1e-8 or less.** With (7) uncorrected it misses by up to 2.4 where one is dropped, so that correction is essential.
- The trio rule, the loss at once and the jumps -P_k S and -P_k Z are right. Second order doesn't pick the reading: A is as exact.

**3. Two readings, not to be mixed: SOUND (H, O). The unpaired term: page 1 is right, page 2 isn't [decides].**
- B needs no such term. Adding it makes B miss by .16 (no shear), 1.1 (shear 1), 3.6 (shear 3). "The same term" in page 2's column B is wrong; that column was by hand and not run.
- In A it is no extra term of the *kept* partner. It repairs a wrong form for the *dropped* one. By hand the dropped partner alone gives
      P_k { - int dr (k.c_q)(r,r) G_k  -  int dr c_q(r,t) q^T G_k(r,s) }
  where page 2 prints + c_q(r,t)* q^T. The two agree only when q and -q are both dropped, which is why its shear cases passed. It is the correction already judged for (7).
- O, reading A, one kept and one dropped: my form 5e-9 or less at shear 0, 1, 3 with viscosity. Page 2's form with its unpaired term: 3e-10 (plain), .002 (viscosity), **.23 to .27 (shear 1), .25 to .43 (shear 3)**. Page 2 says it hadn't checked shear there.
- "A larger loss" holds along the nudge in every case at shear 0 and 1 (.351 against .098, .222 against .050); at shear 3 no such sign holds. No general law.
- Page 1 at 68d6eefe carries the right sign for A.

**4. "In B, T gets terms that G x G x G doesn't have." True at the next order, but it doesn't tell A from B as argued (H) [limits].**
- *Order:* T's first term is the integral of linear answers times the full source, the same in every reading. The extra terms are one power of the partners' energy (times age squared) smaller. So "right at leading order at weak exchange" stands for A and B.
- *A isn't free of them:* a single trio average is a correlation between separated points. True paths carry only the product at one point, that is the sum over trios. "T needs no new term" is too strong.
- *Energy balance:* unharmed in both; one T for three legs, whatever the answers are.
- *Harmless ride:* an exactly uniform ride (q = 0) is harmless in both and in the cut equations; page 2's "they aren't the same for a moving observer" is wrong for it. For a *nearly* uniform partner (O, q at 1/30, shear 1): both kept 6e-4 in A and B; both dropped .42 in A, 0 in B; both leaving midway .58 in A, **.33 in B**. So B isn't free of it at a moving edge, as page 2 has it, and A pays at every edge. Section 2.3's "at any order" holds on a net for q = 0 only.

**5. Is the reading forced? NO [decides].** "Carrying drops out exactly" is a demand somebody chose. Given it, and nothing else taken out, K is unique. Without it, reading on true paths or at fixed places is as exact at second order. A free choice, to be listed under rule 11.

**6. Is `net = 2` the memory page 1 derived (B)? YES (O, L, R).** Program against my direct solve of the cut equations, all partners at once, net 3.5, shear 1: miss 2.4, 1.1, .75, .42% at steps .1, .05, .025, .0125. `cut.py`, `cut_program.py` and page 2's `check_cut.py` rerun: same numbers.

## Added claims (68d6eefe)
**7. The trio as reason for A. Arithmetic right (H, own count, R: same log); it does NOT force the choice [decides].**
- Right in what it says: for a slow large partner, with one swirl at the edge or losses on one side, dropping a product leaves a.D.a, which A has and B hasn't. A real argument, and not from a result.
- *A limit the nets don't reach:* it takes neighbouring trios as equal (Q -> 0). The slowest partner has wave number 1 on nets of radius 3.2 and 4.2. The reason also presumes that the trio's memory is a product of three answers, itself a listed gap.
- *Outside its good cases A is wrong the other way.* Own count, same measure as `cut_trio.py`, all trios of the net alike, unsheared moment:
| Net, partners | Opposite edges, share | there: exact / A / B | all couples: exact / A / B |
|---|---|---|---|
| 10.5, stirred partners | **.55** | 5.1 / 11.1 / 0 | 4.8 / 8.1 / 0 |
| 17.5, stirred partners | .37 | 8.1 / 17.5 / 0 | 6.8 / 10.3 / 0 |
| 10.5, all partners | **.89** | 4.7 / 15.0 / 0 | 4.7 / **13.9** / 0 |
| 17.5, all partners | **.89** | 7.4 / 24.7 / 0 | 7.4 / **22.8** / 0 |
  Mean error with stirred partners: A 3.4, B 4.8 (net 10.5). With all partners A is *farther* off than B. For large swirls only (all legs |k|² <= 5, net 10.5) A is clearly better, .16 against .83, and opposite edges are 11%.
- So "the trio's memory picks true paths" is too strong. A is preferred by one demand in one limit; B by none I found.

**8. Is settle.cpp at 68d6eefe (`net = 3`) the memory now derived (A)? YES (O, L).** Against my direct solve read on true paths, all partners at once, waves coming in and leaving: nudge at the start 1.1, .60, .38% at steps .1, .05, .025; nudge at .6: 1.4, .85, .49, .29% down to .0125. It falls with the step, no floor seen. My solve shares nothing with `cut.py`. The jumps for A, new on this page, are thereby confirmed. This tests linear answers at second order, not full answers.

**9. Does the named gap matter? YES [decides for wording].** "Two swirls at opposite edges" sounds like a corner. By the table above it is 37 to 89% of the couples, and there A's trio forgets 2 to 3 times too fast to carrying. It touches the exchange, so energy, stress and lowest averages. My count isn't weighted by energy; the energetic trios suffer less. It fades only for trios well inside the net. Its effect on a settled run isn't known.

## Must change before the runs are used
1. Page 2.2, row "Partners that lead out of the net | forced for a net": it contradicts 3c. The reading is a **gap**, with A and B both named.
2. "The trio's memory picks true paths" and "exact" in the last row: only for slow large partners and losses not on opposite sides, with the size of the gap beside it.
3. 3c still ends with "The program has it as `net = 2`"; the deciding one is `net = 3`.
4. Section 2.3, uniform ride: on a net only for q = 0; A loses to nearly uniform partners at the edge.

## Smaller findings
- [limits] Sequence: A replaced B after four `net = 2` runs had been partly seen, and `net = 0` and `1` in full. Declared. That no comparison with draws had been read rests on the author's word.
- [minor] "17:35 UTC" stands in commits made at 17:27 and 17:28. "No line moves" is right; the deciding memory did change.
- [minor] Step .05 costs .6 to .9% (O) or 1.4% (L) of the second-order part in A.
- [limits] Being exact at second order says little at the strengths of R2 and R3; the listed gaps with full answers stay.

## MAY be said
- "Two readings of the cut equations are exact for one swirl's answer at second order, waves coming and going included; the memory run earlier is exact in neither."
- "Runs with `net = 3` test Kaneda's step read on true paths, with C = G R, three answers multiplied and our listed choices, for the equations cut to these nets." The same with "cut carrying" for `net = 2`.
- "This closure keeps, or doesn't keep, possible same-time averages of single waves on these nets"; for "the form" only if nets 2 and 3 agree.
- "The spread between nets 2 and 3 is the size of a choice nothing forces."
## MAY NOT be said
- That the cut equations, or the trio, force A or B; that the opposite-edge gap is small.
- That a miss against the draws measures how far Kaneda's step is off in a fluid, or a match that it is right. Nothing leaves a fluid, where both readings become one; here the edge touches most couples. A bigger net lowers the share for slow partners (.55 to .37), not for all (.89 both).
- That either reading is better because its numbers lie nearer the draws.

## Not checked
Any settled run or its numbers, full answers, the size of the edge gap in energy and stress, the time-dependent trio memory beyond the count, `cut_program.py` at 68d6eefe (claim 8 is a stronger check). An own slip, a conjugate in Z, was found by my direct solve and mended before these numbers. No closed file or later run opened; the diff read covered 3c, 2.2, lines.md and programs. Programs and logs are in this folder; compiled files removed.
