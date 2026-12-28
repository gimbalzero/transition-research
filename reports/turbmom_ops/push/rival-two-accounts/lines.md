# Lines for rival 10, two accounts (Mildred, 28 December 2026, written before any program ran)
Set tested: (1) to (3) of [page.md](page.md): R, T (averages of three) and Q (connected averages of four) at one time; the fives' push on fours is left out. No number in it.
Checks in the brief's order. **The first that fails ends the run of checks.** Made-up nets only. Exact answers: the settled weak series from the full moment equations (no draws needed), else random draws.

**Before I start, what I expect:** 1, 2, 3 pass; 4 fails at possible averages for strong exchange (fours without a loss of their own swing back too far). On paper the exchange also dies as viscosity falls.

| Check | Nets | Passes if | Control that must fail |
|---|---|---|---|
| 1. Weak exchange, settled | tetrahedra of six waves, two of them with two motions each and a lopsided, non-symmetric L (eight swirls), three seeds; three nets of six with unequal losses in which trio 0 has equal energies, so zero push of its own | T at order c³ and R at order c⁴ equal the exact series to 1e-9, relative, trio 0 included | fours die at the losses of the trio they came from: miss above 1e-2 |
| 2. Uniform ride | exact 2-D waves, four half waves, unequal losses and stirring; ride V²/energy = 1, 16; whole, in 2 parts, in 3 parts, and with a finite tempo; t = 0 to 10 | R and T move by less than 1e-9 of their largest entry | loss account kept, handed account dropped: moves by over 10% |
| 3a. Fed swirl | one swirl unstirred, own loss .1, 1, 10; c = .02 | energy and T within .1% of the exact series | rival 7's rate, by hand (already judged) |
| 3b. Slaved swirl | nets 0 to 2 of `trio-memory/programs/damped.py`, loss 5, 25, 100, others .1, c = .3 | energy within 3% of draws at 25 and 100 (draws' error below 1%) | none |
| 3c. Lasting pushers | pushers with loss 1e-3 that the slaved swirl can't change, d = 1, 10, 100 | c²A²RpRq/(d(d+mu)) to 1e-8 | none |
| 4a. Equal energies; energy | nets of six; random R, T, Q | T, Q stay 0; exchange sums to zero, 1e-12 | none |
| 4b. Possible averages | one trio, 24 random starts each with loss 0 and .3 (the starts of `disturbers/programs/marchB.py`); 12 starts on nets of six without loss; unstirred, t to 6 | no counterexample ("open"). **Fails** if an energy falls below -1e-3 of the largest, or the march runs off, at the same time within 1% at steps .01 and .005 | exact draws stay positive by themselves |

If all pass: the kill test of round three, then costs.
