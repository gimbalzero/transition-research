# Rings computed: what it takes to carry the sign (Gwendolyn, 26 December)
**Answer.**
1. **The sign of rings can be carried,** with energy kept exactly. In the forms tried, it took the states of four swirls. Energies are provably positive for F1 and F4 if every swirl is fed and has a loss. Large slow swirls do no harm in F1 and F3; for F4 the test gave no decision (h moves by at most 0.04%). The sign was right on 91 to 100% of the counted nets (F1, F3, F4).
2. **No form passes.** Four were tested against lines fixed before; all are dead. The one that comes nearest (F3) is 3 to 5% off in the median on nets of six swirls (nine nets in ten are within 0.08 to 0.14 in ln) and better still on larger ones, but it holds a chosen number.
3. **It stops at the lifetime of the four-swirl states.** Viscosity alone is far too slow: 21 to 28% too little is handed down (F1, first set). We didn't get a lifetime without choosing something; that isn't a proof that none can come from inside. In F3 it was a chosen number, in F4 a sentence that holds one.
4. **In time, every form with four-swirl states that was run gives impossible averages,** though energies stay positive. In steady states none were found for F3 (1477) and F4 (1521); 103 and 171 runs weren't finished.
5. **Cost:** counted, not timed, by the author: far above the mark for a wall at Re_tau 180. Even a form that passed would be parked for that.

*Labels.* Round 1 TESTED and its deaths and counts JUDGED (`../../judge/push_rings_derivation.md`; the set of claims as first put was found unsound and is corrected in `claims.md`). Round 2 TESTED and audited: upheld with limits, its corrections entered here (`judge/push_rings_round_2_audit.md` on the session branch). All of it is about small made-up nets: no wall, no shear, no cascade.

## The forms
The net: dx_a/dt = c sum_t A^t_a x_b x_c - n_a x_a + noise(2 n_a F_a). Every form uses the exact balance n_a (E_a - F_a) = c sum_t A^t_a T_t and an equation for T (`inventor/card.md`, `inventor/answer.md`).

| Form | Where the lifetime of four-swirl states comes from | Killed by |
|---|---|---|
| F1 | their own outside losses, no number | hands down too little: median ln error -0.23 (-0.33), so 21% (28%); many rings; impossible four-swirl averages at strong, lopsided pushing |
| F2 | no four-swirl states: energies and trios only, least told | sign lost in the hand-down; 37 to 40% off |
| F3 | four swirls forget as fast as the trios around them: ratio g = 1, chosen | the chosen ratio, at the edge of the line; impossible averages in time |
| F4 | "the step from four to five swirls is like the step from three to four" | many rings, no better than the bar on 3 of 6 nets at 1/3, the narrowest count that kills (5 to 6% too high there, 9 to 10% on six swirls); impossible averages in time, in passing |

## Numbers
W is the larger of the two errors in ln(hand-down) over the twins. Strengths: memory at 1/2; 1/3 of its weak value. "Bar": the better of two forms that see only squares (direct interaction).

| | F1 | F3 | F4 | Bar |
|---|---|---|---|---|
| Median W, nets 2001 to 2060 | 0.237; 0.356 | 0.028; 0.043 | not run by the examiner | 0.090; 0.115 |
| Median W, new nets 2061 to 2120 | 0.249; 0.378 | 0.025; 0.047 | 0.070; 0.099 | 0.106; 0.117 |
| 90% mark of W, first set; new set (1/2 and 1/3 each) | 0.393, 0.591; 0.455, 0.631 | 0.113, 0.139; 0.084, 0.106 | -; 0.148, 0.187 | 0.190, 0.227; 0.166, 0.257 |
| Sign right, new nets | 25/26; 30/33 | 25/26; 31/33 | 26/26; 33/33 | blind |
| Twin gap within half, new nets | 6/26; 11/33 | 17/26; 17/33 | 23/26; 28/33 | none |
| Larger nets better than the bar, new | 0; 0 of 6 | 6; 6 of 6 | 4; 3 of 6 | - |
| Pushed 10 times the scale, one swirl fed, 8 nets, median W: first set; new set | 0.28; 0.31 | 0.38; 0.21 | -; 0.20 | 0.35; 0.18 |

- **The last row: no clear gain over seeing only squares.** Its medians compare different nets, since the bar has no answer on 3 of the 16. On the 13 where it has one, F3 is better on 6. Single nets miss by up to 0.6 in ln (F3, F4) and 0.7 (F1). No line was set. Whether a fluid looks like this isn't known.
- **F3's kill on its ratio isn't firm.** Over both sets: 28 of 61 nets at 1/2 (no kill), 39 of 73 at 1/3 (kill). Its kill in time doesn't depend on that.
- **Sign and level are two problems.** F4 gets the twins' difference nearly right and the level wrong; F3 the other way round.

## Why the known relatives fail, in these terms
- Dropping the fourth-order rest leaves trios that forget by their outside losses only. Our control of that kind gave negative energies in 535 of 2200 tries. Cutting one step later moves the same gap to the four-swirl states. F1 is that cut, repaired so that energies are provably positive; the repair costs accuracy.
- Seeing only squares misses the sign, whatever the lifetime.
- A cut that carries four-swirl states has to end the ladder there, and in our forms the end needed a lifetime (F2, without them, ends without one). In a simplified ladder (one number per rung) the numbers a form carries leave it between two limits, which open to zero and infinity as losses vanish. That isn't a proof that nothing inside can fix it, and the exact net often lies outside those limits.

## What we got wrong on the way
- The inventor's general reason ("same-time averages can't forget by themselves"), and its narrower repair ("nothing inside chooses the direction"), are both false. The judge built a counterexample.
- We called F3 dead on one line only. It is two.
- With spins, strong pushing doesn't lead to equal energies, since helicity is conserved too. F4 goes to E = 1/(p + q m). The exact net needn't: on one net it is up to 30% away at 1000 scales. Any argument that ends in equal energies should be checked for this. (We first wrote the formula down for the exact net as well; the audit corrected it.)
- The "settled" check of the earlier linear program can be fooled; its table for nets 1 to 40 has been redone elsewhere.

## What stays open
- **The missing piece:** the loss of four-swirl states, derived together with their rule in time. If both came out of one derivation, the idea is worth another look. It is parked, not refuted.
- How a ring form behaves at strong pushing, on nets made for that question and with a line set first.
- Not tested: averages at two times; the inventor's third idea (many coupled copies); any fluid. The published literature was searched only by the inventor and by abstracts; no claim of novelty.

## How it was done, and its limits
- Cordula made the forms, Drusilla wrote the lines and tested, Ephraim judged, I briefed and checked. Lines were fixed at 04:58 UTC, before any new exact answer. F4 was fixed before its nets were solved.
- That the examiner saw no form before changing to random runs for all exact answers is their statement and mine; no file can show it. With the lines as first written no word changes (judge).
- Checked twice: exact answers by a second route; F1 to F4 by a second program; counts by the lead and by the judge (round 1) and the auditor (round 2, with their own programs). Not checked: whether steady states are unique, 171 unfinished runs of F4 in time, F3's even sharing, the cost.
- Pages: `lines.md`, `claims.md`, `examiner/round_1.md`, `examiner/round_2.md`.
