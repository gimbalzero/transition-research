# Judge report: D73 rev 3.1 delta (DERIVATION), commit 2866ec3248f96f446f1af34f0ecc18701232f92f

Stored verbatim.

```
JUDGE REPORT  mode=DERIVATION (narrow delta)  item=D73 rev 3.1 (§11.1)  commit=2866ec3248f96f446f1af34f0ecc18701232f92f
VERDICT: SOUND WITH LIMITS
Reason: the diff leaves β, the stations, the band formula and the outcome thresholds unchanged, and the provenance fixes reproduce. But the new N0 sentence reuses the word "resolved", which already has a defined meaning in the set rule. Read one way, it changes the outcome mapping. It is sound only under the reading that the §11.1 header asserts.

FINDINGS (most serious first)
1. The N0 "not resolved" rule creates a fork in the outcome mapping (derivations.md:9887–9888 against the set rule at :9862 and :9868, and the gate at :9707 and :9861).
   - "Resolved" is a defined term: the set rule counts "resolved β ≥ 1 stations, minimum 3".
   - Reading A: an N0 station whose b is dominated by u_stat, u_ref or u_match keeps its place in the count and only gets the label "not resolved". This is the faithful form of my finding 3 (a limit on what may be claimed). It matches the header at :9876, "no change to test, band or stations".
   - Reading B: such a station becomes UNRESOLVED and leaves both the denominator and the minimum of 3. That changes outcomes. Example with 3 stations (2 H1, 1 dominated N0): A gives "H1 holds" (2/3); B gives NO VERDICT. Example with 4 stations (2 H1, 2 dominated N0): A gives "Neither"; B gives NO VERDICT.
   - The text also does not say what the set-level "N0 holds" verdict reads when the N0 stations behind it are dominated.
   - Only Reading A is consistent with the declared "no change to test". A Phase B script that implements Reading B, or any other gate, is a change after the freeze.
   - "Dominated = largest single term" is a definite, implementable criterion. It sets no maximum b, so finding 3 is handled as a limit on claims, not as a fix.
2. The two-dataset u_match follows from §10/§11; it does not conflict with them. §10 (:9753–9759) defines the reference as the mean of the DNS and LES interpolants where both cover the Re_τ, and gives u_match only per dataset (:9836). If the monotone assumption holds, the interpolation error of a mean is at most the mean of the two errors, which is at most the larger. Taking the larger is therefore conservative and fills a gap left by the single u_match term in b (:9850) rather than adding a rule. It is acceptable before the run: `validation/turbmom_d73_phaseB.py` does not exist at 2866ec3 (`ls` gave no match). It does widen b, and so favours N0 slightly over "sum" or "mean" choices. It is disclosed.
3. The provenance changes reproduce, with one leftover. I ran `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python tools/verify_logs.py --jobs 2 validation/turbmom_d70_coleman_layout.py` and got OK at commit 2866ec3.
   - Log line 6 is A, x −4.0, −0.0024. Line 20 is B, x −4.0, −0.0769. Line 23 is B, −2.0, δ₉₉.₅ 0.6515.
   - check_crs.log line 6 gives x_sep −1.198, so x_sep − x = 0.802 < 2δ. The −2.0 exclusion is confirmed.
   - The D70 rev 1 §8 declaration is present in cd8419f (derivations.md:8203 at that commit).
   - The script change is to the docstring and the print label only. No computed quantity changed (diff checked).
   - Leftover: §9's exposure line (:9732–9733) still says the Case B layout was "printed at D70 rev 3". The rev 3.1 correction covers only "above and in the script header". This is minor and does not affect the test.
4. The other §11.1 items are declarations only. They implement my rev 3 findings 2, 5 and 6 as limits and change nothing in the test.

WHAT THE RESULT MAY CLAIM: the same as in the rev 3 report. Phase B is blind in Q, β and C_f on Case B. It is a sign-class assumption test of ledger #93 on one developing layer, with in effect at most 4 stations.

WHAT IT MAY NOT CLAIM: everything in the rev 3 report's list, plus:
- any reading of the N0 sentence other than Reading A (dominated N0 stations stay in the resolved count);
- that the two-dataset u_match was set before rev 3.1.

NOT CHECKED: any Case B Phase B quantity (instructed not to); remote branches; the parts of derivations.md outside the diff.

Files: /home/user/transition-research/reports/turbmom_derivations.md (§11.1 at :9876–9894), /home/user/transition-research/validation/turbmom_d70_coleman_layout.py, /home/user/transition-research/validation/turbmom_d70_coleman_layout.log
```
