# The kit on the record's forms (Alruna, 29 December 2026)
The kit was judged and cleared with conditions (`judge/push_test_kit_gate.md`); this page is rerun after them, and the changes are unjudged. Lines: [design.md](design.md), pushed before any run. Seeds: the kit's own (offset 0). Full runs stop at the first **fail**; a `warn` lets the kit go on. `--only` runs are one check alone. Check 6 is not run in a full run. Logs in `logs/`, every attempt in `attempts.log.txt`.

| Form | Stopped at | Warned / can't tell | What was seen |
|---|---|---|---|
| exact | **not stopped** (none expected) | none / none | checks 1 to 5 pass; 6 passes, run alone (below) |
| pairs | **1b** (1b) | none / none | first correction off by 25%, at smaller exchange too. Alone: 4a fails (R moves 1.6% under a ride); 6 (run before check 6 was closed): miss 8.3% as in the record, the ride raises the stress 156%, record 2.55 times |
| rival 7 | **1a** (1a) | none / 1 | its march on fed waves runs off into negative energies (-.5 of the largest); with every wave stirred the same plug matches the exact leading order to .02% |
| rival 10 = Q0 | **2** (2) | none / none | first net: energy negative (-.005 at t = 4), its table at t = 1.4. Alone: 3 passes; 4a passes (moves 4e-12); **4b warns** |
| form Q | **not stopped** (3a) | 2, 3 / 1, 2, 4 | the record's fault, no settled answer at loss 125 on one of three nets, **now only warns**. 20 of 40 settled nets unanswered. Check 5 passes |
| form B | **1b** (1b) | none / 1 | first correction off by 7% (14% on a second seed set) |
| form C (added) | **1z** (1z) | none / none | energy negative at t = 1.5, strength 1 |
| hand-made (added) | **3c** (3c) | none / 1, 2, 3 | 5 times too much (off by 4.0) |

**Under the gate's rules the kit no longer stops form Q:** its recorded fault is "no answer", which the kit only warns of. **Form Q stays out by its earlier judged record** (`judge/push_rival_whole_trio_derivation.md`: the judge's own program found no answer on own nets, 34 of 40 at loss 125).

**Rival 10 and the slow ride (4b).** The fault is real: with no exchange between swirls, a slow carrying wave leaves .74 in a swirl's wave under rival 10 where the exact flow leaves .51, because its closure treats the carrying wave as one more swirl. The check's own figure is not to be cited: the judge found the exact ratio it reads is 1.09 with side waves at one step of the wave (as here), .57 at two and .50 at three. 4b only warns.

## The coordinator's additions (lines written and pushed before running)
- **1z** (one trio, losses 5, 1, 1): form C fails it; exact, pairs, rival 10 and form Q pass at all four strengths; form B and rival 7 can't run it.
- **Table of averages:** exact passes on all 140 nets; rival 10's breaks before its energy does; form Q supplies none. It only warns.
- **3c** (five pairs of pushers): the hand-made form fails; exact and form Q pass. The hand-made plug is a formula on that one net, so it tests the check only.
- Guess and pairs are printed beside misses, for scale only.

## The gate's conditions
1. **Helper mended.** It had two faults, not one: it left out pair averages that only the exchange makes, and trio averages among modes with no coupling of their own. With both mended, rival 10 at 1a on the wave net through it is off by 7e-6, the judge's figure.
2. **Energy line** back at -.001 beside the table; the table's cut and -9 rule are in the design.
3. **May-stop and may-warn** are in each check's heading and in `howto.md`.
4. **No pass** while a net is unanswered.
5. In `howto.md`, with `--smaller` for 1b.

## Where the kit is weak
- **4a** barely tells: the exact draws move up to .9% against the 1% line, and pairs only 1.6% on this small net (2.6 times on the flow). A sound form computes no random numbers there, so it moves by rounding; the thin margin is the draws'.
- **4b** has no recorded fault to prove itself on, and its line is wide by choice.
- **2** stops at its first negative net, so it doesn't say how many fail.
- Draws report no trio averages: "trios not reported" for them.
- A plug's solver counts: `none` only warns (checks 1 and 3 included).
- Rival 7 is tried on one wave net at check 1; on the six-swirl nets it isn't defined.

## Times on 4 cores (some runs shared the machine with the check 6 draws)
| Form | Ran to | Seconds |
|---|---|---|
| form C, hand-made, rival 7, form B | 1 or 3 | under 5 |
| rival 10 | 2 | 35 |
| pairs | 1 | none / none |
| exact | 5, stored answers | none / none |
| form Q | 5 | 2, 3 / 1, 2, 4 |
| rival 10, check 4 alone | 4 | 483 |

**The aim of a few minutes for checks 1 to 5 is met only for forms that stop early.** Check 4 takes 8 to 22 minutes.

## Check 6, the exact answer
**It passes** with six pieces of 20 000 a seed set (the number fixed before the long run; `logs/proof_exact_check6.log.txt`). The ride moves the stress by at most .35%, draws' 2s .35 to .51%, against the 1% line. With one piece a set it was "can't tell".
U .00005 now has its own draws without ride: .703 to .704, .8 to .9% above the unstirred value it had borrowed (the judge saw this). That only enters the line "further from the draws than pairs", where pairs are 11.6% off.
Check 6 only warns and runs only when asked (`--only 6`). The long run and its opening are unjudged.
