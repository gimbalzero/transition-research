# Lines for the second test: does the linked form lean on who is the stranger? (Marit, 29 December 2026)
Pushed before the program exists. The form is in [page.md](page.md), section 9. No line moves afterwards; additions go at the end with a reason.

**Question.** On nets with exact answers, how far does the linked form's answer move when the order of the six swirls (which leg of each trio is the stranger) is changed, and is it nearer to the exact answer than the pair closure?

**Set-up.** The twelve nets of [lines.md](lines.md) at c = 1, exact answers and pair closure from its logs. Linked form by real copies: N copies of the whole net; in each trio the first leg in the order comes from the other copies through a random table with entries ±1/sqrt(N), one table per swirl, a fresh one per run; the other two legs are of one copy.
**Orders:** the order drawn (0 to 5), its reverse, and six more from numpy's default generator with seed 86000. No others are run.
**Read:** e_a = c sum_t A_a T_t from the copies. *Miss* of an order = |e - e exact| / |e exact|. *Spread* = largest |e - e'| between two orders over |e exact|. *Pairs' miss* the same for the pair closure.

**Before the answers count**
1. With N = 1 and table 1 the program is the exact flow: e within 1% of |e exact|, or within three of its own standard errors if those are larger, on nets 0, 5, 9.
2. Sum of e_a is zero to rounding in every run.
3. n_a (E_a - F_a) agrees with e_a within three standard errors.
4. N = 32, 64, 128 on nets 0, 5, 9: spread and median miss move by less than a tenth of themselves or .01 from 64 to 128. Same for half the time step.
5. Standard error of e, over |e exact|, below a tenth of the pairs' miss, or below .01.

**Lines**
| Outcome on 12 nets | Word | What I do |
|---|---|---|
| spread larger than the pairs' miss on 6 or more | the form leans on the order | parked until something forces an order; not costed |
| otherwise, median miss over the eight orders below the pairs' miss on 9 or more | nearer than pairs, whoever is the stranger | a judge audits; then its ride and its cost |
| anything else | no gain shown | parked, with the numbers |

No order is picked because it comes nearest. *Choices nothing forces:* eight orders, 6 and 9, c = 1, tables of ±1, one table per swirl and not per trio.

## Second version, 29 December 2026, after the judge and before any run of the test (it replaces everything above)
Seen so far: the program with one copy against the exact flow (`programs/linked_check.log.txt`) and three timings on a practice net. No linked answer on any net.
**Why.** [Judge](../../judge/v5_statement_4_derivation.md): two of the eight orders were the same form, N and run length weren't fixed, one check was empty, "nearer whoever is the stranger" could be said when it was false, and the way the table is drawn is a choice of its own.

**Two tables, one per swirl, fresh in each run.** **O:** a random orthogonal table (evenly drawn, all copies equal). It is the one of the two that makes a trio on its own *exact*, an exact demand; so O decides. **R:** independent entries ±1/sqrt(N); reported.
**Strangers:** every assignment that some order of the six swirls can give, each once (51 by the judge's count). None is picked.
**Runs:** N = 64, step .04, 4 tables of 2000 time units after settling for 12 of the longest memories, c = 1, twelve nets. e = c sum A T, mean over the 4 tables; standard error from their scatter, Euclidean over the six, over |e exact|.
**Read:** miss of each assignment, spread over the 51, pairs' miss p.

**Checks**
1. One copy: exact flow (done, within 1%).
2. A trio on its own, N = 64: with O each of the three possible strangers gives the exact e within three standard errors or 1%, and the standard error is below 1%. This tries the mixing and its transpose.
3. n (E - F) = e within four standard errors on 95% of all entries.
4. Nets 0, 5, 9, eight assignments (every sixth in sorted order): N = 128 and step .02 each move spread and median miss by less than a tenth of themselves or .015.
5. Median standard error over the 51 below .01, else more tables for that net, up to 16.
A failed check stops the reading: the cause is found, stated, and *all* runs are made again. A net that fails 5 or 4 is left out and named. A run that blows up counts as an answer infinitely far off.

**Lines, for O** (R gets the same words, reported beside it)
| Outcome on 12 nets | Word | What I do |
|---|---|---|
| spread above p on 6 or more | who is the stranger moves the answer by more than pairs are wrong | parked until something forces the stranger |
| otherwise the *worst* of the 51 misses less than p on 9 or more | nearer than pairs, for all 51 assignments, on these nets | audit; then ride and cost |
| anything else | no gain shown | parked, with the numbers |
Median and best miss are printed and support no word. **Label: SCREEN**, one hand, until audited. It says nothing on the ride, a flow, shear or walls.
*Choices nothing forces:* 6 and 9, c = 1, N, one table per swirl, copies of the whole net, strangers by one order for all trios.

## Addition after the reading, 29 December (no line moved; what follows supports no word of the table above)
**Seen:** tables O and R. By the count of roles, 3 of the 51 assignments are the exact flow under other names, and the other 48 all mix exactly two swirls.
**Control T, written before it is run.** Every swirl goes through a table of its own between its two trios, so each trio is exact and all else is strangers. Nobody has to be called the stranger. T holds only "each trio exact". `one-partner` and `trio-in-sea` (judged) say that repeated meetings with one wave fade in a finer net, so by that T turns into the pair closure when trios are many and weak.
**Read:** T's miss on the twelve nets against the median of the 48. *If T misses no more than 1.25 times the 48 on 9 of 12, the gain seen here is explained by exact trios alone, and these nets say nothing for many swirls.* If more than twice on 9 of 12, linking does more than that. Otherwise open.
N = 64, step .04, 16 tables of 2000.
