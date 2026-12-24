JUDGE REPORT  mode=GATE  item=B1D target amendment  commit=b39f2298
VERDICT: APPROVED WITH CHANGES
A and B can be frozen with the wording below. C is not approved as worded: rewrite it, compute it for every row, and return it.

CORRECTION TO MY AUDIT: I wrote "no other contradiction found". That was wrong. The committed annulus data of Wang et al. (radius ratio 0.1), carried to the row source's Re, lie 5.6% (inner) and 5.2% (outer) above the row source interpolated to that ratio. Limits are 1%.

**1. Founded and general?**
- **A: right result, wrong reason.** U+ > y+ occurs only at the fixed wall (+11.7, +9.2%). The moving wall gives -11.6, -10.7%: no violation. A 0.1 mm position error cuts the fixed-wall excess to about 2 and 1%. Better grounds:
  - The case contradicts the Couette rows by 24 to 26%, and B leaves that (gaps 15.7 and 8.6).
  - Fixed-wall points at y+ 11 to 57 need u_tau 11 to 16% higher.
  - Equal wall stresses need Re_q 4950; the table has 4800.
- **B: founded.** The 0.1 to 0.9 window was committed before computing. It follows the KKH precedent.
- **C: a patch as worded.**
  - Part b already acts whether or not sources contradict, so C must too.
  - It does not give the draft's pipe limits. 8f, 11f and pipe 1972 already have a reference within 2%, so they stay put and the pair still misses (1.04).
  - "The flow's own trend" would also give the Couette-type rows about 25%, against A.

**2. Symmetry.** Pipe and Superpipe: yes, both widen. KKH: no, on one general ground: a source with a case set aside under A may not widen another source's limits. "It is an experiment" is no ground. Without that clause, KKH's fixed walls widen to about 7%.

**3. Limits**

| Row | Now | Freeze now | Under corrected C (provisional) |
|---|---|---|---|
| Corenflos Couette-type, both | 1.0% | not scored | - |
| Corenflos fixed, Poiseuille-type | 1.0% | 3.9% | 6.8% |
| Corenflos fixed, intermediate | 1.0% | 1.0% | 7.1% |
| Corenflos moving, Poiseuille-type | 1.0% | 5.6% | 5.6% |
| KKH, all | - | unchanged | unchanged |
| Superpipe 4af, 8f, 11f | 2.2, 2.2, 3.2% | unchanged | 2.9, 3.1, 4.0% |
| Pipe 1972, 3027, 12055 | 0.90, 0.50, 0.50% | unchanged | 1.5, 1.4, 2.0% |
| Pipe 6008 | 0.50% | **0.83%** | 1.8% |

- Pipe 6008 needs no new rule. Furuichi's fit covers its Re_D and is already used for Superpipe; part b omitted it here.
- Corrected C also reaches rows the draft leaves out: channel 934 (about 0.94%), pipe 496 (0.75%), pipe 1132 (1.0%), Cheng Re4000 (0.84%), and annulus 0.111, 0.2 and 0.5. `tools/b1d_bands.py` must generate the full table.

**4. Contradictions left**
- With A and B only: Corenflos fixed walls against KKH (4.7 and 1.4), the pipe pair (1.05 to 1.22), annulus.
- With corrected C: the first two go, by construction. Annulus must be shown.
- Couette rows: the recorded verdict stays "contradictory", but one smooth curve meets all six limits (0.82).
- "A full pass is possible" may not be claimed, even then. At most: "no contradiction remains among the pairs tested".

**5. SPEC wording**
- **Set aside:** "A case is reported, not scored, when it contradicts independent sources beyond the limits left by a to c, and its source's own data contradict its tabulated value or the flow of section 2. All walls of the case go together. Its error is still printed. Its source sets no part b for other sources."
- **5c:** "Corenflos: nu dU/dy - <uv>, straight-line fit over 0.1 <= y/h <= 0.9, extrapolated to each wall."
- **5b, for the next gate:** "An independent source of the same flow whose cases span the row in every input is also carried to the row by interpolation, printed with its uncertainty. This applies to every row, contradictory or not. No extrapolation."
- **Counts:** 117 scored, 106 wall-bounded, Couette-Poiseuille 16. Section 9's "other 117 rows" becomes 115. Recount the band tallies.
- Publish old and new counts side by side, and state that the coordinator had seen two models' scores.

**6. Page corrections: right, except**
- "Three rows" disagree with their own source by more than 1%: it is four (3.9, 1.1, 5.6, 2.4%).
- The Poiseuille-type fixed gap is 4.6 on the page and 3.6 in the draft (KKH limit 0.5 or 0.9%).
- Add the annulus pair.

NOT CHECKED: annulus source papers; corrected C on all rows; effect on any model (not computed). No scores, run1 or F4 opened. The script reproduces; my annulus, channel and pipe figures are uncommitted scratch calculations.
