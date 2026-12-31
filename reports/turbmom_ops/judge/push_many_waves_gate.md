JUDGE REPORT  mode=GATE  item=push/many-waves (plan, lines, programs)  commit=5bf08595  (Gisa, 28 December 2026)

# VERDICT: CLEARED WITH CONDITIONS
The equations are right. The numerical settings, one control and three lines are not, and "given R" is not what the plan says it is. As written the likely end is "no decision". All of it can be mended before a deciding run.
[K] own program, [H] by hand, [L] read.

## Conditions
Write 1 to 11 into an addendum, hash and push it before any pair solve at size 4 or more.

1. **Window.** Replace "products to age 12.8, transform length 4096" by: the time window (length x step) is at least 820 at nu .02 and .015 and 410 at nu .03, or any method in age that needs no window; the early part of g is below .5%. "Step .025" keeps the window in time; "twice the ages" doubles product age and window. Control 2 is met with these settings, not others.
2. **Control 3.** Couplings x 1e-4, not .01; products to age 100 or more.
3. **Given R.** Call it "pairs on the flow's R, with made-up stirring Q_k". Per wave report Q_k's smallest and largest eigenvalue beside the true q, and the negative share of the spectrum of C. Report de, ds, beta and ring for the loop-closed answer too. "Dead as worded" needs SETTLES or GROWS by given R **and**, in the same family, loop closed: |r(40)| > .03 or de(40) > .5 de(4). Otherwise the word is "at the flow's R only", and the claim gets no decision.
4. **Definitions.** de, ds, ring are square roots of d² and ring²; all lines and their 2s are tested on the squares; a negative square counts as 0 in ratios. Ring in the lines is from H; ring from P is reported. State that beta is from H, and give it from P as well.
5. **Noise.** Before any pair solve at size 40, show from the draws alone that the sampling-noise part of s of ring² at 40 (scatter between twins apart) is at most .0005 (S and U; about 3 times the planned times). Lengthen the size-40 draws until it is. If not reached: no FADES and no SETTLES. State that times are per seed.
6. **Lines.** (a) "Must hold" 4 blocks FADES only, not GROWS or SETTLES. (b) SETTLES also needs ring(40) >= .7 ring(10). (c) Every outcome not listed under "The claim" is "no decision".
7. **r in U.** r(U) is the value at stirring .00005 (scaled by area like q), if accepted and within .01 of that at .0002. The answer at exactly 0 is reported and decides nothing.
8. **Must fail.** Line 6 becomes beta(ride)/beta(no ride) >= 1.10, in S and U, sizes 4 and 40; line 7 uses beta(ride) - beta(no ride).
9. **Errors and solves.** State how M enters the jackknife (solved again per batch, or fixed, with its error from the two halves). List every solve with start, step and window, with a timed cost, before S at 40. Second start, half step and double window at least: S and U, sizes 4 and 40, flow and one twin. If over the allowance, drop A, R, G, S+ in this order; without S+ the claim can't hold.
10. **Seen list** in the lines: every pilot value in cells S, U, S+, G, R. Say that "must hold" 1 and the 1.2 of line 5 were known to pass (Om 1.42 to 1.22, 1.29 to 1.06; 1.58/1.22 = 1.29), and that .5, .7, .05, .10, .15 are judgement.
11. **What follows** is replaced by the wording at the end. Plan section 1: "z -> -z and (x,y) -> -(x,y) hold for the flow, not for one twin".

## Findings
**(a) Equations: right** [H]: factors 4, 2, 2, legs, conjugates, D + D^H, half for k2 = k3. My program gives S6 +2.1% (judged +2.2); X's exchange fits each wave's budget to 5e-5; trios (6, 44, 234, 774, 3292) match a brute list [K]. *Minor:* C^ is a full-line transform, not the half-line one defined.
- **[decides] Window too short.** With 4096 x .05, S6 gives -8.8% instead of +2.1%, early part .21. The uncoupled answer is still .5 at age 205 at size 4, and 1.0 in S+ [K]. The 1% rule would refuse such answers.
- **[decides] Control 3 can't be met.** Ages to 12.8 miss the weak exchange by 27% [K]; at x .01 second order isn't below .1% [H].
- **[decides] Given R answers for another flow,** one stirred by Q_k. Q_k - q is the miss in W [H]. S6: -.011 to +.022 where the flow has .002, negative in 5 of 6 waves; U1: -.065 to +.18 where it has 0. C's spectrum is then negative in places (.1 to .2%). S6's exchange per wave is off by up to 108%, its loop-closed stress by 2% [K]. A fair probe, but it can call a useful closure dead.

**(b) Twin:** signs enter squared; reality and energy survive; mirror symmetries don't in one twin [H]. *[limits]* T and X get different R, so ring² compares misses at different R. Rings for X fall as N_eff^-1/2 per trio, so x .35 is fair [H]. No unstirred collapse in 3,000 to 15,000 units at size 4 [K]. At size 40 (one draw, 60 units, no closure) twin stress is 10% (S) and 18% (U) above the pilot's flow [K]: Dx is nearly known, and "r fades" is unlikely if pairs become exact for X.

**(c) Estimators:** d² is unbiased up to M's curvature in R; noise shared by M^a and J^a does no harm [H]. No few trios rule: half of sum J² sits in 1,016 of 9,872 legs at size 40 [K].
- **[decides]** At the planned times s of ring²(40) is about .0016 [K]. FADES then needs a *negative* ring², SETTLES a ring of about .075: tilted against FADES, "no decision" near certain.

**(d) Family** *[limits]*: more, weaker trios, yes; "same exchange", no: strength falls 14 and 18%, U's energy 23%. Waves with k_x = 0 fall from 15 to 3%, the smallest other k_x from .5 to .16.

**(e) Lines** *[decides]*: "must hold" 4 hides a miss that grows from under .05. SETTLES' .7 from size 20 to 40 is just what N^-1/2 gives (.695). U can't reach "r fades": no valid answer at zero stirring (judged), so the claim couldn't hold. Must-fail depends on the plain miss: by wave, U1 goes from beta .74 to .85, never 1.10; S6 from 1.0 to 1.3 [K]. FADES and SETTLES exclude each other. The pilot spoils no closure reading.

**(f), (g)** *[limits]*: line 8's streak also doubles Om (1.35 to 2.64) and G is half as strong as S, so neither shows ride or gradient alone. Draws' cost fits; 2.5 hours for pairs is one solve per flow and half, without starts, refinement, jackknife or the longer window. Order is fine.

## What may be said
- **Holds:** "On this family, up to 192 waves, gradient given, the pairs' miss falls to at most 10% per trio and 3% in stress." Not that it goes to zero, or that only the ride is left.
- **SETTLES, GROWS (condition 3):** "It hasn't faded by 192 waves." No limit for endless numbers.
- **Larger of |beta - 1|, |r| at 40:** to .03 "good enough here"; to .10 "yardstick here"; above "not this closure, at places". Nothing on closures on paths.
- **Dx** bounds only closures with one answer in which each trio's coupling enters squared.
- **Never:** walls, no slip, an answering mean, wide ranges of size.

## Not checked
Closures on deciding cells (kept to S6, U1); G and R by run; half step in my pairs; `verify_logs.py` (programs are .txt). One draw overlapped another run and was discarded. Nothing refused, no closed file opened, repository only read. Programs: `pr.py`, `t1` to `t11.py`.
