# State of line `cleanslate`

Opened 2026-12-12.

## 2026-12-12: assumption ledger, first version

- `ASSUMPTIONS.md` written on paper from the incompressible Navier-Stokes equations: 35 rows (A1-A35), each marked
  exact, derived under conditions, assumption or premise. Read so far (charter isolation): AGENTS.md, lines.md,
  goal.md, requirements.md, coverage.md, data READMEs and file headers, the charter. Nothing else.
- Two exact negatives found on paper (no data needed): A18, the three-input local algebraic class
  −u'v' = f(y, |dU/dy|, ν), cannot hold across a whole symmetric channel (F(0) would have to be 0 at the wall and
  positive at the centre); A22, inner scaling of the total stress fails at fixed y⁺ by exactly y⁺/Re_τ.
- Three sketch-lane tests frozen in `ASSUMPTIONS.md` §2, not yet run:
  - T1 (A16-A18): one function N = F(ζ) on the wall-side branch of channel 1000/5200, Couette 500, pipe 1000.
    Pass R_max ≤ 1.25, fail ≥ 2.0.
  - T2 (A29): P/ε at fixed y/δ in channel 1000/5200, Couette 500, pipe 1000, ZPG Re_θ 4060. Pass |P/ε−1| ≤ 0.10,
    fail ≥ 0.25, log and outer regions graded separately.
  - T3 (A22): Re_τ-spread of U⁺ and k⁺ at y⁺ ≤ 100 over five channels. U⁺ pass ≤ 1-2%, fail ≥ 5%; k⁺ pass ≤ 3%,
    fail ≥ 10%.
- Coordinator ACK 19:19 UTC. Scripts committed at 7a7330a before their single run; outcomes (amendment 2 of the
  ledger, screen-grade): T1 FAIL (one F(ζ) only below y⁺ ≈ 120; R_max 5.4); T2 PARTIAL (P/ε within ±18%, not ±10%,
  over 0.05-0.5 δ; the outer imbalance changes sign between flows); T3 U⁺ PASS (0.6%), k⁺ FAIL (20-52%, monotone in
  Re_τ).
- Coordinator's instruction: stay isolated until the next three tests are frozen; then read the negatives ledger and
  mark which rows the project already tested. A18 and A22 paper negatives are with the novelty check.

## 2026-12-12: T6b and the torque prior-art result

- T6b PASS (amendment 14). The MRE unforced and weakly forced wakes show no mean-shape difference that the
  digitisation can resolve (outer flank y/b 0.75-1.20 not compared), yet their v'² differs by 2.4× after β scaling.
  This is a committed-data case of A15 failing for the normal stresses.
- Prior art on "the torque T as a 2-D closure target": **N1** (`reports/turbmom_ops/prior_art_reports/cleanslate_torque_target.md`).
  - Perot & Moin 1996 and Perot 1999 already propose ψ₃ (with ∇²ψ₃ = T) as the transported quantity.
  - Force-vector ML closures have a known failure: small force errors give large velocity errors.
  - Not found: T itself used as an a-priori score of arbitrary closures on a fixed mean field in separated flow; a
    normal/shear split of T inside 2-D recirculation (that sub-part N2, provisional).

## Next

1. **Second product: no law proposed now.** A transport or constitutive law for T would restate the turbulent-potential
   programme (N1) unless it differs in a named way, and the ledger names no such way yet. What is not found in the
   literature is the scoring method (T7u). Offered to the coordinator as a shared tool: an a-priori cell-torque score
   for any closure on a fixed DNS mean field, validated on manufactured fields. It would be shared as a fact or tool,
   not as a claim.
2. Continue the ledger on untested rows with committed data:
   - A33 (free-shear self-similarity: profile collapse across stations);
   - A30 (small-scale isotropy of ε_ij: needs component dissipation budgets; Sillero `.bal.uu/vv/ww` and Hoyas-Jiménez
     budgets may carry them);
   - A32 (pressure-strain as a local function).
   Each test is frozen, validated where it involves derivatives, and sent before it is run.
3. Charter review point: the lane is reviewed after twenty ledger rows. 37 rows are written and 10 are tested.
