---
name: turbmom-find-target
description: Find and record a citable measured target (with its spread across experiments and definitions) for a turbulent flow before any model is solved on it. Use when adding a new flow, geometry or held-out test.
---
# Finding a measured target

1. **Definition first.** Write down the exact quantity and convention: half-width at half deficit vs full width vs
   vorticity or momentum thickness; spatial vs temporal growth; virtual origin. Conversions used so far:
   - plane wake S = Delta0/(2 W0) (Wygnanski 1986), or beta/2 for full width (MRE 1998);
   - mixing layer r_omega = (delta_omega/delta_m) r, with ratio 4.8 (DNS) or 4.44 (erf profile);
   - round wake S = 1.375 a/(3 b) (Johansson et al. 2003).
2. **Range, not a point.** Free shear flows remember their initial conditions. Plane wake S is 0.072-0.103
   unforced (13 generators) and up to 0.145 forced. Round wake S is 0.27-0.68. Mixing-layer r is 0.014-0.022. Record
   the spread across experiments and DNS.
   **Error limit:** the largest of the source's own stated uncertainty (quote it, with its confidence level if it gives
   one), the difference from independent sources, and the source against itself; a floor only when neither of the first
   two exists. Two files from one experiment or one
   simulation are not independent. For 1-D rows the rule is in `reports/turbmom_ops/b1d/SPEC.md` section 5.
3. **Reliability.** Prefer data that satisfies the momentum integral. Example: HCG 1994 recovers 0.97 with LDA;
   older hot-wire jets were confined, so S of about 0.086 is low. Note regime checks (Johansson et al.: most older
   axisymmetric wakes were not in the high-Re similarity regime).
4. **Search.** Do standard web searches first. Open theses and
   NASA/NTRS reports often reproduce paywalled tables. Use `turbmom-get-papers` for PDFs.
5. **Record before solving.** Create `data/<flow>_<author><year>/README.md` with the citation and doi, the table or
   figure source, the definitions, a table of values with the range, and a "Consequence for scoring" line. Commit it
   in, or before, the rule commit. If no citable number exists, say so and skip; never invent a target.
