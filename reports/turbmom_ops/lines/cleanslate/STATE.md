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

Freeze tests T4-T6. Coordinator's suggested rows: A15 (does the mean field alone fix the stress: look for pairs with
the same mean and different stress), A6/A8/A34 (state dependence: the Couette 20π/100π pair; forced vs unforced),
A16 with declared non-local inputs, A4. Then open the negatives ledger.
