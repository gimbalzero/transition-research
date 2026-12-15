# Judge report: D65 (DERIVATION mode), commit 4ff382bf

Stored verbatim (2026-12-15).

```
JUDGE REPORT  mode=DERIVATION  item=D65  commit=4ff382bf (prediction 32b5b2fb)
VERDICT: UNSOUND
The R table is computed correctly and reproduces. But the entry names ledger #81, the min(τ̂^p, 1−y/Y) composition, as the broken assumption, and its own data do not isolate #81. The entry also overrides its frozen region-to-assumption map, and the cross-row link from the length error to C_f runs the wrong way.

FINDINGS (most serious first)
 1. The min composition does not change between ZPG and APG. I evaluated the script's formulas on every ZPG profile (Re_θ 2000–4060). The share of points where τ̂^p < 1−η/c is 0.00 in all three regions, the same as at all 20 APG stations. The cap binds everywhere in ZPG too, so dividing by R_ZPG cancels it. What the data show is narrower: inside the rule, only D responds to APG. Measured l_m/(κy) rises from about 1.0 (ZPG inner) to 1.09–1.42 (APG). That shortfall is equally consistent with a fixed κ, the u_τ-based scaling, the cap shape or the missing stress factor. It cannot be pinned on the min. The entry's own text says the rule "reduces to the ZPG shape κ y D (1−y/Y)", which concedes the point. Ledger #81 is marked "BROKEN under APG" (assumptions.md, D65 table); the evidence does not support that attribution.
 2. The frozen map was overridden without being declared. P1 (32b5b2fb §4) froze "inner → W3, middle → W1/W2 switch, outer → W1". The inner region departs most (0.71–0.90), which under that map names W3 (damping). The outcome instead names the W1/W2 composition for inner and middle alike.
 3. The causal direction is contradicted across rows. I computed, over the 20 rows, the correlation of C_f error with the log's R/R_ZPG. Inner: r = −0.76. Middle: r = −0.54. A shorter inner length goes with a better C_f. Without m18n, inner r is still −0.45. Fitting C_f error on outer R alone gives R² = 0.25. m18n x 2105 contradicts the compensation story: outer R is 0.999 (no excess), inner 0.739, middle 0.822, yet the C_f error is +0.95. The write-up discusses x 1500/1800 and 2300 but leaves out 2100.
 4. P1 was not blind, and the prior exposure is undeclared. The same a-priori comparison on the same Bobke profiles is already committed: validation/turbmom_apg_damping_apriori_r81.log (F0 principle, lM/lD 0.71–0.75 at y+ 50), and also R73, edge_cap_apriori and D40/D41. D65 has no SEEN list and cites none of them. P3's β half (r 0.78) is quoted from the diagnostic, so it is seen data. P1's threshold ("≥5% in one region") was near-certain given R81. P1's m18n escape clause ("or two regions compensate") makes it hard to falsify.
 5. "Local reading, not recovery" overreaches. An a-priori test on the measured state cannot test locality. W4 was frozen as inflow recovery only, but the statement in the status line is broader. Pressure-gradient history, the subject of the Bobke paper, is not tested. Across all 20 rows x and β correlate at r = −0.48. My within-case r(error, x) is 0.00 and r(error, β) is 0.54. The result rules out a uniform recovery trend with x over x 1500–2300 only.
 6. No uncertainty is attached to R. The prediction has no stated LES statistical spread and no DNS-vs-LES bias (ZPG reference is the Schlatter–Örlü DNS, APG is the Bobke LES). It also gives no numerical error, so the 3% and 5% thresholds are bare numbers. The outer departures at mild APG (+0–7%) are within a plausible dataset bias.
 7. Not confounded (I checked):
   - The τ̂ definition matches sigma.march geometry() (balance stress / τ_w), with the boundary-layer approximation applied to the measured total stress.
   - The length formula matches length(): H(y, Y−y) = y(1−y/Y), constants from principle.CONST.
   - The forcing-set τ̂ belongs to other closures, not the scored "principle" (scorecard.py:164).
   - The y+ normalisation is the same in both datasets.

WHAT I RAN: tools/verify_logs.py on validation/turbmom_d65_apg_length.py gives OK. My own checks:
   - u'v' sign and file columns: uv+ is column 6 and dU+/dy+ is column 12, as the script uses.
   - The ZPG reference with np.gradient instead of the file's dU+/dy+ changes R by <0.3%.
   - Averaging on a uniform η grid instead of grid points changes R by ≤2%.
   - Bobke δ99 against 0.99 U_e: within 1.5%.
The l_m computation is correct and uses the same definitions as the Principle.

WHAT THE RESULT MAY CLAIM:
   - The prediction (32b5b2fb) predates the D65 script and log (both first committed in 4ff382bf).
   - Evaluated on the measured state, the Principle's inner and middle l_P/l_m falls 10–29% below its ZPG value, and the shortfall grows with β.
   - The outer layer is 13–14% long at m18n x 1500–1800.
   - Over these 20 rows, r(C_f error, x) ≈ 0.

WHAT IT MAY NOT CLAIM:
   - That #81 (the min composition) is the broken assumption, or that it is "BROKEN".
   - That the inner/middle shortfall causes the C_f deficit.
   - That compensation explains the non-monotone dependence on β.
   - That the cause is local rather than history.
   - That the test was blind.

NOT CHECKED:
   - Bobke LES statistical uncertainty: not in the repository.
   - Behaviour in the Principle's own solution: no solver run, by design.
   - The diagnostic's C_f error values: taken as committed on main.
Worktree: /tmp/claude-0/s/755704392552/scratchpad/judge_d65
```
