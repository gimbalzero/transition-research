# Judge DERIVATION: D87 (rev 2)

JUDGE REPORT  mode=DERIVATION  item=D87  commit=9bc4183. Rev 1 was fd3e8d2. I read the diff with `git diff fd3e8d2 9bc4183` in /home/user/transition-research, read-only. The scratch copy matches 9bc4183 byte for byte for the derivation, script, log and claims.

VERDICT: SOUND WITH LIMITS

**Reason:** All five rev 1 changes are answered in substance. What remains is a set of limits on what may be claimed and frozen. Nothing in the derivation steps is wrong, but two sub-predictions are not yet cleanly freezable (P87c on the hump, and the P87b2-pipe fail branch), and the title still overclaims.

**What I ran:** `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d87_field_operator.py` on /tmp/claude-0/s/755704392552/scratchpad/d87_judge3 returned OK.

## The five required changes

**(1) Corners: met, with limits.**
- **Geometry as input.** Taking the continuum wall geometry as an input is legitimate. The wall shape is part of the boundary-value problem; it is not a flow label or a threshold.
- **No tolerance on "normal is discontinuous" (§13.1).** For piecewise-defined or rounded geometry, any tiny slope jump at a knot then counts as a corner. Example: the hill's polynomial pieces, if their coefficients are rounded; I did not check this numerically.
- **Hump interpolant not stated.** The hump's "stated interpolant" is not committed, and the corner set depends on it: a piecewise-linear interpolant brings back fork A at every table point. No hill or hump geometry file is committed under data/. Under §13.1's own rule, the hump "cannot be run with PT2" yet, while §6's P87c still covers "the five separated rows", which D87 never lists by name.
- **C1 shows only that fork A fails.** The fan share is 0.180, 0.138 and 0.152, consistent with my d/(R+d) estimate, which does not depend on N. C1 does not show that the chosen rule converges with the mesh: the continuum reference is computed once, with no refinement. "l converges ... away from corners" is asserted, not checked.
- **C1's claim is too broad.** C1 covers convex walls only (a single circle). §13.7's "faceted curved walls" overstates it: concave facets have no fans.
- **3-D one-sign test.** τ_F(s)·τ_F(d) > 0 is well defined (a dot product with the end value), reduces to the 2-D sign test, and is in the registry as chosen. The smooth-foot 3-D reference "τ_w" is not written as a dot product, but the reading is unambiguous. None of this is evaluated in 3-D.

**(2) P87c: mostly met.**
- **What is fixed.** P87c is now stated as bit-identity on a fixed gathered field. Q1 is mathematically independent of numbering.
- **Floating-point fork.** Bit-identity under renumbering also needs a canonical order of arithmetic, and none is specified. Reading A: the face-crossing interpolation runs from vertex a to b. Reading B: it runs from b to a. The same applies to the vertex order in the Q1 inverse map. The two readings differ in the last bits.
- **No test.** The script has no renumbering test; it permutes only the evaluation order and the tree order.
- **Attribution.** §13.2 attributes such a failure to "incomplete definition or implementation fault", so P87c is freezable as an implementation test only.

**(3) Pipe band: honest about its source, but its fail branch is not separated from numerical error.**
- The 1% is labelled chosen, and the NO VERDICT rule triggers only above 1%.
- The problem: two runs that each change by up to 1% between grids can differ by up to about 2% from discretisation alone. A P87b2-pipe FAIL therefore does not localise to the operator.

**(4) W4 and W4b: met.**
- W4 logs 1 tie and a control that changes 0 nodes; it states honestly that W4 alone cannot detect a bad tie rule.
- W4b can fail (control 83 of 100).
- Minor: the evidence entry for D87.W4b checks only the "on 0" count. The control's 83 is not checked, so the claim would still pass if the control showed 0.
- The rotation-covariance and partition-independence claims are withdrawn.

**(5) Period length: met.** §13.5 declares the dependence and that no log line has a wrapping chord. It does not affect the parallel rows, whose chords run along e_y.

## Overclaims
- **Title.** It is unchanged: "one complete 2-D/3-D field operator ... unique ... at every point of any steady state". §13.0 narrows it only through the precedence clause.
- **§12.10.** "A complete definition in 2-D" is dropped from §13.7's list but never explicitly withdrawn. The §6 table still shows the old P87b and P87c text.

## Can each prediction be frozen?
- P87a and P87d: yes.
- P87b1, P87b2 and P87b3: yes.
- P87b2-pipe: yes, with the attribution limit in (3).
- P87c: yes for the parallel rows and the analytic separated rows; not for the hump until its interpolant is committed.

## What it may claim
§13.7's may-claim list, except that C1 is limited to faceted convex walls.

## What it may not claim
- §13.7's may-not-claim list;
- that the chosen corner rule converges with the mesh;
- bit-identity under renumbering as a property of the definition;
- that a P87b2-pipe fail is an operator fault;
- any reading of the title beyond §13.0.

## Required before the freeze (text only)
1. Name the five separated rows in P87c, and commit each one's continuum geometry, including the hump interpolant. Otherwise remove the rows that lack it.
2. Explicitly withdraw the title's universal reading and §12.10's "complete definition in 2-D".

## Not checked
- SU2 (not built).
- Whether the hill's pieces have slope jumps (not computed).
- 3-D (none exists).
- Any renumbering of a mesh (outside my remit).
