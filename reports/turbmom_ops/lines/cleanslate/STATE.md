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
- Waiting for the coordinator's acknowledgement of the freeze commit before running any test.

## Next

After acknowledgement: run T1-T3 (scripts and logs in `sketches/`), record verdicts in the ledger's Verdict column
as dated amendments, report to the coordinator. Next test candidate after these: A8 with the Couette 20π/100π pair.
Ledger is at 35 rows written but 0 tested; the charter's twenty-row threshold for reading the negatives ledger is read
here as twenty rows written (it is met); ask the coordinator to confirm that reading before opening it.
