JUDGE REPORT  mode=AUDIT  item=b1d/v2_supply_law.md  commit=2051cf4
VERDICT: UPHELD WITH LIMITS for the readings and for stopping this study. NOT UPHELD: "no form survives", the C < 3.3 line, and "the pipe asks for another number".
The four logs replay byte for byte (scripts run directly; `verify_logs.py` failed in my copy because it isn't a git checkout).

**FINDINGS**

1. **decides. A length already in the repository passes the author's own lines.**
   - D7's length (inverse squares of 1.43y and W; W = h/2 in the channel, R/3 in the pipe), rewritten in this page's notation, is 0.2806 L. Near a wall it gives 0.401y.
   - Against the needed length it breaks 0 of 63 counted heights. It is off by -1 to +12% in the channel and -15 to +1% in the pipe.
   - Pipe over channel is off by -4 to -11%, so line 3 holds too.
   - Its constants come from the plane wake and κ. Its exponent 2 was chosen after seeing channel and pipe data, so this is a known answer, not a prediction.
   - Section 12 ("a constant fitted on the channel is needed") and section 15 ("the pipe asks for a smaller number… one constant isn't enough without another rule") are therefore wrong as written. D7 has that rule: area weighting.

2. **decides. D7 already ran supply at this strength.**
   - Diffusing `k` with constant 1 equals C = 4.17 here (q²/k = 0.240). The page's table says only "1 for `k`, assumed".
   - With a finite length, D7 gave channel -1.25 to -0.28% and pipe -1.42 to -0.51% (its log).
   - It misses Couette by +2.2 to +8.4% in centreline velocity, and its length fails in the boundary layer (D8). It has no square root at a frictionless wall.

3. **decides. "Below 3.3" is not a constraint.** K = 0.6 ↔ C = 3.3 is correct algebra for an exact layer only.
   - I solved the law over a finite gap, with q²/τ = 1 or 1.5 at the outer end. Near C = 4 the approach to the exact layer is extremely slow (distance^0.04 at C 3.99). Local K:

   | C | y/H 0.03 | 0.1 | 0.2 |
   |---|---|---|---|
   | 3.3 | 0.54–0.56 | 0.51–0.54 | 0.49–0.53 |
   | 4.74 | 0.61–0.66 | 0.56–0.61 | 0.52–0.58 |

   - So C = 4.74 lies partly inside the published 0.45 ± 0.15.
   - Knopp's K uses the wall pressure gradient, not the actual stress slope, and depends on the fit region (his section 6.4). If the stress slope is 0.7 of the pressure gradient, K = 0.48 gives C ≈ 0.
   - These slopes give no usable bound on C, up or down.

4. **limits. 4.15 is exact, but not a visible threshold.** Above it the velocity power is 0.53 to 0.57 instead of 0.5. It also assumes l = κy at the frictionless wall.

5. **limits. C.** My code gives 3.99 to 5.51.
   - *Gradient:* well away from zero over y/h 0.2–0.8, about a third of its peak at 0.9. Lower and upper halves agree within about 16%.
   - *Pressure transport:* opposes turbulent transport by 12 to 32%. Turbulent transport alone gives C = 5.3 to 6.9. Lumping is a declared closure, not a fact.
   - *q² against `k`:* handled correctly. For `k` the constant is 1.12 to 1.23.
   - *Near the wall:* local C is 5 to 14 at y/h 0.1, so C isn't constant where the square-root argument applies.

6. **minor. Reynolds number.** "Within 5%" compares 547 with 5186. Over all five sets the spread is 4 to 8%. "Flat" means a rise of 5 to 11% from y/h 0.5 to 0.9. Finiteness at zero stress follows from assumed smoothness; nothing above 0.9 was read.

**1. The four points**
- **(a) Right.** Exponents 1.139, 0.639, 0.5 and 0 confirmed. High Reynolds number, smooth centre.
- **(b) Right with limits.** 200 random lengths and constants gave no violation. In Lee & Moser's Couette data production/dissipation is lowest at the centre (0.60 to 0.63) and √(ν_t ε) highest. It needs one length for viscosity and dissipation (or a fixed ratio), a positive gradient diffusivity, symmetry and constant stress. It concerns the core's energy balance, **not friction**.
- **(c) Right with limits:** finding 6; channel only. The pipe falls 8 to 11% from 360 to 1000.
- **(d) Wrong as stated.** The channel range straddles 4.15 (547 gives 3.99 to 4.17; higher Reynolds numbers lie above). What stands: tension with an *exact* square-root layer at high Reynolds number, if l = κy there. The third leg falls.

**2. Kill lines**
Written before the readings by commit order, and applied as written. Limits:
- The scripts were committed only with the results.
- Failure on size was announced beforehand from D7's fit to the same kind of data, so it isn't blind. This is declared.
- Line 3 breaks by about half a point at mid-radius (18.0% against 17.5% allowed). Line 1 breaks massively.
- Refitting κ can't rescue the length: its error varies by a factor of 1.47 to 1.59 across the channel.

**3. "No form survives": not earned**
- **(i)** One averaging rule is refuted, not supply with a finite length (findings 1 and 2).
- **(ii)** Dead as written: no value at a frictionless wall. Other normalisations weren't examined. The jump alone wouldn't kill it.
- **(iii)** Fair to set aside as not being supply. It is untested, as section 14 says; the headline contradicts that.

**4. The argument against stopping: an unfinished question, not a contradiction**
- Measured pipe/channel ratio at 1000 falls from 0.91 (y/h 0.2) to 0.76 (0.9). At 550 it falls from 0.94 to 0.75.
- The direction average gives 0.78 to 0.64, D7's width 0.87 to 0.69. So one geometric rule fails and another comes within 11%.
- The data don't show that the ratio follows from geometry, nor that it can't. Both rules are assumed.
- Stopping can rest on D7's known failures and the limit on forms, not on the pipe.

**5. Use word for word**
"A carried intensity whose length is the direction-averaged wall distance is refuted on simulated channel and pipe data: that length is 30 to 70% too long from mid-height outward in the channel. Supply with another finite length is not refuted; the nearest such law, D7, held channel and pipe within 1.5% but failed in Couette flow and its length failed in the boundary layer, and this study found nothing better, so it stops."

**May not be said**
- No form survives, or supply is refuted.
- Channel and pipe need different constants.
- Near-separation data require C below 3.3.
- C is determined to a useful precision.
- Couette friction is out of reach.
- The extended mixing length failed.

**NOT CHECKED**
- Results 87 to 99 (R89 included), and D7's solves (log and code read, not rerun).
- Free-shear and annulus remarks, the odds, and novelty.
- Townsend's text; Knopp beyond sections 2.3, 6.4 and part of 6.5.
- Pipe above 1000; Hoyas & Oberlack's Couette budget.
- My gap solve used one grid setting and no viscosity. It needs a committed script before it is cited.

My files are in /tmp/claude-0/s/755704392552/scratchpad/judge.LlP4. The failed call may have left /tmp/verify_logs_p2efer3w. No repository file was changed, and no sealed, injection or scores file was opened.
