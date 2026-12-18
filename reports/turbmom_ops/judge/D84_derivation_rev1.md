JUDGE REPORT  mode=DERIVATION  item=D84  commit=0c8ee8b (branch claude/d84-kappa-impossibility; §0 frozen at 7111cd4; I also reviewed 355b594..0c8ee8b)

VERDICT: SOUND WITH LIMITS

The core algebra is correct and reproduces: κ depends on the length-scale diffusion coefficient, and the homogeneous and wall-viscous limits in L84 never reach that coefficient. But the stated claims go further than the work shows in four places: the title implies L84 is complete, "κ covers (0,∞)" is not shown, F4 is called non-empty without a witness, and W3 is called a full witness when it is not.

WHAT I RAN AND READ
- `verify_logs.py --jobs 1` on both D84 scripts at 0c8ee8b: OK, OK (5 s, 1 core, nice 19).
- `check_claims.py`: the D84 row is consistent.
- `git diff 7111cd4 0c8ee8b`: in §0, only the status line changed, plus an "Outcome" paragraph that is labelled as added.
- I re-derived by hand:
  - the F3a, F3b and F4 log-layer identities, including the Daly–Harlow result κ² = (C_ε2−C_ε1)/(c_e k⁺² v²⁺);
  - the near-wall orders;
  - RNG 1986 κ ≈ 0.370.

RULINGS ON YOUR SIX QUESTIONS
1. **Class.** M84 is tight enough, and the claim is not circular, but its content sits almost entirely in the choice of L84. Because L84 holds only homogeneous and wall-viscous statements, the theorem follows in a few lines from E84.2, which is textbook (N0).
   - Non-vacuity is shown for F1, F2 and F3b (W2, W3).
   - It is not shown for F4 under the frozen outcome rule. Some F4 members (TCL) carry limit 5, so F4 needs one member that carries limits 1–5 at the same time. TCL is cited "from memory" (§5 table; claims D84.json "missing").
   - The outcome rule handles limits that no member can carry. It does not handle limits that are each carried by some member but cannot all hold together.
2. **Limits.** I found no omitted exact limit that reaches the absolute level of the diffusion coefficients. But completeness is argued only for fronts, and that argument is prose in §8, not a lemma:
   - It is a dilation argument: in a shear-free, high-Re flow with no wall, scaling every diffusion coefficient by λ is the same as x → √λ x.
   - Stated properly, it would cover front propagation (Cazalbou/Spalart/Kok/Paullay), the decay of a turbulent patch with any invariant integral, and the conservation properties of divergence-form diffusion, because any condition of these kinds sees only ratios of diffusion coefficients.
   - No script checks it, and the Cazalbou conditions are quoted from memory.
   - Not addressed at all: limits for inhomogeneous flows with shear or a wall, such as RDT blocking (Hunt–Graham) and RDT of inhomogeneous shear, and realizability of triple-correlation fluxes. The last needs fourth moments, so these models cannot carry it exactly. Each needs a stated reason, or an explicit "not covered".
3. **Near-wall orders.** Correct. σ_ε first appears at absolute order y² of the ε balance (sympy prints the lowest power), and the σ term in k-ω at relative order y⁴. One caveat: L84 limit 1 constrains exponents and identities only. The wall coefficients (a₂, ε_w) do change with σ; that is harmless but should be said. A84.1 is declared.
4. **Witnesses.**
   - W3 and W2 reproduce: κ runs 0.288–0.485 (W3) and 0.30–0.50 (W2); the grids agree within 0.015%; fit against formula is within 0.54%; the near-wall exponent spread is below 1e-4; the final-period exponent is 2.5000.
   - The near-wall exponents are partly imposed by setting ω = 6/(β_w y²) at node 1.
   - W3 does not carry limit 4 in general strain: it has no C_μ limiter, yet the table marks limit 4 "yes" for F3.
   - "By ε = β*kω … σ becomes its ε-diffusion coefficient" is incomplete. The mapped model has cross-diffusion terms that carry σ and σ*, so it is not a standard F3a (JL/Chien) member, and F3a has no witness of its own.
5. **RNG and Baumert.** Correctly scoped. RNG takes its constants from an approximate theory, not from L84, and E84.1 still applies to it. Two problems:
   - §11 states that "κ ≈ 0.372 … is the identity" as fact; the prior-art report marks it unverified. My arithmetic (0.370) is consistent with it.
   - §11 does not say whether Baumert's model lies in M84.
6. **Amendment after the freeze (§11).** Acceptable. It is dated and narrows the scope; it does not touch M84, L84 or C84. RNG never contradicted C84 as frozen.

FURTHER FINDINGS
- Three "symbolic" checks are tautologies: "KE/KW homogeneous system d/dσ: 0" and "RS near-wall order … power: 0" differentiate, or take powers of, expressions that were written without σ, or with the answer built in (`exact.py` lines on hom_sys, KW homogeneous, RS Daly–Harlow). The KW homogeneous expression is also physically malformed.
- The impossibility claim still needs a second-opinion judge from another model family (CLAUDE.md); it has not been done.

WHAT IT MAY CLAIM: the limits listed in L84 do not fix κ in F1, F2, F3b and Rotta+IP F4 members, under A84.1. Along the scaled family κ varies over an open interval, solved and grid-converged for 0.29–0.49 (k-ω) and 0.30–0.50 (S-A).

WHAT IT MAY NOT CLAIM:
- that the "exact limits such a model can carry" leave κ free (the title);
- that κ covers (0,∞);
- the F4 result for members that carry limit 5;
- that a solved F3a member exists;
- that W3 satisfies limit 4 in general;
- novelty for the identities.

REQUIRED FIXES
1. Retitle the entry, and reword the outcome line, to "the limits of L84".
2. Restrict "(0,∞)" to the interval actually shown, or prove that solutions exist for every λ.
3. F4: build or cite (read) a member that carries limits 1–5 together, or restrict the F4 claim to IP members. Add joint incompatibility of limits to the outcome rule, as an amendment.
4. Promote the dilation argument to a stated lemma with its premises (no mean shear, ν negligible, no wall) and check it symbolically. Then give a reason, or "not covered", for RDT of inhomogeneous or blocked flow, flux realizability, and patch invariants.
5. Fix the W3 claims: either add a σ-free realizability limiter or mark limit 4 as shear-only; correct the F3a-mapping sentence.
6. Relabel the tautological sympy lines as structural (paper) in the claims file.
7. Mark the RNG identity in §11 as unverified, or check it in the script; say whether Baumert's model is in M84.
8. Obtain the second-opinion judge.

NOT CHECKED: the content of Cazalbou 1994, Kok 2000, Paullay, Hunt–Graham, Oberlack and TCL (no sources read); A84.1 for general damping functions.

Files: /tmp/claude-0/s/755704392552/scratchpad/d84/reports/turbmom_derivations.md (D84 section from line 14229), /tmp/claude-0/s/755704392552/scratchpad/d84/validation/turbmom_d84_kappa_exact.py, /tmp/claude-0/s/755704392552/scratchpad/d84/validation/turbmom_d84_kappa_numeric.py, /tmp/claude-0/s/755704392552/scratchpad/d84/reports/turbmom_ops/claims/D84.json
