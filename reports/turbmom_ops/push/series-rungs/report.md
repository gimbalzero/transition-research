EXAMINER REPORT  mode=EXAMINE  commit=321953906f8d991f6c52d86222fcdde61fa61691
# F3, "the whole series": do the rungs close in? (Edeltraud)
Lines: `lines.md`, sha256 b6f755769baa...338b9, 10:35:51 UTC, before any rung was computed. Addendum 0731abd0a3d4..., 10:41:43, before the 40 nets. No line was changed.

**AUDITED (Rosalinde, `judge/push_series_rungs_audit.md`, 27 December 2026): UPHELD WITH LIMITS. The core is PARKED, not dead.** These words replace the text below:
- "By my committed line the core would be dead there; by the house rule it is PARKED. The four forms are closed there."
- "At 0.2 to 0.35 of that strength, where the strongest trio has lost about 6% to 15% of its memory, form OG closes in (12 practice nets); SG passes L1 on 6 of 12 at 0.35."
- Legend of "none": add "or a hand-down that isn't positive (33 of 1280 answers)".
- "Which assumption broke" begins: "My guess, not tested:".
- "'Run once per form' was not kept: all 40 were run again after a program fault."
- *To be quoted:* "On 40 made-up nets of six swirls at half memory, the pair closure with one memory rate per swirl misses the energy handed to the weak swirls by 9% in the median (worse of two sign twins; worst case 45%), mostly too high, and by construction can't see ring signs. The next rung gets the sign right on 20 of the 22 nets where it matters by more than 3%; its size error, 7%, is not distinguishable from 9%."

## Verdict
**On the 40 six-swirl nets at half memory the rungs do not close in. All four forms are dead, each on L1, L2 and L4.** Beyond rung 2 the errors swing from side to side and grow, and then the
equation for mu, Q loses its solution. By my committed line the core is dead **there only**: "the self-chosen series is controlled, and its step is its error, at half memory".
At a fifth to a third of that strength the series does work (practice nets), so nothing is said against the exact splitting itself. The four forms share the self-consistent choice of mu, Q;
they differ in which two answers are kept and in how "unchanged" is read. A reader who doesn't count that as "built differently" should read PARKED.

## The forms
Rung r = order 2r. One mu and one Q per swirl. Kept unchanged: **G**, R and the whole answer to a nudge; **P**, R and the whole two-time average. **O**: every order leaves them unchanged. **S**: only the sum does,
as the equation is printed. OG at rung 1 is a known pair closure (Edwards-type energy balance, direct-interaction loss). S at rung 1 isn't one: it loses energy between swirls
(5% to 9% of the exchange in the median). Literal noise (1-c)^2 Q is dead by algebra: it can't hold one temperature.

## The 40 nets (W: larger error in ln h of the two twins; "none": no solution on the branch from c = 0)
| | OG | OP | SG | SP | line |
|---|---|---|---|---|---|
| median W, rung 1 | 0.088 | 0.080 | 0.207 | 0.851 | |
| rung 2 | **0.066** | 0.107 | 0.240 | 0.332 | |
| rung 3 | 0.107 | 0.088 | 0.316 | none | |
| rung 4 | 0.336 (0.148 where solved) | none (0.137) | none (0.253) | none (1.19) | <= 0.05 |
| nets with no answer, rungs 1 to 4 | 0, 1, 2, 18 | 0, 11, 4, 21 | 7, 1, 12, 23 | 18, 12, 24, 30 | <= 10 at rung 4 |
| L1 step 3-4 at most half of step 1-2 | 1 | 3 | 2 | 0 | 30 (fail < 24) |
| L3 rung 4 better than rung 1 | 4 | 9 | 7 | 3 | 27 (fail <= 20) |
| L4 last step covers the error, rung 4 | 19 | 10 | 10 | 2 | 30 (fail < 24) |
| the same at rung 2; rung 3 | 32; 28 | 21; 18 | 16; 17 | 7; 6 | |
- *Margins.* Not near a line. Of the 21 nets where OG has all four rungs, one passes L1, and none of the 40 has W <= 0.05 at rung 4. OG's median ln error by rung: +0.05, -0.05, +0.06, -0.09.
- *"Shrinks, but to a wrong answer"* isn't what happens (0 of the few that pass L1). It simply doesn't shrink.
- *No solution means a fold:* followed by arc length, 249 of 256 lost branches turn back (4 run off, 3 got stuck). For OG rung 4 this happens at 0.35 to 0.94 of the net's strength (median 0.61).
- *Baselines.* Bare series in c: useless (ln error 1.1 at the first order, then worse). Its [2/2] Pade sum: median 0.30, no answer on 8. OG's rung 4 beats Pade on 13 nets only; the self-chosen rung 1 is far better than either.
- *Hindsight, not a result:* OG at rung 2 is the best single stop (0.066, better than rung 1 on 21 of 40, a coin toss), and there the step covers the truth on 32 of 40. But the step's median is 0.15, over twice the error.

## Sign twins (22 nets with |D| > 0.03)
Rung 1 is blind (D < 5e-6). **Rung 2 sees them:** sign right on 20 (OG), 15 (OP), 21 (SG), 13 (SP) of 22; size within half on 12, 6, 6, 4. Rung 3: 18, 15, 10, 7. Rung 4: at most 8.
By the 90% line OG and SG carry the sign from rung 2, and lose it again above.

## Does the choice of mu, Q move the answer more than the step?
G against P: no. The gap exceeds the last step on 2 of 29, 1 of 24, 2 of 12 nets (O, rungs 2, 3, 4); gaps of 0.03 against steps of 0.14 to 0.21. O against S (G): yes at rung 2 (20 of 31) and on 4 of the 6 nets left at rung 4.
So how "unchanged" is read matters as much as a rung; which second answer is kept matters less. All pairs count only nets where both have an answer.

## Where it does work (practice nets 5001 to 5012, own exact answers; no line set)
| share of half-memory strength | OG median error, rungs 1 to 4 | L1 passes | last step covers | Pade |
|---|---|---|---|---|
| 0.2 | 0.020, 0.002, 0.0002, 0.0001 | 12 of 12 | 10 | 0.0004 |
| 0.35 | 0.043, 0.014, 0.002, 0.0015 | 12 of 12 | 10 | 0.007 |
| 0.5 | 0.056, 0.032, 0.013, 0.008 (1 without answer) | 8 of 11 | 7 | 0.024 |
| 0.7 | 0.067, 0.058, 0.061, 0.039 (4 without) | 3 of 11 | 7 | 0.063 |

On single trios carried to rung 7 at 0.35, three of four stop improving by rung 4 to 6 and then get worse (0.064, -0.019, 0.013, -0.011, 0.012, -0.015, 0.021). It looks like a series with a best stopping
point, not a convergent one; no proof. At half memory the nine trios with a settled exact answer behave like the nets: OG +0.10, -0.18, +0.16, then no solution or a negative hand-down.

## Which assumption broke
That demanding "R unchanged" tames the series. mu and Q must then equal physical rates, so they can't grow with the rung and hold the later terms down. In a one-variable x^4 model (`toy.log`) the same demand also
worsens with order (-0.07, -0.14, -0.25), while choosing mu so that the *last* order vanishes gives -0.075, -0.002, 0.002. That model passes my lines, so they don't kill everything.
On the nets that other choice (V, no verdict) didn't help: no answer on 33 of 40 at rung 4. My root search for it was crude.
**Worth another look if** mu, Q are chosen by a rule that isn't self-consistent and has a proof or a clean root for two conditions per swirl; or if the wanted flow is shown to sit at weak pushing (below about a third of this strength); or if someone sums the O series by a method fixed beforehand.

## Checks
| Check | Result |
|---|---|
| Weak pushing, against the exact series to order 12 | errors fall with slopes near 2, 4, 6 for rungs 1, 2, 3; **within my 0.5 only at 0.05 to 0.025 of the scale** (not at 0.1 to 0.4) |
| One temperature | exact to 3e-16, every form and rung |
| Second way | complex circle: agrees to 1e-3 only (I had asked 1e-8; its rounding error grows with the order); separate raw-moment code on nets 4, 22, 25: conditions met to 3e-12 |
| One trio, own random run | E 0.843, 0.262, 0.092 against exact 0.843, 0.263, 0.092, within 1 standard error (a first, shorter run was 3 off in one number) |
| Osmund's h by my own solve | net 36 agrees (0.1%); nets 1, 25 only bracketed (degrees 12, 14 not settled), so the 40 truths rest on his runs |

**Two program faults, both mine.** The first O code left mu out of the moments; the circle check caught it before any net was marked. After the 40 were run, a finer step showed that my follower jumped to another solution
sheet or gave up early in places (55 of 1280 answers). I reran all 40 with arc length; that is the table above. First pass: OG L1 1, L4 20, 15 without answer; the same verdict on every form.

## Cost
Per rung and net here: 0.2, 0.3, 0.6, 1.2 s (OG). Unknowns grow like n^d/d! with d = 3, 4, 6, 7 for rungs 1 to 4, and once more per swirl for the nudge. For 100 swirls, all coupled: 2e5, 5e6, 2e9, 3e10.
Rung 2 is feasible for tens of swirls, rung 3 isn't beyond that. Random sampling of the terms wasn't tried; with terms that alternate and grow it would also fight cancellation.
Solves: 1280 rungs twice, 320 for V, 250 repeats; walls: none; scored flows: none. One thread, except a few minutes where a practice run overlapped the first of the 40.

## Not checked
Turbulence, walls, many swirls. Other nets than Osmund's at half memory. Solutions beyond the first fold. Whether the series is truly asymptotic. The published papers (choice V is from memory). Whether another reading of the sentence does better.
Files: `lines.md`, `lines_addendum.md`, `lines.sha`, `series.py`, `redo.py`, `run40arc.py`, `anal.py` with `anal_arc.log` (of record), `anal.log` (first pass), `chk1`, `chk2`, `extra`, `second`, `last`, `tail`, `toy`, `forty_arc.jsonl`.

**Status (coordinator, 27 December 2026):** stored word for word; audited, see the top.
