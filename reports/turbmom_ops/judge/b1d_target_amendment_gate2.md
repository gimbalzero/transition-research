JUDGE REPORT  mode=GATE  item=B1D target amendment  commit=a099940c
VERDICT: APPROVED WITH CHANGES
This replaces my b39f2298 report where the two differ. The removal of two rows and the count (119 to 117) stand. The Corenflos stress limits and the pipe exception must change before anything is frozen.

**Author's three points**

1. **He is right about "U+ above y+".** It fails only at the fixed wall and depends on probe position (a 0.1 mm shift leaves about +2 and +1%). Saying which wall is honest, but it is not enough to remove both rows. Using Couette simulation data is legitimate: this is a cross-source check, not a model. Put these grounds in the section 3 text:
   - The case contradicts the Couette rows by 24 to 26%, and no source-based limit covers that.
   - Fixed-wall points at y+ 11 to 57 need u_tau 11 to 16% higher; no single value fits the moving wall.
   - Equal wall stresses need Re_q 4950; the table has 4800.
   - Both walls go together.

2. **Founded: the single window 0.1 to 0.9, giving 3.9, 1.0 and 5.6%.**
   - It was committed before anything was computed. The other windows were added after the audit; taking their maximum picks the worst of several late choices.
   - Windows are variants of one route. Print their spread as its uncertainty; do not count it as w_c.
   - The intermediate row's 4.6% comes only from the 0 to 1 window. Near the fixed wall (y/h above 0.91) the measured stress falls 7 to 21% of the wall stress below the straight line that developed flow requires. My five windows inside 0.1 to 0.9 that are centred on the gap or start at 0.1 give -0.7 to +1.2%; the upper half-gap window gives -1.8%.
   - So 0.045847 is not founded. Its w_c is 0.7% and the 1% floor stays.

3. **He is right that it needs new text, but an exception naming one pair is a patch.** Use the general sentence below, for every row. The values for 4af, 8f, 11f and pipe 1972 to 12055 are computed correctly, but may not be frozen until the same rule has run on all rows.

**The two KKH gaps (1.40, 1.33).** Both use the unfounded window limits. With 3.9 and 1.0% they are 1.4 (Poiseuille-type) and 4.7 (intermediate). The general sentence covers them: about 6.8 and 7.1%, gaps below 1 by construction. I reject removing those two rows to clear the gaps: no exact check fails there.

**Limits**

| Row | Freeze now | After the general rule (provisional) |
|---|---|---|
| Corenflos fixed, Poiseuille-type | 3.9% | 6.8% |
| Corenflos fixed, intermediate | 1.0% | 7.1% |
| Corenflos moving, Poiseuille-type | 5.6% | 5.6% |
| Pipe 6008 | 0.83% (Furuichi's fit, omitted under the existing rule) | 1.8% |
| Superpipe 4af, 8f, 11f | 2.2, 2.2, 3.2% (as now) | 2.9, 3.1, 4.0% |
| Pipe 1972, 3027, 12055 | 0.90, 0.50, 0.50% (as now) | 1.5, 1.4, 2.0% |
| KKH | as now | as now |

**Wording**
- **Keep:** "a reference is within 2% only if both are". It is well founded.
- **Replace the pipe exception with:** "An independent source of the same flow whose cases span the row in every input is also carried to the row by interpolation, printed with its uncertainty, and the difference counts in part b. This applies to every row, contradictory or not. No extrapolation. A source with a case set aside sets no part b for other sources."
- **Part c:** "fitted by a straight line over 0.1 <= y/h <= 0.9".
- **Tallies if frozen now, 106 rows:** a 6, partial 2, b 19, c 6, floor 73. w_c sets six bands, not seven. Recount after the general rule.
- **Section 12:** "made without looking up any model's result" is true of the author only. Add that the coordinator had seen two models' scores.
- **Counts:** 117, 106, 81 cases, 16 and 115 are right.

**Still contradictory if frozen now:** Corenflos fixed walls against KKH; the pipe pair; and the annulus pair from my last report (radius ratio 0.1, 5 to 6% against 1% limits), which this draft does not mention. "A full pass is possible" may not be claimed.

**Next step:** `tools/b1d_bands.py` generates the general rule's table for all rows, annulus, channel 934, pipe 496 and 1132 and Cheng Re4000 included. That table comes back for one gate. Adopting everything together then avoids changing limits twice.

NOT CHECKED: the general rule on all rows; source papers; effect on any model (not computed). No scores, run1 or F4 opened. The script reproduces; my window table is an uncommitted scratch calculation.
