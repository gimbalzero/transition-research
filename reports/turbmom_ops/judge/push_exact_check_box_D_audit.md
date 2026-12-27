JUDGE REPORT  mode=AUDIT  item="exact check, words for box D"  commit=b277cb9f  (Thibault)

| Word | Verdict |
|---|---|
| Q1, waves: "misses here" (d only) | **UPHELD WITH LIMITS** |
| Q2, waves and heights: "misses here" (r and d) | **UPHELD WITH LIMITS** |
| Q3, what feeds -uv: "not shown wrong here" | **UPHELD WITH LIMITS**: right by the frozen lines, but it means "undecided at the line", not a pass |

Reason: lines, program and arithmetic are as frozen, and no error I could size turns Q1 or Q2. Q3's d sits on its line. All stay provisional.

## Findings
1. **[decides what Q3 means] Q3 isn't agreement.** d = 0.251 (0.215 to 0.287), line 0.25; without its interval it would read "misses". r = 1.086 (1.047 to 1.125) excludes 1. So a difference is known; only that it is larger than the line isn't.
   It also hangs on the wobble: held against -(L R + R L^H) with the mean U the form was given, d can lie anywhere from 0.15 to 0.38 before error bars (triangle bound from the printed 0.092).
2. **[limits] "D's averages aren't a steady state of form 1c" holds, but by a step the page doesn't show.** A steady state is about that other target; the lines use the triples, with the wobble taken out. By the same bound d is still at least 0.42 (Q1) and 0.51 (Q2), or 0.34 and 0.45 with the form's error bars taken off.
3. **[limits] The words stand without what must be beside them.** `status.md` gives no r, d, interval, label (F-c), R4 sentence, E6 or wobble. Nor does the page say that **the main prediction failed**: "misses on Q3, r above 1.25" was written down.
4. **[limits] The cap's share in D isn't known.** It is active: at the first age all 966 maps, up to 10 motions cut, then 1 from about step 23 of 51, 0 at the end. The border runs move r and d by at most 0.001, but they test the border, not the cap. No run without it exists. On my made-up net, dropping it moved r by up to 0.04 and d by 0.04 to 0.07; that doesn't carry over to D.
5. **[limits] The table's stars say less than they seem to** (19 of 20 cells). The intervals leave out shift, border, modes and wobble; the cells depend on each other, so "one by chance" is rough. Four stars are thin: streaks 30-60, k 8-16 at 10-30, k 16-32 at 10-30 and 30-60.
6. [minor] Q3's numerical error is small for what the author says of B (error falls as one over the number of modes): 48 to 64 modes then means about -0.012 in d, not 0.004. No word turns.
7. [minor] The table's exact column adds up to -0.5%; exact energy gives zero. Rounding alone does that about 3 times in 10 000. Perhaps a transfer to motions beyond the 48 modes; unexplained, too small to matter.
8. [minor] `audit_files.md` says the first start printed "E1 to E3"; the log also has three rows of E4. They are changes only: harmless.
9. [minor] No other form was tested, so there is no baseline.

## The questions
**1. As frozen: yes.** No `--low`; settings, bands and lines match. The two commits don't matter: the change skips a table the sampler threw away, and all 48-mode blocks, behind every r and d, came from one commit. Only the 64-mode set (one row of E4) is mixed. The memory stops left whole blocks or none, and the second `word` run repeats the first one's rows. That C's chain started before D's word rests on the author's note; no log of C is in git.

**2. Measures and words: right.** My own loop gives the program's r and d on a made-up net to 4 digits. The three words follow from the printed numbers, also with three times the numerical error. The rounded table alone gives d = 0.57 by class and band.

**3. Error bars: honest enough.** Twenty blocks of 15 time units, used as fifths of 60; the slowest known memory is about 9. To turn Q1 the bar on d must be 2.9 times larger; Q2, 5.3 times. In my made-up averages (75 to 300 independent draws) noise gave a right form d of 0.03 to 0.10. Q1's r (1.230 to 1.304) straddles its line. Q3 can turn either way.

**4. Rivals.**
| Rival | State |
|---|---|
| Unsteady averages, wrong projection | excluded (E1) |
| Ages, last age, border, modes | excluded (E4, E5) |
| Too few samples | excluded for Q1, Q2; not for Q3's side of the line |
| Slip in the evaluation | unlikely, not excluded. K2: partner sum at age zero. K3: linear motion. K4: same formulas, so bookkeeping. K5: a second program, whole N, but 8 waves at viscosity 1/20, from a page by the first program's author. The bench gate read the equation separately and agreed |
| Plane-average wave | left out alike on both sides; as target, findings 1 and 2. Giving the form the moving mean isn't tested |
| Box small, D not converged | no rival for a word about D; open for anything wider |
E3 shows that losing all streak trios is noticed. It prints no r or d, so not how small an error is seen.

**5. The table.** k is a wave number: "k 0 to 8" holds the **longest** swirls, not the smallest; six waves and their mirrors, as long as the box, a half or a third of it.
- *Streaks:* at y+ 10-30, -33.7 exact against -49.0 (interval 1.1); at 0-10 the sign differs, -1.2 against +4.2 (0.8); from 30 up they are close.
- *k 0 to 8:* 7.0 against 18.9 at 10-30 (1.3), 2.8 against 7.4 at 30-60 (0.9), beyond 60 the other sign, 0.4 against -2.8 (0.3).
The wobble isn't given by cell; by Q2's 0.079 one cell could hold 8 points or more. Counting it, only the two differences at 10-30 look safe, and that isn't proven.

**6. Births** are computed whole; the memory they meet holds only motions above the border, so one of their two sides is cut by the border's rule. In my net at most 0.3% of them lies outside; in D the border runs move nothing. It doesn't matter for these words. The cap: finding 4.

**7. What it carries.** It counts against form 1c as an equation: on one flow, D, on its 484 waves, as coded, plane-average wave left out, true U and R given. The idea behind the form isn't judged. Q3 allows only: no reason here to drop it. It covers the swirls' own exchange in the balance of -uv, not production, viscosity or the momentum transport itself.

## MAY be said (label, R4, E6 and wobble beside it)
- "Given the true averages of the flow in D, form 1c's exchange misses on energy by wave: r = 1.267 +- 0.037, d = 0.505 +- 0.088, line crossed: d."
- "In the flow in D it misses on energy by wave and height: r = 1.501 +- 0.069, d = 0.634 +- 0.073, both lines crossed. So the averages of the flow in D aren't a steady state of form 1c on D's waves."
- "On what feeds -uv it isn't shown wrong for the flow in D: r = 1.086 +- 0.039, d = 0.251 +- 0.036, on the line. A difference is known. This isn't support."
- "In the flow in D, at y+ 10-30, the form takes more from the streaks and gives more to the longest swirls than the exact exchange does."

## MAY NOT be said
- "In the flow in D form 1c gets the momentum right", "passes Q3", "is within 9%".
- "In the flow in D it misses by more than twice", or, for Q1, "is over 25% too large".
- "In the flow in D the cap (fading, births, ...) causes the miss."
- Anything without "the flow in D": a channel, near a wall. That form 1c or pair equations are dead; that its own solution is far; better or worse than another form; friction, slopes, rows.

## Before "provisional" goes
1. A's extended marks are read; if M1, M2 or M4 fails, all words are pending (F-c).
2. Numbers, label, R4, E6, wobble and the failed prediction stand beside the words, and finding 2's step is on the page.
3. Someone else repeats the words from the snapshots: sums and forms exist on one machine only.

C's words don't lift D's; they are about a second flow.

## Ran, and not checked
**Ran** (made-up data, 3 cores): K1, K3, K4 hold; K2 with a tenth of the draws, inside its lines; the 10 tests pass; my scripts are beside this report.
**Not checked:** the words from D's own data (4.2 GB, not in git); D's hash; K5 (log read only); `_chdns.cpp`; form 1c's page between walls (on neither commit; I relied on the bench gate); `verify_logs.py` (no clone allowed). Nothing on the closed list was opened. Repository unchanged.
