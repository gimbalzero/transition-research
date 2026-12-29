# The kit on the record's forms (Alruna, 29 December 2026)
One hand, unjudged. Lines: [design.md](design.md), pushed before any run. Seeds: the kit's own (offset 0), not the record's nets. Full runs stop at the first failure; `--only` runs are one check alone. Logs in `logs/`, every attempt in `attempts.log.txt`.

| Form | First failure (expected) | What was seen |
|---|---|---|
| exact | none through 5 (none) | check 6: see below |
| pairs | **1b** (1b) | first correction off by 25%. Alone: **4a** fails (R moves 1.6% under a ride as strong as the swirls); **6** fails (miss 8.3% as in the record; the ride raises the stress 156%, record 2.55 times) |
| rival 7 | **1a** (1a) | fed waves run away; with every wave stirred the same plug matches the exact leading order to .02% |
| rival 10 = Q0 | **2** (2) | 1 passes; first net negative (-.005 at t = 4, both steps). Alone: 3 passes; 4a passes (moves 4e-12); **4b fails**, not in the record |
| form Q | **3a** (3a) | no settled answer at loss 125 on one of three nets (its memory has none there). 2 is "can't tell": no time form, and 20 of 40 settled nets without answer, none negative |
| form B | **1b** (1b) | first correction off by 7% (14% on a second seed set) |
| form C (added) | **1z** | see below |
| hand-made (added) | **3c** | see below |

**Rival 10 and the slow ride (4b).** With the ride, its exchange changes by .91 of the no-ride size; the draws give 1.12 (19% apart, line 15%). The difference is there before any exchange between swirls: with a wave of size a quarter of theirs carrying them, rival 10 leaves .74 and 1.05 in two swirls' waves where the exact flow leaves .51 and .77 (from 1.0 and 1.4). Its closure treats the carrying wave as one more swirl and cuts there. A uniform ride cancels exactly, so this did not show before. One net, sidebands cut at one step of the wave: a hint.

## The coordinator's additions (lines written and pushed before running: design.md, last section)
| Addition | Result |
|---|---|
| **1z**, one trio with losses 5, 1, 1, before every net | form C fails it (an energy negative at t = 1.5, strength 1, the judge's time). Exact, pairs, rival 10 and form Q pass at all four strengths. Form B and rival 7 can't run it, and still fail 1 where they did |
| **table of averages** in check 2 | exact passes on all 140 nets. Rival 10's first net: the table breaks at t = 1.4, its energy at t = 4.0. Form Q supplies none |
| **3c**, one swirl fed by 5 pairs of pushers | the hand-made form fails (5 times too much: off by 4.0); exact passes. It is a formula on that one net, so it tests the check only |
| guess and pairs beside each miss | printed at 1z, 1a, 1b, 3a, 3b, 3c; `none` where the pair program has no answer (lasting pushers). At 4b and 6 an equal-energy guess hands over and carries nothing; pairs' 6 figures are the stored 8 to 12% |

With its first version my table line failed the exact draws on a net where one swirl never moves (it is left out of the table now). That was my slip, not a moved line.

## Where the kit is weak
- **4a** barely tells: the exact draws move up to .9% against the 1% line, and pairs only 1.6% on this small net (2.6 times on the flow). A sound form computes no random numbers there, so it moves by rounding; the thin margin is the draws'.
- **4b** has no recorded fault to prove itself on, and its line is wide by choice.
- **2** stops at its first negative net, so it doesn't say how many fail.
- Draws report no trio averages: "trios not reported" for them.
- A plug's solver counts: `none` fails 1 and 3.
- Rival 7 is tried on one wave net at check 1; on the six-swirl nets it isn't defined.

## Times on 4 cores (some runs shared the machine)
| Form | Ran to | Seconds |
|---|---|---|
| rival 7, form B | 1 | 1, 6 |
| rival 10 | 2 | 41 |
| pairs | 1 | 48 |
| form Q | 3 | 407 |
| exact | 5, first time, draws included | 581 |
| rival 10, check 4 alone | 4 | 561 |

**The aim of a few minutes for checks 1 to 5 is met only for forms that fail early.** A form with fours on 20 modes spends about ten minutes in 4b.

## Check 6, the exact answer
