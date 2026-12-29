JUDGE REPORT  mode=DERIVATION (with audit of small runs)  item=v9 positive cut  commit=25c2b99
VERDICT: SOUND WITH LIMITS
Claims 1 and 2 and bound (3) are right and the logged numbers reproduce, but two run results are attributed to swirl on swirl when they come from a cut of the stirring, and the cost count is a property of one chosen cut, not of the flow.

Checks of my own (programs in scratchpad/torunn/):
- diag.py: the diagonal of (2), random rho, random points, with a push, matches (1) to 3e-15.
- mine.py (own matrix elements, different steady solver): reproduces the cut energies.
- mc.py (20000 paths, time averaged): c=3 gives 1.0625, 2.6331, 2.0498 (reference 1.0632, 2.6317, 2.0526); c=1 gives 1.0245, 3.4543, 1.4158 (1.025, 3.4577, 1.4172). The reference is good.
- The committed programs rows 1/4, "1 4 2..8", "3 4 4..8", top 3 4 8 and runaway 3 4 .01 reproduce. I did not use tools/verify_logs.py (.py.txt).

CLAIMS
1. Right, exact, for any smooth rho (by hand and diag.py).
2. Right for positivity and total chance at every M, and for the losses P b P = b P, when the quantum equals the agitation theta. Not for stirring above theta (finding 1) or smaller quanta (those need a gain term, which the cut alters).
3. Energy not exact: right (only the top two rungs produce energy). "No cut of this kind exact for both" is an admission of not having one, not a result (finding 4).
4. Right as algebra: (b+b*)^2 <= 2(bb*+b*b); (4) and (c+1)^n follow with c = floor((1/e-2)/4), for total loss-weighted quanta about rest, and a cut that must reproduce the true D.
5. Only under those conditions, and e <= 1/6 (finding 3).
6. Overstated (finding 6).
7. Lines met at c=1, F=4: right. c=3: right, and stronger (finding 7). F=8 and the c=1 net energy need finding 1.
8. Right for energy; "doesn't settle" is an observation up to a finite M on one trio.

FINDINGS (most serious first)
1. limits (decides the wording of 5b). The cut also cuts the stirring (gain b*) on the stirred wave. lines.md says so; page section 3 says "the only thing cut is swirl on swirl (and the push)". mine.py with no exchange at all (c=0):
   - F=8, M=11: stirred energy 6.763 against exact 8, a 15.5% miss. The page's "F = 8 still misses by 15% at M = 11" (c=1: 15.2%) is the stirring cut, not the exchange.
   - F=4, M=11: 3.948 against 4, a 1.3% miss, above the 1% line. So the c=1 pass at .86% is set by the stirring tail.
   - The row "energy made at the cut" is (swirl production) minus (stirring lost), not production. At c=1, M=7: swirls +0.57% of input, stirring -2.05%, printed -1.5%. At c=3, M=6: 11.5% - 2.4% = 9.1%. The difference is small by M=11 (.28% at c=1), so the 14% at c=3 stands.
2. limits. Unlisted choices (page "Choices" has only M and theta):
   - The lift. Many rho and many dynamics have the diagonal law (1): adding jumps that only multiply by a function of u changes nothing in p. Jumps b_i are one lift.
   - The centre of the quanta (rest). P(b+alpha)P = (b+alpha)P, so a cut centred on the mean, or anywhere, also leaves the losses uncut. Its cost and settling were not looked at.
   - The shape of the cut (total count), the weight w = nu in (4), and e = 1/10.
   The finite-M answers and the counts depend on these. None is forced.
3. limits. (c+1)^n counts the states inside a cut of a given shape, not states a flow needs. (3) bounds a mean number of quanta, which a single state can carry. With one limit per wave, (3) asks nothing of a wave with <u^2> <= 2 theta', and the count then depends on the spectrum. e is not tied to any accuracy: at 1/10 it gives 3^n, between 1/6 and 1/4 it gives 1 state, as e->0 it grows. "More than a hundred powers of ten" holds for e <= 1/6 (2^352 ~ 1e106), this cut shape, and the Keefe number (a dimension estimate at one Re and box, not opened by me). Section 4 says "weighted by loss"; section 5, the three lines and the lab book drop it. Low-rank is not the only loophole (section 6): other shapes, centres and lifts are open too.
4. limits. The direction cut's "then the losses are cut" holds for jumps P b P. It is not shown for every positive lift. For equal losses the loss operator in (1) is rotation-invariant, so I see no stated obstacle to a lift commuting with a direction cut. This is my unverified argument, not a construction.
5. minor. "What they hold makes more energy the higher they are" is called measured, but no committed program computes production by rung. I did: only the top two rungs produce, and per unit chance at the top is 32 at M=6 and 68 at M=8. It is true, but not in the record.
6. limits. A crowd of flows is not energy-exact or choice-free at finite size: its energy balance holds up to sampling noise (~1/sqrt N) and step error, and number, seeds and averaging time are numerical choices. It is a sampling of (1), not a cut of rho. "Cost growing about as n" is not counted anywhere. The exact part is that swirl on swirl keeps each flow's energy (up to the time step).
7. minor (strengthens). c=3 continued with mine.py, M=12,14,16,20: worst miss 21.6, 22.2, 22.8, 24.0%; swirl production 13.9, 14.6, 15.3, 16.7% of input. No turn up to M=20. This is not a proof that the cut never settles.
8. minor. Line 6 ("leak ... falling with M") names no c. At c=3 the leak rises, so as written it is crossed there; the page reports "not falling" but says all six lines are met only for c=1.
9. minor. The struck explanation: g>0 was predicted, g<0 found, correctly struck. But g is typical growth; rho's quanta involve the mean square of pi, which g<0 does not bound. So the failed test does not show rho is well behaved. "No c* up to 6" is right.
10. minor. "Two repairs agree to nine digits": the second repair is not committed. The committed one (symmetrise) is a repair, not a choice: the exact flow keeps rho symmetric and my solver agrees. The blow-up logs come from an earlier program.
11. minor. Order: lines.md is committed (7cb36d3) before the program (4bbad5b); the g prediction before its log (25c2b99). Git cannot show nothing was run earlier. Row 5 was read as written.

MAY BE SAID
- There is a cut of the law of chances, built from quanta of the fluid's own agitation, with no negative chance and total chance 1 at every size.
- It does not keep energy exact.
- On one made-up trio it came within 1% at weak exchange; at three times that it was 20-24% off and still worsening up to M=20.
- Holding every wave of a wall flow in one matrix with this particular cut (loss-weighted, about rest, agitation 1/10 of the loss) needs at least about 1e168 states.
MAY NOT BE SAID
- That no positive cut can keep energy, or settle at strong exchange.
- That any one-matrix description of a wall flow needs 3^352 states.
- That the miss at F=8, or the negative "energy made", is due to swirl on swirl.
- That the g test ruled out rho growing without bound.
- That a crowd of flows is an exact, choice-free cut.
For the owner: the idea of keeping every chance positive works on paper, but this way of doing it creates false energy when swirls trade strongly and would be far too big for a wall flow; other ways of building it have not been ruled out.

NOT CHECKED: the cited papers and Keefe/Berera numbers; e=1/10 as an accuracy; c=2 and c=6 against a reference; the pushed-wave hand count beyond re-running; the c=6 runaway; existence of a lasting state of the uncut (2). No closed file opened; worktree not written.
