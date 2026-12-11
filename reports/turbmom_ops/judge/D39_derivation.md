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

---

# Judge, DERIVATION mode: D39 re-review (commit 55ebdf7), stored verbatim

JUDGE REPORT  mode=DERIVATION (re-review)  item=D39  commit=55ebdf7 (extracted to /tmp/claude-0/s/755704392552/scratchpad/wt_d39b)
VERDICT: UNSOUND
The earlier findings are fixed as stated, but the frozen P5 front contradicts the entry's own "exact" channel reduction, which makes the mandatory channel pre-check unpassable as written. The flat-plate 2% pre-check is also not well-defined. On the step itself only small forks remain.

What I ran: `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d39_step_rule.py` returned OK. I read the D39 entry (`reports/turbmom_derivations.md` 2132-2440), `src/turbmom/r61_2d.py`, the check script and log, the ledger diff in `reports/turbmom_ops/discriminator/assumptions.md`, `R104_design.md`, R52.md, R61.md, and the rans2d flat-plate and backstep scripts. Findings 1-2 are by hand argument from the text; I ran no new numerics.

FIXES VERIFIED (each against the entry text)
- Reading B is stated in G3 and matches check E1, which covers the band.
- The front is labelled premise P5, with ledger row A22 present.
- Section 4 and G2 say no free-flow reduction is claimed.
- Forks (a), (b), (d), (f), (g) are closed in the text: per-segment tau_o in G7, the omega rule in G7, one lambda_E per front point in G6, solver settings and the FAIL rule in section 6.
- Fork (c) is closed: grid-point front, with E1b in the log at 1.3e-2.
- Fork (e) is mostly closed in G9; residue is in finding 3.
- The 7-15 range is withdrawn and the sign is stated as not derived, with both directions listed.
- The freeze-order limitation is recorded in G4.
- Minor items are fixed: G1 wording, A20 now lists favourable-gradient layers, finite-Re D is under P4, E2 is labelled near-tautological.
- The solver settings match the committed SA backstep script (`nut_relax` 0.3, cfl 50, Anderson 8, tol 1e-8, 4000 iterations).
- The 6.0-6.6 band is in `data/backstep_driver1985/README.md` lines 41-42.

FINDINGS (most serious first)
1. **P5 puts a front on every ray, including in the channel, so the "exact" channel reduction is false for the frozen rule.**
   - G2 takes P0 as the maximum total pressure on the ray. At the sample holding that maximum, |u| = U_I exactly, so a qualifying sample always exists. "s_F = infinity" (G2, G5) can never occur in a moving fluid.
   - In the periodic channel p is uniform across y, so U_I is the centreline velocity and s_F is at or before the centre. v_E = 0, so lambda_E = 0.
   - G5 then gives omega = (s_F - y)/s_F <= 1 - eta, which is below th^p = (1 - eta)^0.639 everywhere, and G3 gives l = 0 beyond s_F. So l is strictly below R61's at every interior point.
   - R52.md:52 says the opposite for the channel: "there is no TNTI, so omega = 1".
   - Checks C and D pass only because they hard-code omega = 1 and no front (script `part_C`; `R61Wall2D`, "flows with no front").
   - Section 4's "Exact: the parallel channel and Couette" and ledger row 22's "Holds" column therefore describe the wall-owned formula, not the frozen rule G1-G9.
   - Consequence: section 6 requires "the channel case of check D reproduced by the full closure". Implementer A applies G2 literally and the pre-check fails. Implementer B adds a "no front when the ray ends on a wall" exception; every step column ends on a wall, so that changes the whole step closure.
   - The size of the channel C_f change was not computed.
2. **The flat-plate pre-check is not well-defined.** The line is "within 2% of R61's march C_f at matched Re_theta 2000-4000 (a consistency check)". It leaves open:
   - the metric: maximum over the range, at stations, or a mean;
   - how Re_theta and the C_f reference velocity are computed in rans2d (integration limit, U_e or U_I or inflow velocity);
   - which march is the reference (dx, start profile; R61 row 2 quotes a 0.41-point dx sensitivity);
   - whether both grids must each pass and whether they must agree with each other;
   - what follows if it fails: stop, law fail, or revise;
   - the tolerance for "reproduced" in the channel pre-check.
   - The TMR plate also has a symmetry stretch at x < 0 (`validation/turbmom_rans2d_flatplate.py`), so points there have their foot at the wall's end point. That is neither a face foot nor the "convex vertex" of P2, so the rule is undefined for them.
   - 2% is of the order of the effects being frozen (E1b 1.3% of nu_t; SA plate grid error 0.4-1%). No link from a 2% plate C_f error to x_r is given.
3. **Remaining forks on the step (each small, each real).**
   (i) G7 writes tau_hat = |tau_M(x)|/tau_o with tau_o "tau_M at the maximum", which is signed. Read literally, tau_hat is negative in negative-stress segments, and `front_owned_length` clips it to 0, giving l = 0. With |tau_o| it is positive. The orientation of t on lip rays is also unspecified, so the literal reading is orientation-dependent.
   (ii) "Sample points where S_tn changes sign" does not say whether s_k is the last sample before or the first after the change. This moves ownership, W and the segment bounds by one cell.
   (iii) The difference stencil for n_out = grad(|u| - 0.99 U_I) is not given. U_I carries a per-ray P0, so it jumps across foot changes and between fan rays.
   (iv) The initial nu_t for run A (run B's SA field or zero) is not stated. The entry itself says the closure is non-smooth and may not have a unique iterate path.
   (v) Lip rays: the first sample position and "the cell that holds" the vertex are open, as is bilinear interpolation next to solid cells. G9's "only the stress segments, s_F and tau_o are needed there" conflicts with G6, which also needs W, u_m and v_E there.
   (vi) "Ownership map" is not defined: owner type only, or also s_F and segment index. A one-cell flicker with the residual at 1e-8 is a FAIL as written.
   (vii) The interpolation for the x_r zero is unstated (trivial).
4. **An omitted limit: rays from the vertical step face.** These are rows running to the outlet at x = 50H inside the floor layer. By finding 1 they always get a "front", at the row's total-pressure maximum, tens of H downstream. That is not an interface. W, v_E and lambda_E there have no R61 meaning, and length jumps across the 45-degree line and the fan boundary follow. The entry's "On the step every region is wall-bounded" does not examine this. It is defined, so not a fork, but it is an unstated artefact of P5.
5. **Ledger and code text lag the entry.**
   - Row 18's "Holds" column still says "reduces to R52/R61 ownership in channel, Couette, BL, wall jet, free flows (D39 checks C-E)". Section 4 says the wall jet and free flows are not shown.
   - The `r61_2d.py` docstring says "owner = nearest point of the 99% front"; G4 says the front point of the point's own ray.
6. **There is no prediction.** The entry gives no number or uncertainty ("prediction: not derivable"). The three uncertainties are listed separately, but there is no rule for an x_r within the 1.8% numerical error of a band edge. SA passes the same criterion (6.19), which the entry admits.

REQUIRED FIXES
- Resolve finding 1 in the rule text. Either state when a ray has no front without creating a step-specific switch, or withdraw the exact-channel claim and the channel pre-check for the full closure. Correct section 4 and ledger rows 18 and 22 to match.
- Define the plate pre-check fully: metric, Re_theta and C_f definitions, reference march, grid requirement, failure consequence, treatment of wall-end feet.
- Close forks 3(i)-(vi).

WHAT THE RESULT MAY CLAIM (once fixed): a pass or fail of R61 + P1-P5 on D&S x_r, with no constant fitted on the step. Reduction is exact only at the formula level in parallel flows (with omega = 1 imposed) and in the ZPG march.
WHAT IT MAY NOT CLAIM:
- that the outcome was predicted or blind;
- that it tests R61 alone;
- that the frozen 2-D rule reduces to R61 in the channel, Couette, wall jet or any free flow;
- that a pass separates the rule from SA;
- that runs C and D or observables O2, O3, O5 are evidence for the law;
- that P1 was chosen blind.

NOT CHECKED:
- the size of the channel C_f change under literal P5 (no new code was run);
- `rans2d._wall_distance` segment order for the tie rule;
- `papers.md` entries;
- the discriminator's observable values against the data files;
- runtime feasibility of per-cell lip rays;
- the 273x193 plate script (about 40 minutes).
The step was not solved, by design.

Parent note: still UNSOUND. Findings returned to the D39 session; no result is reserved and no step solve is launched until a re-review passes. Finding 1 is the substantive one: the ray-based front premise (P5) is not the R61 rule in a channel, so either the front must be defined by something that is absent in a channel without a per-flow switch, or the 2-D rule is a different rule from R61 and must be scored on the wall rows as such.

---

# Judge, DERIVATION mode: D39 second re-review (commit edc547f), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D39 (second re-review)  commit=edc547f
VERDICT: UNSOUND
The channel objection is answered at formula level, but the new P0 is not uniquely implementable on the step's own inflow, one parallel-flow statement is false, and a classification fork remains in G3/G4/G7.

Ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d39_step_rule.py` gives OK, so every log number including C2 reproduces. Read the D39 entry, `src/turbmom/r61_2d.py`, the check script, ledger rows 18-22, the backstep and flat-plate scripts, `rans2d.py`, `sigma.py`, `scorecard.py` and the level-4 TMR grid. No new code was run; magnitudes below are estimates unless they cite a log.

FINDINGS (most serious first)

1. **P0 is ambiguous on the step's inflow, and the fork can decide the row.**
   - `validation/turbmom_rans2d_backstep.py` prescribes u = 1, v = 0 on every inlet face in 1 < y < 9, and both no-slip walls start at that same x. So every inlet face is "irrotational", including the ones touching the walls.
   - G2 takes P0 as "the mean" over the cells next to those faces, with no weighting stated.
   - On level 4 the first cell is 3.36H long and 12 of the 32 inlet cells lie within 0.05H of a wall (counted from `grid_4levdn_y.txt`). Those cells are already inside the wall layer.
   - Reading A (unweighted mean): P0 is biased low by several percent of the dynamic head or more, and by a grid-dependent amount. R6 (limit 0.002) then fails, and by G2 "the row counts as failed".
   - Reading B (area- or mass-weighted): the bias is of order 0.1-0.5% of the dynamic head, the same order as R6's limit (0.002 in velocity is 0.4% in dynamic head).
   - "Prescribed inflow has zero vorticity" is not a defined test either. Boundary data gives du/dy but not dv/dx; no tolerance is given; the face next to a wall is rotational or not depending on the stencil.
   - R6 has never been evaluated on the committed SA solution. Nothing committed shows that any implementation can satisfy it, or that an irrotational core exists at mid-channel at x/H = 30.
   - R6 failing is scored as a law failure although it is a numerical or definitional outcome.

2. **"There are none in parallel flows" (G4) is false, and so is section 5's "Every R61 row gives the same answer under P1/O1".**
   - Couette-Poiseuille is an R61 scorecard row set (KKH CP1-3). Its zero-stress plane sits at y0/δ = 1.556, 1.813 and 1.974 in a gap of 2δ (`scorecard.py:71`).
   - R61 splits ownership at the zero-stress node (`sigma.py` `parallel`, "two walls split at the zero-stress node").
   - D39 uses nearest-wall distance (G1) plus P1. Points in 1 < y/δ < y0 have the moving wall nearest, with a sign change in between, so they are not wall-owned. With F empty they get l = 0.
   - That is zero eddy viscosity over 28-49% of the gap, where R61 gives the fixed wall's length.
   - The check script covers channel and Couette only. Section 4's "not claimed" list omits Couette-Poiseuille, and ledger row 18's "Holds" column does not mention it.

3. **The P5 branch is a switch, contrary to section 6's "No new constant, switch or per-flow option".** It is keyed on boundary data rather than a flow name, but it is binary, global and exact-zero.
   - Knife edge: any non-zero prescribed inlet shear gives F empty and ω = 1 everywhere, which is a boundary layer with no edge cap. No tolerance is stated.
   - Developing duct with uniform inflow: the front exists until the core speed drops below 0.99 U_I. At that station ω jumps from the chord form to 1 on wall-owned points. C2 puts the two forms 6-7% apart in channel C_f. The same jump can occur on the step for 30 < x/H ≤ 50, where R6 does not look.
   - Non-local: a point that is not wall-owned gets l = 0 if no irrotational inflow exists anywhere in the domain, and gets the G7 length from a front point arbitrarily far away if one does.
   - The far-downstream wall-owned limit is consistent with the periodic channel (ω = 1 in both), so this is not a per-flow constant. It must still be recorded as a switch with these failure modes; ledger row 22 lists none of the three.

4. **Remaining forks in G3, G4 and G7.**
   (a) G3 says "inside the front" includes "any front-owned point". G4 says every point that is not wall-owned is front-owned. So a core point beyond a sign change and beyond s_F, and every lip-fan point in the core, is both "inside the front" (G7 applies) and "in the irrotational stream" (l = 0). The effect on ν_t is probably small but the classification is circular.
   (b) Band points that are wall-owned by P1: G5 applies by check E1, but G7 says band points "carry no S_tn segment test" and use the front point's segment. The G7 reading does not reproduce R61 in the boundary-layer band.
   (c) Front-owned band points: G7's d_v = |x − f_F| + λ_E grows outward and l drops discontinuously to 0 at the band edge. `unify._lam_sym`, which check A tests, uses Yv − a, which falls to 0 there. So check A does not test G7 as written outside the front.
   (d) Vertex rays have no s_F, and where such a ray ends is not stated ("the end of the ray"). The τ_o segment for lip-fan points depends on it.
   (e) "Mid-channel" in R6 downstream of the step is y = 4.5 or 5. R104 lists stations −4, 3, 10; D39 adds 30.

5. **Checks C and D still pass ω = 1 as a literal.** No code classifies the inflow, computes P0 or F, or implements G4, G6, G7 or G9. Under the new text ω = 1 is the prescribed channel value, so "formula level" is accurate, but the front or no-front decision is exercised nowhere. Pre-check 1 remains the only test of it, and it is trivial for a periodic domain.

6. **C2 reproduces but is mislabelled.**
   - It sets s_F at the centre. The withdrawn rule put s_F at the first cell with |u| ≥ 0.99 U_c, before the centre, with l = 0 beyond. So −5.8 to −7.3% is not "the size of the withdrawn variant"; it is a milder form.
   - It is a single-grid number, quoted in the entry, the ledger and the commit message without a two-grid check.
   - Check D: the entry quotes +0.19% for 192 cells; the 96-cell figure against the same points is +0.77% (log).

7. **Pre-check 2 is now defined, with one gap.** A failure is declared an "implementation failure", but no committed evidence shows a correct implementation meets 2%. The 2-D plate starts at a leading edge; the march starts from a Re_θ 677 DNS profile.

8. **No prediction, as before.** "Prediction: not derivable", sign not derived, and SA (6.19) passes. The MARGINAL rule is well defined. The 6.0-6.6 band is the README's "proposed" band, which itself merges measurement ±0.10 with cross-experiment and inflow spread.

9. **Minor.** Ledger row 19 omits wall end points. "Step-face rows have s_F = ∞" is asserted, not checked on the SA field.

REQUIRED FIXES (statements, not physics)
- Make P0 and the irrotational-face test unique: weighting, which cells, tolerance. Show from a committed log that R6 is attainable on run B before it can invalidate run A.
- Correct G4 and section 5 on parallel flows; state the Couette-Poiseuille behaviour in section 4 and ledger row 18.
- Record the P5 branch as a switch, with its three failure modes, in section 6 and ledger row 22.
- Close forks 4(a)-(e).
- Relabel C2.

WHAT A RESULT MAY CLAIM (once fixed): PASS, FAIL or MARGINAL of "R61 wall formulas + P1-P5" on Driver & Seegmiller x_r, with no constant fitted on the step. Reduction to R61 at formula level in the symmetric periodic channel, Couette, and the ZPG/APG march.

WHAT IT MAY NOT CLAIM:
- that it was predicted or blind;
- that it tests R61 alone;
- that the rule has no switch;
- that it reduces to R61 on Couette-Poiseuille, pipe, annuli, the wall jet or any free flow;
- that an R6 or convergence failure refutes the law;
- that a pass separates it from SA;
- that C2 is the cost of the withdrawn rule as written;
- that runs C and D or O2/O3/O5 are evidence;
- that P1 was chosen blind.

NOT CHECKED:
- the actual size of the P0 bias, and R6 on the SA field (would need new code);
- whether the core survives to x/H = 30 or 50;
- the R61 clip against abs on the Couette-Poiseuille rows;
- the plate script at 273×193;
- `papers.md`;
- R104's observable values against the data files;
- runtime of the lip rays.
The step was not solved, by design.

Parent note: third UNSOUND. The judge calls the required fixes statements, but two of them are not: (a) the 2-D ownership rule (nearest wall plus P1) is not Result 61's zero-stress split, so it gives zero eddy viscosity over 28-49% of the Couette-Poiseuille gap; (b) the front exists or not according to a global, binary test on the inflow, which is a switch. A step row can count on the progress bar only for a rule that is the same rule on every other row. The D39 session gets one more revision with that requirement; if the fourth review is not at least SOUND WITH LIMITS, D39 closes as "Result 61 does not extend uniquely to enclosed 2-D flow" and the missing premises become the next derivation's subject.

---

# Judge, DERIVATION mode: D39 final review, closed negative (commit 5f8e987), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D39 (final review, closed negative)  commit=5f8e987
VERDICT: SOUND WITH LIMITS
The headline ("R61 does not extend uniquely to an enclosed 2-D flow with a separated shear layer; nothing frozen") is supported by the forms examined, but obstruction 4A is worded as a proof over all ownership rules, and it is not one.

Ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d39_step_rule.py` on an extract of 5f8e987 gives OK. Read the D39 entry (`reports/turbmom_derivations.md:2132-2310`), ledger rows 18-22, `src/turbmom/r61_2d.py` docstring, the check script header and log, `sigma.py:458-459`, `scorecard.py:67-72`. The extract is at /tmp/claude-0/s/755704392552/scratchpad/wt_d39d.

FINDINGS (most serious first)

1. **"No ownership rule built from R61's ingredients meets both" (derivations.md:2218-2219, bold) is not proved.**
   - Section 4A opens "Two 2-D generalisations were examined" and gives no argument that these two exhaust the family.
   - At least one form in the same family is not examined: the nearest wall among those that pass the segment test, rather than "the nearest wall, if it passes". On Couette-Poiseuille that hands δ < y < y0 to the fixed wall, which is R61's split. Its behaviour on the step is not stated anywhere.
   - I did not evaluate that form. The point is only that the universal is unsupported; the sentence must read "neither form examined".

2. **4A-(ii)'s step outcome rests on an unstated definition, and on a field nobody computed.**
   - "Distance to the walls each region touches" (2205) can mean the touched portions only, or the whole wall.
   - Touched portions only: the foot is the lip vertex and d_o ∝ x, as the entry says.
   - Whole lower wall: the foot is on the floor below, d_o ≤ about H, and wall data exist there.
   - "Same-sign region" is frame-dependent in 2-D and is not defined. The region topology (2208-2209) is asserted from a sketch; no committed field was classified.
   - So "hands the shear layer to the wall through the lip vertex" is one reading, not a derived consequence. This adds to non-uniqueness but removes "derived" from the 4A heading for this item.
   - "Reproduces every parallel row" for (i) and (ii) is a paper argument. The entry admits no check exercises an ownership decision (2306); say so in 4A as well.

3. **Two statements about R61 itself are presented as findings without a run.**
   - "R61 already has a front switch between a developing and a developed wall flow" (2238) and N4's "R61 already jumps where the core closes" (2261). R61 has no developing-duct row and none was run. Section 8 correctly calls this a check still to do. The two sentences contradict that.
   - "Local continuous fronts ... need a new constant" (2237) is asserted with no argument and no example examined.

4. **N3 and ledger row 20 over-cite check F.**
   - "No R61 row has th < 1 off a centre plane (check F)" is wrong as worded: th = 1 − η < 1 throughout a channel. The intended statement is about the forcing-set stress reaching zero.
   - Check F covers ZPG and the five APG marches only. The wall-jet row and the parallel rows are not in it.

5. **N7 and 4C are not open needs, and they cite text that no longer exists.**
   - N7 says "closed in revision 2 (G6), within 0.07% of the march". The G sections are not in the entry at this commit, and 0.07% is check E3 on the ZPG march only.
   - 4C's "closed in revision 2" has the same problem.
   - Dangling references elsewhere: ledger row 21 "D39 G9"; docstring "D39 G2", "choice C4", "premise P5", and "See ... entry D39, for the definitions and the choices made".

6. **The `r61_2d.py` docstring disagrees with the entry.**
   - Its first line says "the formulas below are the parts that do [extend]". The list below it includes the front-owned branch, nearest-front ownership and the P5 inflow front, which the entry says do not extend (4B).
   - The check script docstring and log title still read "Result 61's rule written for a general 2-D steady flow". The script header omits C2 and says "front-owned length is unify._lam_sym (R61 free regions)" without the entry's "algebra only, inside the front".

7. **Ledger row 21 claims "the ZPG/APG march (D39 E1, E3, E4)".** Checks E are ZPG only; APG rests on check F's sign count plus the formula. It also omits the 1.3% of E1b. Row 22 quotes C2 without "one grid".

8. **Earlier may-not-claim items.**
   - C2 label: fixed in the entry (2227-2229), the log and row 22.
   - Check D: both grids quoted (2184-2185); matches the log.
   - Parallel-flow statements: the false ones are gone; row 18 "Holds" now lists channel, Couette and BL only, with the Couette-Poiseuille break. The 28/41/49% figures recompute from `scorecard.py:71`.
   - The P1 freeze-order admission is kept (2251).

9. **Minor.** `RESTART.md:63,88` on this branch still say "revising" and "running". "The D&S profile tables ... were not read" (2284) cannot be verified; the branch merged them in 5848830.

REQUIRED WORDING FIXES
- 2218: "Neither ownership form examined meets both", and note that other forms were not examined.
- 4A-(ii): state the distance definition used and that the alternative gives a different foot; mark the region topology as not computed.
- 2238 and N4: "R52's ω is defined differently for a boundary layer and a channel; behaviour where a core closes is untested".
- 2237: "the ones considered need a threshold", or remove.
- N3 and row 20: correct "th < 1" and limit the check F citation to the marched ZPG/APG rows.
- N7 and 4C: remove "closed" or cite surviving text; remove all G/C4 references from the ledger and docstring.
- Docstring: separate the wall-owned formulas (extend) from the front and front-owned pieces (withdrawn).
- Row 21: "ZPG march"; add E1b.

WHAT MAY BE CLAIMED
- Of the two ownership forms and the two total-pressure fronts examined, none is R61 on every scored row and also defined without new choices on the step.
- Nearest-wall + P1 gives l = 0 over 28/41/49% of the Couette-Poiseuille gap (paper argument).
- The wall-owned formulas reduce to R61 at formula level in the channel, Couette (ω = 1 imposed) and the ZPG march.
- N1-N6 are open needs for the next derivation.

WHAT MAY NOT BE CLAIMED
- That no ownership rule from R61's ingredients exists, or that connectivity is the only form reducing on the parallel rows.
- That connectivity necessarily puts the foot on the lip vertex.
- That R61 has been shown to jump in a developing duct.
- That continuous fronts require a new constant.
- That anything about the step, N1-N7, or checks A-G is evidence for or against a law.
- That any 2-D mixing-length rule fails on the step.
- That C2 is two-grid or is the withdrawn rule's cost.

NOT CHECKED
- Stress-region topology or P0 on the committed SA step field (would need new code).
- R104's d0 values against the C_p data.
- `papers.md` and the planner entry.
- The behaviour of the unexamined ownership form in finding 1.
- The step was not solved, by design.

Parent note: SOUND WITH LIMITS as a negative "of the forms examined". Wording fixes sent to the session. Two leads for the next step derivation come from this report, not from D39: the unexamined ownership form (nearest wall among those that pass the segment test), and classifying the stress-region topology on the committed SA step field as an assumption test.
