JUDGE REPORT  mode=GATE  item=`push/first-wall-test/plan.md`  commit=8cd899fb  (Solveiga, 28 December 2026)

# VERDICT: CLEARED WITH CONDITIONS for step 0, the twin run and step 1. Steps 2 to 4 NOT CLEARED as written.
The question and the same-net partner are sound. The time step, the noise demand, the control line and the freeze order aren't. [H] by hand, [K] own program, [R] rerun.

## Findings
1. **[decides] Step too coarse.** The hours rest on step .01 (`count.py`; the plan never says so). The box is half as long as Adelind's, so waves are carried twice as fast. RK4's false loss at a carrying speed of 15 (a round number), step .01 [K]:

| net | false loss | viscous loss, kx²/Re |
|---|---|---|
| 5x5 | .03 | .13 |
| 7x7 | .33 | .30 |
| 9x9 | 1.7 | .53 |

At .005: .06 on 9x9. So .01 isn't a baseline there, and the 9x9 hours at least double.
2. **[decides] "Ends <= .25%" is out of reach in the stated hours.** Scatter of bulk speed, plan's box, Re_tau 90, 8+8 [K], 2s: one copy .3 to .4% over 740 time units (5x5), .25 to .28% over 340 (7x7); M = 4 .24% over 340 (5x5). So at T = 400 with M = 8, e alone carries .3 to .5%, and the change from M = 4 to 8 another .3%. "Ends" adds them, so even a perfect closure would seldom be Candidate.
3. **[decides] The lines come too late.** They are frozen after step 1, but step 1 shows n and must-fail 1, which have lines (1%, 1%).
4. **[decides] The control line is unsound.** A 10% stronger exchange need only move bulk speed by 1%. In proportion, the exchange excess on record (4 to 6%, `push_many_waves_audit.md` finding 1) moves it .4 to .6%: about the pass line. The test could be "valid" and blind to the known fault. The line also ignores noise and names no net.
5. **[decides] "By a third" can't carry Stop.** On record the miss fell 35%, rose 31%, fell 25% between neighbouring sizes. With e = -2% and -1.2% and errors of .125% (1s), Stop comes up in 17% of draws [K].
6. **[decides] No program.** `run.py` refuses Re_tau >= 100, fixes the other box and prints no speed or profile. Factor 1.1, redrawn signs, A and the fine run have no named or committed code. The copies' audit is pending.
7. **[limits] One sign draw** for a twin on 24 to 40 waves, and no line for "lies with pairs". On record a small-net twin still missed pairs by .065 against the flow's .083.
8. **[minor]** The .5% is a floor, labelled chosen in the benchmark; 120 isn't a row.

## (a) What is compared
- **A >= |e| is right [H]:** U_b = -(1/2) int y U' dy; both must be divided by the same exact U_b. After "less its noise" it is no longer true, and the subtraction is undefined.
- A equals the stress difference by height, so a separate stress test is rightly dropped. It can't see wrong energies or wrong wave sizes behind a right stress. "Cancelling faults" needs energies by height and stress by wave.
- **Partner:** fair for "closure against exact on this net". The cut leaks no energy: it stays in the net until viscosity takes it, and may pile up at the last waves. Both share that, but needn't respond alike: a pass or miss is about the truncated system. n <= 1% in bulk speed alone can itself be a cancellation.

## (b) Lines
.5% and 1% follow SPEC (pass, "near"). The words are disjoint, and "all else" makes them exhaustive. A later choice can still move them: averaging length, settling time, blocks, which start, step, "starts agree", "settle apart". Candidate's starts at 9x9 aren't costed.

## (c) Controls
- **Must-fail 1** is exactly the same flow with its stress on the mean divided by 1.21 [H]. It tests overall strength, not lost rings.
- **Must-fail 2** shows friction feels a shortened memory. Extreme; .05 is unforced, M unnamed.
- **Twin:** the only one aimed at rings. It removes everything the signs remove, and mirror symmetry draw by draw.
- **Missing:** a must-pass, exact against exact from other starts, giving zero.

## (d) The twin run first
Yes, as exploration, screen-grade. But the twin is the copies at M = 1: its result forecasts e. So the lines for e must be frozen first.

## (e) What may start
**Step 0: now.** Another box and speed, so it can't fix the hours alone.

**Twin run and step 1, once all are pushed:**
1. Herlinde commits every line (e, A, n, controls, twin) before any output at Re_tau 120 is opened; a judge confirms.
2. Program and hash committed, with 1.1, redrawing, A and the fine run; the copies' audit has no open finding on what is used.
3. Step per net fixed from a halving test that prints only the relative change.
4. Lengths, settling, blocks and starts fixed from scatter alone.
5. Twin: at least three sign draws a net, exact against exact beside it, and a written line for "differs" (A above both scatters) and "can't tell".
6. The guard closes each run before any speed or profile is printed.
7. Somebody other than Herlinde runs and reads the lines.

**Steps 2 to 4 also wait for:**
8. Conditions 1 to 7 met; step 1 reported whole.
9. Control line tied to the fault to be seen, less ends, on the net that carries the word.
10. "Falls by a third" given its error, or dropped from Stop.
11. "Ends" defined with noise counted once; hours redone from measured scatter and step.
12. A second gate.

## (f) Guard
Used rightly. Stops at .51 to .53 and .59 to .60 confirmed [R]. Wanted: every run guarded, fine and control runs included; averaging window fixed beforehand; no rerun with another window, net or speed after a stop. A stop itself tells the speed to 2%, so record it as seen.

## (g) Words
- **Candidate may mean:** "on these nets, at Re_tau 120 in this small box, friction and mean profile agree within the lines; worth scoring at low speed." Not: right, right in energies, right at higher speed, near experiment, or final.
- **Stop may mean:** "on these nets the plain pair closure misses the exact equations by over 1%; not scored now." Not: refuted for the full flow, "rings are to blame" (unless the twin shows it), or anything about other closures.

## Not checked
Noise at 120 or with 16+16; the copies' program; saved states; full costs; `push/pairs-between-walls` (not in this commit). No value at Re_tau 120 was made; my runs at 90 printed scatter only. The shell saved two long printouts and one background output outside my folder; none opened. Nothing refused, no closed file opened, repository only read.

**Slip:** the folder already held another worker's files (page.md and programs, dated 04:58 to 05:07); I noticed only at the end and opened none. I wrote report.md, noise.py, noise.log, rk.py, third.py, and made and later deleted count.py, jobs, go.sh, r/, build/. I didn't look first, so I can't exclude that a file of the same name was overwritten or deleted.
