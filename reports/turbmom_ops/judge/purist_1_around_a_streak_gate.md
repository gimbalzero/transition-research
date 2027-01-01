JUDGE REPORT  mode=DERIVATION and GATE  item="pairs around one real streak"  commit=af3127859155428f10b375497da990abffc7650e
Judge: Seraphine, 1 January 2027. Ruled together with it: answers.md, cov.py.txt and yardsticks_net8.txt (copies in my folder, said to be df9d83e1 and 74f86466). [O] my own run or sum, [R] read in files. Errors are one standard error.

**VERDICT: CLEARED WITH CONDITIONS** (C1 to C9, all to be met on paper or by a check before a reading). DERIVATION: SOUND WITH LIMITS. GATE: not testable as first written, testable with C1 to C9.
In one sentence: the equations are the pair closure about a real streak and can be built, but the reason given for more push has fallen, the record holds a closer warning than the one discussed, and ordinary pairs without the streak wave don't settle in the time the plan allows, so "the energy is .80 of the true one" and "an hour a slope" have no footing yet.

## Findings, most serious first
1. **DECIDES (lines, cost). No settled state is assured, and the page never asks for one.** I ran `pairs4` with (0,0,1) held at zero, the page's own s = 0 case, net 8, step .15 [O]. Energy of the others, true value .744 +- .012:
   | time | 12 | 36 | 72 | 120 | 156 |
   |---|---|---|---|---|---|
   | past 6 | 1.08 | .65 | .43 | .26 | **.18, still falling** |
   | past 3 | 1.08 | .64 | .45 | .34 | .33, level |
   The free flow settles by t = 20 to 45; this doesn't. Read at t = 45 it would pass as "about .8 of the true one" on its way down. At net 20 the same run follows the same path as far as I could take it (1.03 at t = 13, net 8: 1.04). With s = .25 the streak feeds the swirls, so it may settle; nobody knows.
2. **DECIDES (the reason). "M = N of their own, that is the reason to expect more push" falls, three times over.**
   - By its own numbers: pairs' N is .046, and ordinary pairs' push is already .074. A rule that gives .046 is no reason to expect more than .074.
   - The .046 belongs to the free flow with its living streak (true there .085). With the streak held true N is .061 to .070. The same shortage (.55) and the same factors (2.25, 1.99) give a push of **.076, or .55 of the true one: inside the give-up row**, not .10 [O]. And .046 x 2 is .092, not .10.
   - The factor is 6 at net 8 (author 5.9, mine 6.3 +- 1). The author now says the reason is gone. I agree. **-.10 is a bare guess and no prediction of the theory.**
3. **DECIDES (record). The page missed the nearest entries, and its reading of T0834 is too strong.** T1031, T0957 and T1030 are on shear alone, with a large streak: a twin with every trio of the waves (0,0,n) exact and random signs on the rest still keeps only .740 +- .021 of the roll (.713 with all signs random). `ada-day/page.md` section 9 even names this idea: "a closure that follows only the waves (0,0,n) ... and treats the crowd around them by pairs ... should then miss by about as much". Its judge ruled that this hint has no size. So it is a warning, not a refutation, but it belongs in section 3.
   *And "the larger part lies between pairs and twin" isn't shown:* in that flow the twin's stress is 17 to 20% short and pairs' 22% [R], so most of the gap lies between **flow and twin**, the kind T0834 speaks of. For the 3:2:1 box no twin is on record that I found.
4. **DECIDES (lines). The comparison number .54 is from another flow.** It is ordinary pairs' push in the free flow, fed by their own streak. In the held set-up ordinary pairs' push (s = 0 swirls) is smaller and falls with their energy: -.055 at t = 36, -.040 at t = 72, net 8 [O]. Without that number nobody can say whether a real streak *helped*, in either direction.
5. **LIMITS (equations).** (a) In (1) the mean waves can only have **odd** n: n = 2 and 4 are exactly zero (half a wavelength along z, with x and y reversed, maps the flow on itself). So at net 8 there is **no Ubar at all**, and net 8 never tests (1); at net 20 only n = 3. (b) "The same with Ubar_j" is wrong for its up-and-down part V_j, which needs i ky V_j and a term in e_y. (c) How G of (0,0,1) is read, when that wave isn't in the system, isn't said.
6. **LIMITS (answers.md).** "The word is given at net 20, whatever net 8 says" and "if the two nets disagree there is no word" contradict each other.
7. **LIMITS.** "Ordinary pairs fail in a strong streak (Mireille's audit)": I find nothing on ordinary pairs in that audit; it is on 2.2.
8. MINOR. "M = N holds exactly" is the small-slope form. At one fixed shape a turned shear gives M over same-run N of 1.02, 1.07, 1.19 at s = .25, .5, .75 [O].
9. MINOR. The author's own guess (.73) falls in the row "else", that is, no word.

## The questions
**1. Equations.** (3) to (5) are right in sign and factor, and so is (2) for the streak. I typed them anew on a tiny net (62 waves, full matrices, s = .75) [O]: averages hang together only inside a column; the energy the swirls trade adds to zero to 1e-16, mean waves included; lowest average never below -1e-6 of the energy; at s = 0 all is diagonal in n. The swirls' exchange changes the energy by -.0051 in the closure and -.0044 +- .0004 in exact draws (coarse step). The push is too noisy there to check. Held means: both parts of (0,0,1) have no spread, drive nobody but through a(z), and the force on them is only read. That agrees with the exact runs.

**2. What is exact.**
- *Streak's action:* yes, for the linear motion L. Not for how the streak bends what the swirls do to one another; that is closed by pairs.
- *Energy, and a process behind it:* yes. The many-copy model with one common streak and one common mean flow exists, so with the **whole** past negative energies can't arise. With a cut past that is no longer promised; it must be watched. "Energy closed" must include the work of the held streak.
- *Turned shear:* yes for a very wide streak, and the places one reads from don't matter. **The claim in answers.md, section 2, is right:** a known motion, the same in every copy, only renames places at each moment, and the closure keeps its form. My own test, a uniform ride added, leaves energy and push the same to 2e-5 and 2e-4 [O], and cov.py repeats to the printed digits [O]. So this is no free choice, apart from the net. It doesn't hold for a streak that differs from copy to copy. As a help for this box it is empty (finding 2).

**3. New?** As a *tested* claim: I found no run of it here. As an idea it stands in `ada-day/page.md` sections 9 and lines_loop_settled.md, strength_on_paper.md and, as real large swirls with scrambled rest, T0945. In print, from memory and unchecked: pair closures about a real, place-dependent mean flow (Kraichnan 1964; Frederiksen's for flow over ground). "New" may not be said. T1000 is read fairly.

**4. Lines.** They can fail. They don't separate the claim from its rivals yet:
- *Success that isn't one:* swirls too weak but too long remembered give the right push by two errors; print push per energy beside it. The streak held by decree also feeds the swirls for nothing, so a good E(s) may be the feeding alone; that E(.75)/E(.25) comes out is nearly given by L. And push and brake can both be short and cancel for the roll (Yolanda).
- *Failure that isn't one:* a push short only because the swirls starve (finding 1). It fails this form, but says nothing on how pairs answer a streak.
- .65 itself may stand as a line for this form. "The route is given up" may not; the author's new word, "this form doesn't mend the push", is right.
- **The brake** (answers.md) may be added: no code exists, the true values are known and said. But its reading must be the exact runs' (nudge, lags to 8, weight e^(-t/2), viscosity off). The predicted 30% is with viscosity; without it the same numbers give .16 for .24, **34%**. The ratio line (above 1.35, true 1.69) is weak, since E alone rises by 1.65. It gives **no word of its own** and can't rescue a missed push.

**5. Step one, and which net carries a word.** The new yardsticks agree with my own 128 draws (E .76, push -.118 +- .006 at s = .25). They make net 8 a fair copy in the *true* push, brake and energy, not in the squeeze, nor in Ubar. **Net 8 carries no word, in either direction:** it has no mean waves, and ordinary pairs starve there. It is a fair and cheap test of the program and may be reported as "the theory against the exact net-8 flow". **Only net 20 carries a word, and it is a word for net 20.** Smallest fair first test: net 8 at s = 0 and .25, run until settled; then net 20 at s = .25 with its s = 0 companion.

**6. Cost.** My count, net 8 / 20 / 40 [O]: columns 77, 188, 374; waves 280, 1126, 3165; memory .3, 1.9, 7.3 GB. Work on points at least 3 times ordinary pairs against the page's 5.5; in heights 36 against 51. Inside a factor of two, with two warnings. *Memory:* it holds only if all averages are real, and they are if the streak is taken as a **sine**; as the page's cosine the odd ones are imaginary [O], and plain complex storage doubles it. *Time:* the hour assumes t = 45. If s = .25 settles as slowly as s = 0, three or four times that and more.
*Past:* 6 against 12 agree to .2% in energy and 1% in push up to t = 72; 3 is off by a factor of 1.8 at t = 156 though it was within 1% at t = 36. So a past can look sufficient early and be wrong late: test it on the settled state.

**7. Checks:** not enough; see C6 and C7.

**8. Choices not listed:** how long it runs and what counts as settled; the start; the brake's reading; comparing with the free flow's pairs; energy without the waves (0,0,n). *Too strong:* "rightly", "the reason in physics", "mends pairs", "given up", "T0834 says". *What the test could never say:* anything on a streak that lives, on its strength, on many streaks, walls, other speeds or a finer net, or why pairs are short.

## Conditions
- **C1.** Settled: E, push and brake change by less than 1% between two windows of 9 time units *and* by less than 2% over the last 30. If not reached: "no settled state found", and no ratio is quoted.
- **C2.** At each net a companion: the same program at s = 0, with ordinary pairs' push and brake on the passive wave (0,0,1). It is reported beside every ratio. If s = 0 doesn't settle, that is said, and the comparison is made at equal times and called that.
- **C3.** Equations: odd n only, the V part of Ubar written out, the one-time equation, and the reading of G for the passive wave, with the nudge's phase against the streak.
- **C4.** The reason from the turned shear and "times 2" struck; -.10 labelled a guess; section 3 names T0957, T1030, T1031, T0945 and ada-day section 9, and takes back "the larger part, between pairs and twin".
- **C5.** One rule for the nets: net 8 gives no word and can veto none. The word at s = .25, net 20, can only be the failing one or "go on"; success needs all three slopes. Two errors of the true value and the closure's own step and past errors lie wholly inside a row, else no word.
- **C6.** Checks: s = 0 against pairs4 to 1e-8 (at any time, no settling needed); exchange off against the exact program with its quadratic term off, s = .75; cosine against sine streak; energy account with the streak's work; lowest average; **one check with Ubar alive** (a net with n = 3); second order in time with the streak on, and with an error small enough to see a wrong factor in the *push*; half step and longer past on the settled state, 2%.
- **C7.** The second program is written from the corrected page alone by somebody who hasn't seen the first. Shared: equations, flow, start, the definition of each reading. Not shared: code, list of waves, way of summing (one on points, one in heights), step scheme. Besides net 8 at s = .5 it repeats one short run with n = 3.
- **C8.** Printed beside each word: push per energy, N, the part out of phase, energy by size, the brake. Brake lines as in question 4.
- **C9.** All this is pushed before the program reads a settled push.

## Wording that may be used
- *Push .85 to 1.15 and E .9 to 1.1, all slopes:* "In this cut flow, with the longest streak held, pairs about that streak give the swirls' energy and their push on the roll within 15%." "Mends" only if the companion of C2 is clearly worse.
- *Push .85 or more, E below .9:* "the push is right in size with too weak swirls; push per energy is too large by ...". Not "the answer is mended".
- *Push .65 or less at s = .25:* "This form, pairs about a held streak, doesn't mend the push at net 20." With C2: "it gives ... more or less than ordinary pairs in the same set-up".
- *Anything else:* the numbers. *Not settled:* "no settled state found up to t = ...".

**May not be said:** that the route or the claim "a streak has to be kept as the real thing" is dead; that a living streak would do the same; that the turned shear explains any of it; that T0834 allows or forbids it; that it is new; any size beyond the net; net 8 as a second confirmation.

## NOT CHECKED
The theory itself at any net (not run, on purpose: it is the test); whether s = .25 settles; the s = 0 case beyond t = 13 at net 20 and beyond t = 160 at net 8, or with half the step; the factor in the push beyond its noise; the published papers; the commits df9d83e1 and 74f86466 themselves (I had copies); the brake runs; lab book. I took twin and pairs figures from `ada-day`'s pages, not from its logs.
*Keeping to the limits:* for a short while two of my programs ran at once (one was then paused). Three of my commands were moved to the background by the tool; I read one of these output files once, which your limit on task-output files covers. It held only my own table. One search of the ledger was too long and was cut; I didn't open the stored copy. No closed file opened, no commit, worktree untouched.

## Appendix
*Odd n.* (x,y,z) to (-x,-y,z+pi), (u,v,w) to (-u,-v,w) keeps S y, box, equations and a(z) = A cos z. So Ubar(z+pi) = -Ubar(z). The same with z to -z and reality: C(n,n') is real for n-n' even, imaginary for odd; shifting the streak to a sine makes all real. Tiny net: n = 2 exactly 0, n = 3 not; parities exact in both phases.
*Renaming places.* y_t = T(t) x_t, T the same in all copies: L to T L T^-1 + T'T^-1, B to T B(T^-1, T^-1), G to T(t) G T(s)^-1, C to T(t) C T(s)^H. In Sig(t,r) each inner T^-1 meets its T at the same time. (3) to (5) return. A cut of the past at a given age is kept; a cut of the net isn't.
*Turned shear.* Local slope g = s sin: along the turned axes `<v'w'>` = N' g/(1+g^2), so M/N' = (2/s^2)(1 - 1/sqrt(1+s^2)) = .955, .845, .711, and N(run)/N' = 2/sqrt(1+s^2) - 1. N' at fixed shape and strength.
*Push from N.* .55 x .0614 x 2.25 = .55 x .0695 x 1.99 = .076; over .138: .55.
*Ordinary pairs, free flow, net 8* (past 6, t = 27 to 36): E of the others 1.18, push -.071, .60 to .62 of the true held value; net 20: .54.
*s = 0 run.* (0,0,1) made passive: it takes kicks and answers, drives nobody. Taking the wave out of the list altogether gives the same E to all printed digits at t = 24. Past 12 reached t = 72: E .431 (past 6: .432), push -.0399 (-.0401). With a start less than a fifth as strong and a past of 3 the energy also goes to about .32.
Programs, in my folder: pairsj.cpp, rem.cpp, tiny.py, rd.py, cnt.py; outputs l40.txt, l80.txt, long8.txt, lstart.txt, probe20.txt, t1 to t4.txt.

Ledger: one new line, and one short addition.
1. New (Vivienne, Ada; version 2.1, purist 1; topic "Pairs and trios of swirls, and what they miss").
   - idea: "Pairs go wrong with a streak because they take it for one more random swirl; with the streak kept real, pairs for the rest answer it rightly."
   - tested: "Paper only: pairs about one held streak, box 3:2:1. Equations judged, no run of the theory."
   - outcome: "not tested". why: "shown by a judge: signs, factors, energy and freedom from the place one reads from. The reason given for more push (turned shear) fell: push over squeeze is 2 at net 20, 6 at net 8."
   - happened: "Found beside it: ordinary pairs with (0,0,1) held at zero, net 8, don't settle; energy .18 and falling at t = 156, true .74. A past of 3 shows a false level at .33."
   - open: "Whether the theory settles at slope .25; push at net 20; a living streak." reopen: "the run under conditions C1 to C9."
   - judged: "with limits". See also T0834, T0945, T0957, T1000, T1030, T1031. sources: equations.md, answers.md, this report's stored copy.
2. T1031, open, add: "A closure with the longest streak held real and pairs for the rest is now on paper (around-a-streak)."
