JUDGE REPORT  mode=DERIVATION  item=D80  commit=7a1c578
VERDICT: SOUND WITH LIMITS
The frozen scan was run as frozen and reproduces, and outcome (N) follows from the log. The construction does not bias the Couette row. But the Limits list and the Reading paragraph claim more than a 1875-point box, at pinned κ, on two rows, shows.

FINDINGS (most serious first)
1. Reading overclaims (derivations.md, D80 §1 "Reading"):
   - "whatever the coefficients" and "neither fitting nor deriving them can supply it inside this class" go beyond the box.
   - κ is pinned at 0.399, so fitting κ was excluded. Wilcox 1988 has κ = 0.408.
   - Only constant coefficients were scanned. Coefficients set by the flow's state, which goal.md allows, are outside C.
   - "A constant-free rule for both families must contain one of them [non-local, rolls, anisotropy]" is not shown. Nothing argues that this list is exhaustive. Stress limiters, other ν_t forms, other second variables and state-dependent coefficients are not excluded.
   - "Under-mixes by at least 6.5%" turns a drag error into a mixing deficit.
2. Limit 1 is wrong in two ways.
   - The nearest member sits on the edge in all five coefficients: α 0.3, β* 0.05, σ* 0.4 at lower edges; σ 1.3 and σ_d 0.25 at upper edges. The limit names only three.
   - The "saturation" at −6.52% across channel bins [2,4) and [4,6) does not come from σ. In the log, the σ = 1.3 members with σ_d 0, 0.125 and 0.25 have the same Couette error −6.52 and channel errors +4.22, +3.87 and +3.52. σ_d moves only the channel, so the plateau says nothing about σ > 1.3. Over the box σ moves Couette by +0.81 per step. That widening σ would not help is unsupported, not merely "not shown".
3. "Covers Wilcox 1988, Wilcox 2006" (§0, Class C) is true of the form only. W88 (κ 0.408) is off the scanned surface. W06 has σ = 0.5, which is not a grid value. The only standard closure that is a grid point is the π-only one.
4. Bias in the channel row, not stated. Oracle U+(100) is 16.389, against 16.433 in the channel2000 DNS (I computed both from committed data). On the π-only member the oracle log shows channel +3.49 (Couette inner) against +3.08 (channel inner). So channel errors and the trade-off axis read about 0.4 point high, and "nearest member channel +3.5%" would be about +3.1. Outcome (N) does not change, because Couette fails on its own.
5. Error sources are not separated (DERIVATION item 5).
   - The grid error is stated (0.01 point).
   - The target spread is not. From committed Lee & Moser data at Re_τ 500, the 20π and 100π boxes give U_c 19.885 and 19.935, about 0.5% in Cf. data/couette_dns/README.md gives a target-definition shift of 0.07 to 0.31 point.
   - These are far below the 3.5-point gap, so (N) stands, but the entry should say so.
6. The Sherikar & Disimile comparison is loose. Their Re = 21,333 is Pirozzoli's Re_τ 986 (data/couette_dns/README.md), they use their own wall treatment, and they compare against a different DNS. In the oracle log the same closure gives −10.8% at couette989 against −7.2% at couette1975, so "same size" depends on Re.

Checks that passed:
- Freeze order. §0 is in f29bce0 (22:49:36). The scan .py and .log first appear in 7a1c578 (22:54:51). §0 text is unchanged between the two commits (git diff). The re-run takes 3 min 51 s, so it fits in the gap. Git cannot prove the script was not run before f29bce0.
- Script matches §0: box, β relation, rows, both grids, the 20 nearest by max |error|, and the reported items. I re-derived κ² = (β/β* − α)√β*/σ from the log-layer solution, and the script's β matches it.
- Composite does not force the Couette floor:
  - Oracle U+(100) is 16.389 against 16.387 in the couette1975 DNS, so the splice bias is about 0.02 point.
  - I computed that the DNS outer increment (7.27) is below a pure κ = 0.399 log (7.48), which would give about −1.7%. So the −6.5% floor comes from the members' core ν_t, not from the splice.
- Convergence: stop test 1e-10 relative change per step, cap 40000, at-cap runs excluded (komega.py:82-87; numerics MULT is empty). All 1875 members met the stop test, and the two grids agree within 0.01 point.
- Reproduction: verify_logs gave OK for the class_scan, core_reading, kflux_reading and oracle_baumert_inner scripts.

WHAT THE RESULT MAY CLAIM: in class C, on the 1875 grid points with κ = 1/√(2π), with the inner layer up to y+ 100 taken from Couette DNS, at channel Re_τ 2000 and Couette Re_τ 1975, no member has both drag errors within ±3%. The best Couette error is −6.5%, at a box corner. On the box mean, no coefficient moves Couette opposite to the channel by more than 0.01 point per step.

WHAT IT MAY NOT CLAIM:
- That coefficient values cannot fix Couette outside the box, at another κ, or with coefficients set by the flow's state.
- That a constant-free rule must contain non-local transport, rolls or anisotropy.
- That the −6.5% is a property of standard k-ω or SST.
- That the trade-off curve's channel axis is unbiased.
- Anything about other Re_τ or other rows.

NOT CHECKED:
- Whether the π-only member in the scan reproduces the oracle log's +3.49 / −7.16. It is not printed, and I did not run new solves.
- The behaviour outside the box. Testing it would be a new experiment, which is outside my role.
- The prior-art PDF itself.
