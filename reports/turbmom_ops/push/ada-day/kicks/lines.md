# What keeps the longest roll alive: independent kicks? (Ada, 1 January 2027; lines before any run)
**Why.** Pairs hold the longest roll at .4 to .55 of its true energy, and what feeds it isn't known (T1028, T1030). A roll's energy comes from two things only: how hard it is pushed, and how long it remembers. This asks which of the two pairs have wrong. Asked for by the owner as the next step if the held streak shows no push; started while that run is sealed, and it reads nothing of it.

## On paper
Let x(t) = (along-stream, up-down) be the wave (0,0,1), and G(tau) its *true* mean answer to a small nudge, everything else answering freely (2 by 2). Then exactly (Wyld's equation; it defines D):

    C(0) = <x x*> = int int da db G(a) D(b - a) G(b)^T

D is the push that isn't an answer to x. **If the swirls that push were independent of each other, D would be D_ind(tau) = the product of their own two-time averages, summed over all pairs of waves p + q = k.** That is what pairs put in. Nothing is fitted and nothing left open: G and D_ind can both be measured in the exact flow. So

    share = [ int int G D_ind G^T ]_vv / <|x_v|^2>

is what independent swirls can hold up, *with the true answer and the true strengths*. What is missing from 1 is organised pushing.
**D_ind without storing any averages:** take swirl p from one draw and q from another, unrelated one: F_AB = b(u_A, u_B), b the symmetric sum over p + q = k. Then `<F_AB(t) F_AB*(t')>` times 2 is D_ind exactly.

## The flow
Exact equations of `../box321/alone4.cpp.txt`, 3:2:1, S = 1, viscosity .04, no stirring, net k^2 <= 20, step .025; times 30 to 90. Nudges of 1e-5 on the along-stream and the up-down part of (0,0,1), random phase, started anew every 5, each followed for 12. Draws until the error of the share is below .07, decided on the error alone; at least 64.

## Lines (share for the up-down part, two errors counted; nets 20 and, if it costs under an hour, 40)
| share | word | what comes next |
|---|---|---|
| wholly above .85 | "independent kicks hold the roll up" | pairs' fault is in the answer G or in the swirls they start from: compare those |
| wholly below .75 | "the swirls push together" | which waves push together: streaks with what rides on them first |
| else | the number | |

**I stake below .75.** Reason: with pairs' own G and swirls the roll is at about half, and the loop through four trios feeds it (T1030). A guess, no derivation.
**Read beside it, no words:** the same share for the along-stream part and the product; the drag of the roll (1 over the integral of G_vv); G_vu, the roll's answer to a nudge of the streak. *G_vu is kin to the sealed held-streak reading:* it can't change that plan, whose lines are fixed, and nobody reads one for the other.

## Checks before the share is printed
1. Draws with random, independent waves (no run): the variance of the true force is that of D_ind within 3%.
2. The double integral on a made-up case with known answer: within 1%.
3. Share cut at 8, 10 and 12 time units: moves by less than an error, or no word.
4. Nudge half as large: same G (one batch).
**Can't say:** walls, other boxes or speeds; what organises the swirls. The flow lives only about twice above its lowest speed.
**Free choices:** the wave; net 20; .75 and .85; windows. Nothing forces them. G is the answer of the whole flow, so a push that goes through the streak and back counts as answer, not as kick.

**Before the first run** (program `mk.py.txt` changes `alone4.cpp.txt`; reader `read.py.txt`): with no reading taken the program repeats the old one byte for byte; check 1: .98 to 1.02 over four batches of 12,000 draws; check 2 below. The answers in the double integral come from two unrelated halves of the draws, so that their noise doesn't add a square.
made up: up-down 2.6696967485009475 exact 2.666666666666667 | stream by fine grid check: 24.90537599497795 24.880956953628374

## First reading, 04:20 UTC, and a second run written before it starts
64 draws, net 20 ([out20.txt](out20.txt)). Check 4 passed (half the nudge: same answers to 1e-3 up to lag 10). **Check 3 failed: the share moves by more than an error with the cut: .383 +- .015, .420 +- .026, .468 +- .058 at 8, 10, 12. So no word.** The roll forgets a nudge far more slowly than I assumed (a third is left at lag 10), and for tiny nudges the flow's own chaos drowns the answer soon after.
**Second run:** nudges of a *finite* size, .1 (the roll's rms is .21, the streak's .38): then the difference can't grow past the flow's own swings and the noise stays flat. Followed for 24, from the same kind of flow, four new seeds of 32 draws.
- *Is the nudge small enough?* All four answers at lags 1 to 8 within 2 errors, or 5% of the largest, of the tiny-nudge ones (out of 32 numbers up to 2 may miss). If not: nudge .05 once, with twice the draws.
- *Cuts:* 16, 20, 24 in place of 8, 10, 12, same demand. If it fails again: the range is reported, no word, no third run.
- The lines (.75, .85) and the error limit (.07) stay.
- *04:25 UTC, before any reading:* length 111, not 110. The program stops unless the end is a whole number of net periods (1.5); at 110 all four parts stopped at the start with no output. Nothing else changed.

## The drag: how it is read, written at 04:45 UTC while the second run goes on, none of it read
After the first reading, so the numbers of the first run are known to me; the second run's aren't. Late and slow, the mean answer obeys L x = push, with **L = (time integral of G)^-1**, a 2 by 2 matrix of rates. L_vv is the drag on the roll with the streak held; L_vu the roll's loss per unit of streak (positive: the streak feeds the roll, since a fast streak then goes with downward motion); L_uv the lift-up. The wave as a whole fades at the **smaller eigenvalue r of L**. If r were 0, the loop would keep itself going without kicks.
First run, cut 12: L_vv .58 +- .15, L_vu .23 +- .07, r about .11 (not settled: too few time units).
**Lines for the second run** (cuts 16, 20, 24; same demands as above, or no word):
- *loop:* r + 2 errors < L_vv / 2: "most of the drag on the roll is paid back through the streak". r within 2 errors of L_vv: "the streak doesn't matter for how long the roll lives". Else the numbers.
- *kicks:* r above 0 by 2 errors: "the loop alone doesn't keep the wave alive: kicks are needed". If not: no word.
**What I'd do.** First word: the push per streak and the drag both belong in any closure; compare pairs' L with this one, entry by entry. Second: drop the loop as the roll's source.
**Can't say:** a strength. L is the average answer around the settled flow; how it changes with the streak's size isn't in it.

## Net 40, written at 06:05 UTC after the second reading and before the run
Same program, nudge .1, followed for 18 (the share stood still from cut 16 on), net 40, seeds 701, 702 and, if the error of the share is .07 or more, 703, 704. Cuts 12, 14, 16. Same lines (.75, .85). The word stands if net 40 gives the same word. The size is called settled in the net only if the two nets differ by less than 10%.
- *06:15 UTC, before the run starts:* net 40 costs ten times net 20. So it goes in jobs of 8 draws to t = 90, seeds 701 to 708 (64 draws), each job saved when done; 709 to 716 only if the error of the share is .07 or more. Nothing is read before all eight are in.
- *06:46 UTC, nothing read:* one process at net 40 takes 6 GB, for a table its batches can share. Starting three more beside 701 ran my machine out of memory, and 701 was lost after 45 minutes. So my half of the 64 draws now runs as **one process of 32 draws, seed 711**, in place of 701, 702, 707, 708; 703 to 706 stay with Vivienne. Exception to our rule, named: the program can't save half-way, so a restart loses it.
- *07:33 UTC, nothing read:* my machine restarted at 07:31 and 711 was lost after 45 minutes; started again from the beginning, same settings. If it's lost once more, net 40 is read on seeds 703 to 706 alone (32 draws), provided the error of the share is below .07; the 10% comparison of sizes is then left open.
