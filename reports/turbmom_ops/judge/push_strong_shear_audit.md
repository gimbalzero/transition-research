JUDGE REPORT  mode=AUDIT  item=push/strong-shear-test (report.md, report_second.md, book_entry.md)  commit=29b2ff38  (Mathilda)

**VERDICT: UPHELD WITH LIMITS.** "No decision" is right at both settings and I get the same numbers. The programs do what the plan says. Some after-look sentences, mostly in the book entry, say more than was earned; corrections below.

## Rulings
**1. Order: kept.** Main line of setting one started 04:18:05 UTC, two seconds after 504be078; S = 0 of setting two 05:54:10 on be101320 (A to H, chosen wave, saved form answers, `verdict3.py`, tests); its sheared draws 06:06:06 on 6e6bfe75 (S = 0 read, known answers). `verdict3.py`, `form.c`, `exact.c` weren't changed after that. A to H are met, with small departures:
- [minor] A: the settling numbers of all three waves aren't beside the word. The report gives one range and points to `second_setting.md`.
- [minor] G: saved form answers carry no cut, S or e, so the reading can't check them. I solved cut 8 again: same to 1e-5.
- [minor] The known-answer logs for `form.c` are older than its last change (the "dead" option). I reran the reference case with the final file: 2e-6, unchanged.
- [minor] Setting one, "all met before the first sheared draw": at 504be078 the repaired weak-strength log (line 1%) held 4 of 19 lines, not yet the full C = G R one. The first try had missed for all choices (1.3%). The rest was committed at 04:24 and 04:41, while draws ran. No word hangs on it.

**2. The word: right.** My own reading (own redraws) at (1,0,0): as given .259 to .307, C = G R .068 to .129; the report has .257 to .306 and .067 to .129. `verdict3.py` rerun gives the committed log line for line; its 23 tests pass. **.0488 is right** (8 to 9; 8 to 10 is .032). At 48 ages E as given is .264, .313, .296 at cuts 8, 9, 10: between the lines each time. So "narrowly settled" doesn't change the word; a missed check would give the same one. It limits two things: the form as given at 2 tau0 (.554) is known to about .05, and its error grows at the end (.011, .020, .049), so nothing may be said beyond 2 tau0.

**3. "The exact average answer doesn't die": right only with its reading named [limits].**

| At 2 tau0 | stretch | 95% from draws | net, upper end | read at fixed places | linear motion | h alone, given / G R |
|---|---|---|---|---|---|---|
| (1,0,1) | .453 | .411 to .497 | .041 | .014 | .035 | .006 / .008 (mine) |
| (1,0,0) | .271 | .251 to .292 | .041 | .010 | .020 | .002 / .004 (mine) |

- It isn't noise: directions picked on one half and read on the other give .453 and .269.
- **Neither report's text says that the same draws, read at places moving with U, fall to .01.** Carrying counts as forgetting there, so that isn't "death" either; but the claim belongs to the reading on paths.
- *Linear motion dies too.* So the h-only answers vanish chiefly because shear and viscosity take the wave away, not because h is wrong in size.
- At (1,0,0) the exact answer hasn't died without shear either (.209); 2 tau0 is only 1.42 of that wave's lifetime.
- The rise at (1,0,0) from 1.375 to 2 tau0 is .068 ± .022 by the draws; the net's upper ends (.030, .041) together are as large. At (1,0,1) it is .030 ± .022: not to be said.
- *Partners:* yes, a property of this set-up. One correction: the gain holds them **down** (g falls to .288; free, their energy would grow 12 times). What keeps the pattern alive is that partners move linearly and never forget. In a real flow they do. That the late part is a shifted path meeting a frozen pattern is my reading; I didn't split it.

*May be said:* "Looked at afterwards: read on paths, with given partners that move linearly, never forget and have their energy held, the exact average answer still has a stretch of .45 at (1,0,1) and .27 at (1,0,0) at 2 tau0 (draws ± .04 and ± .02, net at most .04). Linear motion and the answers with h alone are below .04 there." *Not:* "the exact answer doesn't die in strong shear", or anything about a real flow or later ages.

**4. "The two partner averages part": right as an after-look.** Stretch of the difference: .057 at 1.5, .129 at 1.75, .261 at 2 tau0, against settling errors of .049 and .012. Two things are missing [limits]:
- The table's .293 beside the exact .271 looks like a match and isn't: C = G R misses by .110 there (.41 of the exact stretch), mostly in the spanwise entry (.187 against .080).
- They part without shear too, the other way round (as given .051, C = G R .195, exact .209).

*May be said:* "At (1,0,0) the form's answers with the two partner averages differ by .26 at 2 tau0; the exact stretch is .27. Looked at afterwards, no line was set." *Not:* that one average is right, or that shear alone parts them.

**5. "Same exact answer within .03: here the pair averages were enough": too strong [limits].** .028 of the peak is the plain difference; its upper end is .084, before a net error of up to .034. In units of the late stretch it is .08, upper end .23. Pure noise alone would give about .024, so no difference is seen, but only one above about .1 is excluded. Forty waves with random phases look nearly Gaussian at any point whatever their sizes, so this is a mild change of partners.
*May be said:* "At (1,0,1), partners of fixed size gave no difference we could see: .028 of the peak, upper end .084, net error apart. No sentence follows about pair averages being enough."

**6. Programs: nothing wrong found.** I read `exact.c` against section 1 (small answer, path shift, reading, pressure, viscous steps, cut) and `form.c` against (3) to (8) with g'/g in B_q and g(t)/g(r) in C. My own solver, written otherwise (divergence form, direct sums at labels), repeats four saved draws, two at each wave: 2e-6 at (1,0,0), 4e-5 or less at (1,0,1). Undeclared, harmless:
- The field reading in `exact.py` (`byfield`) means nothing when fields are off, as they were; it isn't used.
- The share at the net's edge reaches .070 in block 8, twice that of the pairs in the net check. I ran that pair (175) at net 32: its mean moves by .010 at most.

**7. Book entry, corrections in exact words [limits]:**
- *"needs far more waves than the exact problem":* the exact side was never run at a smaller cut here, and at the last step the form moved less (.020) than the exact net error (.034). → "In this setting the form with full answers wasn't settled at cut 9 by our line. Show the form settled ALONE before paying for exact draws."
- *"then waves far out feed the wanted one through the coupled answers":* → "after that the cut matters; why wasn't tested."
- *"It doesn't die in one direction ...":* put "Read on paths," before it.
- *"here the pair averages were enough":* → the sentence in 5.
- *"At both waves the exact average answer doesn't die ... wrong picture ... misses for that reason":* → the sentence in 3, then "So in this set-up the question is how large the late part is. The answers with h alone miss most at the last age, where they and linear motion have vanished."
- *"matters as much as the scattered part itself":* the averages differ by .26; the scattered part makes .55 (as given) or .29 (G R). → "Which two-time average the partners get matters at late age: .26 at 2 tau0."
- *"Untilted waves settle worse":* → "The two untilted waves tried here settled worse."
- *"C = G R lies nearer":* add "in E; its spanwise entry is still over twice the exact one."
- Beside the second word add the judge's fixed sentence on the first setting and the lines.

In `report.md`, "the same exact answer within .028" needs the wording of 5. In `report_second.md`, add the C = G R miss at 2 tau0 (.110) and the fixed-place reading.

**8. For or against the form: nothing, at either wave.** Setting one isn't settled. In setting two neither line is met with both averages. After-look facts point both ways and may stand only together: against h alone (.244 to .293 with either average) the scattered part leaves E as given no smaller (.257 to .306) and makes it smaller with C = G R (.067 to .129); as given it is twice too large at 2 tau0. No leaning, no pooling, nothing on walls, the cap or other choices.

## Not checked
C1 (unread, left so); C3 at the second wave (not run); cuts above 5 of setting one against the exact answer (not done, as told); cuts 9 and 10 and 80 ages solved again (I used the saved answers); the unused branches (cap, C2, carried back, fixed-place form) beyond a glance; most known-answer programs (logs read, only the reference case rerun); exact side beyond four repeated draws and one at net 32; when files were written, beyond commits and launch lines. No new setting, wave or draw. Nothing was refused. Repository unchanged; I stopped one process, my own. Programs: `myE.py`, `mine.py`, `h.py`, with `mine.log`, `h.log`, in this folder; the copies of the repository's files they read were removed.
