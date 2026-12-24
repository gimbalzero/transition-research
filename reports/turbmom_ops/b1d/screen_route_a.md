# Screen S-A-PAIR, result: the pair can't be refitted. Route A closes

**Status:** screen-grade, 2026-12-22. **Judge on 978eb669: UPHELD WITH LIMITS;** closed for these data, not for the class. The class is treated in [what_a_rule_needs.md](what_a_rule_needs.md), section 3. Plan with its lines: [screen_route_a_plan.md](screen_route_a_plan.md), committed (d3b27df4) before the script existed. Script and log: `validation/turbmom_v2_route_a_screen.py` / `.log`. No flow solver, no scored row.

## Answer
**It fails.** On the exact symmetry line, constants that give the measured plain shear lose their turbulence near R = -0.68 and +0.10. Needed: -1.00 and +0.35.
**This is not a matter of the fit** (after the fact): of 579 admissible sets that reproduce *some* plain-shear state inside the range of the seven sources, **none keeps turbulence at R = -1 and none at R = +0.35.**
The judge's wide window (-0.99 to +0.48; here -1.00 to +0.50) is real, but it exists only with a wrong plain shear.
**What may be claimed:** no admissible refit to these seven sources passes; the form can't hold both ends with a measured plain shear.

## Lines
| # | Line | Rule L (linear theory): g1 2.58, g1\* 0, g3\* 0, g4 1.92, g5 1.17 | Rule P (g1\* = 1.8) |
|---|---|---|---|
| 1 | plain shear | b_11 0.181, b_22 -0.171, b_12 -0.160: **pass** | - |
| 2 | window | -0.68 to +0.10; at P/eps 1.886 -0.68 to +0.08: **fail, both ends** | same window (it doesn't depend on the split) |
| 3 | pipe fraction, A included | 0.44: **pass** | same |
| 4 | HOM14, then HOM12 b to d | rms 0.084 against 0.066 for the published set (+27%): **fail**; 0.053 against 0.049 (+8%): within its line | - |
| | | **fail** | **no admissible value:** g1 would be -0.33 |

- All seven single-source fits give the same verdicts on lines 2 and 3.
- **Apart, rotating shear (Brethouwer), rms error, published set in brackets:** R = -3/2: 0.061 (0.063); -1: 0.122 (0.049); -1/2: 0.090 (0.033); 0: 0.093 (0.073); +1/2: 0.094 (0.080). The published set is better in four of five and equal in the fifth.

## Which assumption broke
**That the rapid pressure can be linear in the stress with the exact symmetries, and the size-dependent term can then supply the rotation range.**
- Plain shear wants g3\* at zero or below; the exact solution for the mean state is -0.38. Across all measured states it allows at most 0.94. The published value is 1.3.
- With the published pair on the line (g5 = 1.31) plain shear runs to b_12 = -0.217 and b_11 = 0.085, against -0.156 and 0.212 measured.
- *Only that borrowed point has a shear stress so far off.* In general the price of a wide window is b_11 too small, or b_33 above zero.
- So the published model reaches R = -1 **and** a right plain shear only because its g4 and g5 leave the symmetry line.
- What remains on the line is LRR with a slightly different constant (g5 1.17, against 1.16 and 1.31 for the two published LRR sets).

## Where the plan was changed
- **The first run was made before four edits to the script.** That run wasn't committed, so **"the verdicts didn't change" is my word only:**
  - rule P is now stopped at its negative g1, as the plan says; the first run went on and overflowed;
  - finer direction grids for linear theory (first difference 0.0012, limit 0.001; now 0.0003);
  - section 6 of the log was added: the check against the judge's numbers, the unbounded solution, and the scan. **It is after the fact.**
- The exact solution was not admissible (g3\* below zero), so the bounded weighted fit of the plan was used. Without the bound the window is narrower still: -0.58 to +0.08.

## Limits
- Plain shear is treated as steady. The stresses still drift a little in the sources, most in the run Rogers & Moin w (b_11 = 0.32).
- **The scan's routine can miss equilibria with large |b|** (found later). A closed form replaces it and gives the same answer: [what_a_rule_needs.md](what_a_rule_needs.md), section 3, T1. It holds within the sources' range only.
- The scan takes states on a grid of 16 x 12 x 6 at three values of P/eps.
- The spread of b_11 is inflated by one run (0.319, Rogers & Moin w).
- **The published set fails line 2 as well:** its upper end is +0.12 to +0.15, not +0.35.
- The 579 states of the scan have b_11, b_22 and b_12 in range; b_33 was not checked. With b_33 in range too, none has admissible constants.
- HOM14 is the only laboratory flow in the verdict that can feel rotation, and its files state no uncertainty. **Lines 2 and 4 fail separately, so the verdict doesn't rest on it.**
- **HOM12's rotation can't act on any model of this kind** (shown in the plan, and zero in the run). *Not true* for terms quadratic in the rotation or coefficients that depend on it. The measured effect of about +0.04 is missed by all of them, the published one included.
- Not examined: a P/eps target that varies with rotation; terms quadratic in b; coefficients that depend on rotation. Walls and friction: nothing shown.

**For the register:** 9 formulas times flows, as planned. Rule P on HOM14, HOM12 and Brethouwer was computed once, by mistake, and gave no usable number. My odds before the run: 5% for all four, 20% for line 2.
