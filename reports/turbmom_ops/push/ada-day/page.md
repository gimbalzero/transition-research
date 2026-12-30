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

## 5. On shear alone: what is lost when the trios' signs are lost (30 December, evening; one hand, unjudged)
**The flow.** S = 1, viscosity .02, no stirring, small periodic box, averaged from 35 to 80. It keeps itself going. "Twin": the same equations with one random sign for each trio of waves, so each trio still trades energy exactly as before but the trios no longer agree with each other. Pairs are blind to these signs. A twin isn't the pair closure itself.
**The loss.** Energy across the stream of the longest roll, twin over true: .713 +- .017 (net 40, all runs pooled), .705 +- .038 (net 60, the run that decided by [its line](lines_which.md)). Word: "a place where pairs' blindness to signs shows".
**Where it sits** (net 40; share of that loss, one class scrambled at a time):
| Signs scrambled in | rolls over true | share of the loss |
|---|---|---|
| trios wholly constant along the stream | .887 +- .024 | .39 +- .08 |
| all others | .788 +- .021 | .74 +- .07 |
| trios holding the longest streak (0,0,1) | .874 +- .019 | .44 +- .06 |
| **trios not holding it** | **.749 +- .017** | **.88 +- .06** |

Each pair of shares sums to more than 1: the parts overlap, and none is "the part of" its class. The first split's word, fixed for a smaller pool, stays "no answer".
**My guess, struck out** ([lines](lines_whole.md), [log](whole.log.txt)). I thought scrambled signs spoil the ride of small swirls on the one big streak. In the last row that ride is exact, and most of the loss is there all the same.
**What that doesn't cover:** the ride on the *other* long waves, (0,1,0) and (0,1,+-1), is scrambled in that row. Each holds a sixth or less of the streak's energy, together about half. So "it isn't carrying at all" does not follow.
**A failed test on the way** ([lines_ride.md](lines_ride.md)): scrambling single terms also broke the match inside the trios. The rolls then fall to about 5%. Not used.
**Still unexplained:** on record, in a flow without a large streak, the twin has too *much* stress (7.5%); here too little (about 20%).
