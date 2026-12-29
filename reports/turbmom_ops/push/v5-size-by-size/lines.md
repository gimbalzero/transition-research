# Lines for the first test: do two cuts come together? (Marit, 29 December 2026)
Pushed before any program of version 5 exists. No line moves afterwards; additions go at the end with a reason.

**Question.** On small nets with exact answers: how far does the answer of a cut step move with the filter's shape, and does the next cut bring the answers together?
**What it decides.** Whether version 5 goes on with door (a) of [page.md](page.md). It says nothing about any flow.

## Set-up
- **Nets:** twelve nets of six swirls in four trios, `push/test-kit/nets.py.txt`'s coupling table with my own seeds 85000 to 85011, losses and stirring drawn as in its `fed_net`, but with every swirl stirred. Each net at couplings c = 0.5, 1 and 2. Swirls get sizes k = 1, 1.3, 1.6, 2, 2.5, 3.2 in the order drawn; the sizes enter the filter only.
- **Exact:** settled averages by draws, error at most 0.3% of the largest energy; two time steps.
- **Filter:** extra friction only, K² s(k/K), K from very large to 0. Three shapes: **smooth** s = x²/(exp(x²) - 1); **edge** s = (1 - x²) for x < 1, else 0; **even** s = 1 for all sizes.
- **Cut 1:** pairs with whole memory, coupling bare, foursome part zero. **Cut 2:** the coupling of each trio, with its whole memory, follows its own step; everything above zero.
- **Control, must not move:** cut 1 with the full change of the pair in place of the filter's part. It is the pair closure, by an exact derivative.

## What is read
e_a = n_a (E_a - F_a), the energy swirl a is handed (n loss, F the energy it would have alone).
- **spread** D = largest |e(shape i) - e(shape j)| over pairs of shapes, over |e exact|, Euclidean norms.
- **miss** M = |e(shape) - e exact| / |e exact|, worst of the three shapes.

## Before the answers count
1. Control: D at most 0.2%, and equal to the pair closure solved directly within 0.2%.
2. Weak exchange (c = 0.05): cut 1 gives the exact leading order within 1%.
3. Frequency step, frequency range, filter step and filter start each moved by 2: D and M move by less than a tenth of themselves, or by less than 0.2%.
4. Energy: sum of e_a printed for each cut (exact: 0). A cut that breaks it is reported so; it isn't mended.
5. A run without an answer is counted as such, never left out.

## Lines (at c = 1; the other two are reported)
| Outcome | Word | What I do |
|---|---|---|
| cut 1: D at most 2% on at least 9 of 12 nets | the filter hardly matters here | on to shear |
| otherwise, cut 2: D at most half of cut 1's *and* M not larger, on at least 9 of 12 | coming together | a third cut is costed, then shear |
| cut 2: D larger than half of cut 1's on at least 6 of 12 (no answer counts here) | not coming together | **door (a) is closed;** the owner is told; door (b) on paper |
| anything else | no decision | said so; no second try with other nets |

A pass is no evidence that a cut is right. Three shapes can't show blindness, only its absence.

## Added 29 December, before any program for cut 2 exists (seen by then: cut 1 and its control on net 0 at c = 1, nothing else)
**Reason, by hand.** Cut 1 is right at relative order c² of the coupling only. At the next order the pair law needs the corrected coupling *and* the foursome part, which starts at c⁴ and enters there. Cut 2 has the first and drops the second, so it is **not** a whole order better than cut 1. I had taken for granted that it was.
**What changes: no number moves, one word does.** "Not coming together" no longer means that a longer row of cuts can't converge. It means: *not at a cut we could ever afford.* Cut 3 needs foursomes with three times each. Whole trios with their memory are already out of reach between walls (`push/three-swirl-answer/`: by twelve powers of ten or more). So a row that needs cut 3 gives no equation for a wall flow, and door (a) closes for that reason.
**Also by hand:** adding what is missing at c⁴ with the present lines gives the total change of the second diagram closure, which is blind and known (version 2's "first dropped term"). So mending the filter dependence order by order leads into ordinary closures, as statement 1 says it must. That this is known in print for other fields: [Blaizot and others](https://arxiv.org/abs/2102.13628).
**Edge shape:** its slope in K jumps at each size; the program uses the slope by formula on each side of the jump and steps onto it.
