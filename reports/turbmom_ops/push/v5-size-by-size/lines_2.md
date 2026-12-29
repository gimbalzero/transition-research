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
