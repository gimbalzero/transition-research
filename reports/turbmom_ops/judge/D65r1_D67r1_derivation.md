# Judge report: D65 rev 1 and D67 rev 1 (DERIVATION mode), commit 84ad7584

Stored verbatim (2026-12-15).

```
JUDGE REPORT  mode=DERIVATION  item=D65 rev 1 + D67 rev 1 (+ D66 premise note)  commit=84ad7584 (prediction 97c18b98)
VERDICT: SOUND WITH LIMITS
D65 rev 1 answers my report. D67 rev 1's prediction was committed before the run, its log reproduces, and (a) holds by a wide margin. But the ΔU⁺ budget does not close, the solved edge is not matched to the LES edge, m16n/m18n are not converged in dx, and there is no baseline. The supporting numbers for the outer and for (c) therefore cannot be used as stated.

FINDINGS
 1. The budget is not exact. The script's regions stop at the LES δ99, so they sum to U⁺(δ99), not U_e⁺. This leaves out (U_e − U(δ99))/u_τ.
    - In the solved profile, u at the LES δ99 is 1.011–1.024 U_e, while the LES value is 0.99 by definition.
    - The term left out is −0.58 to −1.08 U⁺ in every b1n, m13n and m18n row I ran. That is the same size as ΔU_e⁺ itself (0.49–1.39).
    - Closed to the edge, the b1n/m13n outer is about −0.8 to −1.0, not "≤ 0.14". m13n's positive outer values (+0.01, +0.14) come from the truncation.
    - (a) survives: inner+log is 1.7–2.4× ΔU_e⁺.
    - I ran this in scratchpad/jchk/chk.py and chk2.py.
 2. The edge is not matched. The solved profiles overshoot the imposed U_e: max u/U_e is 1.08–1.09 (b1n) and 1.20–1.24 (m18n), at η 8–14. The cause is the inflow, whose maximum is 1.045 or 1.089 U_e (scorecard._apg_inflow, line 270, right=Ud[-1]).
    - The solved U_e⁺ uses the imposed U_e, which is not the velocity where the solved shear layer ends.
    - The solved δ99 is 0.85–0.91 of the LES. The η splits use the LES δ99 for both, which the entry does not state.
    - Stations are matched: recorded x is exact, LES x is within 5, U_e within 0.07%.
 3. dx and convergence. No two-resolution check is committed. I re-marched at dx 0.02, 0.01 and 0.005:
    - b1n: inner+log 2.09, 2.08, 2.07 (converged). ΔU_e⁺ 1.25, 1.16, 1.11 (an 7% change from 0.02 to 0.01, which fails 2%).
    - m18n x 1500: C_f −5.4, −2.1, −0.9. ΔU_e⁺ 0.96, 0.36, 0.15. The change sits entirely in the outer and above-edge part.
    - So every m18n number and the "(c) mixed" reading are unconverged. At finer dx, (c) would hold at x 1500.
    - The sentence "net deficit smallest where give-back largest (m18n, at fine dx)" rests on values that are not in this log.
    - The scored cells for m16n/m18n are the F1 re-reads (bl_family_r113.md:11, 45–53), so the dx 0.02 solution D67 analyses there is not the scored one.
    - On b1n/m13n, D67's C_f errors (−8.7 …) are the raw dx 0.02 values, not the scored Vf (−8.12 …).
 4. Prediction order and reproduction: confirmed.
    - The prediction and script are in 97c18b9. The fix in 3af844f changes only how the return value is unpacked (`fin["xrec"]`), so the original script could not have produced rows.
    - The log is first committed in e5803fa and is labelled "partial", but it is complete. 84ad758 adds no "final log", contrary to its message.
    - `verify_logs --jobs 2`: OK (4 s).
    - The commits are seconds apart, so git cannot exclude an uncommitted earlier run. No SEEN list is given; the C_f deficits themselves were seen (diagnostic).
 5. There is no baseline. S-A passes these rows, but its solved budget is not shown. The inner (y⁺ < 30) ΔU⁺ of +0.55 to +2.7 is not separated from near-wall or solver behaviour shared by all models.
 6. "Produced in the inner/log layer" is a bookkeeping statement. It depends on the split variables (own-u_τ y⁺ against LES-δ99 η) and is not a causal one. The entry's "What it does not show" is correct on this.
 7. The ledger #83 text names b2n, but criterion (a) was frozen on b1n/m13n only. (b) is restated as "7–11%" for b2n/m16n, but m16n:2100 is 12% (2.41/2.74).
 8. D65 rev 1 answers my findings 1–6. Bookkeeping:
    - §5's reading bullets ("consistent in sign", "explains the non-monotone dependence on β") are still unmarked in the text. Only the #81 bullet is struck, although §6 withdraws them.
    - Finding 6 (uncertainty on R) is acknowledged but not quantified.
    - D66's §1 ("always won (D65, #81)") and §6 still read as premised on #81. Only the status line notes the withdrawal.
    - D67's heading still says "Data only, no solver" and does not mention rev 1.

WHAT THE RESULT MAY CLAIM:
- Frozen before the run, the Principle's own dx 0.02 marches put inner+log ΔU⁺ above the whole ΔU_e⁺ in 8/8 b1n/m13n rows.
- This is robust to closing the budget and converged in dx for b1n.
- The outer has the opposite sign.
- The solved inner l_m is 0.56–0.72 of the LES and the outer 1.05–1.23 (dx 0.02).
- The solved −uv⁺ peak is low in all 20 rows.
- #83 is supported as an assumption test.

WHAT IT MAY NOT CLAIM:
- An exact ΔU⁺ decomposition, or the outer magnitudes quoted (the outer is understated by 0.6–1.1).
- Any m16n/m18n number, or (c), as converged or as describing the scored solution.
- That the inner/log layer causes the deficit, or which assumption does.
- Any comparison with standard models.
- Evidence for a law or for #81.

NOT CHECKED: wall-normal grid sensitivity (n); dx sensitivity on b2n, m16n and m13n; LES statistical spread (not in the repo).
Worktree: /tmp/claude-0/s/755704392552/scratchpad/judge_d67. Checks: /tmp/claude-0/s/755704392552/scratchpad/jchk/chk.py, chk2.py, chk3.py.
```
