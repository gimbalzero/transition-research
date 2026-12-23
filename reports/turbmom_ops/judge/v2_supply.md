JUDGE REPORT  mode=DERIVATION  item=V2 supply  commit=9b1e740
VERDICT: UNSOUND as written. The S-A result is wrong. The ω and ε non-existence results are right.
The three scripts replay exactly.

FINDINGS
1. **decides: S-A (Q4, `squareroot.py`; section 10 table).**
   - Q4 sets S̃ = S + ν̃/(κd)². Far from viscosity fv2 → 0, so S̃ = S (`src/turbmom/b1d.py:304-316`). With Q4's form, S-A's own log law leaves a residual of 0.806. With S̃ = S it is 0.
   - Corrected, an exact d^0.5 layer still fails, but only just: destruction reaches at most 6.495 against diffusion 6.599.
   - The limit is then U ~ d^0.510, not d^1. d^1 is also inconsistent in itself: it needs S d²/ν̃ constant, but gives ~d.
   - This supports Coleman's sentence for S-A.

2. **Numerical decider.** I solved the full gap, stress zero at one smooth wall, viscosity included, H = 10² to 10⁶ in ν/u_p. The 400 and 800 cell grids agree to about 0.005 in exponent for H ≥ 10³. Values at H = 10⁶:

| y/H | S-A exponent | S-A dU/d√y | k-ω 2006 exponent | k-ω dU/d√y |
|---|---|---|---|---|
| 0.001 | 0.546 | 3.29 | 0.754 | 0.46 |
| 0.01 | 0.556 | 3.70 | 0.772 | 0.84 |
| 0.1 | 0.602 | 4.31 | 0.993 | 1.85 |
| 0.2 | 0.891 | 4.98 | 1.234 | 2.81 |

   - S-A looks like a square root with a drifting slope.
   - k-ω never does. Its 0.75 appears only below about 1% of the gap, and only for long layers (H ≥ 10⁴).

3. **decides: "k·l: yes; one set gives both laws" is existence and positivity only.**
   - For Q2's constants I linearised about the solution. Exponents: +4.39, −1.96, −3.44, −7.49. A layer with two conditions at each end needs two of each sign, so this one is not generically approached.
   - Solved over four decades, it leaves the square root over most of the range even with exact end values. A 2% change at the outer end removes it or gives no steady solution.
   - The wall term is folded into a constant c2. A term depending on l/d differs between the two layers.
   - Tested for this one set only.

4. **Rederived and correct:** Condition R, for constant coefficients and gradient diffusion of ψ.
   - ω: diffusion is zero, so P/ε = c2/c1 > 1, while the k equation needs < 1. This doesn't depend on s_k.
   - ε: too weak by 5.6 (k-ε) and 5.0 (elliptic).
   - 0.746 and 0.736 are correct supply-only exponents.

5. **minor: constants.** S-A, k-ω 2006, the inner ω set (5/9, 0.075, 0.5) and elliptic (1.83, 1.15) match the repository. I did not find k-ε or k·l constants there.

6. **Version 1: right.** 1.5 − p = 0.861. A frictionless wall owns nothing (`version1_statement.md:52`). Only p acts there, and 0.5 needs p = 1. That p = 1 spoils the channel is asserted, not shown (limits).

7. **Shear-free exponents.**
   - 1.34, 2.49 and 15.75 are right. SST's comes from a near-cancellation, so it is very sensitive to constants.
   - **limits:** S-A's 0.62 is not a decay exponent. ν̃ ~ y^0.381 carries viscosity toward the plane, so its source is at infinity. Remove the row.
   - Condition S's range 1 to 1.5 rests on a search summary and can't yet serve as a criterion.

8. **limits: novelty.** Huang & Bradshaw 1995 (abstract read) already show that ε fails and prefer ω in pressure gradients, for the law of the wall, using a general k-ε length-scale variable. Catris & Aupoix 1999/2000 (1999 abstract) give general constraints on the length-scale equation "whatever the pressure gradient". Treat Condition R as probably known.

WHAT IT MAY CLAIM:
- ω and ε equations of this form have no exact square-root layer.
- k-ω 2006 tends to d^0.75 in a long layer.
- S-A has no exact one but comes very close.
- Version 1 gives d^0.86.

WHAT IT MAY NOT CLAIM:
- S-A gives d^1, or fails Stratford's form in practice.
- Coleman is refuted for S-A. For k-ω, the conflict stands only if the sentence means solutions, not scaling.
- k·l equations deliver both laws.
- Anything about row scores, or novelty.

NOT CHECKED: the texts of Coleman, Huang & Bradshaw, Catris & Aupoix and Briggs; numerical layers for SST, k-ε and the stress models; the measured square-root slope; stability for other k·l constants; law L beyond its replay.

My solvers were temporary and are deleted, so findings 2 and 3 need a committed script before they are cited. My worktree is removed.
