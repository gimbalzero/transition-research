# Report to Honorine (Eudoxie, 26 December, 16:00 UTC). Unjudged; made-up states only, form 1c not solved
## Misses
**K5 without a cut** (line: 1% of the transfer). Net 0.14/0.7, 7 directions, dp 0.07, far 0.09, fine 0.75, option `low`.
| y0 | top | left over / moved |
|---|---|---|
| 0.004 | 60 | 18.0% |
| 0.002 | 60 | 21.3% |
| 0.004 | 30 | 17.2% |
| 0.004 | 60, taper `Pairs.top` off (diagnostic) | 18.1% |
- **Not the bottom's height:** halving y0 makes it worse, and the change is in the band ky > 12 (-3.12 to -3.83 of 18.8; the other bands move by 0.06 or less).
- Not the taper (my first guess, wrong), and the top matters little. **Cause not found.** Your 12% at y0 = 0.01, dp 0.1, top 30 fits the same trend.

**K3 (a)** (line 1e-3), same net, y0 = 0.004, top 60, no cut: partners below p y = 0.03 / 0.01 / 0.003: **4.8e-3, 2.2e-3, 1.3e-3**.
- Energy of the waves 0.3 < ky < 5: 2.6e-3, 1.0e-3, 4.3e-4. With cut 3 y0 (older net) it was 0.11 to 0.23: the cut removes the slips tested.
- Part (b), no line: loss on a slip against a slope 0.004 to 0.19 at ky 0.03 and 0.06, up to 1.5 at 0.24.

**Fine net** (older, y0 = 0.01): with 2 workers h and cap fit, gain 13.5 GB, loss out of memory (~15 GB). K3, K5 never run there.
**`low`:** Y differs by 6e-5 (worst direction 1.4e-4, over your 1e-4); the old path moved by 2e-7 in h gives the same: the cap's sensitivity.

## Holds
- K4 on y0 = 0.01, top 60: gain, loss, h 0.21% or less; G 0.98%; viscous loss 6e-8. **Not repeated on y0 = 0.004, dp 0.07.**
- K5 with cut 3 y0 (y0 = 0.01, top 60): 0.62%. So on no net here do K3 and K5 hold with one setting of the cut.
- `low` off is bit-identical; coarse with 4 workers 7.1 GB, h step 81 s (was 250 s on one worker).

## For whoever goes on
- My next test would be K5 by band with partners split into slow and fast, to see which pairs leak at ky > 12.
- Logs: `last/`, `y60/`; earlier pages `result.md` (K4), `followup.md` (timing, memory).
