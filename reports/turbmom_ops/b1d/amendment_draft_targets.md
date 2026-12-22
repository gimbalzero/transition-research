# DRAFT, NOT IN FORCE: limits of the rows that cannot all be met

**DRAFT, NOT IN FORCE.** A proposal for the owner. No frozen file, centre, limit or status is changed. Numbers:
`validation/turbmom_b1d_target_consistency.log`; evidence: [target_consistency.md](target_consistency.md). Data only.

## Corenflos and KKH rows
"As written" is SPEC section 5 today. The stress route is added the way the KKH force balance already counts. "Within
2%" read by one parameter gives the two KKH columns; the difference is taken after removing that parameter's difference
with a Re^0.875 trend (Re^0.92 changes under 0.2 points).

| Row | Present | SPEC as written | + stress route | KKH by wall speed | KKH by flow rate |
|---|---|---|---|---|---|
| Corenflos fixed, Poiseuille-type | 1% | 1% | 3.9% | no case within 2% | 5.5% (CP2) |
| Corenflos fixed, intermediate | 1% | 1% | 1% (route 0.7%) | 9.4% (CP3) | no case within 2% |
| Corenflos fixed, Couette-type | 1% | 1% | 1.1% | none | none |
| Corenflos moving, Poiseuille-type | 1% | 1% | 5.6% | no case within 2% | 40.6% (CP2) |
| Corenflos moving, Couette-type | 1% | 1% | 2.4% | none | none |
| KKH CP3 fixed | 0.5% | 0.5% | 0.5% | 8.6% | - |
| KKH CP3 moving | 15.4% | 15.4% | 15.4% | 103% | - |
| KKH CP2 fixed | 0.91% | 0.91% | 0.91% | - | 5.2% |
| KKH CP2 moving | 8.4% | 8.4% | 8.4% | - | 68% |

- CP3 is 1.0% from the intermediate case in wall speed and 3.3% in flow rate. CP2 is 0.4% from the Poiseuille-type case in
  flow rate and 33% in wall speed.
- **As written** changes nothing: SPEC counts only the routes its target script prints, and it prints none for Corenflos.
- A wall-law route (13.4% for the Couette-type fixed wall) is outside knowledge, not the source's own numbers. It is not
  in the table; admitting it would be a new rule.
- The stress route depends on the fit window (fixed intermediate -4.6 to +0.1%), and at the fixed wall it is nearly the
  source's own u_tau measurement, so it cannot be a full check there.

### Which reading of "within 2%" I find better founded
**Both inputs within 2%.** A plane Couette-Poiseuille flow is fixed by two numbers, the wall speed and the flow rate (or
pressure gradient); SPEC's "within 2% of the row's parameter" can only mean the same flow. Either one-parameter reading
shows it: it takes as "the same flow" two cases whose moving walls differ by a factor of two (CP3 17.7 against
Corenflos 35.6) or by 68% (CP2 49 against 82), and would widen those rows' limits to 103% and 68%. Under this reading no
KKH case qualifies and part b does not apply. The KKH disagreement is then a finding about consistency (carried in both
parameters, +7% at the fixed wall), not a source of limits.

### My proposal
Add the source-only stress route to Corenflos (3.9, 1, 1.1, 5.6, 2.4%). It does **not** remove the contradictions below,
so for the Couette-type rows the owner also has to choose between keeping them as they are, marking them reported-not-
scored, or finding the thesis' uncertainty. I find reported-not-scored the honest choice for the two Couette-type rows:
their u_tau is not supported by their own profile and their flow is not exactly developed.

## Superpipe against the pipe simulations
Cross-source difference by linear interpolation in ln Re_D, the input of both (a quadratic differs by under 0.15
points), as a part-b limit in each row's own quantity. **This goes beyond SPEC as written**, which needs a reference
within 2% in the parameter; these references are interpolated across gaps of up to a factor of 2.5 in Re.

| Row | Quantity | Present | Proposed |
|---|---|---|---|
| superpipe 4af | lambda | 2.2% | 2.88% |
| superpipe 8f | lambda | 2.2% | 3.11% |
| superpipe 11f | lambda | 3.18% | 3.96% |
| superpipe 14f, 18f, 21f | lambda | 3.88, 5.49, 5.50% | unchanged (not reached) |
| pipe Ub Re 496, 1132 | U_b+ | 0.50, 0.86% | unchanged (not reached) |
| pipe Ub Re 1972 | U_b+ | 0.90% | 1.51% |
| pipe Ub Re 3027 | U_b+ | 0.50% | 1.42% |
| pipe Ub Re 6008 | U_b+ | 0.50% | 1.75% |
| pipe Ub Re 12055 | U_b+ | 0.50% | 1.96% |

## Do the limits remove each contradiction?
g above 1 means still contradictory.

| Pair | As written | + stress route | KKH by wall speed | KKH by flow rate |
|---|---|---|---|---|
| Couette-type (both walls) against the Couette rows | no | no (g 15.7 fixed, 8.6 moving) | no | no |
| Intermediate fixed against KKH carried | no (4.7) | no (4.7) | **yes** (0.40) | no (4.7) |
| Poiseuille-type fixed against KKH carried | no (3.6) | no (1.4) | no (1.4) | **yes** (0.64) |
| Poiseuille-type moving against KKH carried | already consistent (0.5) | - | - | - |
| Couette rows among themselves | no change proposed (rule: contradictory; my reading: marginal) | - | - | - |

**Superpipe against the pipe simulations:** present limits no (one law through all 12 rows misses by 1.13 to 1.24);
with the cross-source limits above, **yes** (0.61 to 0.84).
