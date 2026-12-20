# Judge DERIVATION: D87 (rev 1)

JUDGE REPORT  mode=DERIVATION  item=D87  commit=fd3e8d2 (rev 0 ddb818c; diff read from /home/user/transition-research with `git diff ddb818c fd3e8d2`, read-only)
VERDICT: UNSOUND

**Reason:** Most of the rev 0 changes are now in place, but the operator is still not unique, and P87c is not freezable. Three problems remain: "sharp convex corner" has no discrete definition, §12.6's quad-splitting rule depends on node numbering, and P87c still freezes bit-identity of SU2 states under renumbering and MPI, which the definition cannot deliver.

**What I ran:** `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d87_field_operator.py` on the scratch copy returned OK. The tolerance is loose, as in rev 0: it confirms the booleans and the counts. I also grepped for PT2 outputs: none exist outside the D87 script and log, so nothing has been solved yet.

## How each rev 0 required change was answered

1. **Tie rule: partly met.**
   - What is fixed: `nearest_root` (script lines ~619-630) takes the lexicographic (x, y) minimum over the tied set, so the choice no longer depends on evaluation order or tree order. W3 and W4 now rebuild the tree in other orders, and the results are bit-identical.
   - W4 cannot detect a failure. The log never counts the tied nodes, so "ties present" is an assertion in the text, not a logged fact. There is also no negative control showing that the rev 0 KD-tree order would have changed l on this column.
   - The 1e-12 tie tolerance is not in the registry.
   - A coordinate tie-break is not rotation covariant on the tie set. §4(d) still claims "rotation covariant".
   - The MPI claim in §12.1 is not supported. The result is partition-independent only if the gathered root cloud and its directions are identical to the last bit. In SU2, nodal Green-Gauss gradients are summed in an order set by the partition and the local numbering. That changes g near g*, σ1 near the floor, and n in the last bits. This is my reasoning; I did not run SU2.
2. **Text and code agree: met.** §12.2(a)/(b) matches `chord_bounds(..., sigref=smax_dom)`.
3. **R2 exercises the quiet test: met, with a limit.**
   - R2's f is built from the closure's own l, so by construction it is quiet exactly where l vanishes. That is weak.
   - R2f, which uses the physical f, is the meaningful check: 3 of 3.
   - The quiet test is still never exercised on the drivers' solved states. The entry declares this.
4. **Corner: the continuum value is now finite, but a corner has no definition on a mesh.**
   - The continuum value is finite: I checked that ∫ s f ds converges for the Stokes corner exponent λ > 0.
   - The script finds a corner only because its wall polyline has exactly two segments (`corner = len(segs) == 2 and ...`, line 515). The text gives no criterion for a mesh.
   - Fork A: a corner is any wall vertex with a normal jump. On a faceted convex curved wall (hump, bump, hill crest), the vertex fans then cover a share of about d/(R+d) of the near-wall points, and that share does not shrink as the mesh is refined. Those points get τ̂ = 1, so the rule does not converge to the smooth-foot definition.
   - Fork B: a corner is a vertex tagged sharp in the CAD geometry. That is a user input, or else an angle threshold has to be chosen.
   - In 3-D, "τ_F keeps one sign" is undefined for a 2-vector, because no reference direction is stated. The code uses the value at x.
   - Parallel rows: I found nothing that changes. The walls are flat or concave from the fluid side, and the R1 and W1 log lines are unchanged.
5. **Periodic wrap and truncation: declared, but the periodic case is still not unique.**
   - A wrapped chord is a line on the torus, so the result does not depend on where the periodic cut is placed.
   - A chord that is nearly parallel to the periodic direction can stay inside the layer for the whole cap. The cap of 2 × the domain diagonal then decides the answer, and that cap depends on the chosen period length.
   - No log line exercises a chord that actually wraps (W1's chords are along e_y), and the code wraps in x only.
   - The inflow/outflow dependence is declared, together with a placement requirement, and it is marked unchecked. That is acceptable as a limit.
6. **Gaps specified: met, but one new rule depends on numbering.** "Quads and hexes split along their lowest-index diagonal" (§12.6) makes the P1 reconstruction, and so l, depend on node numbering. That contradicts P87c's bit-identity under renumbering.
7. **P87d: met.** NO VERDICT is defined for |Δ| ≤ e.
8. **P87b: met for planar rows; the pipe band is wrong.** P87b2 justifies its 0.1% band by "the extrusion is exact". The pipe is run as a 2-D axisymmetric case against a faceted 3-D section with J from a quadratic fit, so it is not an extrusion.
9. **Naming: met.** `principle-pt2` is distinct from the scored principle-c1. R11 is claimed against L only, and no src change was made. The R11 and "defaults unchanged" statements are now honest. The title "The Principle as one complete ... field operator ... a unique ... l at every point of any steady state" still overstates the result.

## Overclaims
- §12.10: "a complete definition in 2-D". This fails because of finding 4.
- §12.1: "independent of the partition". This fails for the reason given under finding 1.
- Stale text in §7 (L ≈ 10²) and §8 (counts) is overridden only by the §12 precedence clause.

## Prediction
- P87a and P87b: blind and falsifiable. They are implementation and dimension tests, not evidence for the law, as the entry says.
- P87c: not freezable as written. Bit-identity of the SU2 state under renumbering and 1 against 4 ranks fails for floating-point reduction reasons outside the definition, and §12.6's diagonal rule makes it fail by definition. §11 would then misattribute such a failure to "a definition is incomplete".
- P87d: freezable as restated.

## What it may claim
E87.1-E87.6; R1 (29/29); R2 and R2f (9 witnesses); the ε² trend; finite l ≥ 0 that does not depend on evaluation or tree order on the two prescribed 2-D fields; a finite corner value in the continuum.

## What it may not claim
- a unique operator on meshed curved or convex walls, or in 3-D;
- partition or renumbering bit-identity;
- independence from the period length;
- corner convergence;
- any evidence for the law.

## Required changes
1. A corner criterion for a mesh that needs no user threshold or label, or else a declared one with the convergence consequence above stated. Also a 3-D reference for the corner's "one sign" condition.
2. Restate P87c as bit-identity of the operator on a fixed gathered field (identical input bits), or as a stated tolerance. Replace the lowest-index diagonal split with a rule that does not depend on numbering, or exclude it from P87c.
3. Restrict P87b2's 0.1% band to rows that are true extrusions, or give the pipe its own band and its source.
4. Make W4 able to fail: log the number of tied nodes and run a control without the tie rule. Withdraw "rotation covariant" for the tie set and "independent of the partition".
5. Declare that the periodic cap makes the result depend on the period length.

## Not checked
- SU2 behaviour (not built here). The MPI and renumbering points are reasoning, not runs.
- The actual tie count in W4 (not logged; running modified code is outside my remit).
- 3-D.
- The P87b3 0.5% solver band's source.
