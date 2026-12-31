JUDGE REPORT  mode=DERIVATION  item=form C, `reports/turbmom_ops/push/birth-by-birth/page.md`  commit=34f177e4  (Hildeburg, 29 December 2026)

# VERDICT: UNSOUND as worded, not to be frozen. "Out by its own line" is confirmed
Loss-free equations and numbers hold. Wrong: "a slow partner gives exactly this", the 80% explanation, "nearest so far". With unequal losses the form breaks at very weak exchange too.
[H] by hand, [K] own program, [L] their logs.

## (a) Equations
- **Same as Q0 to second order: right.** Energies agree with the exact time series through t^4, part at t^6 (three nets) [K].
- Energy by trio: right [H]. **Uniform ride: harmless,** whole or in parts, to 5e-8 [H, K].
- **[decides] "A single slow partner ... gives exactly this" is wrong as said.** It holds for one real amplitude, or pushes that commute, outside the trio. Size of a trio average [K]:

| frozen partners, t = 2 | exact | form C |
|---|---|---|
| one | .272 | .272 |
| two turning, two axes | .157 | .033 |
| two straining, two directions | 71 | 297 |

  A real wave has several amplitudes. With the partner *in* the trio even one fails: energy difference at t = 1.5 is -.048, exact +.011.

## (b) Equal energies end the memory: RIGHT for any net that keeps energy
- There V is minus a positive number times B transposed, so V B is never positive [H]. All 114 nets tried agree [K].
- *Left alone:* averages with B theta = 0: only beside an idle swirl, rightly.
- **[limits]** The *Gaussian* end is the assumption, not a finding.

## (c) Numbers: REPEAT [K]
- Nets 70, 73, 85 fail at 1.50, 1.60, 1.86, also with an explicit stepper at .005. Nets 3, 12, 26, 60, 63, 84 pass to t = 12. Many partners, net 5: 2.0 at two steps.
- **Change of stepper: fair.** The three fail under both.
- Counts 3, 1, 0, 26 are right. *[minor]* 26 is a floor (13 looks); false failures were 65 at the coarse step, not "about fifty".
- **[limits]** Lines, programs, logs share one commit: "lines before the runs" can't be checked.

## (d) Not on the page
**Losses.** Exactness through c³ with one equation per birth forces this: carry the birth back along linear motion to each push. Where leg l becomes x with partner y, the push weighs exp(-(n_x + n_y - n_l) age). Other ways differ from c^5 on, or lose c³.
- **[decides] For n_l > n_x + n_y the weight grows without end.** If that path feeds the trio, no settled state exists, however weak the exchange [H]. One trio (-.3, 1.3, -1), losses 5, 1, 1, stirring 0, 3, 1: an energy goes negative at strength 1, .3, .1, .03 (t = 1.5, 2.4, 3.2, 4.1), though at .1 the true partners move by .4% [K].
- Nets of six [K]: losses .4 to 2, one of ten breaks (c = .3 and 1); one swirl at 25, one of ten even at c = .1. **All losses equal: none of 30.**
- **In its favour:** unbroken stirred runs miss by 1 to 4%.

**Swirl living on two others: not starved** [K]. At equal damping 1 to 22% too much.

**Slow ride that isn't uniform: passes** [K]. 2-D waves, large swirl at 1/2 and 1/4 of their wave, V² to 16: exchange by wave off by .02 to .13, as without it; Q0 .5 to .8 late.

## (e) Explanation: argued; the 80% is wrong
- **[decides]** Fresh nets, one strong swirl [K]:

| its share | fail, of 24 |
|---|---|
| .7 | 1 |
| .8 | 9 |
| .9; .95 | 16; 16 |

  From .9 up: **16 of 16 where it feeds both partners in one of its trios, 0 of 8 where not.** Two strong swirls also fail.
- "Without a brake": supported. A birth's rate holds the *sum* of past pushes [H].

## (f) Comparison: NOT enough
Twelve nets of six, many partners, median miss [K]:

| t | C | pairs, own two-time averages | Q0 | "all energies equal" |
|---|---|---|---|---|
| 1 | .022 | .038 | .033 | .595 |
| 2 | .049 | .075 | .217 | .308 |
| 4 | .054 | .048 | .445 | .085 |

- **[decides]** The page's t = 4 column shows little: a guess without physics gets .085, pairs equal C.
- Earlier C is somewhat ahead of pairs.

## (g) Choices and record
- *Missing:* pushes by total, not order; how losses enter; Gaussian start; zero means.
- *Record:* no page I read has it for trios. `DERIV_LRA_T.md` (A1, 8.6) uses the step for one swirl's answer, unsolved.
- *Print, from memory:* Kubo's and van Kampen's second cumulant, both faults known. Claim no novelty.

## (h) Wording
**May be said:** "Without losses, form C is right at weak exchange, blind to a uniform ride, and forgets at equal energies. It gives negative energies in 3 of 100 small nets (47 without fives) and 1 of 24 with many partners."
**May not:** that it beats pairs; anything on walls or shear.

**For the owner:** "This form forgets by itself and does much better than the last one. But it still gives impossible energies beside some very strong swirls and, when friction differs between swirls, sometimes even at weak exchange, so it isn't our equation."

**Lab book.** *Reasoning:* "exact for one frozen amplitude outside the trio". *What broke:* "a strong swirl that feeds both partners; share alone doesn't decide; unequal losses break it at weak exchange (judge)". *Outcome:* "at t = 4 'all equal' misses by .085, pairs by .048". **Blackboard:** drop "nearest so far"; add the fourth failure.

## Not checked
The other 91 nets, nine swirls, count 26 (logs only); shear in a net, walls, 3-D; pairs with losses; cost; print. Nothing refused. `verify_logs.py` can't take .txt. Programs: `my/`.
