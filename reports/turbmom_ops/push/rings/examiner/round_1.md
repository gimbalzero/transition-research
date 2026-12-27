# Round 1: Drusilla's test of F1, F2 and F3 (26 December, commit 447c0e0)
The examiner's report with its words and numbers; the lead left out only file paths and build lines, and added the last section. Lines: `../lines.md`, unchanged. Forms: `../inventor/`. Logs and programs: `round_1_CLOSED/` (closed to whoever repairs a form: they show the exact gaps).

**Answer.** (1) **F1: form dead.** It loses too much: hands down 23% too little at half memory, 33% at a third (medians); worse than the squares-only bar on 44 of 58 and 47 of 57 nets. (2) **F2: form dead.** In the hand-down h its ring term cancels at first order, and it is about 37 to 40% off. (3) **F3: form dead on one line only, and narrowly:** its chosen clock ratio g. It beats the bar on 57 of 58 and 54 of 57 nets and on all 6 larger nets. (4) **Ideas:** C1 parked (missing: a derivation of g, and a rule in time). C2 parked (one form tested, core not tested directly). C3 skipped as told. No line was changed.

## Controls (stored 09:21 UTC, before any form's word): all good
| Line | Must fail | Must hold |
|---|---|---|
| A, E | Edwards: error equals d on all counted nets | new random runs, half the step, other seeds: W median 0.0008; 6 of 6 larger nets |
| A0 | turned sign: ratio -1 by construction | linear program, 60 nets: 0.976 to 1.002 |
| B1 | Ogura: negative energy in 535 of 2200 tries | fixed memory: none in 2200 tries and 20 walks |
| B2, C2 | feeding 10% too small: shift 1.0, floor broken | 1e-14 |
| C1 | feeding dropped: 2.4 | 4e-16 |
| D1 | Edwards: h moves by up to 2.0 in ln | 2e-14; exact random run moves at most 0.18% |
| G1 | cut set against itself | exact answer below it |

**The bar** is direct interaction at both strengths (W median 0.090 and 0.115; Edwards 0.146 and 0.153). A shorter step moves it by at most 0.0024.

## Form against line
"1/2; 1/3" are the two strengths. Counted nets: 35; 40. Settled nets: 58; 57.

| Line | F1 | F2 | F3 |
|---|---|---|---|
| A0 ratio to algebra | 1.000 to 1.001: **pass** | 0.0000 on all 60: **kill** | 0.999 to 1.000: **pass** |
| A1 sign right | 34/35; 38/40: **pass** | 21/35; 25/40: **kill** | 34/35; 39/40: **pass** |
| A2 error at most d/2 | 49%; 53% | 14%; 15% | 69%; 60% |
| A2 error at least d | 34%; 33%: **between** | 49%; 42%: **between** (one net short of a kill at 1/2) | 9%; 5%: **between** |
| A3 W < d/2 | 6; 1 nets | 0; 0 | 14; 22 nets (24%, 39%) |
| A3 not below bar | 44/58; 47/57: **kill** | 58/58; 57/57: **kill** | 1/58; 3/57: **between** ("better than the forms tried; sign not shown to be the reason") |
| **W median** | **0.237; 0.356** | **0.368; 0.402** | **0.028; 0.043** |
| **W 90% mark** | **0.393; 0.591** | **0.625; 0.664** | **0.113; 0.139** |
| B1 possible averages | energies: none negative. Four-swirl averages impossible in 24 of 1596 steady states: **kill** | none in 2200 tries (330 not finished) and 20 walks, proof on the card: **pass** | steady: none in 1477. In time: see below. **No decision** |
| B2 floor | **pass** | **pass** | **pass** |
| C1 energy | 4e-16: **pass** | 3e-15: **pass** | 4e-16: **pass** |
| C2 rest states | 1e-16: **pass** | 1e-16: **pass** | 1e-16: **pass** |
| D1 slow swirl | 1e-13: **pass** | 1e-13: **pass** (given stirrers never act on a trio in it) | 2e-11: **pass** |
| E1 below bar, of 6 | 0; 0: **kill** | 0; 0: **kill** | 6; 6: **pass** (W 0.005 to 0.036) |
| E2 at 1/2 | no decision (2 counted) | no decision | no decision |
| E2 at 1/3 | 2 of 3 fail (one wrong sign, one error twice d): **kill** | 3 of 3: **pass** | 3 of 3, errors 0.19, 0.33, 0.80 of d: **pass** |
| E3 larger over six | 1.01; 1.10: **pass** | 1.04; 1.06: **pass** | 0.42; 0.51: **pass** |
| F1-line, units, labels | 1e-15: **pass** | 1e-15 | 1e-14 |
| F1-line, choice moved by 1.5 | none on a net: **pass** | the 1/3: over d/2 on 0 or 1 net: **no kill** | g: 18 of 35; 22 of 40, both up and down: **kill** |
| G1 plain cut set | counts 10 numbers: below it on 98%; 61%. Counts 25: 10%; 0%. **No decision** | 7%; 18%: **kill** | 10 numbers: 100%; 100%. 25: 76%; 82%. **Pass** |
| G2 fluid | **parked, too dear** | same | same |

G2 rests on the card's own count (1e4 core hours for one application against 30), not recounted. *Side remark:* F1 without its completion equals the plain degree-4 cut set digit for digit and is closer to exact than F1 (W median 0.178; 0.308): the completion that buys the proof costs accuracy.

## What killed each form, and what it reaches
**F1.** A3, E1 and E2 fail for one reason: h too low, more so with stronger pushing. *Assumption that broke:* four-swirl states die only by the outside loss. F3 differs in nothing else and removes most of the miss. *B1:* its steady four-swirl averages give a correlation above 1 (worst: squared average minus bound = 2.78 in scaled units; the author's script gives the same), at strong, lopsided pushing, never on the marked nets. The author's check looked at T² only, and that bound holds; the card says these averages are not proved. Reaches the form. Worth another look if the loss of four-swirl states is derived.
**F2.** *Assumption that broke:* the even split (minus beta/3). With two feeding levels h is proportional to the sum of beta_t r_t at first order, and the split that protects the proof is exactly what makes the ring terms cancel in that sum. Reaches the form. Worth another look if a split keeps the proof without that cancelling.
**F3.** Killed only because g is a choice. Moving g by 1.5 moves ln h by about 0.035 in the median. *Margin:* 18 of 35 against a line of 17.5, 22 of 40 against 20; errors of the exact answers can't change it, another draw of nets could; counting the less moved twin it is 17 of 35 and 20 of 40. The card itself lists "no outside number: no" for F3. Reaches the form, not the claim. Worth another look if g is derived. *B1, why no decision:* no equation in time. Run in time by the card's lemma (T slaved to E), T² or a four-swirl average breaks its bound often (T² in 201 of 992 runs, fed, without an emptied swirl); in steady state nothing breaks. "I gave this word after seeing the numbers. Whoever counts the lemma's time rule as part of the form should read B1 as a kill." It couldn't pass anyway: no proof that the clock exists.

## The card's predictions
| Prediction | Came true? |
|---|---|
| F1: h below exact in both twins; further below when pushing is stronger | yes: 97%; 100% of nets; yes, 100% |
| F3: h above F1; nearer to exact than F1 at 1/3 | yes, 100%; yes, 88% |
| F2: h above exact on nearly all nets | yes, 100% |
| Own kill of F1 (wrong twin order at half memory, or worse than squares-only) | **triggered**, both |
| Own kill of F3 (worse than F1 at strong pushing) | not at 1/3; **yes on 5 of 8 nets** at 10 scales with one swirl fed |
| Script does what the card says | yes: own program from the card agrees to 1e-9 on all three |

## The claimed reason (no lifetime from inside)
*For it:* F1's only clock is the outside loss, and its miss grows with pushing; a clock from inside mends much of that, and it needed a number. *Not tested:* these nets always have given losses, so losses going to zero wasn't reached. *Caution:* h depends weakly on g here, so these nets hardly measure g.

## What surprised the examiner
- **How good F3 is:** 2.8% and 4.3% in the median with g = 1, and 1.2% and 2.2% on the larger nets. It gets better with more rings.
- **How that fades** (side check, no line uses it): on the 8 nets at 10 scales with one swirl fed, F3's median W is 0.38, against 0.28 for F1 and 0.35 for direct interaction (7 nets). F3 is mostly too high there. A cascade could look more like this than like the marked nets.
- F1's twin gap is right in sign and mostly too large, while its level is far off. F2 loses its branch from c = 0 on half of the strong nets, also in the author's script. An emptied, unfed swirl never refills from exactly zero in F1; in F3 it does.

## Not checked, and changes on the way
- F3's second choice (even sharing among trios). Whether the clock is unique: in 86 of 2200 time runs the iteration didn't settle; of 12 looked at, heavy damping solved 5. Bounds on F2's four-swirl averages. F2's 330 and F3's 103 unfinished runs. C2's core against exact four-swirl averages. Anything in a fluid; the card's papers; C3.
- Changes to programs, not to lines: a gap below 1e-7 counts as blind, and horizon and call limit of the search (both before any form ran); F3's clock set to zero where all trios on a state have zero average, 0/0 on the card (after the A lines; the author's script agrees on 40 marked solves).
- **For a repair:** seeds 2001 to 2060 and the six larger nets are used up as unseen nets.

## Checked by the lead
- Recount of A1, A2, W for all three forms with the author's own script on the stored exact answers (`lead_recount.py.txt`): the same counts on every one of the six rows. Medians of W agree within 0.002; the 90% marks differ (F1 0.35 and 0.57 here, F3 0.11 and 0.14), most likely by how the mark is read off 57 or 58 nets; no line uses them.
- F2's vanishing ring term, nets 2001 to 2003 at weak pushing: the twin gap in h falls to zero over c², while the gaps in the single energies stay, at about half their size in F1. So the card's gaps were in the energies, and both statements hold.
- **After the judge (26 December):** every count above was reproduced by a second person, but the word for F3 on possible averages (B1) is a **kill**, not "no decision": the lines run the form in time and count T² above its bound. So F3 is dead on two lines, not on one (`../../../judge/push_rings_derivation.md`, claim 2).
