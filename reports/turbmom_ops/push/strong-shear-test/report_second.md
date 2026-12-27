# Strong shear against a true average: second setting (Gislind, 27 December 2026)
**Audited: upheld with limits (Mathilda, `judge/push_strong_shear_audit.md`, 27 December). Where the text below says more, these words hold:**
- *Read on paths,* with given partners that move linearly, never forget and have their energy held, the exact average answer still has a stretch of .45 at (1,0,1) and .27 at (1,0,0) at 2 tau0 (draws ± .04 and ± .02, net at most .04). Linear motion and the answers with h alone are below .04 there. The same draws read at fixed places fall to .014 and .010. Looked at afterwards; a property of this set-up, not of a real flow.
- At (1,0,0) the form's answers with the two partner averages differ by .26 at 2 tau0; the exact stretch is .27. No line was set. C = G R only looks like a match there: its miss at 2 tau0 is .110.
- Nothing here speaks for or against the form, at either wave.

**Word: No decision.** Every check is met; neither line is. PROVISIONAL until audited.
*The first setting, k = (1,0,1), ended with no decision. This is a second wave of the same flow, taken because the form settles there; lines .5 and .25 are our choice, made after a neighbouring case and the first setting's small cuts had been seen.*

**Setting.** k = (1,0,0), 40 given partner pairs, energy held, e = .030604 a wave, nu = .02, S = 7.1042, ages to 2.2522, 200 pairs of draws, seed 9001. S tau0 = 8 by the flow's tau0; 11.26 by this wave's own unsheared lifetime (1.408 tau0), of which the last age is 1.42. Conditions A to H, choice of the wave and settling numbers: `second_setting.md`. Reading: `run/logs/verdict_B.log`.

| E to 2 tau0 | lower end | upper end | S = 0, upper end |
|---|---|---|---|
| **form, partners as given** | .257 | .306 | .211 |
| **form, C = G R** | .067 | .129 | .082 |
| h from (5), as given | .244 | .293 | .207 |
| 1c's h | .244 | .293 | .207 |
| linear motion | .453 | .477 | .829 |

Before a word is read, the ends move by .090 both ways (net .041, form .049). A miss needs both lower ends at .5; "not killed" needs both upper ends at .25. With partners as given neither holds.

| Age / tau0 | .5 | 1 | 1.25 | 1.5 | 1.75 | 2 |
|---|---|---|---|---|---|---|
| exact, largest stretch | .552 | .277 | .232 | .207 | .238 | .271 |
| form, as given | .565 | .194 | .166 | .197 | .315 | .554 |
| form, C = G R | .595 | .264 | .197 | .177 | .187 | .293 |
| h from (5), as given | .570 | .142 | .060 | .022 | .007 | .002 |

**What the table shows, without a word attached.** The exact answer doesn't die by 2 tau0: from 1.25 tau0 on it stays at .20 to .27 and turns up slightly. The h-only answers do die. With partners as given the form's late rise is about twice the exact stretch at the last age; its miss there, .286 of the peak, is as large as the exact stretch then.

**Checks.** 24 lines, all met: settling (largest .0488, line .05: narrow), settings of all runs, half step 6.6e-5, no reruns, known answers, S = 0 with the form's own error 1.4e-4, tails, net (.041 at most), all ages count.

**May not be said:** a leaning either way; that two undecided settings add up to anything; anything on (1,0,1), on other choices, the cap or walls. The form's wave was taken because it settles there, which favours forms that don't come back.

**Limits and omissions.** C3 wasn't run at this wave. h with C = G R wasn't printed beside E with shear (at S = 0: .083). No second hand has read `exact.c`, `form.c` or `verdict3.py` line by line; the form was met by the judge's own program in the reference case. (0,0,1) and (0,1,1) don't settle at cut 10 with 48 ages; their 80-age change is .11 to .17.

**What blocks a sharper answer.** The late ages: there the two partner averages part (.554 against .293), and there the form needs many waves and ages. No line was set for the difference between the two averages.
