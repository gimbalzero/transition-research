JUDGE REPORT  mode=AUDIT  item=`push/real-waves/`  commit=bc7b401f  (Adelgunde, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS. B's miss is real; the word follows from the letter of the form line. Not upheld: the pairs' numbers in the unstirred cells, and "which assumption broke" beyond the gap as a whole
[K] own program (modes, u x vorticity couplings, ladder-operator f, no symmetry used, own draws, own pairs), [H] by hand, [L] read in their logs.

## (a) Lines first, and followed: YES BY THEIR OWN RECORD, WITH SLIPS
- [limits] Lines, programs and results came in one commit (06:37). That the lines were first rests on `times.log`; git can't confirm it. The lines' hash fits the committed file.
- [minor] Solver changes after S1 and S2, the thread slip and the full disk change nothing I can find: S2 has the same B before and after, and my numbers for S2, S6 and U1 agree.
- **[limits] An acceptance line was not met and the report doesn't say so.** Theta was to agree three ways within 2%. In U3 the averaged turns gave none (`testB_U3.log`); the report names only the two ways that agree. By the letter U3's answer isn't accepted.
- [minor] S4's draws at two steps differ by 1.0% in stress, 2.6 joint s against a limit of 3. Not mentioned.

## (b) Own numbers: B AND DRAWS UPHELD; PAIRS IN U CELLS NOT
| cell | exact stress, mine (theirs) | B, mine (theirs) | pairs, mine (theirs) |
|---|---|---|---|
| S2 | -.5332 ± .0020 (-.5353) | +48.9% (+48.3) | +54.0% (+53) |
| S6 | -.3607 ± .0015 (-.3619) | +28.5% (+28.1) | +2.2% (+1.9) |
| U1 | -1.1210 ± .0037 (-1.1206) | +39.4% (+39.5) | **about +4%** (+9) |

(Percentages against each hand's own draws.) B's stress agrees to four digits where I compared (S6 -.4635, U1 -1.5629). Trio counts 108 and 288 agree. Couplings, shear, pressure, stirring, repeated swirls and the order f Theta are right [K]; f is the right second-order term [H].
- **[decides for U cells] The unstirred pairs' answers aren't answers.** I get their U1 figure (+9.1%), with these faults [K]:
  - The answer to a nudge has a part *before* the nudge, of size 2 where the nudge is 1 (wave (0,1)). Marched in age from the same loss, it is a different function.
  - Total energy doesn't balance (.9% of the loss).
  - The same unstirred equations, from other starts, settle just as well at +54% and +468%, with imbalances of 17 and 122%.
  - Lowering the stirring through .0002 and .00005 gives +4.3 and +4.0%, balance within .2%, and the early part shrinks as the window grows. At exactly zero it jumps up.
- Their logs show the same jump in U2 (14 to 28%) and U3 (0 to 2, then 7%): more energy with less stirring. I didn't solve those two.
- Agreement of two age steps can't see this. B was tested for a growing memory, the rival wasn't.
- **Effect on the word: none.** Pairs come nearer to the truth, so B compares worse.

## (c) The word: FOLLOWS, BUT THE LINES CONTRADICT EACH OTHER ON IT
- Read literally, a cell counts by its draws and controls, not by B's path. Then 8 count, 7 are not below the pairs, 6 are needed: FORM DEAD. Without all U cells it is 4 of 5, still over two thirds.
- **[limits] The other reading is open.** "The followed one counts", and an off-path answer can't make a cell alive or dead "by accuracy". If its accuracy has no standing in the form line either, one cell is left and the earned word is **NO DECISION**. The report says this fairly.
- **Fair ground?** As a reason to stop using B: yes. It was the page's own kill line, set beforehand, with the stronger rival the earlier ruling asked for. As proof that B is false: no, it is a comparison.
- **B's own miss stands without the line:** 11 to 48% in eight cells, two hands on three of them.
- **The miss at the draws' own R stands alone as evidence.** It needs no path, no choice among answers for R, and no pairs. Mine: S6 24.5% by wave, 16.7% on whole blocks; U1 30.2 and 15.4%. No line was set for it.
- [limits] "S2 5%" there is misleading: whole blocks are off by 39% (mine 40%), left out of the report. Nor does the size carry over: S1 has 16% and a stress miss of 2%.

## (d) Which assumption broke: ONLY AS A WHOLE
- Excluded as cause: choice among answers (see above), numerics (two programs), truncation (both sides solve the same truncated equations).
- [limits] The start, first and second slopes are exact, so the miss sits in how the disturbance is remembered. That is one sentence on the page but several choices: ratio 1, the same K, entry by entry, the order. Nothing here separates them. The report's section 5 says so; the lab entry's "What broke" does not.
- [limits] "A flow that began with strangers forgets that it did" is assumed as well and wasn't tested here.

## (e) Slow wave; following from weak coupling
- NO DECISION is right. [limits] R3 isn't settled: draws at two steps differ by 9%; B's age integral is off by 2.2% (over the 2% line); pairs at the finest step fall to -.0001. "Speaks mildly for B" is too much: B .93 and pairs .85 aren't told apart.
- "Following can't choose the answer": earned as "this rule was unfit here". [limits] The turn was traced in S2 only; elsewhere the solver stopped. In S3 a steep rise is shown at four couplings; no test for two states was made, so "jump" isn't shown. In S2 the exact flow passes smoothly and B's branch does not: a fault of B, not of following.
- [limits] "(6) gave no Theta at all" (S5): what the log shows is a solver without an answer.

## (f) Numbers, independence, claims
- Table and counts follow from the logs. Pairs in S2 hold with three times the ages [K].
- Cells aren't independent, as the report says: nested wave sets, one shear. "7 of 8" is a count, not odds.
- Less claimed than shown: B's miss. More claimed: pairs in U cells; "jump".

## (g) What it says elsewhere
- **Exact trio law:** nothing, for or against. **Other closures of it:** nothing directly; F and J weren't run.
- **Pairs with their own average:** within about 2% in S3 and S6, about 4% in U1, but 10 to 14% in S4 and S5 and 53% in S2. No ride, few waves, no wall friction: no recommendation.

## May be said
- "On eight small nets of real waves with a fixed gradient, form B's stress is 11 to 48% too high; two programs agree on three of them."
- "Put on the exact flow's own averages, B's exchange is already wrong, so no choice among its answers can rescue it."
- "FORM DEAD by the line 'no nearer than pairs', counting answers found off the path; not counting them, no decision."
- "What failed is B's rule for how a trio's disturbance is remembered, as a whole."

## May not be said
- That pairs miss by 9, 28 and 7% without stirring, or have a converged answer there.
- That the ratio 1, or any single part of the assumption, is shown to be the fault here.
- That trio memory, or every closure of it, has failed; that pairs work for real flows; that B rides well.
- That exact truncated flows jump, or that following from weak exchange fails in general.

## Not checked
Own runs of S1, S3, S4, S5, U2, U3 and the ride cells; the arclength trace; draws at other couplings; 4f from other starts except S2 (+192%, not alive). `verify_logs.py` can't take .txt programs. Nothing refused, no closed file opened, repository unchanged. Programs and logs lie beside this report: `net.py`, `dr.c`, `go.py`, `b.py`, `s2.py`, `p.py`, `p2.py`, `p3.py`, `a1` to `a14.log`.
