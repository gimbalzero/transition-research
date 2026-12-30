DESK SECOND READING step a, weak pieces (Isrun)

## Word
**Upheld.** With a taken in n weak pieces, <e b c> at order (e)(a)^2(d)^2 is -.0787/n: it goes to zero as the first power of 1/n.
It rests on (i) one reading the pages do not spell out: d's nudge of <a e> is answered by the whole law, also in <e b c>,
which has no <a e> among its arguments; (ii) my computation below. **It does not rest on the tester's hand argument, which as
written is not a proof** (section 2), and one of its numbers is wrong. Under the other reading of (i) the term does not vanish.

## 1. The sentences on pieces (carried_form.md 3; carried.md 1)
"It enters as endlessly many weak, independent, Gaussian pieces of the same wave, whose energies add up; pieces that haven't
entered count among V. For the first term of (1) alone this gives the Gaussian average over its courses. A check to second order
in each newcomer's coupling is allowed, and a failure there counts." carried.md: the step is first order in their number.
- **Given when a piece enters:** defined. d and all later pieces are courses in V; earlier pieces are small. "Same wave, energies
  add" fixes n pieces of energy F with every coupling, ties to e and to d included, times 1/sqrt(n). So each piece gets its own C, g.
- **Earlier pieces in the small law:** only partly written. After the first piece (6) is wrong (answers 3) and (1) counts; (1)
  says how one average changes, not how that changed average answers a later nudge of r. Readings: (A) as the law itself answers
  (exact linear response with each push closed): the term vanishes as n grows. (B) <e b c> gets no answer to a nudge of a quantity
  it was not built from: it does not (limit +.143; n=1 +.078).
- **Chance excess of the single e:** nudged or not. Makes no difference to the zero (both computed).
- **Ties with d:** kept whole given d (repair); in pieces each tie belongs to one piece.
- **Average over d:** after all pieces, on the whole answer, by (1) with claim (4) in its push (answers 1, 2). One reading.
- **The last sentence** can be read as letting n=1 count as a check (then -.079 is a failure) or not (the term is fourth order in
  a's couplings, ties counted). The row's own line says "second order in coupling to pairs, any order in ties". I do not choose.

## 2. The tester's argument, line by line
| Step | Finding |
|---|---|
| ring term = two-piece term, each piece twice | right (parity; my exact two-piece sum is twice the exact single one) |
| the earlier piece's own closure has no d^2 part | right (my drop at its pushes and at e's: 0 at this order) |
| "claim (4) drops something": the three parts P/M, P/tie, tie/M | incomplete. pieces.py lets the nudge run on in e, b, c only (ops(l1)); the earlier piece also acts **after** the later piece's push, through the dressed law |
| given a slow d, form .2195, exact .2376 | exact right; form **.2151**. Dropped per ordered pair .0450, not .0362; .0087 of it is the missing part (.0363 is the tester's class) |
| (a) push P, action M: kernel has no d | rests on the same short kernel |
| (b) F h + p R = 0 | the Gaussian identity is right at d=0 (equal energies, q+s+p=0; the form is exact there at these orders). It takes d's push to act on the dropped part through the response R to a nudge of <a e>: that is reading (A), which the form's formulae don't write. The "invariance" is a fact about the exact Gaussian; it reaches the form only through (A) |
| "hence zero" | not proved for the dressed evolution the tester left out. It is true: section 3 |

## 3. My computation
Route: time-ordered Wick diagrams of the net, settled state, rates and couplings of the tester's report. Exact = all diagrams.
Form = at every push (newcomer fed by smaller swirls, at every level) the chance excess is only a nudge of means and pairs of the
one-time law (claim 4); courses given count as given; then evolved by the law; d averaged last. No Gaussian or moment code shared.
Any term holds at most two pieces, so  X(n) = S/n + (n-1)/(2n) D.  S (one go) and D (two pieces) computed; n values assembled
from them, not run separately.
| | exact | form |
|---|---|---|
| given d (no d-push), two pieces, d as in report (rate .6) | .313235 | .285877 |
| d-push, two pieces | -.313235 | -.285877 |
| **D** | 0 | **0 (to rounding)** |
D = 0 also for three random sets of rates and couplings (sums zero per trio), with the single nudged or not (|D| < 3e-15).
| n | 1 | 2 | 4 | 8 | infinity |
|---|---|---|---|---|---|
| <e b c>, reading A | -.0787 | -.0393 | -.0197 | -.0098 | 0 |
n=1 is the tester's number: first term .077935 against .156618, d's push taken as the law's exact response. Also reproduced:
given a constant d, one go .1162 (exact .2376).
A further reading at n=1: if the d-push is held to what one (1) for the whole of a itself contains, the push is not exact
(-.0119 against -.1566) and S = +.066 instead of -.079. Either way S/n.

## 4. Unequal energies, one entry: <a b c>, (a)(e)^2
| | value |
|---|---|
| exact, diagrams | **.020424** (tester .0204) |
| form by (10) as written | **.062263** (tester .0623) |
| form by (10), single e also nudged | .052228 (tester .0522) |
Split of the .0418 miss: .0397 from a's push (claim 4), .0022 from a's actions, where (10) moves only singles and pairs and not the
standing triples. Both tester values hold.

## 5. Not checked
<a e>, <a b c>, <d a e> under pieces; the pair averages; the order b, c, a, e, d; times before the settled state (mine is the late
value only); complex amplitudes; reading B beyond the two numbers given; the other five unequal-energy entries; the next order.
My filter is my own reading of (4) as a program; its support is that it reproduces the tester's five numbers named above.
Programs in work4/: diag.py (engine), run1lib.py; run1, run2 (equal energies), run3/run4 (one go), run5 (random numbers), run6/run7
(where the tester's drop differs), run8/run11 (section 4), run9, run10, t3copy/ (copies of the tester's ring.py, pieces.py).
