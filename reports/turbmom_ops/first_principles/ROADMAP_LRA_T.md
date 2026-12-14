# Roadmap: from the frozen κ test to an official result (rival a'' and its successors)

Written 2026-12-14 at the owner's request.

**How to read it.**
- Each step names its pass condition.
- Each step lists 2-3 alternatives to take if it fails. A failure is always recorded as a negative first: name the
  assumption that broke, then pick the alternative.
- Nothing here is a result. It is the plan.
- "Official" means this repository's bar:
  - claim-lane result;
  - judge AUDIT;
  - a second-opinion judge from a different model family;
  - `verification.md` PASS;
  - held-out predictions scored on the scoreboard.

## Stage A: the κ test now running (DERIV_LRA_T 9.6, frozen at 5f298b1)

**Step 1. Every frozen run reaches a valid fixed point.**
- Pass: rule 1 of 9.6 for all seven runs (dr < 1e-3, B stable, R positive, net transfer between -5% and +1%).
- If a run does not converge:
  1. a better solver for the same equations (Newton-Krylov, or a pseudo-time march to the steady state). This
     changes numerics only, so it needs a disclosed re-freeze;
  2. if no fixed point exists at all, record FAIL as frozen ("no realisable fixed point") and go to Step 2's
     alternatives;
  3. if only the alternative start fails, report non-uniqueness and study both states.

**Step 2. κ verdict PASS under rules 2-7.**
- Pass: the fine κ ± (coarse-fine difference) lies inside [0.37, 0.43], and the C_s, window and start checks stay
  in the band.
- If FAIL or INCONCLUSIVE, test the assumptions in the order of the expected failures:
  1. **Memory (A6').** Replace the exponential memory with the closure's own response curve (the 9.3 integral, no
     asymptotic shortcut). Cheap, and a direct test of the biggest uncontrolled step.
  2. **Sub-table eddies (A7).** If κ moves with C_s or ξ_max, extend the table upward until A7 carries a negligible
     share, or derive the sub-table closure from the model itself (Step 5).
  3. **One memory per eddy (A6).** Go back to the two-time closure (rival a'), now that the dealiased basis
     (fp61) and the thread fix make it affordable. Or add the LRA-T terms of 8.6 that the plain LRA leaves out.

**Step 3. Audit and independent checks of the κ result.**
- Pass: judge AUDIT finds no overclaim; a second-opinion judge from another model family agrees; `verify_logs`
  reproduces every log; `verification.md` records PASS.
- If it fails:
  1. fix the defect the audit names and rerun the affected runs (disclosed);
  2. if the defect is structural (for example, the result depends on a numerical choice), downgrade it to
     PROVISIONAL and add the missing convergence or uniqueness study;
  3. if the reviewers disagree, run the disputed check both ways and report both.

**Step 4. Prior-art and novelty check.**
- Pass: the prior-art agent finds no earlier forward closure computation of κ, so the novelty rating stands.
- If prior work exists:
  1. reproduce their number with our code, which is a strong check on both;
  2. restate the claim as "independent confirmation" with the differences named;
  3. if they found a failure we have not, test it at once.

## Stage B: no borrowed constants, and the whole log layer

**Step 5. Remove the borrowed constant C_s.**
- Pass: the sub-table eddy viscosity is computed from the closure's own inertial range (its own Kolmogorov
  constant and memory rate), and κ is unchanged within the error.
- Alternatives:
  1. widen the table (larger ξ_max) until the A7 share of the stress and dissipation is below 1%, which makes the
     constant irrelevant;
  2. derive the cut-off viscosity, including its cusp, from the homogeneous version of the same closure
     (EDQNM-style asymptotics);
  3. if neither works, keep C_s as one stated universal constant, honestly labelled, which is still not a per-flow
     tuning.

**Step 6. Everything else in the log layer, from the same solution.**
- Pass: frozen predictions within the measured spread for:
  - the fluctuation levels uu, vv, ww;
  - the shear-stress correlation;
  - production over dissipation (≈ 1);
  - the energy spectra and the Townsend–Perry constant for the large "inactive" eddies.
- If κ passes but these fail:
  1. **Direction-dependent memory.** Allow a matrix memory rate (relax A6), since eddies forget at different rates
     in different directions under shear;
  2. **Missing pressure terms.** Add the slow-pressure (LRA-T 8.6) terms;
  3. **Window effect.** If the large-eddy numbers drift with ξ_min, the log layer depends on the outer flow, so take
     up Step 8 before judging.

## Stage C: complete wall flows

**Step 7. The viscous layer next to the wall.**
- Pass: with viscosity added, the closure predicts:
  - the log-law intercept B ≈ 5.0–5.2;
  - the near-wall peak of uu at y+ ≈ 15;
  - skin friction at low Reynolds number.
- Alternatives:
  1. drop the log-layer similarity near the wall and solve the closure directly in y at a finite Reynolds number;
  2. matched asymptotics: a viscous inner solve joined to the log-layer solution;
  3. if the closure cannot represent the streaks and vortices there, add the missing physics as a stated assumption
     and test it against DNS (direct numerical simulation) budgets. DNS data is used only as a check, never as an
     input.

**Step 8. Outer region and whole flows.**
- Pass: frozen drag predictions against Reynolds number for channel, pipe, Couette and zero-pressure-gradient
  boundary layers, scored on the project benchmark, beating the current bar with no per-flow settings.
- Alternatives:
  1. a full inhomogeneous solve across the whole channel or pipe, with no similarity;
  2. if that is too expensive, derive a cheaper transport model from the closure (a reduced spectral or one-point
     model) and check it against the full closure, not against data;
  3. if pipe and channel differ in a way the closure misses, look for the outer-geometry physics (very large
     motions) that the table window cuts off.

## Stage D: flows without walls

**Step 9. Jets, wakes and mixing layers.**
- Pass: frozen spreading rates and profile shapes for the plane jet, round jet, plane wake and mixing layer, with
  the same closure, the same constants and no switches. This includes the round-jet/plane-jet "anomaly" that
  defeats most models.
- Alternatives:
  1. a self-similar free-shear version of the same solver (similarity along the flow instead of along y);
  2. if the edges fail (the turbulent/non-turbulent interface), add intermittency, which is beyond the Gaussian
     assumption A1, as a stated new ingredient;
  3. if only one family fails, treat it as evidence of missing physics and run the discriminator on it. No
     per-flow fix is allowed.

**Step 10. Harder flows.**
- Pass: frozen predictions for pressure gradients, separation (for example a backward-facing step or a separating
  airfoil), wall curvature and rotation.
- Alternatives:
  1. a cheaper derived model (from Step 8) solved on real geometries;
  2. if separation fails, test the memory and inhomogeneity assumptions in strongly non-equilibrium flow;
  3. narrow the claim, honestly, to the flows that pass.

## Stage E: official

**Step 11. Held-out vault and scoreboard.**
- Pass: the rule, its constants and its pass criteria are committed before the sealed held-out cases are opened, and
  it beats the bar there.
- Alternatives:
  1. record the failures as negatives and return to the assumption ledger;
  2. if the failures cluster in one regime, scope the claim to the regimes that pass;
  3. call the strategy review if two reviews pass with no gain.

**Step 12. A usable form.**
- Pass: a reduced model derived from the closure, with no new fitted constants, that reproduces the closure on all
  the passed flows and is cheap enough for engineering use.
- Alternatives:
  1. tabulate closure results as functions of the local flow state;
  2. a surrogate trained only on closure outputs, never on measurements;
  3. keep the full closure as the reference theory and publish it as such.

**Step 13. External confirmation.**
- Pass: write-up, independent replication from the committed code and logs, and outside review.
- Alternatives:
  1. release the code and frozen predictions for others to test;
  2. invite targeted challenges on the flows they think will break it;
  3. correct or retract in public if they find a flaw.

## Honest scale

- Stage A finishes tonight, or turns into a documented negative.
- Stages B-E are months of work, and any step can fail.
- If the idea survives, the "one rule" is a principle: energy exchange among eddy triads, with a memory the flow
  sets itself. It is solved numerically. A short formula, if one exists, would be distilled from it at Step 12.
