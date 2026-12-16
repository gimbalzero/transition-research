JUDGE REPORT  mode=DERIVATION  item=D81 §4 (rev 2, K2a)  commit=41c0089
VERDICT: UNSOUND
All nine fixes are addressed, and most are applied in full. Three numerical prescriptions in §4 can still send two implementers to different verdicts: the ε step, the Newton tolerance and the DECAYS definition. The decision rule also has two loopholes.

What I ran: verify_logs on turbmom_d81_rdt_k1.py and turbmom_d81_rdt_tensor.py (both OK at 41c0089). I also read komega.py, rans1d.grid, the D80 override (validation/turbmom_d80_class_scan.py:36) and tools/constants.py. No K2a or QCR code exists, so the test is still blind.

FIXES 1-9 (one by one)
1. Grids: applied. Caveat: rans1d.grid uses geomspace(y1, Re_τ, n). On G1 the first cell is 0.2 and the next is 0.0108, an 18:1 jump. The base is also not "the D80/fact 62 state" (D80 used n 600, y1⁺ 0.05), so the SEEN line is inaccurate.
2. Domain: applied. I checked the Couette mirror U(2h−y) = 2U_c − U(y).
3. Production: applied. I checked that P = −R:A gives the 1D base for all three models.
4. Realizability: applied (no limiter). This conflicts with requirements.md R6 and is not stated.
5. Operator: applied, with defects; see findings 1, 4 and 6.
6. Thresholds: applied, with a contradiction; see finding 3.
7. Control cases: applied, but the carried kill is not operational; see finding 5.
8. Conventions: applied. I checked the QCR formula by hand. τ − c(Oτ − τO) equals Spalart's bracket under either stress sign, because the correction is linear in τ. In simple shear it gives R33 − R22 = 2c ν_t U′ > 0 and leaves R12 unchanged. The D81 b-signs with W = (A − Aᵀ)/2 reproduce −26/315 and 10/315.
9. Registry and wording: applied in part; see finding 7.

FINDINGS
1. The ε step is a fork that changes the result (§4 "ε_j = 10⁻⁶ × (1 + max |base field|)").
   - Reading A takes the maximum over the whole field. Then ε_ω is set by the wall value 6/(βy1²): about 1.5·10⁻³ on G1, 5.9·10⁻³ on G2 and 2.4·10⁻² on G3. The Couette centre ω is about 0.02 (hand estimate). The central-difference error in ν_t = k/ω scales as (ε/ω)², which is percent level on G2, and on G3 ε exceeds ω. The ε/2 check "within 10⁻⁶" then fails, so the run STOPs.
   - Reading B takes the node value. The check is then satisfied.
2. The Newton tolerance cannot be met as written ("max residual < 10⁻¹⁰").
   - The tolerance is absolute and unscaled. FD form (per unit volume) and FV form (×Δy) are not chosen.
   - At node 2 of G2, 1/Δy² is about 1.2·10⁵ and ω about 6·10³. Round-off in the ω residual is then about 10⁻⁷ (estimate).
   - No outcome is defined if Newton fails. D79 K2 went VOID for exactly this.
3. DECAYS contradicts UNRESOLVED.
   - DECAYS is defined as "g ≤ 10⁻³ on both grids", with no trend condition.
   - UNRESOLVED is said to cover "a growth rate rising with refinement".
   - So a D81 g of −0.2 on G1 and −0.001 on G2 is DECAYS by one sentence and UNRESOLVED by the other. That case decides KILL.
4. The eigenvalue filter "|λ| < 10⁴" silently drops large positive eigenvalues. A grid-scale or ill-posed growth would be hidden, and the case would read DECAYS. The units of the 10⁴ and of the 10⁻³ (u_τ/h or code wall units, a factor Re_τ) are not stated explicitly.
5. Two loopholes in the decision rule.
   - GROWS does not require a roll eigenvector. A growing mode with ψ′ ≈ 0 (a k-ω or streak mode) gives SURVIVES. The ψ′/u′ share is only a reading.
   - The item 4/5 kill ("seeded C1 sustains rolls") leaves the amplitude, the period for C1 when C1 has no β_p, and the meaning of "sustains" to K2b. Undecided freedom at K2b can decide the kill.
6. Operator forks that are not frozen.
   - (a) How ∂ψ′/∂y = 0 enters: as a zero-mass row or by eliminating a node. Also how ∂F_3/∂y is formed at node 1, which needs F_3 at the wall, where a three-point stencil of ∇²w needs a ghost value.
   - (b) The ω′ = 0 row at node 1. Removing it, keeping it with zero mass, or keeping it with identity mass gives no extra eigenvalue, an infinite one, or a spurious λ = 0 or −1.
   - (c) The projection normalisation. Projecting cos(βz) onto e^{iβz} returns L/2, while B is analytic, so λ is scaled by 2.
   - (d) Which β and which model the Jacobian check uses. "Relative" is undefined when λ ≈ 0.
   - (e) What is held fixed in the Couette re-convergence (wall speed or τ_w), and what "drag" means for the channel, where G fixes τ_w.
   - (f) QCR O = 2W/|A| is 0/0 at the channel centreline.
7. Registry.
   - Counts match (exact 4, chosen 10).
   - Missing structural choices: production reading B, the ω source α(ω/k)P with the full P, and no realizability limiter.
   - The Baumert entries do not meet goal.md's new conditions yet. Condition 1 (the check is "in progress") is open. Condition 2 ("no other way") has no argument, although D79 tried such a route and went VOID, not negative. Condition 3 is unmet: Baumert's eddy-pair premises are not in the A-table as closure assumptions with expected failures. The registry must name "the check", and it does not. prior_art.md:622 notes that Baumert has no wall treatment, which is consistent with the wall rule being labelled chosen.
   - "exact" for c0..a3 is defensible as limit values of linear RDT. The note should tie them to A1–A3.
8. Risks that are not forks.
   - The 2% agreement in β_p on a flat maximum may make GROWS unreachable for C1, which forces UNINFORMATIVE.
   - Eigenvalues of this non-normal operator may be ill-conditioned against the 10⁻⁶ check.

REQUIRED FIXES
1. Make ε per node and relative, and justify the 10⁻⁶ check tolerance.
2. Scale the Newton residual and define the outcome when Newton fails (VOID).
3. Make DECAYS require a non-increasing g or two-grid agreement, and remove the contradiction.
4. Report discarded eigenvalues with Re λ > 0 and make the case UNRESOLVED if any exist. State the units of every threshold.
5. Require a roll component for GROWS, or record its absence as a limit of SURVIVES.
6. Freeze items 6(a)-(f).
7. Make the carried seeded kill operational now, or declare it a K2b freeze item that the judge must pass.
8. Complete the registry and the A-table per finding 7. Correct the SEEN line, and state the R6 conflict.

WHAT IT MAY CLAIM: the second-order RDT form and the unchanged 1D base (verified); the QCR sign convention (verified).
WHAT IT MAY NOT CLAIM: that K2a is frozen; any K2a verdict computed under §4 as written; "no fitted number" while the Baumert conditions are open.
NOT CHECKED: Couette centreline ω and the residual round-off levels, which are hand estimates since I may not run new code; whether komega converges on G1/G2; whether linear QCR growth is published; Baumert's derivation.
