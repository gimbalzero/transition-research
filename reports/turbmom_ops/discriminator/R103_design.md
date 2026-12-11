# Discriminator DESIGN report: R103 (planner item r99-reverse), verbatim

DISCRIMINATOR REPORT  mode=DESIGN  commit=2648ce271282ba9d8c74d34bbe8219f87241c4af
CLAIM: In cpflow D7 plane Couette, the gain from removing the cap and the gain from changing the core length add up the same in either order.

Definitions (Λ_u is the undamped length, a = 2·LW7, w = clip((y/h−0.35)/0.10, 0, 1); for Couette W = h, so the cap is Λc = 2h):
- g(y) = [1 + (a·y/2)²]^(−1/2), so DEF = a·y·g
- m(y) = (1−w) + w·Λ_DNS/(a·y)
- R1 = a·y and R2 = a·y·m, both exact.

WHICH READING TESTS ADDITIVITY: reading (b), X_b: Λ_u = a·y·g·m. This completes a 2×2 factorial in which two fixed factors, g and m, are switched on in either order. Interaction I = (X_b − DEF) − (R2 − R1).
- Reading (a), X_a = (1−w)·a·y·g + w·Λ_DNS, does not test additivity. Its "core step" also removes the cap beyond 0.45, which is about 80% of the cap's cost: g is 0.84 at 0.45 and 0.57 at 1.0. That gives I ≈ +7 by construction. It only shows where the cap costs drag.
- The cap's own blend form gives a third construction, X_d: Λ_u = [(a·y·m)^(−2) + 2^(−2)]^(−1/2), i.e. the cap blended onto the R2 length. Here g is evaluated at the longer length, so it is a different factor. Use it as the blend-form diagnostic, not as the additivity test.
- X_b and X_d both run through the existing `oracle` callable with no code change.

RIVALS (why each fits the data seen so far):
- A, literally additive: R99's sum matched ORA − DEF.
- B, algebraic interaction only: with k fixed, the drag responds to ∫1/ν_t and ν_t ∝ Λ. A core change made inside the capped region is worth about 1/g more. In velocity units I is already 45% of the core share, so the (target/vel)² metric is not the main cause.
- C, k response: the nonlocal k changes with the order. Structurally small, because k ≈ CK7·τ in the constant-stress core; R99 found core k within 0.1% across runs.
- D, interaction through the blend form: the cap's cost grows with the length it caps.
- E, grid or solver artefact.
- F, Re: the interaction scales with Re.
- G, data source: the digitised Pirozzoli ε sets m and hence the size of I.

DISCRIMINATING RUNS (cpflow D7, n 800 and 1600, Pirozzoli 509 and 989, drag error % scored at n 1600):

| Rival | X_b 509 | X_b 989 | X_d 509 | X_d 989 |
|---|---|---|---|---|
| A (I = 0) | −12.70 | −11.55 | (not defined) | (not defined) |
| B (k-fixed) | −11.8 ±0.3 (I +0.88) | −10.6 ±0.3 (I +0.90) | −14.1 ±0.3 | −12.9 ±0.3 |
| C | departs from B by ≥0.6 | same | same | same |
| D | as B | as B | as B | as B |
| E | I changes between n 800 and 1600 by >0.1 (expected ≤0.01) | same | | |
| F | I(509) − I(989) >0.3 (B gives 0.02) | | | |

- X_d against X_b, rival D: X_d is the native blend, so its reverse core share is +1.8 against +4.2 for X_b. Under D the gap X_b − X_d is 2.36/2.21 ±0.4.
- What X_b separates: A from B by 0.9, which is 3 times the estimator's ±0.3. Solver noise is about 0.01 point, so the ±0.3 is uncertainty in my estimate only.
- X_b also separates C from B.
- Comparing 509 with 989 tests F.
- How I got the uncertainty: my k-fixed reduction reproduces DEF within 0.04/0.03 and R2 within 0.00; R99's earlier k-fixed estimates were within 0.3; the only unmeasured term in I is X_b.
- Optional, rival G: LM 501 (tabulated ε). Scaling B by its core share gives I ≈ +1.0 ±0.4.
- Dropped: HO 1975. B predicts I ≈ +0.3 there, which is inside the noise.
- Also dropped: X_c, an additive-increment reading (B predicts I +2.35; separates no rival beyond X_b); a shifted join (w enters both orders identically).

CONTROLS AND BASELINE:
- (i) Reproduce DEF, R1 and R2 within 0.1 point of the R99 log: −16.02/−7.15/−3.83 at 509 and −14.76/−6.43/−3.22 at 989.
- (ii) DEF run through the oracle path with Λ_u = a·y·g must match native DEF within 0.01 point. This checks the reading W = h, Λc = 2h and the D/½ factors.
- (iii) Channel 1000 DEF −0.00 (solver control).
- (iv) C_f within 2% between n 800 and 1600 for every run.
- State every number against DEF, the scorecard principle (−7.0/−6.3) and k-ω 2006 (−13.3/−12.5).
- Freeze the metric (drag error %) and factor (b) as "the core change". Additivity depends on the metric and on how the change is factored: in velocity units B already gives I = −0.16/−0.17. The parent sets the tolerance. Literal I = 0 is ruled out by the algebra alone if B holds.

RESIDUAL AMBIGUITY:
- No cpflow run separates "length" from "energy". ν_t,DNS fixes only the product √k·Λ.
- None of these runs says anything about the principle/sigma solver's cap.
- Rival G (source against Re) stays open between 509 and 1975 without a tabulated dataset at matched Re that also includes Re_τ ≈ 1000.
- What is learned is specific to cpflow's blend form with n = 2. Testing another cap form (min, or 'ls') would need new runs.

SEEN (data-only k-fixed reduction, scratchpad est.py, using R98.cases(), R1's nut/DNS ratios at 9 points and R1's velocity from the R99 log):
- Estimates at 509/989: DEF −15.98/−14.73; R2 −3.83/−3.22; X_b −11.78/−10.62; X_d −14.14/−12.93; X_a −5.61/−4.87; X_c −10.31/−9.21.
- In velocity units: cap −1.06/−1.06, core forward −0.36/−0.37, core reverse (b) −0.52/−0.54.
- g at y/h 0.45/0.7/1.0 is 0.841/0.707/0.573; m peaks at 1.35/1.36.
- Read: logs and write-ups of R99, R100, R101 and the R99 audit.

NOT CHECKED: no solver run; the LM 501 estimate is scaled, not computed; the 9-point interpolation of R1's nut/DNS ratio is the main error source in the estimates; the derivations file and the ledger text beyond its numbering were not read.

## Parent note (not part of the verbatim report)
The judge gate (judge/R103_gate.md finding 3) found an arithmetic slip above: the k-fixed X_b − X_d at 989 is
−10.62 − (−12.93) = 2.31, not 2.21; and B gives I(509) − I(989) = −0.02, not 0.02. R103.md uses the corrected values.
The SEEN script is committed as validation/turbmom_r103_kfixed_estimate.py.
