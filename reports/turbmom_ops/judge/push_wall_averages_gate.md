# JUDGE REPORT, mode GATE: `push/wall-averages/design.md` at 70460f38 (Hadwig, 27 December 2026)

**VERDICT: CLEARED WITH CONDITIONS.** The reading K is sound, and K = 0 marks no memory. But the design isn't a frozen plan: start III may be blind, several ways of ending have no rule, and the outcomes table says more than the cells can earn. No exact draw past age .19 before W1 to W13 stand in a committed page, with program hashes, and a judge has compared that page with this list.

## Rulings
**1. K: SOUND [limits].**
- *Exact flow:* the swirls at T/2 decide what follows. So K is the effect of everything at T/2 that isn't Gaussian. Without memory it is zero; the reverse doesn't hold (parts can cancel).
- *Closures:* by reading `tiny.py`, answers born after T/2 use nothing older, so K is only the exchange of trios born before T/2. The restart means the same for both: strangers with given averages.
- *Wrong reasons to pass:* a form with half the memory, or 1.5 times it, lies at .50. An error common to both legs drops out; Y must catch it.
- *The doubt is small, in closures only.* I forced the stand-in truth's R on each form up to T/2 (4 waves, U0 6, truth linear + h): 1c .18 becomes .20, fixed places .24 becomes .26, memory off 1.05 becomes 1.18. Start energy 10% off moves K by 7%.
- *Undefined:* what each half restarts from, and the restarted leg's own start error. In exact draws at age .19 (restart at .094, 16000 pairs), K as written gives M = .24 [0, .50]: useless. With that start error taken off through linear motion, as in Y, .11 [.05, .15].

**2. Lines: acceptable, incomplete [decides].** No exact K was seen, and 1 is what no memory prints by definition. The order must be said (W13). Gaps:

| Way the run can go | What the text says |
|---|---|
| step changes of closures and draws | never added to the ends |
| half step <= .01 | of what? .01 of Y is .06 to .08 of K |
| a miss, or memory off, with a wide interval clear of every line | "undecided". On made-up data memory off has half widths .11 on average, up to .20: often above .12 |
| memory off + cap "not solved" or "undecided" | nothing |
| "memory not tested" and the form misses | nothing |
| fixed places prints negative averages | nothing |
| 8 + 8 modes differ | no line |
| control net: point or ends? may such a form still earn a plan? | nothing |
| U0 = 0: which start? | nothing; "7 cells" doesn't cover six, the control net and U0 = 0 |
| "near wall", age 3 | no line; not said what is printed |
| short age undecided, or a program fault found there | nothing |
| linear + h read first, or "one reading"? | both stand |
| Uv undecided everywhere | passes as "nowhere wrong" |

*Short age is nearly blind to memory.* The author's own log has memory off passing .08, even without cap (.054, .073). Full form and linear + h agree there to .002. It checks start, products and source, never S, Z, D, F.

**3. Start III may be blind [decides].** Not looked at by the author. Closures only, 4 modes a kind, distance of memory off + cap in K:

| Start III | against linear + h, 4 / 12 waves | against the full form, 4 waves | linear + h against the full form |
|---|---|---|---|
| U0 3 | .73 / .73 | 1.53 | .60 |
| U0 6 | .54 / .66 | 1.19 | .72 |

If the truth is like linear + h, both cells can end as "memory not tested"; then five follows can't occur. If it is like the full form, linear + h can't follow there.

*Likeliest end: "decides nothing".* From the author's own guesses (independent cells, by hand), a cell follows with chance .5 for the full form and .4 for linear + h; five of six with .1 and .02 (about .5 and .4 if all cells share a fate).

**4. Outcomes [decides].**
- *"3 or more miss" may stop spending, not end a form.* With 26 trios (I count 26; the control net has 17 waves, 52 trios) rings may be the cause, and the control is nearly as sparse: it can show a net effect, not exclude one. "Second order ends" and "reading on paths ends" aren't earned: four forms, one net, one viscosity.
- *"5 or 6 follow" earns permission to write a plan,* no evidence for a steady state. By its own words it says nothing on gaps 5 and 8.
- *If only one form follows, a number has chosen it,* against rule 3 of `push_12_26.md`. W10 closes this.

**5. Uv [limits].** Fair as a word, weak as a veto. From 4 to 6 modes linear + h goes from .18 to .33 and memory off from .77 to .42 (their logs). The partners' change is .17 of all carried momentum in start I (U0 3) and 1.8 to 2.1 in start III, so one word means very different errors.

**6. The cut [decides for the full form only].** Linear + h, 1c, fixed places and memory off don't use the shares. See W2.

**7. Numerics [limits].** 24 against 36 ages: enough, if added to the ends. Number of time steps of the draws: missing. My made-up data (4 waves, 12 ages, 16000 pairs) give half widths in K of .07 to .09 for a right form (largest .16), not .05; the 95% ends held the truth in 97 to 100% of 60 trials at M = 0, but only 78 to 85% at M = 1. At 128000 pairs the draws cost 50 to 100 core hours, not 6 to 12. *Throws:* own seeds make the sampling independent, not the misses: three starts, two speeds, one viscosity, one net.
*Row guard, run by me:* clear at 12.5 and 17.7, but only with height from the wall. As written, `stress(y)`, it raises an error. At U0 = 0 it refuses.

**8. Order: RIGHT.** Full form hashed before any draw, or out for good on this flow. So for every form and the scorer.

## Conditions, to paste
- **W1 Order.** "(a) Shares checked. (b) Programs, estimator test, short age. (c) All closures at 24 and 36 ages, scorer and draw program: hashes pushed. (d) All draws. (e) One reading of all forms at once. A form not hashed at (c) is out for good on this flow. A fault at (b) is repaired, shown to the judge, and the short age repeated with new seeds. A fault after the first draw past .19 ends the test without an answer."
- **W2 Shares.** "The second hand derives the single-trio rate from the equations without the author's programs, and compares it with a reading taken from followed swirls with only the trio (k,q) kept: three cases (U0 = 0, moderate, strong), two wave pairs, two mode numbers, miss <= 1e-4 of the second-order rate; q and -q summed give the judged (7). The program that runs passes the same cases. If this fails, or several shares are exact for different readings, the full form is left out, unless one share follows from the reading's definition, written down before any closure is solved with it. The others go on."
- **W3 Flow.** "Energy 12 is the sum of tr R over all 24 waves, integrated over height. II and III multiply amplitudes by .33 on both sides of R, then rescale to 12. U0 = 0 is run once, start I, own seeds, outside the count. Eight cells in all. Age 3 is not run."
- **W4 K.** "Blocks of 500 pairs; each block restarts from its own R(T/2). The restarted draw's start error is taken off through linear motion. Halves are even and odd blocks. If <K_a,K_b> isn't positive in every redraw, K is undecided."
- **W5 Ends.** "95% from 2000 redraws of blocks within halves, moved outwards by the closure's change from 24 to 36 ages (36 is scored) and by the draws' half-step change, each over the size of the quantity itself. The number of steps is written in the plan; half step on the first 500 pairs, same draws: Y, K and Uv <= .01, .05, .05 of themselves. Before (c), made-up data with known M = 0, .2, .5, .75, 1.5: the ends hold the truth in at least 93% of 200 trials, else they are widened by one factor fixed there."
- **W6 Noise.** "Pairs double while any interval contains a line of its reading and its half width is above the limit. An interval clear of all lines needs no more pairs. The program shows only 'double' or 'done'. At 128000 pairs, or when the hours written in the plan are used up: undecided."
- **W7 Short age.** "Start I, U0 6, the plan's net, age .19: upper end <= .08 in Y and <= .20 in K (restart at .094) for all forms with memory, half widths <= .025 and .05. Undecided at 128000 counts as a miss. This doesn't check S, Z, D or F."
- **W8 Blind cells.** "After (c), before any draw past .19: a cell is blind for a form if memory off + cap lies within .60 of it in K, over that form's K. A blind cell can't follow. A form with two or more blind cells can't earn 'go on'; this is published before the draws. If that holds for every form, no draw is made and the design goes back to the judge."
- **W9 Words.** "'Memory not tested': memory off + cap has its lower end in K below .50, or is undecided or not solved. Such a cell can't follow; it can miss. Negative averages below -1e-8 of the energy, or a solve that breaks: 'not solved'. Undecided, not solved and in between count as neither. The cap is certified at every use (no amplification above 1 + 1e-10, best to 1e-6), and by a second method on 100 made-up cases."
- **W10 Outcomes.** "*Go on:* 5 or 6 follow, none misses, Uv decided in at least 5 cells and nowhere wrong, control net unmoved: a plan may be written; no solve before it answers gaps 5 and 8 and whether memory ends with lasting partners. *Stop:* 3 or more miss, in two starts and both speeds, control net unmoved: we don't solve that form between walls on present evidence. *Uv wrong in 2 or more:* the same. Else: decides nothing. Which form a plan would take is written with its reasons on paper before (d); words can only strike forms out."
- **W11 Control net and modes.** "Moved: the point value of Y or K differs by more than .15. A moved form can earn neither go on nor stop. 8 + 8 modes: closures only, start I, U0 6; if the distance from memory off + cap to linear + h moves by more than .05 (Y) or .15 (K), all words read 'on 6 modes'; if by more than .10 in Uv, Uv is outside the count."
- **W12 Printing.** "Per form and cell: the words for Y, K, Uv; yes/no checks, pairs, seeds, hashes. Not printed: M, its ends, R, Y, K, energies, -<uv>, profiles, any order or difference of forms. M and ends stay local, hash pushed, for the judge; averages are deleted after the audit. 'Near wall' is dropped, or gets the lines of Y and stays outside the count. No closed record is opened, and no word is cited as a guess at one."
- **W13 Guard and statement.** "Guard called with `with` before each closure solve, `stress(eta) = U'(1-eta)/U'(1)`, eta from the wall; at U0 = 0 it can't be asked. The plan says: 'K's lines were set after seeing closure distances and exact draws to age .19, before any exact K at one lifetime. The likeliest end is that nothing is decided.'"

## What may be said
| Outcome | May | May not |
|---|---|---|
| Go on | "On 12 waves between walls, mean flow held, three sudden starts, one lifetime: this form's averages lie within a quarter of the exact ones and its memory reading within a half. A plan may be written." | right memory, justified paths, better than another form, steady or turbulent states, right stress |
| Stop | "On this small net, from sudden starts, this form misses by half in averages or by three quarters in the memory reading. We don't use it between walls on present evidence. Rings of few waves aren't excluded." | second order, paths or C = G R is dead; "its memory is wrong" from K alone |
| Uv wrong | "The change of carried momentum by partners is off by two thirds or more in these cells." | the stress is off by that much |
| Memory not tested | "Memory without partners does nearly as well here." | support for any form |
| Nothing | the words of the cells | a leaning, "nearly", a second run |

If a form misses at U0 = 0 too, add "not about the mean flow".

## Not checked
The shares; the full form at 12 waves with 6 + 6 modes; start III at 6 modes or with the full form on 12 waves (my 12-wave runs have 8 ages); a second program for any closure; `tiny.py` line by line; costs by timing; literature. My exact draws: age .19 only. Nothing refused, no closed file opened, repository unchanged. My programs lie beside this; `tiny.py`, `early.py` and the guard are copies.
