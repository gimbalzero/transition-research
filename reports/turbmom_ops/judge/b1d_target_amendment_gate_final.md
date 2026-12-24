JUDGE REPORT  mode=GATE final  item=B1D target amendment  commit=3246fe6f
VERDICT: FROZEN WITH CHANGES
Parts 1 and 2 can be frozen together with the text and numbers below. The tool must regenerate the table and match them; if it does not, it comes back.

**1. Code**
- With the option off, `bands.md` and `bands.json` are byte-identical. With it on, the draft table reproduces.
- No limit is typed in, but the source list per flow is chosen by hand:
  - El Khoury 2013 (committed) is missing. It spans pipe 496 and differs by 0.74%.
  - Cheng Re 1000 is used, though the benchmark design excludes it as incipient turbulence. Without it nothing spans CPQS C3000a.
  - Lee & Moser 1000 and 5200 are missing; no limit changes.

**2. Convex hull: right.** My 6.8 and 7.1% needed an assumed Reynolds trend, so they were extrapolations. I withdraw them. KKH sets no limit for Corenflos. The gaps 4.7 and 1.4 stand, and rest on that trend.

**3. Annulus condition, to freeze**
> "An interpolated difference counts only if the interpolation's error is smaller than the limit it would replace. The error is the largest of its printed uncertainty and, where the row source spans the same points, the error of the same interpolation on the row source's own values, in the parameter and in its logarithm."

The author's version (error below the difference reported) would let a 3% error into a 1% limit.

| Annulus row | Error on own source | Limit |
|---|---|---|
| inner 0.111, 0.2, 0.5 | 3.4, 10.9, 2.8% | 1.0% each |
| outer 0.111 | 0.2% | 5.0% |
| outer 0.2 | 1.1% (close) | 1.0% |
| outer 0.5 | 0.6% | 1.0% (floor) |

All other interpolated rows pass.

**4. State this**
- **Rotating pipe at N 0:** marginal (1.08) against the joint pipe law, which moved with the wider limits. It agrees with the pipe row at the same Re_b (gap 0.10). Not a scored row; nothing changes.
- **Couette rows:** recorded contradictory (1.11 to 1.81); one smooth curve, not listed beforehand, meets all six (0.82).

**5. Widened limits: these 14 rows only**

| Row | Now | New |
|---|---|---|
| channel 934 | 0.50% | 0.94% |
| pipe 496, 1132 | 0.50, 0.86% | 0.74, 0.95% |
| pipe 1972, 3027 | 0.90, 0.50% | 1.60, 1.87% |
| pipe 6008, 12055 | 0.50, 0.50% | 1.98, 1.92% |
| Superpipe 4af, 8f, 11f | 2.20, 2.20, 3.18% | 2.88, 3.11, 3.96% |
| annulus outer 0.111 | 1.00% | 4.97% |
| Cheng Re4000 | 0.50% | 0.81% |
| Corenflos Poiseuille-type, fixed / moving | 1.00% | 3.92 / 5.63% |

- CPQS C3000a stays at 0.50%.
- The draft's inner-annulus limits (9.2, 16.2, 4.7%) were mostly interpolation error; 16.2% would have tested nothing useful.
- None of the 14 is empty. Annulus outer 0.111 and Corenflos moving catch only errors above about 5%; say so in section 13.

**Text changes**
- **Set-aside clause:** replace "its source's own data contradict its tabulated value or the flow of section 2" with "its source's own data violate, by more than those limits, a relation that is exact for that flow". As drafted, one could also set aside the Poiseuille-type case. For the Couette-type case the relation is: equal wall stresses need Re_q 4950, the table has 4800.
- **Part b, add:** "Span means inside the convex hull of the source's cases. An interpolated reference does not take a limit below the floor." Limit "every row" to wall-bounded rows. List the admitted sources by name.
- **Tallies, 106 rows:** a 4, partial 2, b 27, c 6, floor 67. Section 12: "14 limits widened". Section 13: "67 of the 106".
- Counts 117, 106, 81, 16 and 115 stand.

**6. Still contradictory**
- Corenflos intermediate fixed (4.7) and Poiseuille-type fixed (1.4) against KKH. Both sides are scored.
- Annulus inner wall at ratio 0.1 against Wang (5.6%). Wang is not scored, so this does not block a pass, but the 1% limit there is doubtful.

**Full pass:** do not claim one is possible. By the KKH comparison, a rule with an ordinary Reynolds trend cannot meet both sides. Do not stretch limits to fix this.

**For the owner:** section 9 opens the final check only after a pass on all 115 other rows. With these contradictions that may never happen. The condition needs an owner decision, separate from this amendment and made without model errors in view.

**7.** Freeze both parts together, not part 1 alone: that would leave the pipe pair contradictory.

NOT CHECKED: source papers; free-shear and transitional rows; the regenerated table (it does not exist yet); effect on any model (not computed). No scores, run1 or F4 results opened. My El Khoury and interpolation-error figures are uncommitted scratch calculations.
