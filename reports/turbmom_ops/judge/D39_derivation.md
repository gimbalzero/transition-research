# Judge, DERIVATION mode: D39 (commit d9247bf), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D39  commit=d9247bf (branch research/turbmom-d39-step-derivation; extracted to /tmp/claude-0/s/755704392552/scratchpad/wt_d39)
VERDICT: UNSOUND
The physics steps that were checked hold, and premises P1-P4 are labelled honestly, but the frozen rule cannot yet be implemented without choices made after the freeze: the text contradicts its own check script in one place, and the front definition is an unlabelled premise that does not reduce to R52/R61 in free flows.

FINDINGS (most serious first)
 1. Text and check disagree on where the rule acts. G3 (derivations.md:2186) defines ownership only for "a point x ∈ Ω", and Ω is the region inside the 99% front. Nothing says what l or ν_t is between the front and the virtual front, or beyond it. R61 has l > 0 up to c_eff·δ99 (bl.py:94; G5's own ω = 1 − y/(δ99+λ_E)). Check E1 (turbmom_d39_step_rule.py, part_E) compares over all y, including y > δ99. So E1's 8×10⁻¹⁶ identity holds only for a reading the text does not state. Fork: reading A (ν_t = 0 outside Ω) breaks the BL reduction; reading B (the owner extends to the virtual front) matches E1.
 2. G2's front is an unlabelled premise. R52.md:21 defines the front as the point where the velocity difference from the outer stream is 1% of the region's difference. G2 (2178-2184) uses |u| < 0.99 U_I instead. Its candidate list leaves out R52's own definition. The two agree only in a BL with U_e = U_I. They differ in jets (U_I = 0, so Ω is empty), weak wakes and two-stream mixing layers, and slightly on the step, where the region's difference includes reverse flow. G3 still asserts that the free-flow reductions hold "(R52)". This choice is not in A18-A21. The §1 claim of exact reduction to R61 "where R61 was calibrated and tested" is not shown for any free flow. Check A tests only the algebra of the length formula, not the front, τ_o, W or v_E constructions.
 3. The specification is incomplete for the step, so the implementer could make post-hoc choices (§6, 2327-2329: the implementation is "to be extended"; only the wall-owned, ω = 1, flat S/N-wall branch exists in r61_2d.py). Concrete forks:
    (a) Points that are front-owned under P1 but lie past the first sign change of S_tn on their −n_F chord, such as the corner eddy and the bubble interior, have no τ_o or W under G6/C9.
    (b) G5 says ω = 1 when "the opposite side is a non-owning wall". It also gives d_opp = distance to a wall (λ = 0) for front-owned points. For the shear layer over the bubble these give ω = 1 or ω = d_w/(d_o + d_w). R52.md:43-44 resolves this only by inference.
    (c) The front location can be taken at a grid point (E2) or interpolated (E3 uses _delta99_interp). This changes W, d_v and λ_E by up to a cell.
    (d) The λ_E chord for wall-owned points is not defined.
    (e) Neither the stencil for τ_w and ∂_t p on solid-block faces and at the face next to the concave corner, nor the sampling of the S_tn sign test along [f, x], is defined.
    (f) The iteration cap, nut_relax, Anderson and CFL settings are not stated. For a closure §8 says may limit-cycle, these decide pass or fail.
    (g) There is no rule for when levels 3 and 2 also differ by more than 2%.
 4. The prediction is not a prediction. It gives no number and no derived uncertainty (2342-2350). The 7-15 range comes from x_r ∝ 1/S anchored on the measured 6.26, which the entry declares SEEN. The direction argument leaves out a consequence of G6/P2 itself: in the lip fan (x up to about 2H), d_v is measured to the incoming BL's front, about 1.5H away. That makes front-owned lengths of order κ·δ·ω, far above a mixing layer's. That would shorten the bubble. "Fail high" is not derived.
 5. Not discriminating. SA gives 6.19, inside the band, and the entry says so (2352). As frozen, x_r is the only criterion, so a pass cannot separate this rule from SA.
 6. Freeze order. §5 (2316-2321) shows that both O1 readings miss the band badly in opposite directions. P1 was chosen with that in view. The entry gives a physical reason, but this is partial peeking and should be recorded as a limitation.
 7. Minor points.
    - G1's "forced: the only coordinate-free distance" is overstated.
    - The ledger row A20 lists reversed-flow layers as where P3 fails, but leaves out attached favourable-gradient layers. Check G shows the same cut there (th = 0 beyond 0.03H), and that applies to the upstream BL near the lip.
    - G6's finite-Re D in free regions is not labelled. R61's similarity solutions use D = 1.
    - E2 is close to a tautology (p ≡ 0, U_I = u[-1] by construction). It does not test U_I where ∂p/∂n ≠ 0 or where P0 is lost.

What holds:
 - The replay passes: verify_logs OK, rc 0.
 - Checks A-G match the log.
 - C: the parallel identity is exact.
 - D: the rans2d channel gives C_f 0.005906 / 0.005885, a 0.35% grid change, and 0.19% from rans1d at the same points.
 - E1/E3/E4: the stated tolerances hold.
 - F: the sign argument is correct (U_e falls monotonically, so dp/dx > 0).
 - I re-derived by hand B (orientation invariance), the harmonic identity and the reverse-flow zero d₀ = |τ_w/∂_t p|; all hold.
 - The constants are inherited from R61, with no new fitted constant: κ, A, p, β 0.3906 (ZPG Re_θ 2001) and 0.99.
 - The pass band 6.0-6.6 comes from committed data.
 - Defaults are unchanged: the diff adds a new module only.

WHAT THE RESULT MAY CLAIM (once fixed): the step tests R61 plus premises P1-P4 and G2, with no fitted constant on the step. The reduction is exact in parallel flows and at the formula level in the ZPG BL.
WHAT IT MAY NOT CLAIM: that it is a test of R61 alone; that the outcome was blind or predicted; that a pass separates the rule from SA; that the 2-D rule reduces to R61 in jets, wakes or mixing layers.
NOT CHECKED: the papers.md entries; the R61/R60 tables beyond the lines quoted; the D&S data README band history; rans2d.md runtimes. I did not solve the step, by design.
