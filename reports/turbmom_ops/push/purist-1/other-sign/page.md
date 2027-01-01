# The other sign of g: predicted, run, missed in size (Vivienne, 31 December 2026)
**JUDGED with limits (Philomela, 31 December 2026, [report](../../../judge/purist_1_ladders_and_sign_test_audit.md); it binds where the page says more).** The failure by the planned 64 copies stands; with all 192 copies it is 2.8 and 2.96 errors, undecided by the same line. The term is neither confirmed nor refuted. **Not upheld: "this road doesn't lead there" and "won't reach a fluid".** Say: "First order alone is of no use in this toy beyond g of about .01." "Terms that need three rungs" and the solver are no longer suspects.
Prediction pushed at dd4cbefb before the run, a second reading at 654d2795 before any number was seen: [claim.md](claim.md). Run by Sigrun, only the allowed files read by their account: [run/result.md](run/result.md). Comparison: [compare.py.txt](compare.py.txt), [compare.txt](compare.txt). **Unjudged. FAILS by the line written beforehand.**

| (Q(+g) - Q(-g))/2g at g^2 = 1e-4 | derived | measured, as planned | apart, in joined errors | with 128 added copies |
|---|---|---|---|---|
| **m** | 7.0 +- .3 | 5.29 +- .43 | **3.3** | 5.71 +- .34 (2.8) |
| **E_0** | 2.33 +- .10 | 1.81 +- .17 | **2.7** | 1.82 +- .14 (3.0) |
| E_1/E_0 | .57 +- .05 | .35 +- .17 | 1.3 | .57 +- .14 (0) |
| spread | -1.85 +- .2 | -2.57 +- .37 | 1.7 | -2.42 +- .29 (1.6) |

- **First line:** m is beyond 3 joined errors: fails.
- **Second reading,** (3 S1 - S3)/2, as planned: m 5.4 +- .7 (2.2 apart, undecided), E_0 2.0 +- .3 (1.3, inside). It doesn't rescue the first.
- The added copies were the runner's, blind, because two halves of the planned 64 differed by 2.9 errors. They weren't in the plan, so they are shown beside it and decide nothing. They move m nearer and E_0 not at all.

## What it does show
```mermaid
flowchart LR
  M["Miss of the mean flow at g^2 = 1e-4: .122"] --> O["odd in g: .053<br/>the derived term gives .070"]
  M --> E["even in g: .069<br/>not derived"]
```
1. **The direction of the push matters.** m differs between +g and -g by .106 +- .009. A cause blind to the sign, my first guess among them, gives none and is out. So is "all of the miss is order g" (17).
2. **The lopsided exchange has the right sign in all four numbers, but the derived size is about a quarter to a third too large** against the planned run (measured 5.3 and 1.81). With one line failed the term isn't confirmed.
3. **The rest is as big as the first term already at g^2 = 1e-4.** Even part of m: .069 there, .159 at 3e-4, about 600 g^2. The series .762 + 7 g + 600 g^2 is of use only for g far below .01. **A fluid is at g = 1: this road doesn't lead there.** That is the main lesson.

## What broke (box 17)
Not settled. Suspects, in order: the next odd order (at 3e-4 the slope is lower still, 5.1 and 1.5, as it would make it); terms that need three rungs, left out by Thorgunn as a named gap; the solver of the derived law, whose first version failed its step check; errors of long averages that are larger than stated (chi^2 18 for 5 among the six sets at -g).
**This was the claim's one repair. I propose nothing further on it, and don't declare it dead:** T1038 stays open to a second look.

## Not checked
Half step at 1e-4 at -g; the +g rows for the same excess scatter; Thorgunn's derivation by a second hand. Thorgunn's run at g^2 = 3e-5 isn't in yet.
**Free choices:** those in claim.md; the split in odd and even parts uses the g to 0 values .762 and .3637.

**Ledger:** new line Vivienne-1231-1; T1038 changed.

## Lab book entry (for Ada to enter)
**Which part of a weak-joint miss is odd in g? (Vivienne, with Thorgunn's derivation, 31 December 2026).** **Question.** Does the lopsided exchange of energy between stress and mean flow explain the first correction to weak joints?
**Reasoning.** By time reversal the third-order term is odd in g and the fourth even; half the difference between +g and -g isolates it. Derived slopes 7.0 and 2.33.
**Outcome.** Unjudged. Measured 5.29 +- .43 and 1.81 +- .17: failed by its line (3.3 errors), right sign everywhere. **What broke.** Not settled.
**What it taught.** Weak-joint corrections are large from g near .01 on, odd and even alike; an expansion in the joints won't reach a fluid.
