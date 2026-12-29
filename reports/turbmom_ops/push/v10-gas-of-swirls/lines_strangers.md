# Lines: do the equations make strangers know of each other? (Hallveig, written and pushed before the program is run)
**Kind.** SCREEN: small boxes, low speed, no scored flow, nothing sets or chooses any number of a rule. Under 2 core hours.
**Question.** Put swirls at independent random places (flatness of velocity F well above 3) and let the exact equations go. Does F fall below 3? By swirl on swirl alone, or only with a mean shear?
**Why it decides something**
| Reading | What I do next |
|---|---|
| below 3 without shear | swirls lose independence by acting on each other: drop every law with strangers as partners; look at what two and three swirls do |
| below 3 only with shear, and in u only | the follower road (a gas plus carried momentum, 5e.3) comes first |
| above 3 throughout in both | F < 3 at walls comes from walls, driving or higher speed; strangers may stay as partners away from walls |
| anything else | no decision; no longer run without a new page |

**Set-up.** Box 2 pi, periodic; with shear S by moving waves, folded back every S t = 1. Swirls: curl of A exp(-r²/2a²), a = 0.4, A random (Gaussian), Poisson places, 12 per box on average; velocity scaled so that the rms of one component over all draws is 1. T = a/u' = 0.4. nu = 0.01 (a u'/nu = 40). Case O: S = 0. Case S: S T = 1. 64 draws each, 48³ points, cut at |k| < 16; marks at t = 0, 1, 2, 3, 5 T (T of the start).
**Readings.** F of each component from <u^4>/<u²>² over all draws and points; without shear the three are put together. Bars: one sigma over draws, jackknife.
*The box's own share:* a few large waves of fixed strength give F < 3 by themselves. Beside each F stands that of twins with the same strengths of all waves and random phases, made from each draw at the same time.
**Lines.** At t = 5 T: *below* if F + 2 sigma < 3 and F + 2 sigma of the difference < F of the twins; *above* if F - 2 sigma > 3; else *undecided*. For "in u only", v and w must read *above*. The other marks are shown and decide nothing.
**The program must first** follow a single sheared wave as the known exact answer does (1e-6), keep the energy balance dk/dt = -S <uv> - loss within 1% over the run, and give the same F at 5 T on 48³ and 64³ for 4 draws within 2%. If one fails, nothing is read.
**Not answered whatever comes out:** walls, high speed, a settled state, what swirls do near a meeting. A strong change of F shows lost independence; F > 3 doesn't show that it is kept.

## Change 1 (29 December, before any value of F was seen by anyone; the check stopped before it printed one)
On 48³ points with nu = 0.01 the sheared case missed its energy balance by 5.4% (line: 1%); half the step changed nothing, so the grid was too coarse. Balance misses of one draw: 48³, nu 0.02: 1.5%; 64³, nu 0.01: 2.3%; 64³, nu 0.02: 0.42%. **New set-up for both cases: 64³ points, cut at |k| < 64/3, nu = 0.02 (a u'/nu = 20).** The check on F becomes 64³ against 80³, and against half the step, 4 draws, 2%. Lines, marks, number of draws and readings are unchanged. The price: a lower speed, so "above" says less than before.

## Change 2 (29 December, before the main run)
The check on F failed: between 64³ and 80³ the four draws moved by up to 3.1% (v, sheared) and 2.2% (w, unsheared); line 2%. Half the step moved them by 0.1%. **The main run goes to 80³ points, cut at 80/3; the check becomes 80³ against 96³, same line.** Nothing else changes. *Seen by now:* F at 5 T of these four draws, component by component (`strangers_check.log.txt`, 3.6 to 6.7). They play no part in the readings (other draws are used), and no line was touched after they were seen.
If 80³ against 96³ fails as well, the main run isn't read.

## Second grid check failed; main run not started (29 December)
80³ against 96³: sheared within 0.8%; unsheared w moves by 2.45% (line 2%). By the sentence above the main run isn't read, so it isn't run. The line stays as it is. The way F is measured isn't the cause (own grid 6.5280, the same state on 160³ 6.5279). The cause is being looked for on the four check draws, one by one. No main draw has been made.

## Change 3: PROPOSED, for a judge; nothing runs before the ruling
**Cause found** [NOT SUPPORTED, see the end] (`strangers_draws.py.txt`, `.log.txt`): half the step changes the fourth moment by 0.1% at most; each draw's energy balance is right to 3e-5. Between grids draws 1 and 3 agree within 1%, but draws 0 and 2, with strong swirls, move by up to 8% in the fourth moment at 5 T, up and down. My reading: strong swirls break up, and a single such flow is sensitive to any small change (the top 15% of waves hold 2 to 9% of the loss, less on finer grids). Four draws can't average that out.
**Proposal.** The limit stays 2%, the number of draws in the check goes from 4 to all 64:
1. Main run on 80³ as in change 2, both cases, 64 draws (seeds 100 to 163). The same 64 draws again on 64³.
2. *Grid check, first of all:* for each reading that decides (O: three components together; S: u, v, w) at 5 T, F on 64³ and on 80³ over the same 64 draws differ by less than 2%, **and** by less than one sigma of F itself. If a reading fails, that reading is "not converged" and decides nothing.
3. *Energy.* Each draw's balance miss is recorded. If any draw on 80³ misses by more than 1% of the energy handed over, that case isn't read: with shear such a miss comes from the grid (change 1), so it would need a finer one, and a new page. On 64³ misses over 1% are listed only; that grid serves the comparison. No draw is left out.
4. The program prints the checks first, and the readings only for what passed. Lines, marks and decision table stay as they were.
**What speaks against it:** it is my change to my own check after it failed twice, and I have seen F for the four check draws (3.6 to 6.7 at 5 T, all above 3). The four aren't among the 64. The check is now made with the main draws, so it no longer comes before them; the program keeps the order.
**Cost:** about 4.5 core hours, 70 minutes on four cores, saved after every 16 draws.

## Gate and decision: NOT RUN (29 December)
Judge (`../../judge/push_v10_strangers_gate.md`): cleared with conditions C1 to C6. **I don't run it.** Reasons:
- *"Above 3" says nothing* (C1). Boxes differ in energy, and pooling them lifts F: the random-phase twins alone read 3.60 at the start and 3.28 at 5 T in the judge's screen. "Undecided" says nothing either. Only "below" would, and the check draws (3.6 to 6.7) make it unlikely.
- *Even "below" would say little* (C2): that this whole field is no longer a sum of strangers, not that partners about to meet aren't.
- So nearly every outcome leaves the next step the same, at about 7 core hours by the judge's count, not 4.5.

**My cause for the grid miss doesn't hold.** I wrote that strong swirls are sensitive to any small change. The judge nudged them by up to one part in a thousand: the fourth moment moved by at most 0.16%, against 8% between grids. The cause isn't known. No half step was tried at 96³, where the step was longest for the grid. No single draw here is converged on its grid, and no F from these files may be quoted as a result.
**What it taught.** Read the control by itself before building the test: twins that hold no swirls already gave "above 3". And test a cause by the thing it says, here a small nudge.
