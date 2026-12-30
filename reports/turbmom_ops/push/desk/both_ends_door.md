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
**Two weak places, for Ada and the judge before a form comes:**
1. *An impossible table of averages only warns.* E7 says "averages stay possible", but as the check is written only a negative energy or a run-off fails a form. The dead form's table was impossible in 79 of the 100 nets. Unless told otherwise the desk reports three things apart: energies, run-off, table; and doesn't write "none found" where an impossible table was found.
2. *The settled nets didn't catch this form* (0 of 40), though its judge found 10 of 40 on other nets. The fail rests on the marched free nets. A form that can't be marched isn't tried where it matters: it must hand over a march.

## What a form's author hands over
1. One committed program with the form's own equation, no number to choose. 2. For E4 and E5: a function that gives the first correction to the three energies handed over, for given trio, spectrum, loss k² and one extra partner of size s, by the definition in [both_ends_exact.md](both_ends_exact.md); with every resolution as an argument. 3. For E7: a plug `form(net, ask)` as in `push/test-kit/howto.md` that marches as well as settles, and hands over its table of averages. 4. E1, E2, E3 and E6 are read by hand from the page.
Nothing is read until all three have a final page.
