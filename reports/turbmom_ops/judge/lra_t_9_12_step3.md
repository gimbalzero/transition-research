# Judge report (verbatim): DERIVATION, DERIV_LRA_T 9.12 Step 3, commit 5e51ce4 (2026-12-15)

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.12 Step 3  commit=5e51ce4
VERDICT: UNSOUND (the problems can be fixed in text, but the gate changes enough that it needs a re-judge before any code is written)
Reason: the core contraction lemma is correct. But the gate's integration window does not cover the a‴ memory, the clip share does not limit how much the clip changes the quantity being gated, and one [EXACT] sentence is false, so a PASS could not be read as "A6 measured against a fuller version".

FINDINGS (most serious first; file DERIV_LRA_T.md unless stated)
 1. **The tau range 0-4 is too short at the gate state (L1071).** fp72 took tau up to 4 because g < 1e-3 by s = 3 at the a″ state (fp72_operator_memory_diag.py, the TAU comment). At the a‴ smoke state named at L1069, the g half-lives are 2.38-2.73 (fp67_smoke_coarse.log:72). So ∫₀⁴ cuts off a large part of both memories, and ∫₀⁴m/∫₀⁴g is not the memory time that 9.9 F5 gates or that θ uses.
 2. **The clip share does not protect the "fuller version" (L1062-1067, L1077).**
    - c is an unweighted trace ratio in whitened coordinates. Every direction counts equally, whatever its energy. The many strongly damped (G7, grid-scale) directions make |tr H_−| large, so c ≤ 0.2 can hold even when the clipped part dominates the slow dynamics that set m.
    - The Σ floor of 1e-10 allows whitening factors up to about 1e5. Low-variance directions can then dominate H.
    - Nothing links c to the change in ∫m, and the 0.2 threshold is twice the 10% gate tolerance.
    - The clip removes growth of the Hermitian part in the Σ-metric. That includes non-normal transient growth (shear tilting, lift-up), which 9.9 F2 (L786-787) names as "the content of A6". A PASS can therefore come from removing exactly the physics A6 is suspected of dropping.
 3. **The third [EXACT] bullet (L1051-1052) is partly false.** "P = identity where H ≤ 0" is true by definition. "The clip acts only on the directions that 9.10 and fp76 found growing" does not follow. fp74 and fp76 measured eigenvalues of the unwhitened generator at the a″ state, not the Σ-whitened numerical range at the a‴ state, and a stable non-normal Ā can have H_+ ≠ 0. The same applies to "removes exactly the lower-edge growth" (L1061): it is asserted, not shown. The m_clip = 9.10 equality also needs Σ to be full rank, because with the floor the generator is projected onto range(Σ). The bullet is also vacuous, since fp72 diverged at every angle.
 4. **The |m_clip| ≤ 1 claim is true, but its proof as written is incomplete (L1047-1049).** I re-derived it.
    - Eulerian frame: tr(Ŵρr̂) = tr(Σ^{1/2}ḠΣ^{1/2}) checks out.
    - Label frame: lag_from_eul (lra_t/driver.py:24-26) applies D on one side only, so D sits between non-commuting factors and Hölder does not apply directly. A polar-decomposition plus Hilbert-Schmidt Cauchy-Schwarz step gives |tr| ≤ ‖Ḡ‖ (trΣ · tr WR)^{1/2} ≤ tr WR.
    - The stated bound ‖Ḡ‖₂ trΣ needs R_k to lie in the solenoidal range. That is not stated or checked.
 5. **"Realisable" overclaims (title, L1024, FAIL branch L1078).** Pointwise contraction gives a PSD two-time covariance for each pair (0, τ) only. For a τ-dependent, non-semigroup generator it does not make the multi-time kernel PSD, which is BKO realisability. The FAIL branch would put "this operator memory in place of A6" without that property.
 6. **The outcome table has forks (L1075-1079).**
    - "Any angle that decides the verdict" is undefined.
    - The precedence between FAIL and INCONCLUSIVE is not stated: one angle can fail with c ≤ 0.2 while another has c > 0.2.
    - Case not covered: all angles within 10% and some c > 0.2.
    - The role of the half-lives (L1071) in the verdict is unstated.
    - "Void and repeated finer" (L1073) has no end point.
    - SHEARW is not fixed (fp72 supports 0 and 1).
    - Clip-then-average versus average-then-clip in the midpoint integrator is not specified. Both are contractive, but they give different numbers.
 7. **The convergence rule covers only the τ step (L1072).** It does not cover the Σ floor (1e-10) or the dropped-trace limit (1e-6), and both can move c and the response. m_clip(0) = trΣ/tr WR < 1 after truncation, and this is not declared.
 8. **Blindness.** The gate has not been run, and fp72 has never been run at the smoke state. The prior (60/40 FAIL) is written down (L1081). On these points it is acceptable. The new threshold 0.2 and the INCONCLUSIVE branch are additions to the 9.9 F5 gate, which the owner says still stands (L806-812). They must be labelled as additions, not as the F5 gate.
 9. **The closure declarations are honest:** P-τ (extending BKO93 from a Markovian η to a memory-dependent generator), the Eulerian-frame clip and the edge treatment. The claim that the label-frame phase breaks solenoidality is correct (∂_y acting on D gives i c U′ τ).

WHAT THE RESULT MAY CLAIM (once fixed): the memory-time ratio of a contraction-clipped operator response against g at one a‴ smoke state, with c reported.
WHAT IT MAY NOT CLAIM: that the 9.9 F5 gate is met; a measurement of A6 against the LRA operator closure; realisability; that the clip removed only edge growth.
NOT CHECKED: whether R_k in smoke_a3_coarse.npz is solenoidal; whether any H_+ is nonzero at that state (no script exists, nothing run); I did not run verify_logs on fp72/fp74/fp76; BKO93 appendices.

Files: /home/user/transition-research/reports/turbmom_ops/first_principles/DERIV_LRA_T.md, .../fp72_operator_memory_diag.py, .../fp67_smoke_coarse.log, .../lra_t/driver.py
