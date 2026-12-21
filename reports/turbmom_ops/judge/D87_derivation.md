# Judge DERIVATION: D87

JUDGE REPORT  mode=DERIVATION  item=D87  commit=ddb818c (content commit 8a81122)
VERDICT: UNSOUND

The algebra is correct and the check script reproduces. But the operator is not unique as written, the checked code differs from the text in two places, and one frozen prediction (P87c) contradicts the registry's own tie rule. As written, the object is not ready to freeze.

What I ran: `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d87_field_operator.py` gave OK in 77 s. The tolerance is 1e-2 relative or 0.1 absolute, so this replay does not confirm the 1e-11 levels of W1 or the 1e-3 levels of W2; it confirms the booleans and the counts. I re-derived E87.1, E87.2 (proof by cases on eigenvalue signs) and E87.5 (κ = −1/ε gives (ε+d)τ_F = ετ_w + ∫(ε+s)f ds). All three are correct.

FINDINGS
1. **Uniqueness fails at nearest-root ties.** §4 item 6′ gives no tie rule. The registry (d87_principle_pt2.json, "field ties") says "KD-tree order", which depends on the implementation and the node numbering. Equal Euclidean distances to roots with different (n, t) are generic on structured or symmetric meshes, not measure zero. The W3 "order permuted" test reorders only the evaluation loop, not the construction of the root tree (script `evaluate`), so it cannot detect this. P87c freezes bit-identity under renumbering and under 1 against 4 ranks, and the definition does not support that.
2. **Text and code disagree, so the checked object is not the stated one.**
   - (a) In `chord_bounds`, the layer-significance absorption exempts layers that touch a wall or mirror end. §4 7a′.2 has no such exemption. Reading A (the text) absorbs a weak wall-adjacent reversed layer; reading B (the code) keeps it.
   - (b) For roots, §4 6′ uses a σ1 floor relative to the domain maximum. On the chord, the code uses the chord maximum, which only the registry states. On a chord that lies wholly in weak flow, reading A gives no layer (l = 0) and reading B gives a layer.
3. **R2 does not test the chosen stream test.** `pt2_layer` is called with `fwit=None`, so |t·f| = 0 and every sample counts as quiet. R2 therefore checks the kinematic-only test A3, which §4 says W2 killed. The momentum-quiet half on marched states is untested, so P87a's identity with R117's L column on marched cells rests on no check.
4. **l at the corner is not defined in the continuum.** At the denominator, the "largest one-sided |τ_w|" is singular at a re-entrant sharp corner in viscous flow (Stokes corner stress diverges like r^(λ−1) with λ < 1). τ̂ then depends on the mesh and tends to 0 under refinement. W3 uses a prescribed smooth field and cannot show this. The 2-D sampling check already shows 6% of nodes failing the 2% agreement.
5. **The result depends on where the domain is truncated, which is not label-free.**
   - Periodic exits end the chord, so l depends on where the periodic cut is placed (periodic hill).
   - Inflow and outflow exits are "stream by type", so a tilted chord leaving a layer through an outlet is read against a false stream.
6. **Gaps a second implementer would fill differently:**
   - the sampling step along chords and segments (the script uses h/4 of the minimum spacing, which on stretched RANS meshes contradicts the L ≈ 10² of the cost table);
   - the interpolation scheme;
   - the discrete curvature used for J on faceted walls (flat facets give J = 1 and lose the pipe's r/R);
   - how a pipe row is run in a "2-D periodic box";
   - n orientation in 3-D when n_x = n_y = 0;
   - z in the lexicographic tie;
   - U_s at the far end of an interior stream run, which is an unlabelled choice missing from the 10 listed.
7. **P87d's pass region includes no difference.** It passes on any result except x_r(PT2) < x_r(PT2-B) − e. W3 changes only 38 of 4287 nodes, so a pass is likely by default and would carry no information about A85.8.
8. **P87b merges its numerical bands.** 2% and 0.5% are summed into one 2.5% band. The 10⁻⁸ l-column band depends on the unspecified interpolation and gradient scheme (finding 6).
9. **Labels.**
   - The interval (1/3, 1) is honestly derived, but only as admissibility at two endpoint cases (irrotational strain and pure shear). In 2-D the same criterion gives (0, 1).
   - Choices inside the interval do change roots, streams and borrowed directions on non-1-D fields, and no sensitivity to g* is shown.
   - Counting the interval as a "new derived" item adds no derived value to the rule.
   - |S| is chosen for objectivity, while g (and so the root test) uses ω, which is not objective.
10. **R11 and defaults.**
    - Defaults: no code is changed and R1 holds 29/29 (against a transcription of `sigma.parallel`, which I checked as faithful for const=None and split=None), so the "defaults unchanged" rule is formally met.
    - R11: PT2 reproduces L (`principle_lea`), not the scored principle-c1 (T). In R117, L differs from T on 5 cells, including S:mix0 at 0.3927 against 0.0769, which runs away and is not grid-converged. R11 would then hold against a 1-D rule that is not on the bar.
    - An SU2 PT2 is therefore a different rule version from scoreboard principle-c1. Calling both "the Principle" would mean two code paths under one name.

WHAT IT MAY CLAIM: E87.1-E87.6 as exact. R1 bit-identity on the 29 parallel row-grids. Finite l ≥ 0 on one prescribed 2-D synthetic field. Thin-layer convergence about as ε² on three analytic fields.

WHAT IT MAY NOT CLAIM:
- a unique operator;
- order or MPI independence;
- 3-D definition or coverage;
- convergence at corners;
- that SU2 PT2 reproduces scored principle-c1 on the 5 cells;
- any evidence for the law from P87a-P87d.

REQUIRED CHANGES:
- a tie rule for the nearest root that does not depend on order or the implementation;
- text and code made to agree (2a, 2b);
- an R2 that exercises the quiet test with f;
- the corner denominator's continuum status stated, or a definition that exists in the continuum;
- periodic and outflow exits declared as a dependence on the domain;
- the gaps in finding 6 specified;
- P87d's indistinguishable outcome declared NO VERDICT;
- P87b's bands stated separately;
- the PT2-versus-T naming made explicit for R11.

NOT CHECKED:
- the cost figures (no SU2 run);
- marched-state identity (P87a);
- 3-D;
- D85 and D86 internals beyond R117's summary lines;
- SEEN against git history, beyond confirming that commit 8a81122 touches no data or src files.

Files: /tmp/claude-0/s/755704392552/scratchpad/d87_judge/validation/turbmom_d87_field_operator.py, /tmp/claude-0/s/755704392552/scratchpad/d87_judge/reports/turbmom_derivations.md (D87 entry), /tmp/claude-0/s/755704392552/scratchpad/d87_judge/reports/turbmom_ops/constants/drafts/d87_principle_pt2.json
