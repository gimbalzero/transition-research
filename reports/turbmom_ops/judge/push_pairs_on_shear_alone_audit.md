JUDGE REPORT  mode=AUDIT  item="pair closure on shear alone"  commit=e2fcd929
Judge: Aethelflaed
VERDICT: UPHELD WITH LIMITS
The lines were kept, the words follow and the numbers reproduce. The limits: about 91% of the stress miss sits in one box-sized wave, the closure's error bar leaves out the step, and claims 4 and 5 hold for one small box only.
[F] read from the result files with my own reader; [O] my own runs; [R] read in committed files.

## Findings, most serious first
1. LIMITS (claim 4). **The miss in stress is nearly all one wave.** [F] Half of total stress: true .2366, closure .1856, short by .0510; the wave (0,0,1) alone is short by .0462, 91%. All other waves together are only about 4% short. Energy: (0,0,1) is short by .124 of .154 in all. Other long waves go the other way: (0,1,0), just as long, has 1.39 times its true energy. So "a stress 22% below" is a statement about the longest wave this box admits, not about swirls in general. The page doesn't say this.
2. LIMITS (claim 3, error). ".543 +- .007" covers the true flow's sampling only, as said, but isn't converged to that. Halving the step moved it 1.7% (.552 to .543), more than the error quoted; doubling the past -.5%. The two were never combined. If the step error is first order (the known leak is), the answer goes to about .53. Total stress moves .5%, so 22% stands. "Under 2%" is right and the line allows it; tell it as ".53 to .55".
3. LIMITS (claim 4, net). The level hangs on the net's edge: closure R22 of (0,0,1) .0130 on net 20, .0193 on net 40 [O, F]; true .0233 +- .0009, .0355 +- .0005; about .041 on net 60 [R]. The edge carries out 28% of the gain on net 20 and about 10% on net 40. The ratio holds: .56 +- .02 on net 20 [O], .54 on net 40. The stress miss is 17 +- 2% on net 20 against 22 +- 1% on net 40, so its size isn't settled in the net. The closure wasn't run on net 60. The edge doesn't make the difference; it does shape its size.
4. LIMITS (claim 1, settled). "Halves of energy and stress agree within errors" (page.md) is not true of every run. In M = 8, seed 68, energy falls 5.3% (3.9 errors) and stress 5.9% (3.6 errors) between halves (copies.log.txt): alone it fails the settled rule. With seed 69 pooled, as the lines read M = 8, the halves agree within 1%. The error comes from four batches and is itself rough. The word doesn't hang on it. It should have been shown.
5. LIMITS (claim 3, strength of the check). "Agree" was allowed within 2.5 errors, that is +-.05, or 9% of the answer. On net 40 agreement is shown to that, no finer. End value from M = 4 and 8 alone: .55 +- .04 [F]. The finer support is on a tiny net (below).
6. LIMITS (rule 11). lines_direct.md has no list of free choices. Not owned there: start, averaging from 35, first step and length of past. Not owned anywhere on these pages: comparing at given shear; that "the ordinary pair closure" is one of several (direct interaction, places moving with the mean shear); that the program sets averages odd under mirroring to zero.
7. MINOR. The program that made d_*.bin is a copy; that it is the committed one is not shown by a hash. My build of the committed one behaves alike.
8. MINOR. page.md still says in the first-look part that the program "hasn't been checked against an independent pair closure"; the later part overtakes it.
9. MINOR. In (0,0,1) nothing moves across the span: it is up-and-down motion in strips together with a streak. "Longest roll" must be defined, the more so as (0,1,0) is equally long and too strong.
10. MINOR. No standard model beside it. This is a look at a closure, not a score.

## Claim by claim
**1. Follows.** Recomputed [F]: .642, .569, .559; end .513 +- .019 (.020 with the true flow's error); misses under one error. Both under .8, far beyond two errors. "Too weak" means this one energy in this box.
**2. Follows, as a known result now supported by numbers; not proved by these runs.** Tiny net (k^2 = 6), from the start to t = 8 [O]:

| at t = 8 | energy | stress |
|---|---|---|
| their copies, M = 1 (step .02) | 1.960 +- .013 | -.444 +- .004 |
| their copies, M = 4 (step .02) | 1.869 +- .011 | -.427 +- .003 |
| direct program, steps .05, .025 | 1.794, 1.824 | -.411, -.419 |
| the same, carried to step zero | 1.855 | -.428 |

A copies program of my own (random phases instead of signs, other coupling rule, no shared code; step .05) gives 1.910 +- .059 at M = 1 against their 1.916, and at M = 4 1.865 +- .059. *A first M = 4 batch of 24 draws had given 1.626 +- .047, about four errors low; pooled 1.785 +- .043. M = 8 (8 draws): 1.740 +- .051 against their 1.834 +- .018.* So my program supports theirs to about 5%, not better, and leans low.
**3. "The two programs agree" follows by the lines** (.543 against .513 +- .020; stress -.371 against -.372). For the number see finding 2.
**4. Follows with findings 1 to 3 in the sentence.** True totals: stress -.4733 +- .0050, energy 1.534 +- .015 [R, ride.log.txt]. So 21.6 +- 1.1% and 10 +- 1% (sampling).
**5. Follows as a remark.** The record: 5% too much with stirring, about 7.5% without, at 192 waves, gradient held, free-slip planes, no large carrying swirls. Also held at given gradient, so the signs can be compared. The two flows differ in walls, box, range of sizes, net's edge and large swirls at once. "The cause isn't known" is right. The page's remark that the other flow has no long rolls and streaks is a difference, not a reason.

## The open questions
- **Lines kept?** Yes. lines_copies.md and copies.cpp are unchanged since 477c97bc (30 Dec 22:17), before any copies result (first 23:24). Seeds, draws, step and window are as fixed.
- **Early look?** Changes nothing: M = 2 was running with everything fixed, and with M = 4 and 8 below .6 no M = 2 that fits the straight line could lift the end to .8. It is declared.
- **Order of lines_direct.md?** Pushed 02:00:54, first direct result 02:09. Written knowing M = 4 and 8, so the agreement isn't blind; it says so. The direct program has no draws and no constant to turn, and could only take the word away. Harmless.
- **Wrong author?** Corrected openly; only that name and the note on the leak changed. No line or number moved.
- **Given shear, longest wave: fair?** Fair as a comparison of two answers to the same equations, box and shear. Not a measure for fluid at large: the wave read is as long as the box, so the box sets it. At given stress or energy the figures would differ. Stress per energy is also low, by 13%, so the miss isn't only one of level.
- **Another start?** None found. Net 20 [O], start .01, .1, .5 and a lopsided one over more waves: energy 1.107, 1.093, 1.090, 1.090 at t = 60, swinging in to one value (the weakest start is latest). Net 40, lopsided start: energy 1.401, stress -.378, R22 .0201 at t = 50, against 1.387, -.373, .0196, still coming down. Starts that break the mirror the program assumes can't be tried with it, so "the only one" isn't shown.
- **Energy account?** Copies: closed to .1% of the gain. Direct: 1.1% of the gain is lost at step .1, .5% at .05, halving with the step. Far too small to make 22%.

## Free choices and what forces them
Quantity, net, box, viscosity: not forced (owned). Copy rule and signs: conventions with the same limit; my phases agree within their error. M up to 8, draws: cost. Straight line in 1/M: expected form, fits. Start: seems not to matter. Step and past: numerical, moved once each. Given shear, kind of closure, mirror: finding 6. No number enters a rule. I found no choice made after a result.

## What may be said
"In one small periodic box on shear alone (S = 1, viscosity .02, net cut at k^2 = 40), with the shear held the same, the ordinary pair closure (direct interaction, read at places moving with the mean shear, whole memory) settles at a stress about 22% and an energy about 10% below the true flow's. Nine tenths of the missing stress is in the longest wave across the span, (0,0,1), whose up-and-down energy is .53 to .55 of the true one. Two programs by different hands agree on this within their errors."
"By the lines fixed beforehand: pairs at fixed places are too weak here."
"The sign is opposite to our record in another model flow (5 to 7.5% too much stress); the two differ in several ways at once, and the cause isn't known."

## What may not be said
- "Pairs give 22% too little stress in shear flow", or anything on walls, larger boxes, other viscosities, an endless fluid or pairs read on paths.
- That 22% is settled in the net, or that .543 is good to .007.
- "The longest rolls are half as strong" without naming the wave; "all swirls are too weak".
- That large rolls and streaks, or missing signs, are shown to cause the change of sign.
- That the runs prove the copies' limit, or that the closure has only one answer.

## Not checked
Net 60; step and past moved together; the derivation of the direct program line by line; the waves varying along the stream (the files hold none, so their part is total less the rest); standard models; verify_logs.py (these logs aren't registered). t.bin and pairs.cpp in the direct folder were not named to me and not opened.
**My limits:** some of my runs overlapped for a few minutes (up to three processes of one thread), and my folder reached 17 MB for a while before I deleted my own files. Computing about 35 to 40 minutes. Nothing outside my folder was written or stopped; no call was refused; no closed file opened.
