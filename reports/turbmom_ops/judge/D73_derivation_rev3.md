# Judge report: D73 rev 3 (DERIVATION), commit 6d59ee186bc06c509d7744bde62ccd15c5c15bad

Stored verbatim.

```
JUDGE REPORT  mode=DERIVATION  item=D73 rev 3 (§11)  commit=6d59ee186bc06c509d7744bde62ccd15c5c15bad
VERDICT: SOUND WITH LIMITS
Findings 1–10 from the rev 2 report are answered. Phase B is still blind in Q. The station set and the β ≥ 1 filter were chosen after the Case B surface layout had been seen, and the new u_edge term rests on a ±1% δ₉₉ perturbation that nothing justifies.

RULING ON THE REV 2 FINDINGS
- F1, answered. I re-read `validation/turbmom_d70_coleman_layout.py`. It loads `read_crs.surface()`, and that dict does contain Cf (read_crs.py:11), but the script prints only x, d995, Rθ, Ue and dUe/dx for A/B/C, plus Λ = −(δ*/Ũe)dŨe/dx for Case C only. It prints no C_f, no β and no column or model quantity for Case B. The figures match the log: −0.0769 for B at x −4 (log line 20) and −0.0024 for A at x −4. Ran: `OMP/OPENBLAS/MKL_NUM_THREADS=1 .venv/bin/python tools/verify_logs.py --jobs 2 validation/turbmom_d70_coleman_layout.py`, result OK. The claim that this reproduces the original uncommitted print cannot be checked. The only support is the contemporaneous committed declaration at derivations.md:8205 (cd8419f).
- F2, answered: one-sided full difference at x −4.0, fixed in advance.
- F3, answered as restated: a bound only if the reference is monotone, and that is checked per station.
- F4, answered: u_ref is restored.
- F5, answered: §4 is marked superseded at :9578.
- F6, answered: H2 is mapped, no-coverage gives UNRESOLVED, and u_num(ref) is defined.
- F7, answered: assumptions.md row 93 again has "on the APG profiles tested" and "not general".
- F8, answered in form only (see new finding 1).
- F9, answered: each term is printed, b is not called a bound, and it is a sign-class assumption test.
- F10, answered: a25 is added.

NEW FINDINGS (most serious first)
1. **u_edge is too small for the job it is given (:9837–9839).** Moving δ₉₉ by ±1% has no stated basis. The difference it is meant to cover is in edge *velocity* (CRS Ũ_e vs U_Ω vs the datasets' own δ₉₉). Near the edge, U is nearly flat, so a 1% velocity offset moves the 0.99 crossing by far more than 1%. The committed δ₉₉.₅/δ₉₉-type gap is about 10% for a 0.5% velocity step. So the term does not cover the edge difference, and it narrows b toward H1/H2.
2. **Station choice and threshold came after the layout was seen.**
   - The print is declared at D70 rev 1 (cd8419f, 2026-12-15).
   - The stations −4.0…−2.0 and the β ≥ 1 filter were first frozen at 6c2c6c7 (D73 rev 1, 2026-12-16).
   - The layout shows where the gradient is strong, so it informed where β ≥ 1 is likely. It carries no Q, and picking strong-APG stations is where H1 should apply, so Q stays blind. It does mean station selection is not blind.
   - The committed log also shows δ₉₉.₅(−2.0) = 0.6515 against x_sep − x = 0.802. The −2.0 station was therefore foreseeably excluded by the 2δ rule, so the nominal set is in effect at most 4 stations for a minimum of 3. This is not declared.
3. **N0 absorbs a wide band.** No maximum b is set for a station to count as resolved; the only gate is u_num(W) > 2. A large u_stat, u_ref or u_match yields "N0 holds", which can mean "not resolvable" rather than "no excess".
4. **Provenance labels disagree.**
   - §11 and the log header say the print came from D70 rev 2. The committed D70 rev 1 §8 (:8205) already declares it, and §9 says D70 rev 3.
   - §11 cites "lines 20 and 5". The Case A figure −0.0024 is on log line 6; line 5 is x −5.0, −0.0012.
5. **Mismatched Re_θ basis.** u_ref uses Case B's U_∞-based Re_θ against ZPG Re_θ values that are effectively U_e-based, with Ũ_e of 0.77–0.85. This inflates u_ref by a definitional offset. It is declared but its size is not quantified (likely small).
6. **Minor items.**
   - check_crs.log:6 (data directory) gives Case B K and x_sep. It is not in the exposure list; its upstream K is the pressure-gradient layout only.
   - §10 sets β "as in §9", which is a superseded section. This is unambiguous but should be noted.

WHAT THE RESULT MAY CLAIM: Phase B is blind in Q, S_eq, l_P, region ΔU and C_f-based β on Case B. The Case B surface layout exposure is now committed and it reproduces. A sign class for ledger #93, as an assumption test on one developing layer.

WHAT IT MAY NOT CLAIM:
- that station selection was blind;
- that the edge-definition difference is covered by b (any H1 or H2 margin has to be reported per station alongside u_edge, which is stated to be a ±1% δ convention);
- that N0 means "no excess" at a station where b is dominated by u_stat, u_ref or u_match, rather than "not resolved";
- any magnitude prediction;
- any W-sign inference;
- any generality beyond Case B.

NOT CHECKED:
- every Case B quantity: δ₉₉ from the columns, β, C_f, Q (instructed not to);
- whether the uncommitted original print contained more than the script reproduces (cannot be checked);
- the size of the u_edge and Re_θ-basis effects (that would need new runs);
- remote branches.
Rev 3 changed no other validation script (`git show --stat 6d59ee1`), so Phase A was not re-run.

Files: /home/user/transition-research/reports/turbmom_derivations.md (§11 at :9813), /home/user/transition-research/validation/turbmom_d70_coleman_layout.py, /home/user/transition-research/validation/turbmom_d70_coleman_layout.log
```
