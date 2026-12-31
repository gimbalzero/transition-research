JUDGE REPORT  mode=DERIVATION  item=`push/wrinkles/page.md`, `programs/`  commit=b7e14fbb  (Ermintrud, 28 December 2026)

# VERDICT: right for ink, UNSOUND for a swirl. Nothing ready to freeze, and the wall test can't be run as written
Equation (1) is right and repairs the old factor. But (5), which carries it to a swirl, is wrong at the same order as the term it adds, and it is most wrong for the small partners that are meant to bring the end.

| Part | Ruling |
|---|---|
| (a) equation (1) | **SOUND**; "all between" too wide |
| (b) forms 1, 2, 3 | SOUND WITH LIMITS |
| (c) equation (5) | **UNSOUND** as an equation for a swirl |
| (d) comparison with h | inequality SOUND; its conclusion holds for ink only |
| (e) viscosity to zero | SOUND WITH LIMITS |
| (f) equation (6) | SOUND for ink at second order; **"covers the held wave's viscous part" UNSOUND** |
| (g) page, programs, logs | agree; slips and one omission |
| (h) cheapest test | **NOT TESTABLE** as written |

[H] by hand, [K] own program, [T] their logs. Numbers 10 and 24 are unused. No fitted or measured number found.

## (a) Equation (1)
1. **Right** [H]. Own walkers, three dimensions, random gradients [K, `p1.py`]: four cases within two sampling errors.
2. **Factors 2 and 4 are limits only without shear and at first order in nu** [H; limits]. The factor 3A would need, from the page's own `order.log`: 1.66 to 1.77 (nu .2, lasting, no shear), 1.69 to 2.27 (nu .02, lasting, sheared), .2 and even -3.6 (nu .2, sheared). So "all between" is wrong.

## (b) The forms
3. *Form 1.* The bracket is (1 - e^(-x'/2))(1 + e^(-(x-x')/2)), never negative. So **0 < F <= 1 is proved where partners' averages are nowhere negative over age** [H]. Otherwise not shown; the page doesn't say so.
4. *Form 2.* Right at second order [H]. No bound. **The lasting row isn't converged in the net, unsaid:** .50 and .022 on net 3, .58 and .037 on net 5 [T].
5. *Form 3.* Right [H]. 0 <= F <= 1 proved if all g_q >= 0; that can fail for any partner whose memory swings, not only for drifting waves.
6. *Chosen but not listed* [limits]: whether C_q is taken at fixed places in the mean flow's labels (the walkers) or on paths (`kaneda.py`, and any use with C = G R). Equal at second order, not at full strength.

## (c) Equation (5) [decides]
7. **It doesn't follow.** I solved the linearised exact equations around weak lasting partners in a round box, read on the nudged path (`p2.py`). Without viscosity the result equals h to five digits. The viscous part, over what F gives:

| partner's wave / swirl's | .3 | .7 | 1 | 1.5 | 3 | 6 |
|---|---|---|---|---|---|---|
| [K], partners held | .86 | .69 | **.50** | .27 | **.08** | .04 |
| [H], S and Z of next-form's (6) to (8) | .85 | .66 | .50 | .32 | .16 | .12 |

   The rows differ because held partners don't decay; with that put in, hand and program agree (`p5.py`; at 6 up to higher powers of nu). Short memory gives a like fall, but such given partners aren't exact solutions.
8. *Dropped, all of the same order as what is kept:* the swirl stretching its partners, c_q q^T; the shift of partners' paths, Z; and pressure on the bent piece.
9. *Counted twice:* not with S and Z if they are left out, as said. **With h, in effect yes:** for partners smaller than the swirl, h has already removed most of the bent piece, and F lets viscosity destroy it again. "No double count with h" falls.

## (d) Against h
11. M_q <= ... is right [H; T] for round D, short-lived partners, and the one polarisation h acts on.
12. "Wrinkles weigh about as much as h, partner by partner" holds for **ink**. For a swirl point 7 says much less from q = k down in size (shown at second order only).
13. **The named missing proof is not enough.** A positive sum is neither sufficient (the main flow may feed more) nor necessary (viscosity helps). Missing: a valid equation for the swirl; the sign with drift, lasting partners and lopsided D; a loss larger than L's feeding.

## (e) Viscosity to zero
14. Tables come out of the logs; my own march repeats form 1 within .01.
15. **Form 1's error grows as viscosity falls, unsaid** [decides for use]. Walkers over form 1: 1.26, 1.43, 1.58, 1.73. Per factor 5 in nu walkers add 4.7, 5.4, 6.0, form 1 2.7, 2.7, 2.6. So "like ln(1/nu)" fits the forms; walkers recede at least that fast.
16. "It settles" is a property of form 1 on a made-up range without h, main flow or walkers. It is no evidence about a fluid.

## (f) Between walls
17. (6) is right at second order for ink, sign included; F = 0 at the wall on the walker's side is right for spanwise velocity with k_z = 0 [H].
18. **The held wave has pressure as soon as partners vary across the span** [decides]. Lasting partners, box, nu .02, q = 1.5k, turned towards the span by 0, 30, 60, 90 degrees: true viscous part over ink's **1.00, .64, -.09, -.45** [K]. It even changes sign. The judge's cell is full of such partners.
19. (6) has no bound. Written for the box (`p3.py`) at ages 4 and 8: memory 1: .80, .33 (walkers .83, .53); lasting: .63, **-.97** (walkers .78, .48; net not converged).
20. "More than half through partners": 62% of the loss rate at ages 6 to 12, but 31% at 12 to 16 [T]. True only with its ages and nu .0002.
21. **So (6) can't carry a test on the held wave.** Any such test would have to state beforehand: the one equation joining (6) with h, with main flow and viscosity counted once (F and Ĝ both hold the main flow here); how pressure on bent pieces is treated; which averages go in, and whether they are possible; cap on or off; ages, steps, heights; what counts as "ended"; and the closure's error against exact answers in the same cell, since the forms forget too early and so lean towards a pass.

## (g) Page and programs
22. Same equations. `order`, `late`, `wall`, `lasting`, `lemma`, two blocks of `strong` and one row of `kaneda` replay to the printed digits.
23. **Omitted** [limits]: `strong.log` has full-strength sheared rows; the page shows only S = 0 and doesn't say so. (1,0), nu .02, ages 6, 8: walkers .24 .09, form 1 .05 .002, form 3 .17 .05.

## (h) The cheapest test
25. As written it can't be run: no equation gives the held wave's answer with h, and "last age" and line are open. With (6) alone the question isn't tested, as exact ink can't grow. Once stated it could fail, but a pass would show little (points 15, 18, 21).

## May be said
"For ink, viscosity's work on wrinkles has an exact second-order form for any partner memory and any uniform gradient (two hands). A partner stretches the parting there was at the meeting; 2 and 4 are its limits at small viscosity without shear. Three closures share it to first power in viscosity; at full strength with lasting partners all forget far too early." "For a swirl this isn't the viscous part: at second order it is half as large for partners of equal size and about a tenth for partners three times smaller."

## May not be said
That G = F Ĝ follows; that wrinkles match h for a swirl; that small partners end a swirl's memory; that the end settles at high speed in a fluid; that (6) covers the held wave; that any form replaces the cap or is ready for a wall test.

## Not checked
Point 7 with main flow, at full strength or between walls: the ruling on (5) is at second order. (6) in a wall run. Form 1's bound with swinging partners (my search failed on step artefacts). `two`, `blow`, the rest of `strong`; outside papers. `verify_logs.py` can't take .txt files. Nothing refused, no closed file opened, nothing changed in the repository by me. Beside this: `p1.py`, `p2.py`, `p3.py`, `p5.py`, logs.
