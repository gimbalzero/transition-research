# Judge report: R101 GATE (verbatim)

```text
JUDGE REPORT  mode=GATE  item=R101  commit=2049005 (HEAD of main; reservation and data added together in this commit)
VERDICT: FROZEN WITH LIMITS
The decisive criterion is the same as R99/R100 and can be computed from committed files. But the target is literally undefined, two construction forks remain, the outcome labels promise more than the design can separate, and the SWAP control does not discriminate.

FINDINGS (most serious first)
 1. The labels say more than the test can separate. R101.md:40-42 calls an outcome "RE EFFECT" when R2 − R1 ≥ 2.4 at 501. A third rival predicts the same outcome: the Hoyas–Oberlack tabulated source or its conversion is the outlier. R100_audit.md finding 1 shows the HO budget production is about 12% below −uv·dU/dy, so its conversion is not pinned by the files. A pass therefore shows only that "Pirozzoli-509's share is reproduced by a second DNS at matched Re". It does not show a Reynolds-number effect. In the same way, "SOURCE ARTEFACT" cannot be separated from code, box or statistics differences. R101.md:51-53 partly declares this.
 2. The target cannot be read as written. R101.md:30-31 says "U⁺ at y/δ = 1", but the file headers say "Data at y/delta = 1.0 is not computed". The last row of the 100π file is y/δ 0.99369 with U⁺ 19.93458. There are two readings:
    - Reading A (last row, the R98 "DNS last row" convention) gives 19.9346, 0.054% below 1/u_tau = 19.9453. That passes the 0.1% stop check.
    - Reading B (1/u_tau, or linear extrapolation of the last two rows, which gives 19.9454) gives 19.9453.
    The fork moves every drag error by about 0.11 point and leaves R2 − R1 essentially unchanged (it scales by about 1.001). It is not decisive, but it is a real ambiguity. The untracked script validation/turbmom_r101_couette_lm501.py:47 already chooses reading B.
 3. The 20π case is under-specified. R101.md:32 says only "the same with the 20π files". One reading drives it at Re_τ 501.370 with the 100π target. The other uses its own header values, Re_τ 502.635 and 1/u_tau = 19.895 (last row 19.885). The file also does not say what happens if the 20π case fails convergence or the target check.
 4. The dU/dy source is a fork. R101.md:28 says "dU/dy from the mean file". That could mean the tabulated dU/dy column or np.gradient of U, which is R98's construction (turbmom_wall_budget_dns.py:85). In the core, ν_t = |uv|/(dU/dy) is sensitive to this because dU/dy⁺ is about 3.4e-3 there. The effect is probably small, but it was not stated. The sign of uv is also implicit: |uv| is required, because R98 active_length masks tau ≤ 0. The k column choice does not matter, because Λ_DNS does not use k.
 5. SWAP does not discriminate. R101.md:33-34 predicts a SWAP R2 − R1 "near +3.3" under SOURCE and "near LM501's" under RE. Under RE, LM501's value is itself about +3.3. In both cases SWAP puts Pirozzoli's Λ_DNS into the same solver at an Re less than 2% away, and the target only rescales the difference. So SWAP comes out at about +3.3 under either rival. It checks only that Re and target do not matter. It is labelled as reported and not gated, so this does not block the test.
 6. Uncertainties are named but not quantified, and the criterion is not tied to them.
    - Prediction uncertainty: none is given. Each rival's value is simply R99's or R100's outcome.
    - Measurement spread: R101.md:18-19 says "no repeated DNS". However, every LM file header points to an LM_..._stdev.txt file of estimated standard deviations, which was not committed. The 100π − 20π difference mixes box effects with sampling noise.
    - Numerical: the 2% C_f tolerance allows about 2 drag points, which is wider than the 0.9-point MIXED gap (1.5–2.4). R99/R100 achieved ≤ 0.007%, so this is unlikely to bite in practice.
 7. Box: the 20π sensitivity matches Pirozzoli's 18π length but not its spanwise width (LM 5π against Pirozzoli 8π; README_source.txt:13). The downgrade-to-MIXED rule (R101.md:44-45) is conservative and sensible, but it cannot say which box is the right comparison.
 8. Blindness: nothing computed from the LM files exists in any commit. The README repeats only header facts. The rival values are inherited from committed R99/R100 numbers, so they are blind by construction. One untracked implementation script exists (mtime 04:31:33, 43 s after the commit). It has no .log, which is consistent with no run having been made, but I cannot prove that nothing was computed.
 9. Criteria agree with the earlier results: 2.4, 1.0 and 1.5, plus the reproduction control at 0.1 point, are identical to R100.md and R99. The comparison numbers (−16.02/−7.15/−3.83/−3.88) match R100's table. The column statements and the 1/u_tau = 19.945 identity match the file headers, and the README box values match.

Ingredients: no rule. Inherited: C 0.1374, C_D 0.8371, F = 2, a = 2·LW7, R2 blend 0.35–0.45, ORA blend 0.05–0.10, thresholds 2.4/1.0/1.5. New: the 0.1% target tolerance, the 20π downgrade rule and SWAP.

WHAT THE RESULT MAY CLAIM: Whether R99's construction reproduces Pirozzoli-509's core share (≥ 2.4, |R2 − ORA| ≤ 1) or not (< 1.5) on Lee–Moser tabulated ε at Re_τ 501, 100π box, in cpflow D7, with 20π box sensitivity reported.

WHAT IT MAY NOT CLAIM: That the Reynolds number causes the R99/R100 gap (the HO source or conversion is not excluded). That the digitisation is wrong (code, box and statistics differ). That box effects are absent (Lz is not matched). That anything holds at 989 or 1975. That SWAP separates the rivals. That the margin is significant against a measured spread. Anything about a law, a rule or the principle solver.

NOT CHECKED: I did not compute Λ or run any solver or verify_logs, as instructed. I did not review the untracked script beyond grepping for the target and dU/dy choices. The stdev files are not in the repository.
```

## Parent reply (2026-12-11)
All findings accepted and applied in R101.md ("Gate fixes") before any run. On finding 8: the script was written
after the reservation commit and has not been run; the only values read from the data were header lines and the
last mean row, which the target identity check needs.
