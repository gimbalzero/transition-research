# First steady wall flow for the pair closure: a test design (Herlinde, 28 December 2026)
**GATE (Solveiga, [report](../../judge/push_first_wall_test_gate.md)): step 0, the twin run and step 1 CLEARED WITH CONDITIONS 1 to 7; steps 2 to 4 NOT CLEARED. Time step .01 is too coarse, the 1% control line and the noise demand don't hold.**
Paper and counts only; unjudged. Costs marked * are scaled from Adelind's timings, not measured.

## In plain words
Don't start with the steady program. Copies with random trio signs are the pair closure for many copies, keep their whole memory (no last age), and can be averaged over time. Run them beside the exact equations **on the same waves, motions, box and push**. Their gap is the closure's. How far the exact equations move when the net is refined is the net's.

**I expect a miss:** the model shear flow had 5 to 7.5% too much stress; the benchmark's floor is 0.5% in bulk speed. Steps 0 to 2 (about 40 core hours) are worth it. The rest must be earned.

## Setting
- **Flow:** plane channel, Re_tau 120, box pi x pi/2 (377 x 188 wall units). Not 109: nearer the edge of dying. Not 150: numbers from our box D there have been seen.
- **Guard:** "can't tell" beforehand. At 120 it stops bulk speeds of .51 to .53 and .59 to .60 of laminar. A stopped net gives no number.
- **Pairs:** `da^g_k/dt = L_k(U) a^g_k + (1/M) sum s A(k;p,q) a^a_p a^b_q`, `dU/dt = 1 - d<uv>/dy + nu U''`. **Exact:** M = 1, s = 1.
- **Nets:** 5x5, 7x7, 9x9 waves (shortest across: 94, 63, 47 wall units), 16+16 motions. **Fine exact:** 21x21, 24+24.

## 1. What is compared
- **Friction:** e = U_b(pairs)/U_b(exact, same net) - 1; friction is off by about -2e.
- **By height:** A = (1/2) int |y| |U'_pairs - U'_exact| dy / U_b, less its noise from half runs. Without noise A >= |e| exactly, so it shows faults that cancel in e.
- **Stress split:** no separate test. nu U' - <uv> = -y in both, so it says the same as U'.

**Blind prediction (rough, by hand):** e = -1 to -4% at 9x9, larger on 5x5: the known excess in stress lowers the slope 2.5 to 7.5% where swirls carry the stress, taken as half of U_b. Treating carrying as forgetting may push either way.

| Rival | Explains | Twin or control | If true |
|---|---|---|---|
| closure wrong (rings) | miss | M = 1, random signs | twin lies with pairs, not with exact |
| too few waves | both | three nets | abs(e) falls by a third or more from 7x7 to 9x9 |
| motions, step | both | 24+24; half step | e moves over .25% |
| box | both | twice the width | e moves over .5% |
| too few copies | both | M = 4, 8 (16 on 5x5) | e goes as 1/M |
| which solution | both | three starts | they settle apart |
| last age | neither | copies have none | matters in step 4 only |
| cancelling faults | agreement | A | e small, A large |
| friction can't tell closures apart | agreement | **must fail 1:** exact, swirl-on-swirl x 1.1. **Must fail 2:** copies, signs redrawn every .05 h/u_tau | either stays within 1%: test void |

Must fail 1 also translates e into "per cent of exchange strength".

## 2. Closure or coarse net?
- The net's own error, n = U_b(exact, net)/U_b(fine exact) - 1, is printed apart, never added to e.
- **Forbidden:** pairs on a coarse net against fine or published values. Two faults can cancel there.
- Published data come last, by somebody else, after e, A and n are pushed. They check the fine exact run and change no word.

## 3. Lines (judged and frozen before step 2)
SPEC: w = .5%, "near" = 1%. Ends = 2 s from time blocks + change at half step + change from M = 4 to 8; wanted <= .25%.

| Word | Condition |
|---|---|
| **Candidate** | at 9x9 abs(e) + ends <= .5%, A <= 1%, n <= 1%; e holds at 24+24 and twice the width, and moves <= .25% from 7x7; starts agree; both controls miss by over 1% |
| **Stop** | abs(e) - ends > 1% on 7x7 and 9x9, same sign, falling by less than a third; motions move it by less than a third; controls valid |
| **No decision** | all else, also a guard stop or dying in some starts |

- Candidate means "worth scoring on the plain low-speed rows", not final: the two choices and the high-speed argument stand.
- Stop means "not scored as a candidate". Pairs stay a yardstick with known errors.
- Dying counts against the closure only where the exact flow lives from all starts, watched as long.

## 4. Method and cost
| Way | Cost | Verdict |
|---|---|---|
| March | memory by count (last age 20, step .05): 5 GB at 5x5 and 8+8; 63 GB at 9x9 and 16+16 | cross-check on the smallest net |
| **Copies, averaged in time** | T = 400, M = 8, 16+16: 1.1, 4.8, 13.6 h* at 5x5, 7x7, 9x9 | **main road** |
| Steady loop from copies' averages | 9x9, 16+16: about 6 h* for 100 turns at last age 40, if it settles. On 2 pi x pi, 10x10: 30 turns 3.3 h at last age 4, about 28* at 40 | after copies; hold only the memory, solve gain and loss together (as in `fast-sum`, there with the mean held) |

Copies can be split in time over cores, each part with its own settling time.

| Step | What | Core hours* | Stop |
|---|---|---|---|
| 0 | Adelind's saved Re_tau 90 runs: scatter and 1/M trend only; ratio to the true flow stays sealed | 1 | ends of .25% need over 200 h: redesign |
| 1 | Exact only: three nets, 24+24, twice the width, fine; three starts; must fail 1 | 10 to 15 | dies on 7x7 or 9x9, or control within 1%: end |
| | **Judge freezes lines, hashes, lengths** | | |
| 2 | 5x5 (M 4, 8, 16), 7x7 (M 4, 8); starts, half step, twin, must fail 2 | 25 | control within 1%: void, end. abs(e) - ends > 3% on both, not falling: "likely stop", step 4 dropped |
| 3 | 9x9 at M 4, 8; 7x7 at 24+24 | 27 | "Stop" reached: end |
| 4 | If Candidate is still possible: 9x9 at 24+24 (M = 4); twice the width; steady loop at 9x9, last age 20 and 40, against copies within .5% | 45 to 65 | loop unsettled after 100 turns: "no steady solve"; the copies' word stands |
| 5 | Published data against fine exact | 0 | |

About 65 to a stop, 110 to 135 to a candidate; every run under 30.

## 5. Is it worth it?
- **A pass** teaches little for the final equation: low-speed friction forgives known faults, or they cancel.
- **A miss** alone teaches little too. *Where in height* it sits, and whether the twin shares it, is new: it shows where rings matter between walls.
- **Cheaper and better:** exact against its own random-sign twin (M = 1) on 7x7 and 9x9, by height: about 5 h*, no closure needed. I would do it first and publish it whatever follows.
- **Not worth it now:** a steady solve on the 2 pi x pi net. Its loop isn't shown to settle.

## Left open
- Whether long times and many copies can be taken in either order (only the small march tests it).
- More waves: in the model flow the miss hadn't faded at 192; 9x9 has 40.
- Other speeds: the rows lie elsewhere, so a pass is no forecast for them.

## Seen
- By accident: bulk speeds of truncated exact runs at Re_tau 60 in the committed `exact_march.log.txt` (Wulfhild's branch); not used. The coordinator should decide whether to blank it.
- Standard-model errors quoted in SPEC section 9; pages and judge reports named in the task. Guard scan and counts: `count.py`, `g.py` here.
- No pair or exact number at Re_tau 120.
