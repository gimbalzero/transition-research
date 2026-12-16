# Judge report: D76 rev 1 (DERIVATION), verbatim

JUDGE REPORT  mode=DERIVATION  item=D76 rev 1 (ruled as the version to freeze)  commit=ed6dba7 (base 10fb896; P76 text frozen at 268307e)
VERDICT: UNSOUND
The algebra (E0–E6) and the adverse gate are correct. P76, however, cannot yet decide anything: its band comes from the rule's own SEEN residuals with the measurement spread folded in. On the SEEN data, a constant shortening factor meets the same criterion. The rule's one input, y_m, can be defined in several ways, and the held-out stations are partly exposed.

FINDINGS (most serious first)
1. **P76 does not discriminate.**
   - P76b only tests against G ≡ 1, the Principle, which D41 (A28) has already shown fails in APG.
   - Using the committed residuals in turbmom_d76_outer_class.log, I applied the frozen rule (|R−G| ≤ 0.12 at all three heights) to the 9 Rkein stations with β ≥ 2.5.
     - A constant G = 0.82 passes 7 of 9 (78%), above the 70% threshold.
     - D76 passes 9 of 9.
   - The entry names no baseline at all: no constant factor, no Mellor/Clauser (A27), no Bi 2026.
2. **The band is calibrated, and its terms are merged** (§7 "Three uncertainties").
   - 0.12 is "the SEEN residual scatter (−0.11 to +0.09) plus 0.03, rounded down". That is a tolerance fitted to the rule's own SEEN fit, not derived from A76.1–A76.4.
   - The 70% and 50% thresholds have no stated basis.
   - The measurement spread is set to 0, and the ZPG reference spread is declared "inside the tolerance". So prediction and measurement are merged into one band.
3. **y_m has several readings.** Each changes G.
   - Rule (§4): maximum of the march's τ_bal over the owned region, up to Y = cδ. P76: maximum of the measured total stress over 0 < y ≤ δ. Screen: peak of −uv⁺.
   - §2 says "|τ_bal| peaks". §4 says "maximum of τ_bal" (signed).
   - When the inner and outer stress maxima compete (§9 admits this, and A76.4 exists because of it):
     - the global-maximum reading gives Φ_W ≈ 1;
     - the outer-peak reading gives Φ_W ≈ 1 − y_m/Y.
     - The ±0.01δ prediction uncertainty does not cover this jump, and the β_RC ≥ 1 stations are exactly where it can happen.
4. **The held-out cases are exposed.**
   - D75 §6.1 (in the SEEN list, "D65–D75") commits β_RC, H, Re_τ and C_f for DNS23 S4/S5 and DNS16/DNS22 S2.
   - The station rule (C_f > 0, β_RC ≥ 1, DNS16 excluded because S8 has C_f < 0) uses that table knowledge.
   - D75 §7 itself declares Gungor/Maciel "not clean held-out data for any Q-type test". The documentation figures show outer-scaled U and −uv: that is both the input y_m and, roughly, the outcome ℓ.
   - §7's heading "held-out data never opened by this project" and §8's "Not seen" overstate how blind the test is.
   - Ruling: the stations can serve as a partly exposed falsification test (a fail is informative). A pass may not be called blind or held-out.
5. **The placement is overstated.**
   - "The placement is not an assumption: E4 forces it" (§5; ledger #95). That is false. Φ on Y, i.e. H(y, ΦY − y), and other forms also satisfy L1 as y → 0.
   - The b+ placement was chosen after Φ_W on H had been screened (§6, order disclosed). It is a modelling choice and should be booked as an assumption.
6. **Requirements line 57.** Φ_W is not literally A28: l/δ = f(η, y_m/δ), not f(η). But §4's distinguishing argument ("a geometric form fed by a dynamic quantity") does not hold: D40's excluded c_eff = 1 + βv_E/u_m was the same kind of form. Ruling: the form is not excluded. The entry must say concretely how y_m avoids D40's failure.
7. **Defaults rule.** Neither revision says that Φ_W and the gate sit behind an option that is off by default.
8. **The ledger shows screen numbers as evidence.** Row #95's Evidence column carries "7 of 9 … against 0 of 9". It is labelled "not evidence", but it is still a screen number in a ledger evidence column.
9. **Minor points.**
   - E0's "τ̂ > 1 from the wall up to the outer layer" is presented inside an exact item but is an empirical statement.
   - E2b (b+ placement of Φ_M) and E1c are paper proofs only.
   - §11 assigns failures to A76.1, A76.2 or A76.3 by pattern; that mapping is not unique.
   - R11: no 2-D form exists (§9, §12).

VERIFIED AS CORRECT
- I re-ran the committed rev 1 script from repository root, with its inputs unchanged against main. Output is identical to the .log.
- E5 checked by hand: ∂τ/∂y = p′ + (a a_x/2)y², consistent.
- Gate sign: sigma.py:904 `dpdx = ue_n*(ue_n − ue_o)/dx` = U_e dU_e/dx = −p′. So "dpdx < 0" means adverse.
- ZPG and wall jet:
  - sigma.py:720 `pg = callable(U_hi)`, and dpdx = 0.0 otherwise.
  - The scorecard calls SG.march with a constant 1.0 (lines 425, 649) or 0.0 (line 520).
  - So these rows are identical by construction, and the "still owed" item is closed.
- Parallel rows: sigma.py:109, H returns a when b is inf, so Φ·∞ leaves them bit-identical (code read, not run).
- SEEN screen: it reads only turbmom_highre_wall_targets.log. No Gungor/Maciel file exists in the tree or the git history.

REQUIRED FIXES BEFORE ANY HELD-OUT DATA IS TOUCHED
- (a) Give one definition of y_m, applied identically in the rule and in P76, including a tie/double-peak rule. Propagate its effect into the prediction uncertainty.
- (b) Derive the tolerance and thresholds from stated assumptions, or label them as calibrated on Rkein. State the measurement spread separately from the prediction band.
- (c) Add at least one committed baseline on the same criterion: a constant factor and Mellor/Clauser. Make discrimination against it part of the verdict.
- (d) Retitle P76 as partly exposed and list the D75 §6.1 table values in the SEEN list.
- (e) Reword E4/#95 to book the placement as an assumption.
- (f) State the option and its default.
- (g) Give the concrete argument separating D76 from D40.

WHAT THE RESULT MAY CLAIM (after the fixes): an a-priori check of A76.1 and A76.3 on partly exposed DNS stations, where a fail refutes the form as tested.
WHAT IT MAY NOT CLAIM: blind, held-out, derived tolerance, or evidence for the bar (no march has been scored); anything about 2-D or separated rows, or relaxing APG.
NOT CHECKED: tools/verify_logs.py itself, which cannot run on another branch without a checkout (I re-ran the script directly instead); whether the scored "principle" closure uses SG.march for every ZPG row (bl.march paths exist at scorecard:419 and 641); the Gungor documentation; the Bi and Wei–Knopp texts.
