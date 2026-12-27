# Form 1c's exchange on one true flow between walls (Aurelio, 26 December 2026)
> **Audits (Thibault, `judge/push_exact_check_box_D_audit.md`, 1eb77cc, and `.._box_C_audit.md`, 9a4a3a7, on the coordinator's branch): all six words upheld with limits**; their wordings bind.
> **D: no longer provisional** by the audit's own list (the coordinator, 27 December): Marguerita repeated the words on another machine, bit for bit (b941598), and A's extended marks are read. **C: no longer provisional** (the coordinator, 27 December): Wolfram repeated box, sums, forms and words on another machine, bit for bit ([page](repeat_c/page.md)); the audit's limits stay. Box A to t = 210 (truth library, 7598d08): M1, M2, M5, M6 pass, M3 fails at y+ 5, M4 undecided at y+ 5; A is settled, not converged.
> Plan: `plan.md`. Amendment: `amendment_F.md`. Numbers: `logs/D_word.log`, `logs/C_word.log`.

**The answer in five lines**
1. Given the true averages of the flow in box D, form 1c's exchange **misses** on energy by wave (Q1) and on energy by wave and height (Q2).
2. On what feeds -uv (Q3) it **isn't shown wrong**, which means undecided at the line: a difference is known, not that it is larger than the line. **My main prediction, a miss on Q3, failed.**
3. So D's averages aren't a steady state of form 1c on D's waves.
4. Every check in the plan holds, among them two known answers, one "right" and one "wrong".
5. The same test on the flow in box C gives the same three words; neither confirms the other. There too the main prediction failed. All this is about the flows in D and C only. It says nothing of a channel, of the form's own solution, or of which part of the form is at fault.

## The words, box D
N_f is the form's exchange, N_x the exact one. r = sum(N_f N_x)/sum(N_x²), d = sum abs(N_f - N_x)/sum abs(N_x). Half intervals: 95% noise, its shift and the numerics, all added.

| Question | r | d | Word |
|---|---|---|---|
| Q1 waves | 1.267 +- 0.038 | 0.505 +- 0.087 | **misses here**, line crossed: d |
| Q2 waves and heights | 1.501 +- 0.069 | 0.634 +- 0.072 | **misses here**, lines crossed: r and d |
| Q3 feeds uv | 1.086 +- 0.039 | 0.251 +- 0.036 | **not shown wrong here** |
| whole matrix, no line | 1.378 +- 0.070 | 0.662 +- 0.105 | none |

*What may be said (the audit's sentences; its half intervals add the rounded parts, so a last digit can differ from the table):*
- "Given the true averages of the flow in D, form 1c's exchange misses on energy by wave: r = 1.267 +- 0.037, d = 0.505 +- 0.088, line crossed: d."
- "In the flow in D it misses on energy by wave and height: r = 1.501 +- 0.069, d = 0.634 +- 0.073, both lines crossed. So the averages of the flow in D aren't a steady state of form 1c on D's waves."
- "On what feeds -uv it isn't shown wrong for the flow in D: r = 1.086 +- 0.039, d = 0.251 +- 0.036, on the line. A difference is known. This isn't support."
- "In the flow in D, at y+ 10-30, the form takes more from the streaks and gives more to the longest swirls than the exact exchange does."

*Not to be said:* that the form gets the momentum right or passes Q3; that it misses by more than twice; that the cap, the fading or another part causes the miss; anything without "the flow in D".

**From a miss to "not a steady state".** The lines use the triples N_x, without the wobble of the plane average. A steady state of form 1c, which has only the mean U, needs N_f = X, X = -(L[U] R + R L[U]^H) = N_x + W, W the wobble's part. With sums of absolute values and w = sum abs(W)/sum abs(N_x):

    sum abs(N_f - X) >= sum abs(N_f - N_x) - sum abs(W),   sum abs(X) <= (1 + w) sum abs(N_x)   ->   d against X  >=  (d - w)/(1 + w)

Q1: (0.505 - 0.059)/1.059 = 0.42, Q2: (0.634 - 0.079)/1.079 = 0.51; with the form's error bars taken off, 0.34 and 0.45. Not zero, so it isn't a steady state. For Q3 the same bound leaves d anywhere from 0.15 to 0.38 before error bars.

**Beside every number here**
- "One box at one resolution, without marks of its own: not known whether its averages are converged. The program's main box A: M1, M2, M5 pass; M4 undecided at y+ 5; M3 fails at y+ 5 and is undecided there and at y+ 15; not settled at y+ 5."
- "D (C) is a flow of its own, one resolution, not known whether converged. Against A: rms v and w at y+ 5 -17% and -14% (C: -9% and -7%), rms u in the middle -12% (C: +5%); box and grid both differ, the cause isn't separated. Neither a miss, nor its size, nor the height where it sits carries over to A or to a channel."
- *Since the first of these was written*, D and C have passed the drift test, the stress line and the budgets within 1% (truth library, `howto.md`).
- *If M1, M2 or M4 of A had failed after its extension, all words here would be pending.* None did; M4 is undecided, which isn't a pass.
- *The wobble of the plane average* is left out of both sides. The exact exchange with it, held against the one without it, gives r 1.087, 1.088, 1.109 and d 0.059, 0.079, 0.092 (Q1, Q2, Q3).

## The words, box C
The judge's sentences (2 pi x pi, Re_tau 150, at C's own resolution; `logs/C_word.log`). The labels above stand beside these numbers too.
- "Given the true averages of the flow in C, form 1c's exchange misses on energy by wave: r = 1.297 +- 0.039, d = 0.404 +- 0.034. The word rests on d; r passes its line by 0.008 only."
- "In the flow in C it misses on energy by wave and height: r = 1.459 +- 0.048, d = 0.541 +- 0.033, both lines crossed. So C's averages aren't a steady state of form 1c on C's waves."
- "On what feeds -uv it isn't shown wrong for the flow in C: r = 0.978 +- 0.020, d = 0.180 +- 0.016. d shows a difference, smaller than the line. This isn't support." **The main prediction, a miss on Q3 with r above 1.25, failed here too.**
- "The same test, made in each of the two flows against its own exact exchange, gives the same three words. Neither confirms the other."
- "In each of the two flows, at y+ 10-30, the form takes more from the streaks and gives more to the longest swirls than that flow's exact exchange does. This was seen after the fact, and the classes hold different waves in the two boxes."

Whole matrix, no line: r 1.343 +- 0.047, d 0.535 +- 0.055. E1 to E6 hold: E1 r within 0.002 of 1, d at most 0.018; E2 r 0.97 to 0.99, d at most 0.073; E3 "misses" on all three; E4 at most 0.005; E5 4e-9, none, 0.000; E6 1664 (kx), 2783 (kz). Wobble: r 1.020, 1.020, 1.023, d 0.019, 0.026, 0.023. The step above gives d against X of at least 0.38 (Q1) and 0.50 (Q2), 0.34 and 0.47 with the error bars taken off. The error bars are about 10% small if the flow's memory is 9 time units (the judge).

## The checks, box D
| Check | Result |
|---|---|
| E1 two routes to the exact exchange | r within 0.004 of 1, d at most 0.015: holds |
| E2 known answer "right": one half of the time against the other | r 0.97 to 1.04, d at most 0.079: holds |
| E3 known answer "wrong": no trios with a streak | reads "misses" on all three: holds |
| E4 modes, ages, border | largest change 0.008: holds |
| E5 energy made; cap maps; last ages | 4e-8 of what is moved; none uncertified; 0.000: holds |
| E6 fall of the energy to the last wave | 7876 (kx), 38343 (kz): holds |

## Where it misses, box D
Energy handed to a class, in per cent of the sum of all sizes: exact / form / interval of the difference.

| Class | y+ 0-10 | 10-30 | 30-60 | 60-150 |
|---|---|---|---|---|
| streaks, kx = 0 | -1.2 / 4.2 / 0.8 | -33.7 / -49.0 / 1.1 | -10.0 / -8.1 / 1.8 | -2.5 / -2.3 / 0.4 |
| k 0 to 8 | 2.5 / 4.1 / 0.3 | 7.0 / 18.9 / 1.3 | 2.8 / 7.4 / 0.9 | 0.4 / -2.8 / 0.3 |
| k 8 to 16 | 1.2 / 2.6 / 0.2 | -2.6 / -4.4 / 1.2 | 1.8 / -1.3 / 0.7 | 5.1 / 2.1 / 0.4 |
| k 16 to 32 | -0.2 / 0.0 / 0.1 | 4.3 / 3.5 / 0.8 | 7.7 / 8.3 / 0.5 | 7.0 / 8.2 / 0.2 |
| k above 32 | 0.2 / 0.2 / 0.0 | 3.9 / 3.6 / 0.1 | 3.8 / 3.4 / 0.1 | 2.0 / 1.6 / 0.1 |

k is a wave number: "k 0 to 8" holds the longest swirls. The difference exceeds its interval in 19 of 20 cells, which says less than it seems: these intervals leave out shift, border, modes and wobble, the cells depend on each other, and four are thin (streaks 30-60; k 8-16 at 10-30; k 16-32 at 10-30 and 30-60).
Counting the wobble, only the two large differences at y+ 10-30 look safe, and that isn't proven. The exact column adds up to -0.5% instead of 0, unexplained. No cause is named.

## What I expected, and what came
Written before any data: Q3 misses with r above 1.25; Q1 with r between 1 and 2, about even odds of a miss. **The main prediction, Q3, failed.** Q1 is inside the range.

## Departures, and what went wrong
- D and C are used although box A didn't pass every mark (amendment F, judged). Box C was made before the marks (plan, dated).
- Two starts of the sums and one of the word program ran out of memory. The programs were changed for memory only; one block was made with both versions and has the same bits.
- A push of box C's memory option was refused by the session's permission check and done after the owner's yes.
- The page for the second program had the pressure wave as k+p; it is k-p. Benedetta found it; the main program was right.

## Not checked
The cause of the miss. A diagnosis of form 1c without its cut on D is in `uncut.md`; it names no cause and settles nothing about the cut. How bad other forms would be, so there is no scale; other speeds, boxes or resolutions; the form's own solution. The turbmom tests (26 December, 23:20 UTC): 1179 pass, 20 fail, none of them on these files. 19 of the 20 fail the same way at the commit this branch started from (5752843) and pass on main; the last (`test_committed_claims_pass`) needs the full git history, and fails on main on this machine too. The three validation logs of this work replay (`tools/verify_logs.py`). CI is not read here.
The print program was changed for memory before C's words (it leaves out a pressure table it doesn't use); D's output stayed the same, line for line (`logs/D_word_new_program.log`).
