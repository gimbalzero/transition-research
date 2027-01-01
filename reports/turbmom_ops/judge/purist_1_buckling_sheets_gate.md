JUDGE REPORT  mode=GATE (with the derivation)  item="buckling sheets, claim and plan"  commit=07d98fb2
Judge: Tatiana. [O] my own run, [R] read in committed files, [M] from memory, unchecked.

**VERDICT: plan CLEARED WITH CONDITIONS (C1 to C9 below). Claim: SOUND WITH LIMITS.**
The algebra is right, and holding the streak does measure a push of the swirls on the roll. But the plan's favourable word names a cause the run can't show, its error limit is too loose for its own main line, and the sign of N here hangs on which waves are counted.

## Findings, most serious first
1. DECIDES (words). **A flow in which the claim is false could still earn "the buckling force is there".** The table of accounts leaves out the chief published rival: a streak goes unstable or organises the small swirls, and their stress rebuilds the roll (Waleffe and others; Farrell and Ioannou [M]; the author's own prior_art.md, df1835d1, says "same torque" of the latter). It too gives rho above 0, with no turned plain-shear state behind it. At ripples as wide as the swirls the two can't be told apart by sign, and .5 to 1.5 is too wide to do it by size. The run can show a force, not that sheets buckle.
2. DECIDES (error). **The allowed error makes the main line unreachable.** Doubling stops once the error of rho is .25. Two errors are then .5, so only rho = 1.00 exactly lies "wholly within .5 to 1.5". Any rho below .5 couldn't even have its sign named.
   The author's guess of the noise is too gloomy. In the *free* flow (net 20, 16 draws [O]) the force varies by .084 with a memory of about 1.2. That gives an error of rho of .05 to .08 at s = .25 with 128 draws. The held flow may differ.
3. DECIDES (N). **The sign of N depends on which waves are counted.** Free flow, 3:2:1, viscosity .04, net 20, 16 draws [O]:

   | waves counted | `<v'^2>` - `<w'^2>` |
   |---|---|
   | without (0,0,n), as the plan reads it; all times | -.085 +- .011 (5% of the energy) |
   | the same, only when the net repeats | -.054 |
   | all waves; when the net repeats | +.04 |
   | all waves; all times (adding 2 x .044 for the roll) | about 0 |

   Leaving (0,0,n) out is right for the force at the held wave: those waves have no w. But step 2 speaks of "the plain shear flow", and for a ripple much wider than everything that includes the narrower rolls. Counted so, this flow isn't squeezed flat at all. Neither page says so. It doesn't spoil the test; it limits what rho = 1 would say about wide ripples.
4. LIMITS (normalising). M(s) comes from one flow and N from another, with its longest streak held at zero and perhaps near dying. If the held streak merely makes the swirls stronger, rho grows with no change in the law.
5. LIMITS (second reading). (0,0,2) against (0,0,1) isn't "the same thing with a narrower ripple". With (0,0,2) held, the flow keeps its largest streak and roll; with (0,0,1) held it loses them. Two different flows, two different N. "Goes toward the law as the ripple widens" doesn't follow.
6. LIMITS (third reading). The factor divided out (.955, .844) assumes N doesn't change with the total shear. If N goes as shear squared, as at fixed swirl size, the factor is exactly 1. That choice moves s = .5 against .25 by 13%, inside a line of 20%.
7. LIMITS (slopes). **The coordinator's number is right, and needs one word.** Along-stream energy .135 (t20.log; [O] .141) gives a *peak* slope of 2 sqrt(.135) = **.73**, rms over time and draws. The plan's s is also a peak slope, so they compare directly. The rms across the span is .52. The plan holds a third and two thirds of what the flow shows. That is fine for the sign; it gives no right to speak of the strength at which the flow lives. Hence C5.
8. LIMITS (what rho = 1 means). The run holds v at 0, so it reads only the push from the streak, not the swirls' drag on the roll and streak. With the free flow's figures (-N .085; stress without (0,0,1) about .40; viscosity .04), step 4 at this width gives .29 - .04 - .20 + C/2. That is about zero, and below it if C is as negative as in the claim's table. This stretches the formula past its range, but it shows that **even rho = 1 wouldn't mean the roll grows.**
9. LIMITS (missing outcome). Plain eddy viscosity predicts 0, yet a rho that includes 0 gets "no word". The main rival can't win.
10. LIMITS (fallback). It isn't clear whether viscosity .02 follows dead draws only, or also an N that isn't negative. The second would be a second try for the sign the claim needs.
11. LIMITS (cost). Net 40 has 8.0 times the couplings of net 20 (9.36 against 1.17 million [O]). From my net-20 timing, 128 draws take roughly .7 core-hours a run on net 20 and 5 on net 40 (busy machine). Six runs on both nets are then some 35 core-hours, about 9 hours on four cores, against the plan's limit of two. An estimate; my memory limit didn't allow net 40.
12. MINOR. "With one change" isn't enough: alone4 keeps the all-times record only for waves constant along the stream (`whole=false`), and N needs all waves. Finding 3 shows that reading only when the net repeats is off by a third.
13. MINOR. Largest wave number times smallest swirl is about .67 at viscosity .04, net 40; .4 belongs to viscosity .02, that is to the fallback.
14. MINOR. "In a settled flow their product is even fixed": the balance fixes only the *sum* of force-on-roll times streak and force-on-streak times roll.
15. MINOR. claim.md: "to four digits" isn't so at ST = 2 (.4117 against .4135). "Searched: nobody here tried this" holds by my search too; T0439 and T0408 (roll or duct motion from a quadratic stress law) are near kin and not named.

## 1. The claim, step by step
- **Step 1:** right, signs too, **except that viscosity is left out** of something called exact: nu eta_zz and nu v_zz belong there, and -nu k^2 in step 4.
- **Step 2:** right. `<v'w'>` = -N eta_z follows from turning the axes about the stream, and no closure is needed *under conditions*: swirls far smaller than the ripple; a ripple slow beside their memory; one settled state (or one self-similar growing state) reached whatever the direction of the shear; birth or stirring with no preferred direction across the stream; box and walls without effect. The roll's own gradient and the swirls' lag come in one order of k later (step 4 has them). Spreading of swirls along z and the change of total shear come later still.
  **"This holds for real turbulence too" is stronger than shown.** Its own condition, a settled stable state without walls, isn't met: the plan concedes that shear without walls never settles, and the claim itself says such a state is unstable to ripples. A periodic box has a preferred direction, so there step 2 isn't exact at any strength.
- **Step 3:** eta_tt = N eta_zz, sign right; N < 0 grows at k sqrt(-N).
- **Step 4:** right. My own program, no shared code, solves the linear problem with memory: **.517 and -.347** against .516 and -.35. The blind check should find the same.
- **Growth without settling:** eta = I0(sigma/gam) is right for a ripple **that starts at rest**. "At most I0(c S/gam)" isn't a bound otherwise: the second solution (K0) grows as gam t from the start. A starting speed of gam times the ripple, set at sigma/gam = .01, gives 156 instead of 27 at sigma/gam = 5 [O]. So "nothing happens while sigma < gam" also needs a roll at rest and no random push. The drag of step 4, left out, lowers the gain.

## 2, 3. Does the plan test it?
- *A free flow can't separate the accounts:* true for a fit of force on streak at one moment. A random push on the roll makes the same correlation by lift-up. As a statement on every reading of a free flow it isn't shown.
- *Holding a and v:* cuts that loop. Lift-up, continuity and the definition then can't make a force by themselves, and a random phase gives rho = 0 on average if swirls ignore the streak. The sign of M is unmistakable: M = average(`<v'w'>` a_z/S) / average((a_z/S)^2). Held steady for ever, it reads the full late answer, which a living streak may not reach. It answers: "which way, and how hard, do swirls in this box push on a roll when a steady streak is imposed and no roll is there?"
- Waves constant along the stream, (0,m,n): their v and w don't feel a streak directly. They count in N and answer only through the others.

## 4 to 6. Fairness, sayings, worth
Lines, windows, nets, draws and one doubling are fixed before the run, and I found no run hidden. The .5 and 1.5 are forced by nothing, and owned. The net is good for a word on this cut flow only.
**Worth it?** No committed record answers it; I know of none in print with a held streak in the full equations [M]. Net 20 at s = 0 and .25 costs about an hour and a half of one core; net 40 is nearly all the expense. Hence the order in C8.

## Conditions, to be carried out word for word before the run
- **C1.** Replace the table of lines by this (rho undivided, two errors counted, same row on both nets):
  - wholly above 0, and wholly within .5 to 1.5 by both measures of C3: "swirls push the roll the way a turned shear would, by sign and rough size; the cause isn't shown";
  - any other rho wholly above 0: "right sign", and the number;
  - wholly below 0: "the claim is wrong for streaks as wide as their swirls, in this flow";
  - 0 inside: "no such force seen", and the largest size still allowed.
  Add to the accounts: "streak instability, or swirls organised by the streak (published): above 0, size not given; **this run can't tell it from mine**."
- **C2.** Replace ".25" in the rule for doubling by ".1". If the error is still above .1 after the doubling, the sign may be read but not the size.
- **C3.** Print rho twice: M(s)/N(s = 0) and M(s)/N(same run). Print N also with all waves counted, (0,0,n) included, for every run.
- **C4.** The second reading has no word, numbers only, with the sentence: "the two flows differ in more than the width."
- **C5.** Hold s = .75 in (0,0,1) too, on both nets, as a number beside the lines. The line stays at s = .25. Without that run nothing is said about the free flow's own strength.
- **C6.** The third reading holds only if it holds both with and without the factor divided out.
- **C7.** "Viscosity .02 follows only if over 10% of draws are dead in the run s = 0 or s = .25. If N isn't below 0 by 5 errors, that is the result: 'the premise isn't met in this flow', and no other viscosity is tried."
- **C8.** Order: timing on both nets; net 20 at s = 0, .25, .5, .75; net 40 the same; (0,0,2) last. If the time isn't granted, what is dropped is decided from the timing alone, before any rho is printed, from the end of this list. With one net only: no word.
- **C9.** All averages run over all times, not only when the net repeats. The step check compares M and N separately, in the run s = .25. In claim.md: add viscosity to steps 1 and 4; "for a ripple that starts at rest" to the I0 bound; and replace "this holds for real turbulence too" by "it would hold for real turbulence wherever swirls much smaller than the ripple settle, which shear without walls doesn't do". In plan.md: .67 for .4, and "the sum of the two products" for "their product".

No new gate is needed if these go in unchanged. Any other change comes back.

## What the result may claim
"In a cut flow on shear alone (3:2:1, viscosity .04, two nets), with the longest streak held steady and its roll held at zero, the small swirls push the roll with / against / without the sign a turned shear would give, rho = ..."
## What it may not claim
- That sheets buckle, or that turning is the cause; that the roll grows or the loop holds itself; any strength or streak spacing.
- Real turbulence, walls, endless shear, wide ripples (finding 3). If rho < 0: that step 2 is false in its own limit.
- "No closure" without the conditions of step 2. New: the mechanism, or the rate's first term (in print by prior_art.md, which I read but didn't check against the papers).

## Free choices not listed in the plan
Which waves count in N; which N divides; the factor for finite slopes; v held at 0, not free; a steady streak; reading at s = .25; the 10%, 5 errors, 20%; the fallback viscosity. I found no number tuned and no choice made after a result.

## Not checked
The published papers; net 40 and its time; any held flow (not run, as asked); the claim's row ST = 2; N at viscosity .02; verify_logs.py (these logs aren't registered). N and the noise are 16 draws on net 20, one hand.
**My limits:** one net-20 run went on in the background while two net-40 timing starts ran (both stopped for lack of memory before solving), so for under half a minute I used two cores. Nothing outside my folder was written. No refusal, no closed file opened, no commits.

## Appendix: derivations
*Turn.* Gradient of the mean along (0, 1, -eta_z). Axes y' = y - eta_z z, z' = z + eta_z y, so v = v1 + eta_z w1, w = w1 - eta_z v1. `<vw>` = eta_z(`<w1^2>` - `<v1^2>`) = -N eta_z; `<uw>` = -eta_z `<uv>` = tau eta_z. Hence v_t = N eta_zz, eta_t = v + (tau/S) eta_zz.
*Next order.* (sigma + tau k^2/S)(sigma - C k^2) = -N k^2, so sigma = k sqrt(-N) + k^2 (C - tau/S)/2; with viscosity also - nu k^2.
*Growing flow.* eta_tt = sigma(t)^2 eta with sigma ~ exp(gam t); x = sigma/gam gives x^2 eta'' + x eta' = x^2 eta: I0 and K0. Checked by integration: 2.279 and 27.23 from rest, I0 = 2.280 and 27.24 at x = 2 and 5.
*Finite slope.* `<vw>` = -N eta_z/(1 + eta_z^2); projected on s sin: (2/s^2)(1 - 1/sqrt(1+s^2)) = .955, .845, .711 at s = .25, .5, .75 if N is constant; 1 if N ~ shear^2 = S^2(1 + eta_z^2).
*Balance of v and a, settled.* 0 = -S`<v^2>` + `<v F_a>` + `<a F_v>` - 2 nu k^2 `<va>`: one equation for two products.
*Error.* Force noise (peak value along a fixed phase) .084, memory 1.25, 45 x 128 time units: .0018; divided by .085 x .25: .08. From the spread of the draws' own means: .05.
Scripts: /tmp/claude-0/s/755704392552/scratchpad/judge_buckle/ (lin.py the linear problem, a.cpp the author's program with a printout added, rd.py noise, n.py N and couplings).

Ledger: change Vivienne-0101-6. tested, add: "Steps 1 to 4 re-derived by a judge; rate .517 K - .347 K^2 found by a second program." learnt: "In the 3:2:1 box N is negative (-.085) only without the waves (0,0,n); with them it is about 0 (net 20, 16 draws)." open, add: "the held-streak run, cleared with conditions; it can't tell buckling from streak instability." judged: "with limits". sources, add: the stored copy of this report. Near kin to name: T0439, T0408.
