# Judge report: D73 Phase B (AUDIT), commit 71846e0 (+1920db0), checked on main ca00be5

Stored verbatim.

```
JUDGE REPORT  mode=AUDIT  item=D73 Phase B (ledger #93)  commit=71846e0 (+1920db0; checked on main ca00be5)
VERDICT: UPHELD WITH LIMITS
The script implements the frozen §10/§11 test with only two minor, undisclosed deviations, neither of which affects the outcome. The log reproduces, and recomputing from it gives H1 at 4 of 4. But the edge-definition exposure at x/Y −2.5 is far larger than §12 says, and two stations do not show the 2% two-grid agreement.

FINDINGS (most serious first)
1. §12's claim that the margins at −3.5, −3.0 and −2.5 exceed the edge effect is not supported at −2.5. I read the Case B CSV with awk. The column ends at y = 1.0036, where U = 0.7430. Ũe(−2.5) is 0.7462 (coleman_layout.log), so 0.99Ũe = 0.7387, and U at the top of the column clears it by only 0.58%. An edge-velocity offset of about 0.6% would leave δ₉₉ undefined there, which is exactly what happens at −2.0. The −2.5 δ₉₉ of 0.5705 is also larger than the CRS δ₉₉.₅ of 0.5629, and that ratio rises along the stations (0.92, 0.95, 1.01). So the edge mismatch grows with x, and Q is largest where it is least well-posed. The "10 × u_edge" scaling is the author's own uncomputed guess. Verdict robustness: if both −4.0 (least secure, margin 1.13) and −2.5 dropped out, only 2 stations would remain, which is NO VERDICT. If only one dropped, H1 would still hold.
2. The 2% two-grid rule (AGENTS.md) is not shown at −4.0 and −3.5. The printed bound u_num(Q) = 0.133 is 6.2% of |Q| = 2.144 at −4.0, and 0.212 is 5.3% of 4.027 at −3.5; at −3.0 it is 1.1% and at −2.5 1.8%. u_num is |ΔM| + |ΔO|, which bounds |Δ(M+O)| from above, so the real gap may be smaller, but the log never shows it. Its classification effect is already inside b.
3. u_edge departs from §11 F8, which requires η, Y and Re_τ to be recomputed. In `station()` (phaseB.py:38–47), dscale changes δ⁺ but not `Ret`, and u_edge uses (M+O)_P only, so the reference is never recomputed at the shifted Re_τ. I estimated the effect from the DNS reference slope (0.149 over ln(493/360)) at about 0.005 U⁺. That is negligible, but it is not disclosed.
4. There is an extra UNRESOLVED trigger, `not np.isfinite(b)` (line 104). It is not frozen and it did not fire.
5. Stale records. Ledger #93 has Status "H1 SUPPORTED", but its Evidence column still reads "none yet … not run". The D73 header (derivations.md:9520) still says "Case B still not run".
6. No baseline. No standard model (mixing length, k-ω, SA) is evaluated for Q on Case B, so nothing shows the excess is specific to the Principle's outer length.

VERIFIED
- verify_logs: `OMP/OPENBLAS/MKL=1 .venv/bin/python tools/verify_logs.py --jobs 2 validation/turbmom_d73_phaseB.py` gave OK at ca00be5.
- Each definition matches the frozen text:
  - δ₉₉: first crossing of 0.99Ũe, linear interpolation.
  - η, Y, regions: via PA.split with δ⁺.
  - β: as defined in §9.
  - Q = (M+O)_P − ref.
  - u_match: full bracketing difference, with monotone check.
  - u_DL, u_ref, u_num(ref): sum over the two bracketing points.
  - u_stat: one-sided full difference at −4.0, |Q(−3.95) − Q(−4.00)|; halved central difference elsewhere.
  - Exclusion rule: x_sep − x < 2δ₉₉.
  - Gate: u_num(W) > 2.
  - Set rule: ≥ 2n/3 with a minimum of 3.
- Reading A: the N0 note does not change `inset`. The point is moot because no N0 occurred.
- My recompute from the log rows: −4.0, Q −2.144 vs b 1.012; −3.5, −4.027 vs 1.254; −3.0, −7.187 vs 1.433; −2.5, −13.389 vs 2.248. All are H1. −2.0 is UNRESOLVED because the column top U of 0.709 is below 0.99Ũe (0.722).
- The two-dataset u_match did not fire. The LES set starts at Re_τ 458 (phaseA.log:12), the stations' Re_τ are 288–393, the source printed is "DNS" each time, and u_DL is 0.000. u_match matches the DNS brackets: |−0.16 − (−0.31)| = 0.149 and |0.05 − (−0.16)| = 0.205.
- Blindness: `git log --all -S turbmom_d73_phaseB` and `--follow` show the script first at 71846e0. `git grep` at 71846e0~1 finds Case B columns used only in the declared line sketches. d70_t2p and d72_t72 use only cases C and A. No earlier commit contains these Q values.
- Both MAY NOT lists are respected in §12. The −4.0 margin is reported next to u_edge (+1.13 vs 0.09) and flagged least secure.

WHAT THE RESULT MAY CLAIM: Under the frozen rule, H1 holds on Coleman Case B at 4 of 4 resolved β ≥ 1 stations. This is a sign-class assumption test of ledger #93 on one developing layer, and it is blind in Q.

WHAT IT MAY NOT CLAIM:
- Anything on both earlier MAY NOT lists: blind station selection, edge covered by b, a magnitude or β-trend, W sign, generality beyond Case B, any N0 reading other than A.
- That −2.5 (or −4.0) is robust to the edge-velocity definition.
- That the 2% two-grid criterion is met at −4.0 and −3.5.
- That the excess is specific to the Principle (no baseline).
- That the two-dataset u_match was judged before the run.
- Any evidence for a law.

NOT CHECKED: Q's actual sensitivity to the edge definition (needs new computation, which is outside my remit). Ũe at −3.5 (not in the layout log). Remote branches.

Files: /home/user/transition-research/validation/turbmom_d73_phaseB.py, /home/user/transition-research/validation/turbmom_d73_phaseB.log, /home/user/transition-research/reports/turbmom_derivations.md (§10–§12, lines 9735–9960), /home/user/transition-research/reports/turbmom_ops/discriminator/assumptions.md (row 93), /home/user/transition-research/data/separation_bubble_coleman2018/columns_caseB.csv
```
