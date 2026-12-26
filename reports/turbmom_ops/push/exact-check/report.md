# Form 1c's exchange on one true flow between walls (Aurelio, 26 December 2026)
> **PROVISIONAL draft: not audited yet. Box C's words are still missing.** Plan: `plan.md`. Amendment: `amendment_F.md`. Numbers: `logs/D_word.log`.

**The answer in five lines**
1. Given the true averages of the flow in box D, form 1c's exchange **misses** on how much each wave gets (Q1) and more so on how much each wave gets at each height (Q2).
2. On what feeds -uv, added over all waves (Q3), it **isn't shown wrong**. This isn't support; its distance, 0.25, lies on the line.
3. So D's averages aren't a steady state of form 1c on D's waves.
4. Every check in the plan holds, among them two known answers, one "right" and one "wrong".
5. This is about D only, a small flow of its own. It says nothing of a channel, of the form's own solution, or of which part of the form is at fault.

## The words, box D
N_f is the form's exchange, N_x the exact one. r = sum(N_f N_x)/sum(N_x²), d = sum abs(N_f - N_x)/sum abs(N_x). Half intervals: 95% noise, its shift and the numerics, all added.

| Question | r | d | Word |
|---|---|---|---|
| Q1 waves | 1.267 +- 0.038 | 0.505 +- 0.087 | **misses here**, line crossed: d |
| Q2 waves and heights | 1.501 +- 0.069 | 0.634 +- 0.072 | **misses here**, lines crossed: r and d |
| Q3 feeds uv | 1.086 +- 0.039 | 0.251 +- 0.036 | **not shown wrong here** |
| whole matrix, no line | 1.378 +- 0.070 | 0.662 +- 0.105 | none |

*In the judge's wording:*
- "Given the true averages of the flow in D (pi x pi/2, Re_tau 150, at D's own resolution), form 1c's exchange misses on [Q1: waves; Q2: waves and heights], with the numbers and lines of the table. So D's averages aren't a steady state of form 1c on D's waves."
- "On [Q3: feeds uv] form 1c's exchange isn't shown wrong for the flow in D, within these intervals. This isn't support."

**Beside every number here**
- "One box at one resolution, without marks of its own: not known whether its averages are converged. The program's main box A: M1, M2, M5 pass; M4 undecided at y+ 5; M3 fails at y+ 5 and is undecided there and at y+ 15; not settled at y+ 5."
- "D (C) is a flow of its own, one resolution, not known whether converged. Against A: rms v and w at y+ 5 -17% and -14% (C: -9% and -7%), rms u in the middle -12% (C: +5%); box and grid both differ, the cause isn't separated. Neither a miss, nor its size, nor the height where it sits carries over to A or to a channel."
- *Since the first of these was written*, D and C have passed the drift test, the stress line and the budgets within 1% (truth library, `howto.md`).
- *If M1, M2 or M4 of A fails after its extension, all words here are pending.*
- *The wobble of the plane average* is left out of both sides. The exact exchange with it, held against the one without it, gives r 1.087, 1.088, 1.109 and d 0.059, 0.079, 0.092 (Q1, Q2, Q3).

## The checks
| Check | Result |
|---|---|
| E1 two routes to the exact exchange | r within 0.004 of 1, d at most 0.015: holds |
| E2 known answer "right": one half of the time against the other | r 0.97 to 1.04, d at most 0.079: holds |
| E3 known answer "wrong": no trios with a streak | reads "misses" on all three: holds |
| E4 modes, ages, border | largest change 0.008: holds |
| E5 energy made; cap maps; last ages | 4e-8 of what is moved; none uncertified; 0.000: holds |
| E6 fall of the energy to the last wave | 7876 (kx), 38343 (kz): holds |

## Where it misses
Energy handed to a class, in per cent of the sum of all sizes: exact / form / interval of the difference.

| Class | y+ 0-10 | 10-30 | 30-60 | 60-150 |
|---|---|---|---|---|
| streaks, kx = 0 | -1.2 / 4.2 / 0.8 | -33.7 / -49.0 / 1.1 | -10.0 / -8.1 / 1.8 | -2.5 / -2.3 / 0.4 |
| k 0 to 8 | 2.5 / 4.1 / 0.3 | 7.0 / 18.9 / 1.3 | 2.8 / 7.4 / 0.9 | 0.4 / -2.8 / 0.3 |
| k 8 to 16 | 1.2 / 2.6 / 0.2 | -2.6 / -4.4 / 1.2 | 1.8 / -1.3 / 0.7 | 5.1 / 2.1 / 0.4 |
| k 16 to 32 | -0.2 / 0.0 / 0.1 | 4.3 / 3.5 / 0.8 | 7.7 / 8.3 / 0.5 | 7.0 / 8.2 / 0.2 |
| k above 32 | 0.2 / 0.2 / 0.0 | 3.9 / 3.6 / 0.1 | 3.8 / 3.4 / 0.1 | 2.0 / 1.6 / 0.1 |

The difference exceeds its interval in 19 of 20 cells; one would by chance. Largest: at y+ 10 to 30 the form takes 49 from the streaks where the flow takes 34, and gives the longest other waves 19 where they get 7. No cause is named from this.

## What I expected, and what came
Written before any data: Q3 misses with r above 1.25; Q1 with r between 1 and 2, about even odds of a miss. **Q3 went against me.** Q1 is inside the range.

## Departures, and what went wrong
- D and C are used although box A didn't pass every mark (amendment F, judged). Box C was made before the marks (plan, dated).
- Two starts of the sums and one of the word program ran out of memory. The programs were changed for memory only; one block was made with both versions and has the same bits.
- A push of box C's memory option was refused by the session's permission check and done after the owner's yes.
- The page for the second program had the pressure wave as k+p; it is k-p. Benedetta found it; the main program was right.

## Not checked
The cause of the miss; other speeds, boxes or resolutions; the form's own solution. The full test suite, CI and a replay by somebody else haven't been run on this.
