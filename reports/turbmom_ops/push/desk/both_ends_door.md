# The door for E4, E5 and E7, tried on known cases (the desk, 30 December 2026, 10:12 UTC; no rival's page opened)
Asked for by `push/both-ends/brief.md`, section 4: four known cases go through before any form is read.

| Case | Must | E5, w/s² as s goes to 0 | E4 at s = 10 | Came out |
|---|---|---|---|---|
| **Exact sum,** by a second code (version 9's lines and loop) | pass E4, E5 | within .1% of the ladder in all eight cells | within .01% | **passes** |
| **Pairs** (lines alone) | fail E5 | w goes to a constant, not as s² (w at .01 over w at .03 is 1.00; s² gives .11) | 2.4 to 8.1% low | **fails E5,** and misses E4's 2% at s = 10 too |
| **2.2** (its paths, C = G R) | fail E5 | the power is right; -.066 -.066 / -.149 -.149 / -.006 -.006 / -.009 -.009 for trios 1 to 4 with U1, U2: 50 to 88% short, wrong sign in trio 3 | 3.3 to 4.1 times too large | **fails E5,** and E4 |
| **Averages of two to four, fives left out** | fail E7 | not read | not read | **fails E7:** 20 of 100 marched nets with a negative energy, all still there at half the step |

**So the door opens.** 2.2's numbers agree with the judge's in `weight.md`.

## What was wrong at first, and what changed in the reading
- *First try:* the exact sum came out .5 to 3.1% off at E5 and would have failed one or two cells (`both_ends/door_first_try.log.txt`). Cause: version 9's program takes the change by a central difference with one step; its error is a fixed part in a million of K, and K is thousands of times w at s = .01. The change is a polynomial of degree three, so two steps remove the error exactly. With that the second code agrees with the ladder at s = .01 as well (within 1.1% in trio 3 with U2, within .05% elsewhere). No exact value changed.
- **The sizes for E5 change: s = .1 and .03, not .03 and .01.** A form with a time grid loses its digits at .01. On the exact numbers the two sizes give the limit within .02%, .1% in trio 3 with U2. Changed after known cases only, before any form.
- An overflow in 2.2's program for trio 3 at s = 10 is mended in the door's copy.
- Anybody who computes w by a difference should take it exactly or with two steps. The time grid goes to zero from three.

## E7, by Sunnhild ([report](both_ends/e7/report.md))
Kit check 2 as written: 100 nets of six swirls marched to t = 12, 40 nets with three unstirred swirls settled at exchange 2. The dead form fails at net 0; nothing in form or check was changed. *Control:* the exact flow passes all 140. Plain pairs can't be marched by the kit, so there is no second control where the fail was found; settled, 35 of 40 pass and 5 give no answer.
**Two weak places found:** an impossible table of averages only warned (the dead form's was impossible in 79 of 100 nets), and the settled nets didn't catch this form (0 of 40; its judge had found 10 of 40 on other nets).

**How E7 is read, fixed by Ada 30 December 2026, 10:14 UTC, before any form is seen:**
1. *Not met* on any one of these, confirmed at half the step (for settled nets: at both of the kit's resolutions): a negative energy, a run-off, an impossible table **of the averages the form itself keeps**. The limits are the kit's own: lowest value below -.001 at both.
   - A form that keeps averages of two, three and four: the kit's whole table. One that keeps only two and three: the matrix of pair averages; beside possible pairs any average of three is possible, so there is nothing more to ask of it, and that is said beside its word.
   - The three are reported apart, with the number of nets.
2. *The exact draws go through the same table check first; if they fail it anywhere, that line is off for everybody.* **Done: they pass in all 100 marched and all 40 settled nets** (4000 draws a net; lowest table values in `both_ends/e7/out/`). So the line is on.
3. *A form that has only settled answers* gets E7 "not read in time" beside its settled reading, never "none found".
Without a proof the best word stays "none found".

**4. A line on every trio, added 30 December 2026, 11:01 UTC** (Ada's word, after a judge of version 8's page; the round had closed without a form, so nothing had been read). The table of averages up to four isn't enough. For any three swirls

    <abc>^4  <=  <a² b²> <b² c²> <c² a²>          (Hölder, four factors: |abc| = |ab|^½ |bc|^½ |ca|^½)

and a table can be fine while a trio breaks this. *Not met* if it is crossed at both resolutions, by the kit's own limit: value (F12 F23 F13)^¼ - |T| over the root of the three energies, below -.001. Program: `both_ends/e7/trio_line.py.txt`; run it beside kit check 2. Only for forms that keep averages of four.

| Tried on | Table | Line on trios |
|---|---|---|
| made-up: energies 2, T = 1, <a⁴> = 20, <a²b²> = .8 | passes (+.066) | **fails (-.055)**, as it must |
| the same with T = .7 | passes | passes (+.052) |
| strangers; Gaussian fours with a small T | pass | pass |
| exact draws, 100 marched and 40 settled nets | all pass | all pass |
| the dead form (fives left out), marched | 79 of 100 cross | 40 of 100 cross, all of them among the 79 |

*What the draws' pass is worth:* averages taken over one set of draws obey the line by themselves. It checks the program and the way fours are handed over, not the line. *Read on the net's own swirls only.* The line holds for any three mixtures of them too; a form could cross it there and pass here. Not searched.

## What a form's author hands over
1. One committed program with the form's own equation, no number to choose. 2. For E4 and E5: a function that gives the first correction to the three energies handed over, for given trio, spectrum, loss k² and one extra partner of size s, by the definition in [both_ends_exact.md](both_ends_exact.md); with every resolution as an argument. 3. For E7: a plug `form(net, ask)` as in `push/test-kit/howto.md` that marches as well as settles, and hands over its table of averages. 4. E1, E2, E3 and E6 are read by hand from the page.
Nothing is read until all three have a final page.
