# Pairs plus every loop over four trios: much nearer early, then wrong, sometimes impossible (Ada, 1 January 2027; one hand, UNJUDGED)
[Lines](lines.md) pushed at 1f0c035b (first step) and 66c42f08 (random nets). Programs: [full](full.py.txt), [rand](rand.py.txt), on the judge's `whole.py`. Our own equations on made-up nets of seven waves; no flow, shear, walls or loss.
**Checks:** brakes against differences of F to 9 digits; F unchanged under b -> b + e a; sum of energies exact to rounding; first growth of an empty wave as by hand.

**First step, one empty wave m, three paths** ([out](out_first.txt), step .025):
| <m^2> at t = .5 | truth | pairs | with the loop |
|---|---|---|---|
| X = (-1.5, 1, 1) | .0017 | .0448 | .0040 |
| X = (-2, 1, 1), paths cancel | .0001 | .0602 | .0018 |
I foretold a negative energy at the second. **Wrong:** none.

**Random nets** (every pair of waves in one trio; summed miss of seven energies; [1](out_time1.txt), [2](out_time2.txt), [3](out_time3.txt)):
| time | loop nearer than pairs | median miss, all alive: pairs, loop | nets with a negative energy |
|---|---|---|---|
| 1 | 53 of 60 | .049, .013 | 0 of 60 |
| 2 | 17 of 24 | .144, .198 | 1 of 24 |
| 3 | 14 of 24 | see out | 3 of 24 |
Truth's own scatter in this sum is about .006, so small misses at time 1 aren't told apart. Time 3 at one step only.
**By the lines: fails, possible starts give a negative energy.** Narrowly met: net 21 at time 2, -.0008 at step .1 and -.0014 at .05 (needed: below -.0012); the same net is at -.024 by time 3. Net 6 reaches -.08 at 2.5 at the finer step but not at the coarser, and -.44 at 3: not settled in the step, and its miss is then larger than pairs'. All three negative nets started with four empty waves.
**Nearness by the lines (three quarters):** yes at 1, no at 2 and 3. Foretold so.

**What it says.** At early times what pairs lack is mostly this loop: paths to one swirl adding up. Later the loop alone overshoots; nothing in it holds it back. So the next correction isn't a finished equation either.
**Cost:** each loop ties six lines at four moments. For a net of n waves that is about n^2 more loops than pairs have trios a wave, and two more sums over age. Not payable for a real flow as it stands.
**Limits:** no loss, no stirring, a net chosen to be rich in loops; a forward step; nets and starts of my choosing, written before.
