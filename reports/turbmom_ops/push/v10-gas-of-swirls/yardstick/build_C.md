# Flow C: what is built (Hallveig, pushed before any production draw; conditions C1 to C5 of the gate)
**Changes to the plan, each with its reason; no value of the flow was seen for them.**
1. *Tiny shear.* sigma = [F(S) - F(0)]/S with S = 1e-5 in place of +-.3. That is the first-order answer itself. The gate showed that at S = .3 and .15 single draws differ by up to 21%.
2. *Larger box at once.* Period 4 pi, 128³ points; the box of 2 pi, 64³, becomes the check. Scatter for a given cost is the same; about four swirls lie across, not two.
3. *Three turns of each start* (shear in xy, yz, zx), averaged.
4. *Values stay out of the repository.* Programs print errors and a hash. The program and seeds are public, so anybody could make the values: "blind" means declared, not proven.
**The flow.** Navier-Stokes, period 4 pi, waves k = whole numbers / 2, moving with the shear, cut at |k| < 21.3; nu = .03; start: independent complex Gaussian waves, |k| < 21, amplitude ~ k exp(-k²/9), so E(k) ~ k⁴ exp(-2 k²/9), <u'²> = 1 a component over all draws; no forcing; step .02; to t = 1.6. Taylor-scale Reynolds number about 22 at the start (gate), falling.
**Draws.** 12, seeds 10001 to 10012; small box 40, seeds 20001 to 20040. Pilot and test seeds (9000 to 9003) aren't used.
**Outputs, every step:** sigma(t) and by shells of k one wide; <u'²>(t); E(k,t) by the same shells; v now (t = 1.6) with v earlier on bare fluid paths, without shear, 20 000 paths a draw. Without swirl on swirl: from the formula by hand (`linear`).
**Checks on the program** (`validation/turbmom_v10_flow_c_checks.py`, replayed by `tools/verify_logs.py`; 48³): same draw twice, bit by bit; shear halved; step halved; ride along the span; no exchange against the formula by hand at all four times, each within .1%; energy balance with exchange and a shear of .3 together, .3%. *(The ride failed at first, by a slip of mine: its run without shear had no ride. Mended before any production draw.)*
**Checks on the bed**
| Check | Line | If it isn't met |
|---|---|---|
| Grid: seed 10001, one turn, 128³ against 160³, the four times | sigma .5%, <u'²> .2% | 160³ becomes the grid, all draws again |
| Scatter: standard error of sigma, 12 draws | 2.5% at each time | the value stands with its error; no more draws are added after a look |
| Box: large against small, difference d with its error e | none; both are reported | **the bed's box uncertainty is |d| + e.** The large box is the bed whatever d is |
**Uncertainty of the bed** at each time: statistical (one standard error), box (|d| + e) and grid, shown apart; their root sum of squares is the bed's error. A closure's miss below twice that says nothing.
**Before any closure is set beside it** (C6 to C9 of the gate; not done here): its lines for each quantity and time; which reading decides (its own E(k,t); the exact one put in is a diagnosis, never the pass); first order in S; bare paths; how it takes a ride, as part of the averaged field, or not at all. One ledger for all versions, `ledger_C.md`, lists every form compared, misses included. A form changed after its comparison is marked SEEN.
**May be claimed after an audit:** the first-order flux of one weak sudden shear on one decaying flow at low Reynolds number, to its stated error, and how much swirl on swirl changes it. Not that a closure's memory is right because it fits.
**Cost:** about 13 core minutes a large draw, 2 a small one: near 5 core hours in all. Each draw is saved when done; a lost one is made again from its seed.

## Agreed with the first customer (29 December, 19:20 UTC; while the draws run, no value seen)
Ermengild's page: `push/kaneda-shear/endless_box.md` on `claude/kaneda-shear` (2828a55). They have read no pilot value.
1. **sigma by size is by the wave at the time of reading,** as they ask. *The program files each wave under its size at the start; that would have been wrong to compare.* At first order the difference is exact for a round flow: with <u v*> = -(k_x k_y/k²) E/(4 pi k²),

       sigma of the shell k1 to k2, by present size  =  the same by label  +  t [ k E(k,t)/15 ] from k1 to k2

   (the moving border; over all sizes it adds up to nothing, so sigma(t) is untouched). E at the shells' borders is taken as the start's exact E(k,0) times the ratio of shell energies at t and 0, interpolated in ln between shell centres. Both versions are kept in the first values file; the one by exact size (`sizes_C.py.txt`) holds the present size only.
2. E(k,t) without shear at every step .02 from 0, shells one wide: is saved.
3. v now (1.6) with v at every earlier step on bare fluid paths: is saved.
4. *Without swirl on swirl:* averaged over the start exactly, by the formula by hand, sigma is .1309 .2170 .2729 .3080 in a box of 2 pi and .1313 .2180 .2743 .3099 in the box used here (4 pi). **Their endless box has .1314 .2180 .2744 .3100:** two derivations agree, and the box used here is within .03% for this part. For the part made by swirls the check of the two boxes speaks.
5. Which reading decides, and the lines: their section 7 and this page together, to be written when the bed's errors are known and before any value or any run of the form. Proposal: (a), all by the form, decides; (b), with the exact E(k,t), is a diagnosis.
6. (19:52 UTC) Shell n holds n - .5 <= k < n + .5. *Deciding, by Ermengild's proposal, agreed:* total sigma at t = .8 and 1.6; sizes and memory (ages .4, .8, 1.2, 1.6) are reported beside it. Their page is judged (53d334a). They have seen a rough early output of their own form to t = .4, with a wrong sign still in it, and none of these values. Errors of the bed go to them first, without values.

## First look at the errors (20:10 UTC; `bed_C.py.txt`, `bed_C.log.txt`; no value seen, hash in the log)
Grid .01%, scatter .9 to 1.3% for sigma: both lines passed. Box: |d| 2.3 to 3.0%, e 1.7 to 2.8%, so |d| + e is 4.3 to 5.3%.
**Fault found: shells.** The start's shell energies are off the exact spectrum by up to 9%, far above chance. Suspected cause: with waves in halves many lie exactly on a border n + .5, and the rounding sends both borders to the even shell. Total sigma and <u'²> aren't touched. To be tested by counting.
**Change of the estimate, written before it is computed; chosen for its error, value unseen.** For every draw the answer *without swirl on swirl* is known exactly (`linear`), and so is its mean over all draws. So for each time

    sigma = mean over draws of [ sigma_draw - b ( linear_draw - <linear> ) ] ,   b = the least-squares slope over the draws

It has the same expected value (up to a bias of order 1 over the number of draws in b) and less scatter. The same for <u'²> with the energy that viscosity alone would leave. Both boxes are treated alike. The rule |d| + e stays. The plain estimate stays in the log beside it; if the two differ by more than two of the plain one's standard errors, something is wrong and nothing is used.
*For the shells:* energies as (shell at t)/(shell at 0) times the exact continuous shell at 0; sigma by size as the exact linear part of the continuous shell plus the part made by swirl on swirl, scaled by the ratio of continuous to counted energy.

## The draws again with a clean record by size (20:35 UTC, before it is run)
Same program, seeds, boxes, step; only the filing changes: each wave under (k/q)², a whole number, so no border has to be shared. *It must give:* total sigma, <u'²> and the memory curve of every draw as before, to 1e-9; if not, nothing is used. *Then:* E a wave as a smooth function of k from these rings, for the endless box; sigma by size with borders at n + .5 exactly; errors by the bed's own rule, scatter and |d| + e, for every shell, for E and for memory; the small box put through the same steps. The deciding quantity, total sigma, doesn't change.

## What "the draws' value" is (20:40 UTC, asked by Ermengild's gate judge before any answer of theirs exists)
Fixed in commit 32815fb by the hash in `bed_C2.log.txt` (b1a01966...8b60, over the whole values file, rounded to 5 places). The value of sigma is the mean over the 12 draws of the large box, each draw's known deviation in the exchange-free part taken out by regression, **not corrected for the box.** The repeat run by exact wave size may change sizes, E and their errors; the value and error of total sigma stay those of 32815fb whatever it gives, or the comparison is stopped and the reason told.

## The repeated run, outcome (21:22 UTC)
Passed its condition: totals and memory as before to 8e-11 (line 1e-9). The reading by size (`sizes_C.py.txt`) was mended once, after its errors but no value had been looked at; reason, test and both logs: `result_C.md`, last section. Values file: hash in `sizes_C.log.txt`. Total sigma stays that of 32815fb.
