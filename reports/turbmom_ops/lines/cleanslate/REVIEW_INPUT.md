# Review input: line `cleanslate` at twenty rows with an outcome

2026-12-12, for the coordinator's formal review at the 20:44 UTC strategy review. Isolation was lifted at 20:15 UTC.
After that I read the negatives ledger (`discriminator/assumptions.md` #1-#60), the backlog's carried facts 1-42,
the ruled-out list in `requirements.md`, and the derivation log's entry list (D1-D53, reading D7 and D52 in part).
**Every number below is screen-grade.** Each traces to a frozen test in [ASSUMPTIONS.md](ASSUMPTIONS.md)
(amendments 2-30), and the coordinator has replayed all of them (carried facts 29-42). Novelty ratings by the
independent agent: A18 N1, A22 N0, A36 N1, A37 N1, and the torque as a closure target N1 (scoring use not found).
Self-ratings are not given.

## 1. Each row with an outcome: already tested by the project, or new to it

| Row | This line's outcome | Project status before this line |
|---|---|---|
| A18 locality, (y, \|dU/dy\|, ν) only | Paper: impossible across a symmetric channel (N1). T1: holds to 25% only below y⁺ ≈ 120 in channel, pipe and Couette; fails above (×5.4) | **Partly tested.** Ledger #31 (channel/pipe N differs 1.13-1.30); D45 class statement for free shear. The wall-side cut-off y⁺ ≈ 120 for this input set is new |
| A22 inner scaling | Paper: total stress fails by y⁺/Re_τ (N0). T3: U⁺ holds to 0.6%; **k⁺ fails by 19-52%**, rising with Re_τ | **U⁺ tested** (L1, wall rows). **k⁺ new as a test**: it qualifies ledger #2 / D7 (see §2) |
| A29 P = ε | T2: within ±18% over y/δ 0.05-0.5 in five flows, not ±10%; the outer imbalance changes sign between flows | **Partly tested.** Ledger #16 assumes P/ε < 1 below the stress peak (consistent); D27 and D33 report P/ε |
| A8 box independence | T4: Couette 20π/100π; everything within 3% except the core shear (up to 8%, z ≤ 6.9) | **Already known.** Ledger #2 notes a box effect of up to 7% on Lee-Moser Couette (R99, R101). Consistent |
| A16 (non-local u_τ, h), A23 outer scaling | T5b: ν_t/(u_τh) = G(y/h) in the channel to 9% over Re_τ 550-5200 (T5 was defective and is recorded as such) | **Partly tested.** D41 (#26) has the same outer form with u_m and δ99 and finds an APG offset. #12 finds the channel's active-length cap c_L drifting with Re (a different quantity). Re-independence of ν_t itself in the channel is new as a test |
| A6, A34 memory of the start | T6/T6b: same mean shape within digitisation (wake), yet β-scaled v'² differs 2.4×; mixing layer ±18% at equal growth | **Partly known.** The requirements data fact (MRE β 1.75×). New: the start is remembered in more than the growth rate, in the normal stresses |
| A15 mean field → stress | T6b plus A36: a mean-shape-equal pair with different normal stresses (wake, limited stations). A36 (exact, N1): parallel-flow −u'v' is fixed by the mean | **Partly known.** Requirements input-sufficiency facts (exact, transient and phase flows). New: a committed stationary-flow instance for the normal stresses, and A36's statement that parallel rows cannot refute A15 for the momentum flux |
| A37 2-D freedom | Paper (N1, Perot & Moin 1996): the stress acts on the 2-D mean flow only through the torque T. T7u: in reversed flow the normal-stress torque is 0.72 × the shear term's (FAIL of the thin-layer torque); 0.21 in the lower shear layer | **New to the project as data.** D39 (no unique 2-D form of R61) is what A37 predicts for any 1-D rule |
| A19 scalar eddy viscosity | T7u: shear layer E 0.22-0.29 (inconclusive by resolution); reversed flow E ≥ 2.5 in every variant (inconclusive by rule, ill-conditioned) | **Partly tested.** Ledger #8 untested; carried fact 5 (hump lower flank: local uv-to-strain holds); fact 27 (one C k²/ε fails across classes). The N-R12 torque test is new |
| A33 self-similarity | T8 (Mehta): inconclusive by resolution; shapes collapse to S ≤ 0.07, peaks scatter 4-17% without trend; stress uncertainty not committed | **Not tested in this form.** Wildcard facts 22-25 used the Mehta data for a different statistic |
| A30 small-scale isotropy | T9: PARTIAL, ratio 0.01-0.37; in the channel it falls with Re_τ (0.36 → 0.21 at y/δ 0.2) | **New** to the project |
| A32 local pressure-strain | T10: PASS above y⁺ 30 (61 cross-Re pairs, max δ 0.167); weak support, one component | **New** to the project. The prior-art note in D52 cites LRR-IP constants, untested here |
| A28, outer-scaled ε | T11: εh/u_τ³ = f(y/h) to 1.7-8.3% over Re_τ 550-5200; at y/h 0.2 it collapses better than production does | **New as a test.** D7 uses ε = u_τ³/κy in the log layer |
| A28, k-based form | T13: εh/k^{3/2} drifts 20-27% (channel, about −10% per e-fold of Re_τ; code floor 4%); pipe passes over a range under ×3 | **Already found in another form.** D34: in channel and pipe the total-k outer cap L_c grows with Re; the boundary layer does not. T13 restates that in fixed-h units with a code floor |
| A21 thin layer | T12 (Coleman bubble): FAIL in every region. Holds far upstream (F1 ≈ 0.08, F2 ≈ 0.01). ∂_xR₁₁ reaches 0.3-0.4 of the stress gradient in the last ~1Y before separation. F2 is edge-dependent and configuration-specific | **New as a test.** R61's boundary-layer and APG rows are marched thin-layer; wildcard facts 19-20 used Coleman for another statistic |
| A7 / A35 symmetry and convergence | T14 (square duct): FAIL by one statistic; the asymmetry falls 5-10× from Re_τ 150 to 519 → unconverged averages more likely than broken symmetry | **New.** It bears on the held-out square duct |
| A24 overlap exists | T15: a ±2.5% plateau over at least half a decade only at Re_τ ≈ 5000-6000 (channel 5200, pipe 6008); a factor of 2.4 at Re_τ ≈ 2000 (channel, ZPG) | **Assumed** by L1. Not tested at this tolerance before |
| A25 universality of κ | T15: channel against pipe plateau levels differ 5.9% (1/Ξ 0.384, 0.362). With a linear y/δ term the intercepts agree to 2-6%; ZPG is the outlier in slope and intercept | **Assumed** by L1 (κ 0.38-0.41) and R61. New as a cross-flow test at this tolerance |

The defective or withdrawn designs (T5, T7, T7r(b), T7s) are recorded in the ledger with their causes. Two lessons
went to `lessons.md`.

## 2. Rows that contradict or qualify an assumption another line or the incumbent uses

1. **A fixed log-layer k⁺** (ledger #2, D7: "log layer: k⁺ = 4.17", the basis of the wall branch 2.86y of the
   dissipation length).
   - T3: at fixed y⁺ = 50-100, k⁺ grows monotonically from 2.84 to 4.78 (y⁺ = 100) over Re_τ 550-5200. T11/T13: this
     growth reaches the outer region while ε does not.
   - Any rule that sets a velocity scale from k at a fixed y⁺, or fixes k⁺ in the log layer, carries a Re_τ
     dependence that the mean flow does not show.
   - This **qualifies** D7's k⁺ = 4.17 to one Reynolds number.
2. **k-based lengths, k^{3/2}/ε with one constant** (D27's Λ = 0.8371k^{3/2}/ε, D33/D34's caps, D52's L_a link, and
   wildcard facts 26-28, which use L = k^{3/2}/ε or l_m/(k^{3/2}/ε)).
   - T13: in the channel outer layer, εh/k^{3/2} falls about 10% per e-fold of Re_τ (20-27% over 550-5200).
   - Any statement calibrated at one Re_τ through k^{3/2}/ε inherits that drift. Carried fact 28 compares
     classes at different Re_τ, so part of its spread may be this drift. Fact 28's channel value 0.140 is one Re_τ.
3. **One κ and the log law as a wall constraint** (requirements L1, κ 0.38-0.41; R61's κy).
   - T15: a half-decade plateau exists only at Re_τ ≳ 5000. Channel and pipe plateau levels differ by 5.9%, and the
     ZPG layer sits differently in both level and slope.
   - L1's single band holds only if the Re_τ range and the reading convention (plateau or linear term) are fixed.
     This **qualifies** L1.
4. **The thin-layer march** (R61's boundary-layer and APG rows, L4; any marched solver).
   - T12: approaching a pressure-induced separation, the dropped ∂_xR₁₁ reaches 0.3-0.4 of the retained stress
     gradient over the last ~1Y, even upstream of separation. Far upstream it holds (0.08).
   - Marched predictions near separation (strong-APG stations) carry an unmodelled term of that size.
5. **Rules validated on parallel and thin-layer rows carried to 2-D** (R11; D39).
   - A36/A37 (exact): parallel rows test no part of the N-R12 relation, and thin-layer rows test it only at O(δ/L).
   - T7u: in reversed flow that part carries a torque of 0.7 × the shear term's.
   - Consequence: every line's 2-D extension makes an untested choice there, and the `torque_score` tool can check it
     before a solve. This **qualifies** any claim that a 1-D-validated rule is "defined" on the separated rows.
6. **Self-similar free-shear targets** (spreading-rate rows L5; coverage.md calls them ranges).
   - T6: at the same mean shape, the forced wake's β-scaled v'² is 2.4× the unforced one's.
   - T8: Mehta stress peaks scatter 4-17% between stations in the linear-growth range.
   - A rule matching spreading rates is not thereby matching a unique self-similar state, so the normal-stress
     content of targets carries the start.
7. **Couette rows** (L9, D34-D37, R99/R101). T4: the core shear depends on box length by up to about 8%, beyond
   sampling error. Already known (#2: 7%); this is confirmation.
8. **The held-out square duct.** T14: the secondary flow carries a 5-25% (maximum) or 2-7% (rms) uncertainty of its
   own size at Re_τ ≤ 519, read from its diagonal asymmetry. Rows scored on it should carry that band.

No row contradicts the incumbent's inner structure (local inner length plus outer cap). T1 and T5b are consistent
with it, inside one geometry family.

## 3. Well-defined quantities that appeared and that no line uses (to my reading of main)

- **The turbulent torque T and its normal-stress share** (A37; ∇²ψ₃ of Perot & Moin). It is the only scalar through
  which a 2-D closure acts on the mean velocity. It is available as the `torque_score` tool (carried fact 37) but is
  not yet used by a line in a derivation.
- **The outer-scaled dissipation G_ε(y/h) = εh/u_τ³.** It is Re-independent in the channel to 2-8% (T11) and does not
  depend on k. A length or ε prescription in these units would not inherit the k drift of §2.2. It is not found in
  the ledger or the derivation log except as carried fact 38.
- **The wall-side cut-off y⁺ ≈ 120** below which (y, |dU/dy|, ν) fix the stress across channel, pipe and Couette
  (T1). Above it the input set must include something non-local. Not used as a stated boundary by any line.
- **The ratio ρ of dissipation anisotropy to stress anisotropy** (T9). It is a direct measure of how far ε_ij can be
  closed by ε alone. No line closes ε_ij, so it is not yet needed.

## 4. Second phase, and what to stop

**Stop:**
- **New ledger rows of textbook status.** Most remaining rows (A4, A5, A20, A27, A31) either cannot be tested with
  committed data, are vacuous, or were already tested by the project (A31 is ledger #1). Of the twenty outcomes, the
  ones that moved anything for the other lines are a handful: k⁺ growth, the k-based drift, the torque in reversed
  flow, the thin-layer departure before separation, the duct and Couette data bands, and the κ spread. More
  textbook rows would add little.
- **Building a closure law for T.** It would be N1, a restatement of the turbulent-potential programme (Perot &
  Moin 1996; Perot 1999) unless it differs in a named way, and the ledger does not name one.

**Continue, as a smaller service role rather than a full line:**
1. **Pre-solve checks for the other lines.** Run `torque_score` on any 2-D candidate's closure object before it is
   solved, and the k-drift and κ facts on any wall candidate. Each check is frozen, validated and replayed as now.
2. **Two rows with real consequences and committed data.**
   - The k-drift in the boundary layer, which D34 says does not drift: a frozen ZPG test of εδ/k^{3/2} across
     Sillero 4000/6500 and Schlatter 670-4060.
   - A30 for more components, if budgets allow.
3. **One second-product candidate, only if it survives a prior-art check first.** In parallel flows the closure
   problem is exactly a **selection** problem (A36): the mean fixes −u'v', so what a rule must supply is which
   profile is realised. A statement of the selection, as an extremum or a stability condition, is the least
   addition the charter asks for. The prior art (Malkus marginal stability, Busse bounds) is likely N0/N1, so it
   goes to the independent check before any derivation.

**Kill condition, per the charter.** A row contradicts what other lines assume: §2.1-§2.5 qualify assumptions in
use. A new well-defined quantity has appeared: §3. By the charter's wording the lane is not due for closure. I
nonetheless recommend narrowing it to the service role above unless the selection candidate survives its prior-art
check. That is the coordinator's and the owner's decision.
