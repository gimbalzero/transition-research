JUDGE REPORT  mode=AUDIT  item="pairs around one real streak: result.md, with turned-head/"  commit=d0507421
Judge: Richlinde, 1 January 2027. [O] my own sum on committed outputs, [R] read in files. Errors are one standard error unless said.

**VERDICT: UPHELD WITH LIMITS.** The table, the lines and "no success wording" stand. "Push within 3%" is a central value at net 20 and, at slope .75, a right push out of swirls 16% too strong. "Doubles the push" compares two readings of one state, seen afterwards, and must not be called what ordinary pairs would give. The turned-shear claim missed its lines, as stated.

| Claim | Ruling |
|---|---|
| Push .98, 1.00, .98; E .95, 1.10, 1.16; no success wording | **stands**, pooled yardstick, net 20 |
| "Push within 3% at every slope" | **stands with limits**: central values; 5% with two errors by draws, more at .25; exact runs' step not shown to 3% |
| Pooling rule | **fair**; "settled as chance" is stronger than shown |
| "Keeping the streak real doubles the push" | **doesn't stand as worded**; a narrower sentence does |
| Companion: no settled state up to t = 90 | **stands** |
| Turned shear, both steps missed | **stands**; "a fixed share" isn't earned (and is withdrawn) |
| "Pairs take in 3 to 6% too small a share" | **stands with limits**, as a number; not as the cause |

## FINDINGS, most serious first
1. **DECIDES ("doubles"; "what ordinary pairs would say").** The first column isn't ordinary pairs.
   - It is the program's `-int Sig_vu` for the wave (0,0,1), read in the swirls of the run *with the real streak*. Ordinary pairs would have swirls of their own. The only such state here is s = 0, which isn't settled, and the table gives it no exact value.
   - Both columns are force per steady slope, so the unit is the same. They aren't the same reading: column 1 is the first-order answer to one more infinitesimal wave, averaged over phase, with C and G of the swirls left as they are. Column 2 is the whole push of the held streak divided by its slope, with C and G changed by it.
   - Nearly all of the factor is there at the weakest streak and it *shrinks* with slope: 1.93, 1.84, 1.73 (window means, step .15) [O]. So it isn't a gain from the streak being strong. What the pages rest it on ("a strong streak's pull is exact") isn't shown to be its source.
   - "Half to all" is .51, .54, .56 of the pooled exact push. "Doubles" fits .25 only; 1.7 to 1.9 covers all three.
   - **Seen afterwards.** The kernel was printed from the first run and C2 asked for it at s = 0. No line or expected size for the other slopes was pushed; the table first appears in 5a16283d (20:18). The gate had seen similar weakness of ordinary pairs, so the direction was no surprise.
   - *The kernel's check.* The page says it has none. The committed outputs hold a partial one [O]: at short times both readings must agree, and push/kernel is 1.023, 1.06, 1.13 at t = .15, .3, .45, the same at all slopes within about 1%; it then swings and levels at 1.95, 1.86, 1.75 by t = 30 to 90 (raw step). So sign, factor and normalisation are right. Its settled size isn't checked by a second program, and it moves 3.5 and 7% from step .3 to .15 (1 to 2% still to go). The free flow's judged .54 (steady, kernel) is of the same size, but from another flow.
2. **DECIDES (how far "push within 3%" reaches). The push is right with the wrong swirls, and the page no longer says so.** Push per energy, theory over exact, pooled and carried to step 0 [O]:

   | s | push | E | **push per E** | squeeze | brake |
   |---|---|---|---|---|---|
   | .25 | .99 | .95 | **1.04** | .70 | .79 |
   | .5 | 1.00 | 1.10 | **.91** | .69 | .92 |
   | .75 | .98 | 1.16 | **.85** | .66 | .97 |

   C8 asks for push per E beside each word. It is given at .25 only (.95, by the old yardstick; now 1.04). At .75 a push 15% too weak per energy meets energy 16% too large. The three right values are then no three independent successes.
3. **LIMITS ("3%").** Two errors are 3, 3 and 2.4%, so the push lies between about .95 and 1.03.
   - *Step of the exact runs.* All are at .025. The only half-step test at net 20 that I could read gives M 5% smaller at .25 (1.1 errors); at net 8, .75, it was 6% (2.6 errors). So a numerical error of a few per cent in the yardstick isn't excluded, and the page doesn't name it.
   - *Net.* The exact push at net 40 is -.155, -.155, -.142: 24, 18 and 8% above the pooled net-20 values [O]. "3%" holds for net 20 only.
   - "Within 3%" is no frozen wording. The frozen row is .85 to 1.15, and the push lies wholly inside it.
4. **LIMITS (C6 not carried out as written).**
   - *Half step on the settled state:* never done at net 20. It was replaced by a double step, a change declared beforehand. But the same rule asked for the half step "if that, with two errors, moves push or E over a line". That happened at .25 (push .84) and at .5 (E 1.10 +- .02). It wasn't run, and the page doesn't say so. No verdict hangs on it, because .75 misses by more.
   - *Longer past on the settled state:* compared up to t = 48 only, at .25, step .3. None at .5, .75 or s = 0. The gate had warned that a short past looks right early and is wrong late.
   - *The outputs of both .25 checks (step .3, past 10.8) aren't in the repository.* Their figures can't be replayed. Those at .5 and .75 can, and agree.
5. **LIMITS (yardstick at .25).** The three sets by draws: -.1383 +- .0052, -.1183 +- .0035, -.1252 +- .0024.
   - They don't sit well together: chi-square 10.2 for 2, chance .6% [O]. A byte-equal repeat rules out a program fault on that run and the third set lies between the others, so chance is the best reading. It isn't "settled". By batches the gap was 3.8 errors; that figure was dropped from the page.
   - Widened for this spread, the error is about .004 rather than .0019, and the ratio .99 +- .07 (two errors).
   - *The rule is fair.* It was pushed at 17:39, seed 73 was filed at 18:09 and 18:24, the sizes 512 and 256 were named, nothing was added later, and seeds don't overlap. It was written after seeds 71 and 72 were read and after seed 73 had started. All other ways give .965 to 1.003 (without 72; without 71), so no word hangs on it.
   - Not said: half-step draws at .25 exist and are left out of "all draws of all seeds". At .75 the pool was already known when the rule was written.
6. **LIMITS (the judged held-streak page).** The sign and its word aren't touched. Its numbers for net 20 at .25 are [O]:
   - rho with N at s = 0: 2.25 becomes **2.04 +- .07**, still wholly above 1.5. With N of the run (-.070 and -.071 in two seeds): 1.99 becomes about **1.78**.
   - "At .75 the push per slope is 7% weaker" **falls for net 20**: it is now 5 +- 2% *stronger* than at .25. M(.5)/M(.25) is 1.05, not .95. The weakening rests on net 40 alone, one set of draws, two errors.
   - Push per swirl energy falls by 37%, not 43%. Net 20 to 40 at .25 is 24%, not 12%.
   - `buckling-sheets/page.md` carries no note of this; the warning stands in result.md only. Ceridwen's wordings A, B and E need the new numbers.
7. **LIMITS (companion).** C1 applied right [O]: E .5781, down 1.9% between windows, 7.4% over 30; brake .0626, down 2.7% and 10.9%. Falls shrink by .76 to .77 of the one before, so about .54 if that goes on.
   - Three states are mixed up: net 8 starves (.19, falling 8%), net 20 falls ever more slowly. "Without one they are a quarter or more too weak, with one they live" quotes a ratio that C1 forbids and suggests death at net 20, which isn't shown.
   - "As the plan says, no ratio": the plan also asks for a comparison *at equal times, called that*. It isn't given.
   - What it allows: in this box a streak held from outside, slope .25 or more, lets pairs settle where without it none was found by t = 90. A held streak feeds the swirls for nothing. Nothing follows for a living streak.
8. **LIMITS (claim.md, the pushed wording).** Applied as pushed: E below .62 and no settled state. But the sentence "for pairs a real streak does more than strengthen the shear" says more than the miss shows. What failed is a parabola through three slopes carried to s = 0, with the steepest slope chosen. Pairs on even shear at nu/G = .0388 were never run. A steep fall near the edge of dying, which the page itself names, would give the same miss without any work of the streak. Right reading: *this form of the claim is wrong; what the streak adds is open.*
9. **LIMITS (second_step.md).** Misses stated rightly; my numbers from the raw budgets: intake per energy .4416, share .2450, E 2.582, the other step within .7% (page: .4%) [O]. "Fixed within 3%" was never a constant: .2748 to .2662 is 6 errors.
   - The remaining reading holds as a number: .941 and .974 of the true share, whatever G is taken, two slopes, one net.
   - "That is why pairs' energy rises too steeply" isn't earned. By the page's own split, of the rise .20 in the log of the ratio .13 comes with intake and **.07 with handing down** [O]. And it is bookkeeping, screen-grade by its own question page, not a cause.
   - The pushed line for intake at s = 0 (.250 to .264) is still "out". The run is finished but not settled; the page doesn't say that the line can no longer be read as pushed. The side guess E = .73 missed too.
10. MINOR. result.md contradicts itself from top to bottom: "companion (running)" stands below its result; the old ratio .89 and push per E .95 stand unmarked in the lower tables. equations.md and answers.md still list -.138.
11. MINOR. Ledger Vivienne-0101-15 has the companion at net 20 as open and "answer it rightly" as the idea; with brake .79 and E 1.16 only the push did.

## The questions
**1. Conditions.** equations.md unchanged since dc60ec3a (08:41), before any settled reading. C1 recomputed: every "settled" and "not settled" on the page is right, net 8 included [O]. Resumed run at .25: 46 overlapping rows, all identical in every printed digit [O]. C3, C4, C5, C7, C9: kept [R]. C2: kept late and without the equal-time comparison. C6: finding 4. C8: finding 2. Machines: slopes ran on different ones; no theory run was repeated across two, the exact one was (author's record). The brake misses its line at .25 (21% against 15%), said.
**2.** Findings 5 and 6. **3.** Findings 2 and 3. **4.** Finding 1. **5.** Findings 7 and 8. **6.** Finding 9.
**7. Hidden choices.** Column 1's reading (phase average, lags to 8.1, swirls of the run with the streak); leaving out the half-step draws; the steepest slope in G (owned); E^(3/2) and the border at 5 (owned). Sentences that go too far: "keeping the streak real doubles the push", "what ordinary pairs would say", "with one they live", "for pairs a real streak does more than strengthen the shear", "strong streaks hand energy down better" (one net, strained at 1.5, as the page says). "The gain of this form, measured in one flow" is limited rightly.

**Standing.** A test of an assumption of the pair closure, not of a law. Nothing fitted. Baseline: none settled at net 20. No standard model shown.

## WHAT THE RESULT MAY CLAIM
- "In this cut flow (3:2:1, viscosity .04, net 20), with the longest streak held from outside, pairs about that streak give the push on its roll as .99, 1.00 and .98 of the exact one at slopes .25, .5, .75 (two errors about .03, at .25 perhaps .07; step of the exact runs not settled to this level). Their energy is .95, 1.10 and 1.16 of the true one, so push per energy is 1.04, .91 and .85. The squeeze is short by a third, the brake by 21, 8 and 3%. No success wording."
- "In the same swirls, the first-order answer to one more weak wave, with the swirls' averages left as they are, is .51 to .56 of the exact push; the full answer to the held streak is 1.7 to 1.9 times that. Seen after the runs; settled size of the first reading checked by no second program."
- "Without a streak no settled state was found up to t = 90 at net 20, nor up to t = 150 at net 8."
- "Both pushed lines of the turned-shear claim were missed; it is wrong in this form. Pairs' intake per energy is .94 and .97 of the true one at .25 and .75."
- Held-streak page: "rho = 2.04 +- .07 and about 1.8 at net 20 with all draws; the sign stands."

## WHAT IT MAY NOT CLAIM
That a real streak mends pairs, or the push in general; that ordinary pairs would give half *in this set-up*; that the gain comes from the streak's strength; "within 3%" without net 20, the errors and push per energy; any size at a finer net, other viscosity, box or wall; anything of a living streak; starving at net 20; a cause for the energy's rise; that the held push weakens at .75 on net 20; that the streak adds something of its own beyond shear, as a shown fact.

## NOT CHECKED
- **The draws themselves.** All `.sealed` files and the folder `held/sealed/` are closed to me by the words of my brief. Pooled pushes and errors are recomputed from the per-set lines in `push.txt`, not from draws; E, N and intake from the `.budget` files. Whether the repeat is equal byte for byte rests on the author.
- Step .3 and past 10.8 at .25 (not committed); brake yardsticks; cov.py; the two programs rerun (no theory runs allowed; I read the fast one's readings, not its whole algebra); kernel at late times; net 40 of the theory (never run). The held-roll audit: not read. The held-streak and nudge audits and the two on what is kept and who pays: read in part.
- *Limits kept and touched:* one of my commands would also have read two logs in `held/sealed/`; the guard refused it and I didn't repeat that part. Earlier listings showed me names of sealed files, no contents. Several tool outputs were too long and were cut; I asked again with less and opened no stored copy. No commit, checkout untouched, no processes left.

Programs: rd.py, an.py in /tmp/claude-0/s/755704392552/scratchpad/judge_streak/ ; the s = 1.5 and log-split sums were one-line reads of the `.budget` files.

Ledger: three changes, no new line.
1. Vivienne-0101-15. idea, last part: "with the streak kept real, pairs for the rest give the right push." why: "shown: push .99, 1.00, .98 of the true one at net 20 (two errors about .03); energy .95, 1.10, 1.16, outside 1.1 at .75; push per energy 1.04, .91, .85; brake .79, .92, .97. No success wording." happened, add: "Without a streak no settled state to t = 90 at net 20 (E .578, falling 1.9% per 9 units). In the same swirls the first-order answer to one more weak wave is .51 to .56 of the true push (seen afterwards, kernel's late size unchecked)." taught, add: "A right push can come from swirls too strong that push too little." open: take out the companion at net 20; add "half step and longer past on settled states; step of the exact runs". judged: "with limits", source this report.
2. Vivienne-0101-16. judged: "with limits". why, add: "the miss at s = 0 is of a curve carried from three slopes; even shear at nu/G = .0388 wasn't run, so what a streak adds isn't shown." taught: "the share is short by 6 and 3%; of the too steep rise of energy about a third goes with handing down, not intake."
3. Vivienne-0101-6. why: "1.7 to 2.3" becomes "1.7 to 2.0 (all draws at net 20)". happened: "falls by about 40 per cent" becomes "37 (net 20, all draws) and 41 per cent (net 40)"; add "the push per slope doesn't weaken at .75 on net 20."
