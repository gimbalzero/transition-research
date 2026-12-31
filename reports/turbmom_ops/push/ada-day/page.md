# Ada's day, 30 December 2026: what I worked out (one hand, UNJUDGED unless said)

## 1. The price of "a small piece of the flow, exactly"
Sizes from the rows' inputs only; friction Reynolds number by a textbook power law, good to size, not for anything else. Price of an exact run between walls from our committed timings (9.6 core hours at Re_tau 120, six runs, 25x25 waves, box pi x pi/2), scaled as Re_tau^4. *Assumed:* that scaling, and that the small box is allowed.
| | average as long as at 120 | a tenth of it |
|---|---|---|
| rows under 1000 core hours each | 27 | 35 |
| 1000 to 100 000 | 18 | 27 |
| 100 000 to 10 million | 24 | 12 |
| above 10 million | 15 | 10 |
84 of the 88 wall-flow rows (the closed flow and three sink flows aren't sized; free shear isn't either). The largest row alone is of order 1e12. This container gives about 35 000 core hours a year.
**So an exact piece that spans the layer is out for at least a quarter to a half of the wall rows, whatever anybody accepts as an equation.** What could still save the route is one small patch for each height. Version 4 has been there, judged: unrelated patches can't give the large swirls the right brake and the right kick together unless as many are followed as there are, and no scheme of related ones is known (`v4_one_for_many_derivation.md`, `v4_shared_chance_derivation.md` on `claude/v4-mean-and-swirls`).
**My recommendation of this morning to take that route is withdrawn.** I had both facts within reach and hadn't put them together.

## 2. Which part of a swirl's loss kills which idea
For a settled, evenly stirred wave constant along the stream, 2 R12^2 = R22 (R11 - R22) if the gift is even and *both kinds of lean fade at one rate*. The rate itself drops out, and so does how total energy is lost. So the exact flow's 1.34 to 1.73 (`cancel.log.txt`) strikes out more than this morning's claim: **for these waves, every rule in which others act on a swirl as a plain friction, whatever its strength and however it depends on size, with even gifts.** Same scope: stirred, low speed, small box, the longest streak.
Solving instead for two losses with an even gift, along-stream motion is lost 1.1 (weak shear) to 3.8 times (strong) as fast as cross motion. That is a way of writing three numbers, not a test.

## 3. Why? An explanation, struck out by its own line
[Lines](lines_split.md) pushed before the run (8605bf98); [log](split.log.txt), exact draws, viscosity .1.
*The explanation:* among waves constant along the stream the along-stream motion is only carried, like dye, while the cross motion is two-dimensional and can't lose much to smaller ones; everything else takes both alike.
| Longest streak | loss along / loss across, trios constant along the stream | the rest |
|---|---|---|
| S = 1 | 5.4 +- .1 (half step 5.3) | **4.0 +- .1** (3.8) |
| S = 1/3 (beside, no line) | 4.7 +- .2 | .54 +- .01 |
Line (2) asked 1.5 at most for the rest. **Struck out.** The first half survives in these flows; the second is wrong, and even turns round with the strength of the shear. S = 2 blew up at this step: no answer.

## 4. What is left standing
- **Exact, and known in print as part of the self-sustaining cycle:** waves constant along the stream can't feed their own cross motion. Together they only pass its energy, and its enstrophy, among themselves (held in the run to 1e-15). So whatever keeps the rolls alive comes from swirls that vary along the stream.
- **In this flow the exchange feeds the longest roll nothing:** with S = 1 it takes .0075 from it, in all; the stirring keeps it alive. *So our stirred test flow leaves out the very thing that keeps wall turbulence going,* and says nothing on whether a closure gets it right. That holds for the tests of 2.2 and pairs on flows like it too.
- **Next look:** a flow that lives on shear alone. There the feeding of the rolls is one number for each long wave, the balance gives it exactly, and it must be positive.

## 5. On shear alone: what is lost when the trios' signs are lost (30 December, evening)
**JUDGED: upheld with limits** ([audit](../../judge/push_trio_signs_shear_alone_audit.md)); its corrections are in below.
**The flow.** S = 1, viscosity .02, no stirring, small periodic box, averaged from 35 to 80. It keeps itself going. "Twin": the same equations with one random sign for each trio of waves, so each trio still trades energy exactly as before but the trios no longer agree with each other. Pairs are blind to these signs. A twin isn't the pair closure itself.
**The loss.** Energy across the stream of the longest roll, twin over true: .713 +- .017 (net 40, all runs pooled), .705 +- .038 (net 60, the run that decided by [its line](lines_which.md)). Word: "a place where pairs' blindness to signs shows". That is: this level depends on signs that a closure built on squared couplings can't see, so such a closure can't be right for both flows. No pair closure was run, and its error on the true flow isn't known. Only the ratio agrees between the nets; the level itself is about a sixth higher on net 60.
**Where it sits** (net 40; share of that loss, one class scrambled at a time):
| Signs scrambled in | rolls over true | share of the loss |
|---|---|---|
| trios wholly constant along the stream | .887 +- .024 | .39 +- .08 |
| all others | .788 +- .021 | .74 +- .07 |
| trios holding the longest streak (0,0,1) | .874 +- .019 | .44 +- .06 |
| **trios not holding it** | **.749 +- .017** | **.88 +- .06** |

The streak split sums to 1.31 +- .10: those parts overlap. The other split sums to 1.13 +- .12, so there it isn't shown. No share is "the part of" its class. The first split's word, fixed for a smaller pool, stays "no answer".
**My guess, and a hole in my test of it** ([lines](lines_whole.md), [log](whole.log.txt)). I thought scrambled signs spoil the ride of small swirls on the one big streak. In the last row each wave rides exactly, and most of the loss is there all the same. That excludes only the direct handing-on. What a scrambled trio has built up is moved by the streak into a neighbouring trio, whose sign is another one: so "the ride is wholly kept", as my lines said, was wrong. The judge closed the hole with a better twin: signs that ignore the wave number across the span, so the ride passes through. It loses as much, .98 +- .11 of the loss (.720 +- .030 of the true level; 192 draws, one net, no line beforehand, [programs](judge_programs/)). That speaks against the ride on the streak as the main reason.
**What that doesn't cover:** the ride on the *other* long waves, (0,1,0) and (0,1,+-1), is scrambled in that row. Each holds a sixth or less of the streak's energy, together about half. So "it isn't carrying at all" does not follow.
**A failed test on the way** ([lines_ride.md](lines_ride.md)): scrambling single terms also broke the match inside the trios. The rolls then fall to 5 to 7%, not settled. Not used.
**On the record:** the run of the last row was stopped by a time limit and started again with a faster, equivalent program; nothing had been seen.
**Still unexplained:** on record, in a flow without a large streak, the twin has too *much* stress (7.5%); here too little (about 20%).

## 6. The pair closure on the same flow: first look, before the last run ended (31 December, 01:57 UTC)
**Not a reading by the lines yet.** The owner asked to see the results so far while M = 2 was still running (seed, size and lines were fixed and pushed before, so the look changes neither). NOT JUDGED; the program hasn't been checked against an independent pair closure.

| energy or product of (0,0,1), over the true flow's | M = 1 (twin) | M = 4 | M = 8 |
|---|---|---|---|
| up-and-down | .713 +- .017 | .569 +- .014 | .559 +- .021 |
| product of both | .774 +- .018 | .645 +- .016 | .640 +- .025 |
| along the stream | .871 +- .020 | .771 +- .020 | .773 +- .029 |

M = 4 and 8 agree with each other; more copies move the answer away from the true flow, not back to it. Program: [ends.py.txt](ends.py.txt). The word waits for M = 2 and the straight line in 1/M.

**Read by the lines, 02:10 UTC, NOT JUDGED.** M = 2: .642 +- .015. Straight line in 1/M through 2, 4, 8: **r_end .513 +- .020**, misses .2, .6, .7 errors; r(8) .559 +- .021. Both are under .8 and far below 1. Halves of energy and stress agree within errors. **Word: "pairs at fixed places are too weak here".** Beside it: energy 1.38 against 1.53, stress -.372 against -.473 (8 copies; true).
Direct solution of the same closure ([lines_direct.md](lines_direct.md)), first run, step .1, past 10: r .552, energy 1.387, stress -.373, steady to .1%. Doubled past and halved step still running.

**The direct solution, 02:40 UTC, by its lines, NOT JUDGED: "the two programs agree".** The closure's answer is then the direct one, with the copies as its check.

| direct pair closure, over the true flow's | step .1, past 10 | step .1, past 20 | step .05, past 10 |
|---|---|---|---|
| (0,0,1) up-and-down | .552 | .549 | **.543 +- .007** |
| product of both | .632 | .629 | .624 |
| along the stream | .768 | .764 | .762 |
| total energy (true 1.534) | 1.387 | 1.383 | 1.380 |
| total stress (true -.473) | -.373 | -.372 | -.371 |

The error is the true flow's sampling only; the closure's answer is steady to .1%. Against r_end .513 +- .020: 1.4 errors. Every setting moved it by under 2%. Logs: [direct.log.txt](direct.log.txt), [copies.log.txt](copies.log.txt); reader [read_direct.py.txt](read_direct.py.txt).

**What it means here.** At given shear, the pair closure gives 22% too little stress on this flow and 10% too little energy, with the longest roll at a little over half. The twin was already wrong in this direction and the closure goes further. **It stands against our own record,** where pairs gave 5 to 7.5% too *much* stress; that flow holds no long rolls and streaks kept by the shear itself. Not explained yet, only noted: the sign of pairs' error isn't one thing for all flows.
