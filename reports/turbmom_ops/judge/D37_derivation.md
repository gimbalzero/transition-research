# Judge DERIVATION report, D37 (stored verbatim)

JUDGE REPORT  mode=DERIVATION  item=D37  commit=a8b08f392a5a9784ee12056a0f3dd42bffe4760a
VERDICT: UNSOUND
The algebra holds and the log reproduces. But the decisive case cannot tell A9 apart from the project's existing default cap or from two other simple rivals. A9 is stated two ways (total stress and eddy stress) that give opposite CP3 predictions. Two data-borrowed closures are missing from the assumption table.

What I ran: I made a temporary detached worktree of a8b08f3 (now removed) and ran `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d37_cap_hierarchy.py`, which returned OK. I also read the D37 entry (reports/turbmom_derivations.md:1669-1874), the script and its log, data/couette_poiseuille_kkh/README_source.txt, src/turbmom/cpflow.py:5-18 and :68-92, the R89/R92/R93 KKH logs and the ledger rows #9-#11.

FINDINGS
1. CP3 does not discriminate.
 - The README gives the U maximum for CP3 at y/δ = 1.974, the same place as the total-stress zero. So a "distance to U max" rule gives exactly A9's prediction.
 - "Hierarchy spans the gap" (λ = 2δ = 1.013 y₀) also falls inside the band.
 - The existing default rule already predicts the same thing. cpflow cap 'W' (D7/R87, cpflow.py:12,17) sets the dissipation cap to 2W = y₀ in each zero-stress region. R89/R93 logs show "caps 0.977" for CP3, and the KKH regions were already split at the zero-stress plane in R89. So CP3's L_c,a ≈ y₀ is the existing rule's assumption, not new physics.
 - Ledger #9 is labelled "new" and none of this is mentioned. Rival R3 is written as "~1δ", where the gap rival is 2δ. Only R1 (half-gap) is a separated rival.
2. A9 can be read two ways. The table (line ~1753) states it with total stress, but its physics ("eddies attached to one wall carry one sign of stress") is about Reynolds stress. The README says the zero of −⟨uv⟩ for CP3 is "none resolved".
 - Reading A (total stress): finite cap ≈ y₀.
 - Reading B (eddy stress): no top, so no finite cap. That is rival R2, which the entry counts as a falsifying outcome.
 - CP3 sits inside A9's own failure mode (a), with moving-wall Re_τ = 17.7. The entry lists the README as SEEN but does not say that this mode applies to CP3.
3. Closures missing from the table:
 - The low-Re factor 1.000-1.142 comes from the pipe and boundary layer, the very flows A9 fails on.
 - Re-scaling by y₀⁺ = y₀·Re_τ,f is assumed without being listed.
 - The factor sets the upper half of the interval and therefore the centre value 1.043. Calling it "ranges, not fitted constants" while stating "calibrated constants: 1" undercounts. In fact c_L (channel) and the factor (pipe/BL, log interpolation, reference window 540-1050, max over two families) are both data-calibrated.
4. The prediction is not a derived single number.
 - 1.043 is just the midpoint of the interval [min c_L, max c_L × fmax].
 - The upper end pairs the channel maximum (Lee–Moser 5200, 1.005, a high-Re point) with a low-Re rise. That double-counts rather than carrying the uncertainty through.
 - The channel values 0.938-1.005 rise with Re (D34 says internal flows grow with Re). They are a trend treated as spread, and the high-Re limit of c_L is not addressed.
5. The measurement spread is understated. ±1.9% comes from pairs at Re_τ ≈ 1000. The committed low-Re pair at CP3's Reynolds number gives 3.8% (El Khoury 180: 0.890 against Pirozzoli 180: 0.924, in the log). At Re ≈ 1000 the two pipe DNS also differ by 25% in φ = P/ε (0.823 against 1.030) and in ε at y/R = 0.9 (1.711 against 1.373). The 1.85% cap agreement there comes from these differences cancelling.
6. Overstatements:
 - "A9 explains 2 of 6 SEEN families": the channel is the calibration, and Couette matches only qualitatively (no cap).
 - H1 constrains only the stress, which is trivially similar in y/y₀ for any linear-stress flow, the pipe included. The similarity of S and ε (G, Ĵ) does not follow from it. The pipe has the same τ(η) and fails by 25%, so the one flow that shares the stress similarity contradicts the S-similarity.
 - The E5 statement "entirely the outer gradient; P/ε has no part" rests on two cases per family, whose φ spread is larger than the effect.
 - Ledger #10's evidence (the 1.39 ε ratio) is about the size of the inter-DNS ε spread.
7. Blindness: KKH ε is not in the repository (the README says budgets were not copied), so the target is blind in ε. But ν_t, S and the KKH-derived lengths are committed (turbmom_r89_diag_lk.log). SEEN omits the R89/R92/R93 KKH logs and the cap 'W' precedent.
8. Limits: the script checks the centre limits and the algebra (E1-E4, H1-H3; I re-derived H1 and K = 7.128). It does not check the wall limit, the laminar/low-Re limit, the high-Re limit of L_c, or the CP limits y₀→∞ and y₀→h. Choosing the y₀→2δ case means a failure can be put down to failure mode (b) rather than to A9.

WHAT THE RESULT MAY CLAIM: E1 (Λ_a ≡ Kφ^¼ l_m with κ₀ = 0.401) and the cap-existence condition are exact identities given the D35 closure. The E5 multiplicative split at Re_τ ≈ 1000 for these four DNS. A CP3 value outside 0.475-0.581 y₀ is evidence against R1.

WHAT IT MAY NOT CLAIM: That a CP3 pass supports A9 over a U-max, gap-width or existing cap 'W' rule. That the prediction comes from the derivation alone (it uses pipe/BL calibration). "1 calibrated constant". That A9 is a new ingredient.

NOT CHECKED: the R99 drag recovery (8.3-8.9 points); the D35 log's flat-profile values 0.91-1.01h; whether the ERCOFTAC 046 archive holds CP3 budgets in a form that matches D35's ε definition (true or pseudo-dissipation); the literature citations.

---
## Parent reply
Accepted in full. D37 returns to its author for revision. Nothing is frozen and no data is reduced. The exact
identity E1 stands as a result in its own right.
