# Judge report: R100 AUDIT (verbatim)

```text
JUDGE REPORT  mode=AUDIT  item=R100  commit=6304d22 (write-up 113aed4, run 77c23de, freeze 937b0ee)
VERDICT: UPHELD WITH LIMITS
The run matches the frozen construction and reproduces, and CORE SHARE NOT CONFIRMED follows from the log. But the NOT CONFIRMED/MIXED boundary is crossed by only 0.37 point, the ε unit convention this depends on was not tested, and the "assumption that broke" and the source comparison say a little more than the rows support.

FINDINGS (most serious first)
 1. The margin to the 1.5 threshold is small, and nobody tested how sensitive it is. R2 − R1 = +1.13 against the 1.5 threshold (log, "Decisive"). The frozen conversion (convert=True, factor 1.0789) is a convention. D37's log line 13 shows that leaving ε unconverted raises Λ by about 1.9%. Using only read-only awk on the data files, I found that at y/h 0.504 the budget gives P_k = ½P_uu = 1.935e-3, while the mean file gives −uv·dU/dy = 2.369e-3. After the 1.0789 conversion the budget value is still about 12% low. So the conversion is not pinned by the files, and the Λ range across plausible conventions is roughly ±2–3%. Nobody computed R2 − R1 under the other conventions, and I could not run new code. A shift to CONFIRMED would need +1.27 point and is implausible. A shift to MIXED is not excluded. The reservation declares the closure and conversion limit (R100.md:78-80), but the write-up never mentions it next to the verdict.
 2. "Assumption that broke" (R100.md:178-182) names a "transfer assumption" that no committed R99 text asserts. I grepped R99.md and found no claim about Re or the source, and the R99 audit restricts R99's claims to 509/989. The committed generalisation that R100 does contradict, at 1975 only, is ledger #2's "Couette core: active length 15–27% above 2.86y beyond y/h 0.4" (assumptions.md:11). The statement "tabulated length departs from a·y by −3% to +10%" (R100.md:181) describes the D35 F=2 reduced length, which depends on the conversion. It is not a directly tabulated length.
 3. Two factual slips in the source comparison:
    - R100.md:166 says the sources "agree within about 4%" at y/h ≤ 0.45. The log gives 0.972 against 1.039 at 0.15 (6.9%) and 0.971 against 1.030 at 0.20 (6%).
    - "3–10% in 0.45–1.0" (R100.md:164) leaves out the centre region: the log shows Λ_u at 0.98 is 2.827 against a·y = 2.801, a 0.9% excess.
 4. The index line (R100.md:4-8) sets HO ≤ 1.10 beside "Pirozzoli … reach 1.36" without the "source vs Re not separated" caveat. The bullet and the diagnosis do carry it (R100.md:14, 168-169), and they correctly decline to call the Pirozzoli source unreliable.
 5. A fact the write-up leaves out: ORA − R1 = +0.56, so R2 recovers twice what the full oracle does. The wall-region Λ_DNS of 0.97–0.98·a·y offsets it. "Little deficit remains" (R100.md:170) is consistent with this.
 6. Minor: pytest is never reported. R100.md:187 says "see the run report", and the run report says "see below".

Checks that passed:
- Freeze: `git diff 937b0ee 6304d22` on R100.md only appends text. The imported R98, R99 and cpflow code was last changed at 3471523, before the freeze.
- Construction: R1 uses cap="none". R2 uses r2_len (w = clip((y−0.35)/0.10)). ORA uses oracle_from (blend 0.05–0.10). F=2, C=0.1374, C_D=0.8371. Re_τ is 1975.309 and the target is 23.6609. The lower half is mirrored. The D37 cross-check matches to three digits.
- Verdict: from the log, |R2 − ORA| = 0.57 ≤ 1.0 (met) and R2 − R1 = 1.13, which is below 2.4 and below 1.5, so NOT CONFIRMED.
- Reproduction control: all six diffs are ≤ 0.005 point. Convergence: the C_f change is ≤ 0.007% for all four runs.
- `verify_logs.py --jobs 2` on the script: OK at 6304d22.
- Baselines: the principle (−2.7%) and k-ω 2006 (−8.9%) appear on every row. DEF − R1 = 8.07 is correctly declared as the R89 prior.

WHAT THE RESULT MAY CLAIM: In cpflow D7 at Re_τ 1975, with tabulated HO ε converted by (2013.2/1975.3)^4, replacing the length beyond y/h 0.45 by the D35 Λ_DNS moves drag by +1.13 points. That is below R99's 2.4 threshold and so does not confirm R99's core share. On this convention the D35 length exceeds 2.86y by at most 10% over y/h 0.1–0.95, which contradicts ledger #2's "15–27%" wording at this Re_τ.

WHAT IT MAY NOT CLAIM:
- That the Pirozzoli source is wrong, or that the core share depends on Re (not separated).
- That NOT CONFIRMED rather than MIXED holds under any ε convention.
- That the D37 ratios predicted the outcome.
- That the length is "tabulated" rather than closure-reduced.
- Anything about a law, a rule or the principle solver.

NOT CHECKED:
- R2 − R1 under the unconverted or production-matched ε conventions, and under budget stride 2. Doing so needs new code, which the judge role forbids.
- The pytest suite.
- The HUNT #1 σ_eff argument.
```

## Parent reply (2026-12-11)

- **Finding 1 (sensitivity), tested after the audit.** `validation/turbmom_r100_eps_convention.py` (+ `.log`, verify_logs OK)
  re-runs R1, R2 and ORA under three ε conventions, n 800 and 1600 (agree to 0.001 point):

  | convention | ε factor | Λ_DNS/(a·y) at y/h 0.5/0.7/0.9 | R2 − R1 | R2 − ORA | band (R2 − R1 clause) |
  |---|---|---|---|---|---|
  | raw (as stored) | 1.000 | 1.069 / 1.122 / 1.086 | +1.47 | −0.08 | NOT CONFIRMED, 0.03 below MIXED |
  | frozen (R100) | 1.079 | 1.049 / 1.101 / 1.066 | +1.13 | +0.58 | NOT CONFIRMED |
  | production-matched | 1.183 | 1.025 / 1.076 / 1.042 | +0.72 | +1.37 | NOT CONFIRMED (and the ORA clause fails) |

  R2 − R1 spans +0.72 to +1.47 across conventions, all below R99's +3.2 and below the 2.4 confirmation threshold.
  NOT CONFIRMED holds in all three, but at the raw convention only by 0.03 point. The robust statement is "R99's
  core share is not reproduced at 1975 (0.7–1.5 points against 3.2)"; NOT CONFIRMED vs MIXED is convention-dependent
  at the edge. This is a post-audit diagnostic and does not change the frozen verdict.
- **Findings 2–4, 6:** accepted; annotated in R100.md (the broken generalisation is ledger #2's "15–27%" wording at
  1975, on a closure-reduced length; source comparison corrected; index caveat added; pytest 142 passed / 1 skipped
  from the child and a full parent run in a fresh worktree).
- **Finding 5:** recorded.
