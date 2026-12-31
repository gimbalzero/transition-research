JUDGE REPORT  mode=AUDIT  item="exact check, words for box C"  commit=ff744859  (Thibault)

| Word | Verdict |
|---|---|
| Q1, waves: "misses here" | **UPHELD WITH LIMITS**: d carries it; "r crossed" isn't firm |
| Q2, waves and heights: "misses here" (r and d) | **UPHELD WITH LIMITS** |
| Q3, what feeds -uv: "not shown wrong here" | **UPHELD WITH LIMITS**: inside the line, unlike D, and still no support |

Reason: run as frozen, and no error I could size turns a word. All stay provisional.

## Findings
1. **[limits] Q1's r passes by 0.008 only** (1.258 to 1.336). A bar 1.21 times larger undoes it: C's shorter fifths (40 time units, D's were 60) ask for 1.1 times if the memory is 9, 1.4 if it is 20. The word stands on d, whose bar would have to grow 4.5 times.
2. **[limits] In Q3 only d shows a difference.** r (0.958 to 0.998) leaves out 1 by 0.002, not firmly. d = 0.180 +- 0.016 is far above the exact side's noise (0.017 between halves).
3. **[limits] The prediction failed in C too.** Amendment F repeats "misses on Q3, r above 1.25" and names no box; the report tells the failure from D only.
4. **[limits] C stands on one machine.** Marguerita's repeat covers D, with the print program before the last change.
5. [minor] Two things rest on the author's word: that the table was on disk (`SCRATCH`, `JOBS=2` are in no log), and that the new print program leaves D's output unchanged.

## The questions
**1. As frozen: yes.** Settings, T1 = 210, ten form runs, no `--low`; form hashes agree between log and list. The disk option changes where the table lies, not what it holds (tested on a small net). Blocks are written whole or not at all, so the stop is harmless. The new print program only leaves out a table printing never uses; on made-up averages old and new gave the same 25 lines.
*Order: now shown.* `C_start.log` has the launch at 18:21:37 UTC; D's first `word` start is 18:24:41. It is a copy of the launcher's record, taken at 18:40.

**2. Words and bars: they follow,** also with three times the numerics. C has 20 blocks like D, but of 10 time units, not 15. The bars are fair, about 10% small if the memory is 9. 64 modes move nothing by more than 0.005. Against -(L R + R L^H) with the mean U, error bars included, d is 0.34 to 0.47 (Q1), 0.47 to 0.62 (Q2), 0.14 to 0.22 (Q3). So "not a steady state" holds, and Q3 stays inside its line on this target too; in D it didn't.

**3. The table, for the flow in C.** 18 of 20 cells carry a star, with D's warnings; streaks at 30-60 are thin. Three differences are large beside the wobble (0.026), all at y+ 10-30 (exact / form / interval): streaks -24.6 / -34.7 / 1.2; k 0 to 8, the longest swirls, 6.6 / 18.4 / 0.5; k 8 to 16, -12.7 / -19.1 / 0.7. No guilty part follows.

**4. D and C together.** The frozen text lets the *words* stand side by side (C2, F-e). The release terms forbid holding one's *numbers* against the other's.
- "In both flows": yes for the words, if each is said to be held against its own exact exchange.
- The same-direction misses: one sentence, without sizes, saying that it was seen after the fact and that the classes hold different waves ("k 0 to 8": 6 in D, 25 in C).
- The two Q3 values: each in its own table, as in the report. Not in one row or sentence, not subtracted, averaged or ranked.

**5. Fixed beforehand, and kept?** Kept: C3, chain before D's word and before 22:00 UTC, no `--low`, "The same test on C says ...", labels, "neither replaces the other". Missing: finding 3.
*Settled from my first audit:* the order; D's repeat and its mixed blocks; on the page now: numbers, labels, D's failed prediction, the step to "not a steady state", the slip about E4.
*Open:* A's extended marks; the cap's share; a misreading of form 1c shared by both programs; no baseline; the sum of D's table. The repeat used the same programs: the words come out again, which doesn't show the programs are right.

## MAY be said (labels, E6 and wobble beside it)
- "Given the true averages of the flow in C, form 1c's exchange misses on energy by wave: r = 1.297 +- 0.039, d = 0.404 +- 0.034. The word rests on d; r passes its line by 0.008 only."
- "In the flow in C it misses on energy by wave and height: r = 1.459 +- 0.048, d = 0.541 +- 0.033, both lines crossed. So C's averages aren't a steady state of form 1c on C's waves."
- "On what feeds -uv it isn't shown wrong for the flow in C: r = 0.978 +- 0.020, d = 0.180 +- 0.016. d shows a difference, smaller than the line. This isn't support."
- "The same test, made in each of the two flows against its own exact exchange, gives the same three words. Neither confirms the other."
- "In each of the two flows, at y+ 10-30, the form takes more from the streaks and gives more to the longest swirls than that flow's exact exchange does. This was seen after the fact, and the classes hold different waves in the two boxes."

## MAY NOT be said
- "Confirmed by C", "holds in any box", "so in a channel too".
- "Q3 is better in the larger box", "the miss shrinks with the box".
- "In the flow in C the form gets the momentum right", "is within 2%", "passes"; or, as firm for Q1, "over 25% too much".
- Which part is guilty; that the form or pair equations are dead; friction, slopes, rows, other forms.

## Before "provisional" goes, for C
A's extended marks read (F-c); C's words repeated by someone else; finding 3 on the page.

**Ran** (made-up data and printed numbers): `arithC.py`, `oldnew.py`. **Not checked:** C's own averages and hash; Marguerita's logs (her page only); the planned run without the cap. Nothing closed was opened. Repository unchanged.
