JUDGE REPORT (Radegund)  mode=GATE  item="C1, form on flow C, endless box"  commit=22b7011aa25316a453a5cb4319a64be97dc34a7b
VERDICT: NOT TESTABLE as written
The programs hold up in what I tried, but the lines let two readers reach different verdicts: a run grid with two readings, draws' numbers pinned to no commit, a teeth rule that can cancel a plain miss, and consequences that overlap or are missing.

Paths: L = reports/turbmom_ops/push/kaneda-shear/lines.md (section C1); PB = .../endless_box.md; P = .../programs.

FINDINGS (most serious first)
 1. [decides] "The draws' value" and its errors are pinned to nothing (L:168-179, L:197). No commit, hash, file or formula in the lines gives the value or the error table (PB section 5 has only "[F(+S)-F(-S)]/2S"). Box-corrected or raw, which set of draws, which run: not stated. The order is that the form's answer goes to version 10 first and the values are named afterwards, so whoever names them does so knowing the answer. The bands therefore cannot be checked against committed data here. The box term is most of the band (3.7 of 3.8, 4.0 of 4.2). The one method PB gives for the box effect (the linear answer on both) shows almost none: .2180 against .2180.
 2. [decides] The teeth rule does not do what it is meant to (L, "Teeth"). If linear motion is inside both limits there is "no word on form or pairs from sigma, whatever they give". Example: draws = linear = .218, form = .26. The table says "misses sigma"; the teeth rule says no word. A flow that cannot credit the exchange can still convict it. The two rules contradict each other. The rule also says nothing when linear is inside at only one time (a pass at that time shows nothing), and nothing on whether the numerical error is added to linear's limit.
 3. [decides] The run list forks (L, "Runs").
    a. "largest label 21" (and "28 at dk .5"): reading A is a largest wavenumber K=21 (84 sizes at dk .25, PB section 6 "label N dk"); reading B is the programs' argument N=21 (K=5.25). On a made-up start (width 2/9, viscosity .1, step .05) reading B moves the form's sigma by +3.9% at t=.8 and +2.2% at 1.6, against limits of 7.6 and 8.4.
    b. The beside runs do not all state their grid: the step and K of "dk .5", and the step of the K=28 pair.
    c. "the three changes ... nearest the scored run": the size change can be .5 to .25 or .25 to .125 (the latter at another step); the step change can be .05 to .025 or .025 to .0125.
    d. "else the scored run is refined first": which of the three is refined, and what happens if 1% is never met, is open. The choice would be made with the form's numbers in view.
 4. [decides] Outcomes do not map one to one onto consequences (L, "What each outcome makes us do").
    a. A teeth "no word" has no consequence. The edge "no word" (one out, one in, under 3x) has none either, unless "No miss" includes it, which is not said.
    b. A miss by both with pairs nearer triggers both the first and the second bullet, which order different work.
    c. "Miss, pairs none" can mean "pairs do not miss" or "pairs have no word".
 5. [limits] The first bullet's wording outruns the test. "The path reading costs momentum in weak shear" is applied to a miss of either sign and to "wrong course in time". The form also differs from these pairs in more than where it reads (C = G R against carried two-time averages), so a difference between them does not isolate the path reading. This sits against the list's own "never ... that Kaneda's step alone is to blame". "Miss by both" names "three memories multiplied" as shared; the pairs carry C separately, so this is shared only loosely.
 6. [limits] The midpoint rule can contradict the table. With form = draws and pairs 12% high, pairs are outside the limit and the form inside, yet the draws sit only 6% from the midpoint: "can't be told apart", "nothing earned over pairs". "Nearer" needs the two closures more than about 15-17% apart when the form is exact. As a guard on a difference it is consistent (strict, unforced, declared); as a reading beside the pass/miss words it conflicts. Numerical errors are left out of its margin.
 7. [limits] Rule for one pass and one miss (claim 3). The limits are 2 x "together" (arithmetic checked: 7.6, 8.4; "together" is scatter and box in quadrature, which the lines do not say, and box is a systematic term). The ".8" correlation of the two times has no source in the file. "Over three times" (11.4, 12.6) omits the numerical error that the 1x limit includes: a fork between about 11.4 and 12.4. "Nearly one test" is applied one way only: 7.7% and 8.5% on the same side is a full miss, while 11% at one time and 8% at the other is no word. The 3x is declared unforced.
 8. [limits] The "never" list is incomplete. It omits: any other flow or Reynolds number (one decaying flow); anything on sigma by size or memory (no band, or no word); anything about the form with exact E(k,t). "No miss seen at this size (7.6 and 8.4%)" understates the size actually used by the added numerical error (under 1%).
 9. [limits] The "one use" of <u'^2> ("the miss may come from the energy") is an explanation available only after a miss. It must not soften the word.
10. [limits] The pair closure's first order has no end-to-end check (claim 5). The committed checks cover the exchange sum, kernels Sig and D against full tensors, linear motion, and energy. None tests the first-order assembly of dC/dt and dG/dt or their time stepping. I read that code (endless_pairs.cpp, prates and the step loop) and found no error; that is a reading, not a test.
11. [minor] Freeze record. The header says "20:25 UTC" but the commit is 20:21:26. P/logs/endless_known.log, block 3 (form, exchange on, width 1, viscosity .05) is close to a rescaled copy of this flow up to about t=.4; it is not at the deciding times. No script produces endless_pairs.log (I reproduced its two blocks by hand-chosen arguments). The "1.5 core hours" looks low beside PB section 3 (about 2 for the form alone).

WHAT I RAN (all in scratchpad/gate_out)
- P/endless_known.sh on a copy: output identical to logs/endless_known.log, mutant included.
- endless_pairs_check.py: 4.3e-16, Sig 4.9e-10, D 6.2e-10, as logged. endless_pairs linear (.03 .5 28 .05 1.6 1) and made-up (.05 .4 16 .05 .4 0 1) match the log.
- Own program (my_dia.py): textbook round direct interaction with its own coefficients and stepping, width 1, viscosity .08, dk .5, 20 sizes, step .05, to t=.8. All 14 values of <v(t)v(s)> agree with endless_pairs mode 0 to the six printed digits. It uses the same size grid and flat-triangle half weight. Zeroth order only.
- Convergence (claim 4), both programs, width 2/9, viscosity .1. Changes of sigma at .8 and 1.6: size .5 to .25 at most .044%; .25 to .125 at most .031%; step .05 to .025 at most .034%; .025 to .0125 at most .008%; largest wave 10.5 to 14 at most .003%. Far under 1%. The sum of sizes is a fair bound there.
- Neither program was run with exchange on for width 2/9 at viscosity .03.

ANSWERS TO THE SEVEN CLAIMS
1 No (2, 3, 4). 2 Arithmetic yes; source unverified; the edge rule is unforced and lopsided (1, 7). 3 Teeth no; midpoint strict and in places contradicts the table (2, 6). 4 Probably enough once the grid is unambiguous; shown only at viscosity .1 (3). 5 Zeroth order confirmed by my program; first-order kernels reproduce; first-order assembly and stepping untested. 6 Yes: choosing the draws' value or errors, which grid to refine, the grid reading, and which bullet applies (1, 3, 4). 7 Not yet (4, 5, 8).

CONDITIONS BEFORE THE RUNS (to be settled in the file, committed before any mode-0 run on the flow)
- The draws' values and error table pinned to an existing commit or a hash, with the definition of the value and of the box term, before the form's answer is passed on; the judge or another reader not bound by this gate's closures should check the errors against it.
- The teeth rule made consistent with the miss row, for both and for one time.
- Every run given as dk, number of sizes (or K), and step; which changes enter the error; what is refined and what follows if 1% is not met.
- One word and one consequence for each outcome, including both "no word" cases and miss-by-both with pairs nearer; numerical error stated for the 3x limit.
- The first bullet's wording held to what a miss of either sign shows.

WHAT THE RESULT MAY CLAIM (if run after those are fixed): whether the form, as coded at aacd4be, is inside or outside stated limits for total sigma at t=.8 and 1.6 on this one decaying flow at first order in shear, with the pair closure beside it.
WHAT IT MAY NOT CLAIM: "right" or "confirmed"; strong shear, streaks, settled state, walls, high speed, other flows; that any one term or Kaneda's step is right or to blame; anything from sigma by size or memory; "blind" without saying the author saw a rough form answer to t=.4, the draws' errors and the linear values.

NOT CHECKED: any draws value, their errors, and all of claude/v10-gas-of-swirls (closed); the form or pairs on the flow with exchange on (forbidden); an independent first-order pair closure; convergence at the flow's own viscosity; tools/verify_logs.py (I ran the scripts and programs directly and compared by diff or by eye); equations (1)-(8) again (judged earlier). Repository unchanged; only my own processes ran, all finished.
