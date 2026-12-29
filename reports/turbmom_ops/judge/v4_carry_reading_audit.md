JUDGE REPORT  mode=AUDIT  item=v4 carry reading  commit=30c2514ec51d1ccc4cd1766c2dfb8f573672f61f
VERDICT: UPHELD WITH LIMITS
INDIRECT follows from the frozen lines and replays exactly, but it is a property of one unforced way of counting the loss, and some sentences around it say more, or other, than the numbers.

Paths are under reports/turbmom_ops/push/v4-mean-and-swirls/. All values screen-grade.

FINDINGS (most serious first)

1. LIMITS (decides the wording). The word depends on the counting more strongly than carry_result.md says. I counted the pressure answering b's shear with production and applied the same word() and jackknife:
   32^3: gap/restricted .134 +- .023; shares pressure 1.79 +- .28, carried .09 +- .03, indirect -.87 +- .28. Word PRESSURE, narrowly (|-.87| against .89), with bars far over .1.
   48^3: 2.09 +- .47, .13 +- .10, -1.23 +- .54. Word MIXED.
   So under the lines that counting gives "unconverged (would be: pressure)". The result says only that the dropped terms are larger than the difference (true). It does not say that INDIRECT disappears. "My guess was wrong" (carry_result.md, under "The word") and "Section 8's reading gets no support: that would have been pressure or carried across y" (under "What follows") hold only for production/S. The status line of page.md gives "indirect" with no caveat; the 20:30 note does carry one.

2. LIMITS. Two statements of size are wrong. "T = S/production is about a quarter to a third longer in the restricted flow" (carry_result.md, "What follows"): the ratios are 3.766/2.748 = 1.37 and 3.731/2.826 = 1.32, so about a third (the table's own .37 and .32). "A quarter to a third less momentum per unit carried" (page.md, 20:30): less is 1 - 2.748/3.766 = .27 and 1 - 2.826/3.731 = .24, so about a quarter.

3. LIMITS. "The restricted flow makes up for them through streaks and rolls acting on the waves" (item 2 of "The step fixed for this word"). That term gives back +.139 of .270 (48^3: .159 of .271), about half. The rest is the .145 (.122) difference itself. "Makes up" also reads a difference between two steady states as a response, which the lines say is not shown.

4. LIMITS. "Most of the gap is one pair" (item 1) is loose. The gap is by definition the production difference, 1.02; the pair together differ by .145, only 14% of it. What the table supports: .87 of the 1.02 is matched by more pressure answering the same shear (.86 of the gap; all other kept terms net about -.13). So "indirect .73" is essentially that one term, which answers b's shear at the same instant.

5. LIMITS. "1/G isn't a time in which swirls let go" (item 3) is stronger than shown, and its reason (the pressure's two thirds) is the counting that item 2 says nothing forces. No fluid is followed and no time is measured. Supportable: it is not shown to be such a time.

6. LIMITS. The finer net's agreement is narrow. It holds with the fixed window (from t = 200) and from 300. Read from 400, 500, 600 or 700, 48^3 gives MIXED (from 400: pressure .330 against half of indirect .328; from 700: .38 +- .18, indirect .60 +- .18). 32^3 gives INDIRECT in every window tried. 48^3 is one start, so this looks like sampling noise; I found no drift that I can separate from it. The frozen window governs, so the line is met.

7. MINOR. Research rule 7: tools/verify_logs.py skips carry_checks, carry_cases, carry_read and carry_kept ("no .log"; the logs are logs/*.log.txt). Direct re-runs reproduce all four logs byte for byte.

8. MINOR. carry_lines.md says the gate's changes were "made here at 19:05 UTC"; the commit holding them (2158023d4) is 19:00:51. From file times and elapsed seconds the restarted 32^3 full runs began about 19:00:00, and the first values could not exist before about 19:14. "No value read" from the discarded first start cannot be checked.

9. MINOR. The table of kept terms omits "carried by b" (+.003), so its rows do not sum to zero. "The sign in section 8 holds" is a cos y weighted ratio over the whole box, not T at a height. Section 8 of page.md and the page's lab book entries have nothing on this reading yet. No standard-model baseline, which does not apply: no law is tested and no number enters a rule.

WHAT I CHECKED AND FOUND RIGHT
- Freeze: between 2158023d4 and 30c2514ec the only program changes are two new files (carry_kept.py, carry_reduce.py); lines, carry.py and carry_read.py are unchanged. The changes after the gate (4e8bef225 to 2158023d4) came before any value existed.
- Gate's named changes a to e are made. (e) is mostly in the body rather than in "What it can't say" (pressure includes transport). A cap of .15 on 48^3 bars, a die-out guard and the file's other fixes were added, also before values.
- The committed carry.py, rerun for 50 units (32^3, start 3, full and restricted), gives rows, kx and kh bit-identical to the original run files.
- carry_reduce.py on the original runs gives arrays identical to logs/carry_rows. carry_read.py on reduced and on original files gives logs/carry.log.txt line for line; carry_kept.py gives its log for both nets.
- My own full-FFT route (own b, r, w split, own dealiasing and pressure solve) agrees with the program's 12 terms to 5e-16 at 6 saved states of a 360-unit continuation, full and restricted.
- Every number in both tables, and .68 and .61 in item 1, matches the logs.
- Numerical lines: same word on 48^3; shares differ by .028, .006, .033, under .1; largest bar .045 and .075; sums close; no run dies; blocks of 50 and 200 give the same word.
- Bars: lag-1 correlation of blocks is small and of both signs; blocks of 50 to 500 give much the same bars; starts 3 and 4 separately give INDIRECT (.73 and .74) with gap/restricted .36 and .38. Quantities are jackknifed on the final ratios, so their common errors are in. With 2 starts and 10 to 20 blocks the bars are themselves rough.
- Listed choice "production by the instantaneous shear": on my continuation (360 units each, one start), time-mean shear and <vv> give P/S 3.75 and 2.85 against 3.72 and 2.72 instantaneous; gap/restricted .32 against .37. It does not change the word.
- Cost 3.6 core hours matches the run logs.

WHAT THE RESULT MAY CLAIM
"In one periodic box, at one viscosity, two starts (one on the finer net), screen-grade: production per unit of S is about a third higher in the full flow than in the restricted one (.37 +- .08; .32 +- .10). With production/S taken as the loss rate, the dropped pressure as it acts in the full flow is about a quarter of that difference, the dropped carrying about a hundredth, and the rest, mostly the pressure answering the mean shear, is in terms both models keep: INDIRECT by the lines. With that pressure counted in the supply instead, the difference is .145, the dropped pressure exceeds it, and the lines would not give INDIRECT (unconverged, would be pressure). Nothing forces either counting. No cause, no memory time, no demand on a rule."

WHAT IT MAY NOT CLAIM
That the dropped terms are unimportant, or that giving them back would close any part of the gap; that section 8 is supported or refuted beyond the sign of a box-wide T; that the word is independent of the counting; anything on memory, cause, passing between sizes, other boxes, speeds, walls or flows, or other lasting states.

NOT CHECKED
Box size (no other box run). A third start, or a second on 48^3. No 48^3 rerun. The restarted runs' discarded first versions and the pilot values. The two arXiv statements and the two searches in carry_lines.md. Section 8's channel numbers. No sealed or closed file was opened. No extra run beyond the two short ones above (50 and 360 units); nothing in the worktree was written and no other process was touched.
