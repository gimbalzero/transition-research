JUDGE REPORT  mode=GATE (with derivation check)  item=v5 lines_4 plan  commit=26fd625939b10ffb6032f6cf0f8baf5316fd424d  (Solrun)

VERDICT: NOT TESTABLE as written. It may run, as a SCREEN only, once items 1-6 of the list below are done.
One reason: "largest" can be read as the opposite set of waves, and two of the words do not mean what the table says (the control is not matched; form H does not keep "rings through large swirls").

CLAIMS
1 (exact removal): the linearity and the single removal are RIGHT by hand; two sentences built on them are not (findings 5, 6).
2 (form H): energy per trio per draw, equipartition of the bare exchange, H(0)=T, H(all)=exact: RIGHT by hand. "The border is a numerical limit" is OVERSTATED (finding 7).
3 (counts): held_count reruns identical to its log. What it says about flow S is limited (finding 9).
4 (the test can decide what it says): NOT RIGHT (findings 1-4, 8).

FINDINGS (most serious first)

1. [decides] "The n largest waves held, by the whole number a^2+g^2" (lines_4.md) forks. a^2+g^2 is the squared WAVENUMBER. Reading A (as lines_3: "largest wave (smallest |k|)"): the n SMALLEST numbers. Reading B: the n largest numbers, which are the smallest swirls. At n=12 (cover.py) A keeps .425 of trios whole and holds about .36 of the uncoupled-linear energy (rough proxy); B keeps .295 and .026. Check 1's second program is "written from this page", so it can take the same wrong reading and pass; n=0 and n=94 do not see the choice at all.

2. [decides] The control C(n) holds the same number of waves but not the same number of whole trios. On flow S (774 trios; cover.py; mean, spread over ties or draws):
     n=12:  trios whole  H .425  C .346(.014) | rings of 3 whole  H .148  C .083(.011) | of 4  H .076  C .043
     n=24:  trios whole  H .672  C .593(.010) | rings of 3 whole  H .391  C .278(.013) | of 4  H .279  C .190
Large waves sit in more trios, so "m_C - m_H >= 2e" can be met by trio or ring count alone. The first word ("a few large swirls carry most of the miss") cannot tell size from count, nor from held energy (.36 against .13(.10) at n=12). Scale, heuristic only: between L and Lr, +.19 in the 3-ring share went with -.21 in m; here the H-C gap is +.065 and 2e is about .05. Both shares are listed "beside it, no line".

3. [decides] The second word says "the claim on rings through large swirls fails". H does not keep those rings. A ring stays closed only if EVERY trio in it has a held wave; a ring through a held swirl with one trio of unheld waves is permuted open there. H(24) keeps .39 of 3-rings and .28 of 4-rings whole. So m_H(24)>=.8 can refute "holding the largest 24 waves mends this stress", not "the rings that matter pass through the largest swirls" (page.md section 10).

4. [decides] Words 1 and 3 are not one-way or not warranted.
 a. "but the control does as well" has no definition. Read as the complement of word 1 it is m_C - m_H < 2e, so a non-detection (also from a large scatter of C) is written as "the number held counts, not their size".
 b. Word 1 asks only m_C - m_H >= 2e, no size: m_H=.45 with m_C=.50 and e=.02 earns "a few large swirls carry most of the miss".
 c. "A blow-up ... gives the second word": a numerical failure, in any run including C, n=6 or a half-step check, would declare the physical claim failed. (The exchange is energy-keeping; a blow-up is not evidence about rings. result 3's audit, finding 10: for NaN runs the exchange column reads 0.)

5. [limits, claim 1] page.md section 10: "Pairs come out if the cross terms are dropped and the products in the own terms are replaced by averages." FALSE by hand. Pairs push x through d's FULL two-time correlation and full (damped) answer. Without the t'!=t terms, d is d_f plus trio t's own feed: everything d gets from its other trios is gone and the propagator is the bare exp(-n(t-s)). Take d unstirred, stirred x,y in trio t, stirred u,v in trio t': y(t)*(d's part from u v) is the whole of that push on x, and it is a t'!=t term.

6. [limits, claim 1] "these cross terms are what rings through d are made of" is overstated. The cross terms tie any two trios sharing d, with or without a ring (the example above has none, and dropping them there is wrong). Rings need them; they are not only rings. Also: exp(-n(t-s)) and the two terms are for one removed swirl with a scalar loss n. Removing many at once gives a time-ordered propagator with coefficients from the kept courses, not those two terms; and in flow S the linear part is a 3x3 matrix with the gradient, not -n.

7. [limits] "Move the border until the answer stands still": H is identically the exact flow once every trio has a held wave. By size that is at n=78 of 94 (cover.py). The test stops at 48 with no requirement that m stop moving (48 has no line and no check), so it does not show a border that converges with few held. H also needs N copies of the whole net at any n, as the page admits; no outcome makes it an equation.

8. [limits] Checks. (a) Only n=12 is compared with a second program, and "for n = 12" does not say H, C or both: a C that reuses one set in every run, or that equals H, passes all four checks; so does a wrong selection at 6, 24, 48. Energy checks cannot see wrong routing (result 3 audit, finding 6). (b) Check 4 is very loose against the lines: m may move by .15 (about 7e) with 128 copies or half step, enough to carry m_H(12) from .45 to .59; it is made at H(12) only, though word 2 rests on H(24). (c) Run length, burn-in and seeds of H and C are not stated; nor how e is formed (scatter over runs; what is shared between m_C and m_H); nor what happens if error .06 is missed because C's choice of waves scatters ("longer runs" or "more runs" is not allowed or forbidden).

9. [minor] held_count.py calls its set an "S-like disc"; S is the ring 1<=|k|<=2. On S itself: all 44 odd-a waves are trio-free (holds); contiguously from the smallest swirls up only 16 of 94 can go (greedy, skipping: 33). "Six-swirl nets: four of six" rests on one incidence pattern in the script.

10. [minor] Choices nothing forces and not in the list: held by wave, not by swirl (3 swirls a wave); the set fixed within a run; C matched by number (not by trios); |r| in m (an overshoot reads as miss); 4 and 8 runs; .06, .15, .08; which n carry words.

COST AND REACH
Timed here (T at 94 waves, one core, 64 copies, step .02, run 2000+100): .18 core h a run; .35 with 128 copies or half step. The listed runs come to about 8.5 core hours plus check 1: inside 15. Error of m from result 3's scatter (exact side shared): about .02-.023 for 4 T-like runs, so .06 is reachable; the unknown is C's scatter from the choice of waves (8 runs allow a per-run spread of about .17).

FORESEEABLE? Not known from the record; no program for H exists at this commit (git ls-files), so the lines are pushed first. But a count points at the outcome. My ring sampler gives L .34/.27 and Lr .52/.33 (3-/4-rings), matching the lines_3 gate's .34/.26 and .52/.33; they gave m=.87 and .66. H(12) keeps only .15/.08, H(24) .39/.28. So word 1 (m_H(12)<=.5) is unlikely unless size matters far beyond count, and m_H(24) may well land near the .8 line or in "open". This is a heuristic (the forms differ in which trios stay whole), not a result, and moves no line.
WOULD AN OUTCOME CHANGE ANYTHING? Word 1: yes (audit, wider range of sizes), if it can be told from count. Word 2: parks a form that the page already says is a simulation, not an equation. "open" and word 3: nothing.

WHAT HAS TO CHANGE BEFORE IT RUNS
1. Say which end is held, in terms that cannot be turned round (smallest a^2+g^2 = longest wave, if that is meant).
2. Either make the control able to separate size from the count of whole trios (and rings), or cut the words down to what "same number of waves held" can show.
3. Reword the second word to what H tests (holding these waves does or does not mend this stress), not rings through large swirls.
4. Define "does as well" as its own test, not as a failed detection; give word 1 a meaning that its numbers carry; a blow-up gives "no answer" and no physical word.
5. Checks: the second program covers every H(n) and C(n) set used by a word, including that C differs between runs and from H; state run length, burn, seeds, the formula for e, and what follows a missed error line; make check 4 tight enough that it cannot move a word, at every n a word rests on.
6. Strike or correct the "Pairs come out" sentence and the "rings are made of cross terms" sentence in section 10 (they are not needed to run, but the lines cite that section), and add the unlisted choices.
May it run then: yes, as a SCREEN of one flow. No further science gate is needed for wording-only changes if each is checked against this list; a changed control is a new form and should be looked at.

WHAT A RESULT MAY CLAIM (after the changes): in model flow S at 94 waves, how the total-stress miss of this copies form falls when the trios of 12 or 24 named waves are kept whole.
WHAT IT MAY NOT CLAIM: anything about which rings matter; size apart from trio count or energy unless the control separates them; that the border converges with few held; cost, walls, momentum equation, any benchmark row.

NOT CHECKED: no H or C run for any statistic (that is the test); no rerun of result 3 (audited before); twelve-net trio patterns behind "six-swirl nets"; exact per-wave energies of S (my energy shares are uncoupled-linear and rough, the n=6 ones very scattered); ring shares are from a random-walk sample, unweighted by coupling; the parallel slow-down in the cost; no theory_book or SPEC (nothing 1-D or scored); no closed file opened.

Files: /tmp/claude-0/s/486310496883/scratchpad/solrun_out/ (cover.py, cover.log.txt, err.py, tim.py, held_count.rerun.txt, report.md). Worktree not changed; all programs I started have ended. Compute used: a few core minutes.
