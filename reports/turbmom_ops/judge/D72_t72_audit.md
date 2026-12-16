# Judge AUDIT (assumption test) on D72 T72′ §10 (5ab81b6), stored verbatim

JUDGE REPORT  mode=AUDIT (assumption test, ledger #92)  item=D72 T72′ (§10)  commit=5ab81b6e642b9b70b03ae359114a062bbbbc42da
VERDICT: UPHELD WITH LIMITS
The code matches the gated rule frozen at d9f107b. The counts, exclusions, bands and classes follow mechanically, and the log reproduces. But almost all the evidence comes from Rkein: on Coleman the premise and the rule each hold at only 2 of 4 stations. The whole-layer numbers that qualify the result have no resolution check.

FINDINGS
1. Rev 2.1 was never judged, so the process was skipped. The only judge reports are D72_derivation*.md, and the last one is on rev 2 (1828819). There is no DERIVATION or GATE report on rev 2.1, and no GATE report on T72′ at all. §8 says l72 is updated "only after the judge passes this revision". The gated rule ran on held-out data in the very next commit after d9f107b. Mitigation: rev 2.1 combines rev 1's τ̂>1 gate (judged) with rev 2's H factor (judged), and it answers rev-2 finding 1.
2. The gate is the frozen rule. The §9 text at d9f107b, "1[y ≤ y_s and τ̂ > 1]·H·√τ̂", matches t72.py:34-35 exactly. H and D match sigma.H and sigma.length. git diff d9f107b..5ab81b6 shows t72.py unchanged. The departure from the coordinator's literal wording is disclosed in the freeze commit. That wording is committed nowhere else, so §9's quotation is the only record of it. At d9f107b, t72.log is still the ZPG-only stop log, and no earlier commit has held-out X. Limit: the whole D72 chain is timestamped within 17 minutes, and freeze to run is 37 s, with 44 lines of analysis in the run commit. Git order is clean, but it cannot rule out an uncommitted run before the freeze.
3. Coleman is weak. I recomputed every row from the log against the frozen bands.
   - Rkein: P72a 10/11 (miss: x 632.75), P72b 11/11.
   - Coleman: P72a 2/4 (A −2.5 and A −2.0 miss), P72b 2/4 (A −2.0 +6.14 against −7.64; C −3.0 −14.25 against −4.56).
   - Totals: 12/15 and 13/15, as reported.
   - Two P72b passes come at stations with no established deficit: Rkein 632.75 and Coleman A −2.5. Judge rev 1 finding 4 warned of this. The joint count (a and b both hold) is 11/15, which still meets 2/3.
   - The 11 Rkein stations come from one DNS with β 1.8–3.3, so they are not independent.
   - The deficit is shown removed on Coleman at one station only (C −3.5).
4. The whole-layer overshoot limits the wording. On all 11 Rkein stations the Principle's whole-layer X is already positive (+2.4…+20.3), and the rule adds 9.4–13.2 points. So "deficit removed" is true only of the inner proxy, which is referenced to the Principle's own ZPG X_ref (c-calibrated). The W values have no u_num (with_num computes it only for P, 72 and KC) and no ZPG reference. The magnitudes +13…+50 are therefore not resolution-checked and serve only as a sign indication.
5. Kays–Crawford is no worse on Coleman (report-only; my count). It is within band at 5/11 Rkein and 2/4 Coleman stations, 7/15 in total, and it passes C −3.0, where the rule fails. This is consistent with the existing MAY NOT CLAIM.
6. The cut-off and jump are barely tested. On Coleman, y_s⁺ is 22–73, which is inside the proxy, and the rule passes 2/4 there. On Rkein, y_s⁺ ≥ 113, so these stations do not test them.
7. Mechanics: x=18 excluded, 7826 dropped (4.75 units from 7686), Coleman stations at the nearest columns, three separation exclusions printed, β ≥ 1 set of 15, minimum 6 met. The quadrature band matches §7.6. All u_num ≤ 0.78 is under the frozen 2-point gate. The 5-point floor is a convention, not a measured spread. Smallest P72a margin: 1.45 points (Rkein 385.5).
8. Ledger #92 ("within the ZPG band where the Principle's is low") reads as general. It fails at 2 of 4 Coleman stations.

RAN: verify_logs --jobs 2 on t72.py and rule_check.py: both OK. All §10 numbers checked against the log.

WHAT THE RESULT MAY CLAIM: P72c passes. On the frozen pooled set of 15, the inner frozen-stress, fixed-u_τ proxy (y⁺≤100) of the gated rule lies within the ZPG-referenced band at 13/15 stations, where the Principle lies below it at 12/15. Most of this comes from one DNS (Rkein, β 1.8–3.3).

WHAT IT MAY NOT CLAIM:
- "deficit removed" without the qualifier "inner proxy";
- any whole-layer, solver or C_f benefit (the reported estimate points the other way);
- removal on Coleman or at strong APG (2/4 each);
- support for the Bi cut-off or the jump;
- superiority over Kays–Crawford;
- that the rule run had a judged derivation or gate;
- the W magnitudes as converged numbers.

NOT CHECKED: W and KC on the subsampled grids (that would need new code, which I may not write). The D71 §8 W construction. Bi's δ/β conventions. Uncommitted runs. Coleman δ99.5 values at the included stations, beyond the printed exclusions.
