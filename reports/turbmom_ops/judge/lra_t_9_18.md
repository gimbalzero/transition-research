JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T.md 9.18  commit=bdd103b
VERDICT: UNSOUND
The conservation claim stands, and the repository already checks it numerically for operator memories. The realisability part does not stand: its central structural claim, that damping is A_k R_k and the Lyapunov form survives, is false for operator G_k. The code, the 9.0 text and fp58 all contradict it, and the gate consequence rests on it.

FINDINGS (most serious first)
 1. The damping is not A_k R_k (DERIV_LRA_T.md:1648-1649). The k-leg of the damping is built from the two-time correlation ⟨u_k(s)u_k(t)†⟩ = Q_k(τ)† = R_k G_k(τ)†. So the operator memory sits to the RIGHT of R_k: damp = Σ_t Γ_t R_k G_k(t)†. Evidence:
    - lra_t/transfer.py:112, the triad_ops docstring: "damp = sum_t Gam[t] R_k G_k(t)^dagger … out = M Q_k^dagger".
    - transfer.py:25-69, triad: `Ck = blocks(Qk[t].conj().T)`.
    - I re-derived this from the DIA one-time reduction, C(s,t) = C(s,s)G(t,s)†.
    With the h.c. this gives R ↦ Σ_t (Γ_t R G_t† + G_t R Γ_t†). That is exactly the YIK cross form that 9.0 (lines 450-452) says keeps R positive only inside the full two-time system. fp58 (fp58_lra_t_damping_spectrum.py:1-4, the MG kron construction) found growing directions in that same form on test tables. The form collapses to θΓR only when G_k = g P_k, which is A6. So the sentence "the Lyapunov form A R + R A^+ + F survives" is wrong, and so is the definition A_k = ∫ M G_k dτ (G on the wrong side; M is also never defined).
 2. The consequence for the gate is misstated (1653, 1659-1661). The entry says the operator triad "keeps conservation and loses the guarantee of F ≥ 0", as if F were the only loss. By finding 1, the damping operator also loses its Lyapunov structure, so F ≥ 0 would not be enough for R ≥ 0. The "if A6″ > 10%" branch has to state both losses.
 3. The reason given for F not being PSD is incomplete (1650-1651). The claim "F not PSD in general" is correct: ∫(G N + N G†) with N ≥ 0 is indefinite for a general G. But the stated mechanism assumes NN(Q_p(τ), Q_q(τ)) ≥ 0. With operator memories that is a two-time vertex correlation, which is neither PSD nor Hermitian at each τ. Two sources are left out of the argument.
 4. The scalar-memory comparison leaves out a premise (1652). "F = θ·NN ≥ 0 held automatically" holds only for θ ≥ 0. Under a⁵ that is not automatic: 9.17 at line 1543 makes it a per-iteration check.
 5. "EXACT, if implemented as stated" (1636) is exact only in the continuum. The identity holds for any third moment T shared by the three members. I checked how the code maps terms: for each member, noise ↔ G_k⊗Q_p⊗Q_q, and damping ↔ Q_k⊗G_p⊗Q_q + Q_k⊗Q_p⊗G_q through the x∈(p,q) loop in memory.py:94. That mapping is correct. fp49 already tests the identity with random non-scalar, τ-dependent operator tables (gop). I re-ran it with `tools/verify_logs.py`, result OK. Its residuals are -2.7e-3 at n24, 1.6e-5 at n32 and -1.1e-6 at n40, so on the discrete grid it is a resolution-dependent property. The entry does not cite that fp49 already covers operator G, and does not give this residual.
 6. A step is missing for shared T. T is only shared if all three members use the same τ quadrature. With G_m(τ) = G(φ_m; |m|τ) read from per-angle tables, each member's legs are interpolated at |m|τ, and interpolation differences between members break the shared T. The entry does not say this.
 7. The gate metric for Γ is ambiguous (1656, with 9.17 answers item 5). Under the operator triad, "Γ" is a set {Γ_t, G_t}, not one operator.
    - Reading A: compare Σ_t Γ_t R G_t† against θΓR.
    - Reading B: compare ∫Γ_t dτ.
    The two readings give different numbers.
 8. Not verified: the BKO93 attribution (1652), and the cost figure (1663-1664), which depends on NSTEP5 (not stated here).

WHAT THE RESULT MAY CLAIM: With one shared third moment built from operator memories, per-triad energy is conserved in the continuum and to grid accuracy on the wall grid (fp49 already tests this with operator tables). F is Hermitian and not PSD in general.
WHAT IT MAY NOT CLAIM: That the operator triad keeps the Lyapunov form, or that its only loss of realisability is F. That a realisable F alone would restore R ≥ 0. That conservation is exact on the discrete grid.
NOT CHECKED: fp58 and fp67 were not re-run (fp58 takes about 15 minutes, and neither is needed for the structural point). I did not check the BKO93 content or the size of the operator tables.
