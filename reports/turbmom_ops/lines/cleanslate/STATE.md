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

## Next

T4-T6 frozen in ledger amendment 3, with exact rows A36 (the parallel-flow mean fixes −u'v' exactly, so A15 can be
refuted there only through the normal stresses) and A37 (in 2-D the realised mean fixes the stress only up to one
scalar field). T4: Couette 20π vs 100π (A8). T5: ν_t/(u_τ h) vs y/h across Re_τ 550-5200 (A16 with non-local inputs,
A23). T6: forced vs unforced wake and mixing layer normal stresses after growth-rate scaling (A6, A34). Coordinator GO
19:25 UTC; run once each (amendment 5, screen-grade): T4 PARTIAL (box changes the Couette core shear by ~8%, all
else ≤ 3%); T5 defective (ill-conditioned reduction; A16/A23 untested; re-freeze needed); T6 wake FAIL (v'² 2.4× off
after growth-rate scaling), mixing layer PARTIAL (±18%). Novelty: A18 N1, A22 N0; A36, A37 sent for checking.

## Next

Done: negatives ledger read and cross-referenced (amendment 6); A37 written out
(`A37_two_dimensional_freedom.md`, symbolic check): in 2-D the stress acts on the mean velocity only through one
scalar, the turbulent torque T = ∂xy(τxx−τyy) − (∂xx−∂yy)τxy; Airy stresses are invisible; thin layers see only τxy
(N at O(δ/L)); separated flows need T, i.e. a relation N↔τxy that no parallel row tests.

1. Check which committed 2-D data (periodic hill, step, hump, Coleman bubble) carry N, τxy on a grid fine enough for
   T; if any, freeze a sketch test: T from data against the T implied by a scalar eddy viscosity (A19) on the same
   mean field.
2. Re-freeze T5 with a well-conditioned shear (file dU/dy or mean-profile derivative; report the balance residual).
