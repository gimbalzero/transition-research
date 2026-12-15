# Judge report: DERIV_LRA_T 9.21 (with 9.21.8) and 9.22 (DERIVATION mode), commit 7475d71

Stored verbatim (2026-12-15).

```
JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.21 (with 9.21.8) and 9.22  commit=7475d71
VERDICT: SOUND WITH LIMITS
The C0 record is clean and reproduces, and conservation is properly cited. The 9.18 amendment, however, swaps two-time realisability for an equal-time positivity check while keeping the word "realisability". The reduced run table contradicts the step 5′ grid ruling. 9.22 makes no prediction, so nothing here can be frozen yet.

FINDINGS
 1. (Q2) The amendment narrows realisability without saying so. 9.21.1 (DERIV_LRA_T.md:1908) says realisability is a two-time property. 9.22.1 item 3 (:2241) then says "What matters is R ≥ 0 at the fixed point", and R1-R4 check only equal-time R and stability of 𝓛. In a⁸, Q_m = G_m R_m with LRA legs is not shown to be a PSD kernel. D1-D7 have no counterpart of C2b (the block-Toeplitz Gram check). The label "realisability checked" (:2228, :2323) therefore overstates what is checked; it should say "equal-time positivity checked". Also:
    - R1 (stability of 𝓛) does not imply R ≥ 0 for the cross form. It is a solvability test, not a realisability test.
    - The "precedent" (:2239) is weaker than claimed: a⁵ kept its Lyapunov form, so a θ ≥ 0 check was enough there. a⁸ has neither guarantee.
    - "No constructed candidate survives" (:2232) is overstated, since option 2 is unworked rather than ruled out, and the Decision itself names it as the fallback (:2218).
    - The amendment is labelled "proposed" and the old and new texts are quoted, so it is honest about being a change.
 2. (Q2) The R rules have gaps that allow different readings.
    - The "not PSD" threshold that triggers the Picard fallback, and the 5-iteration INVALID rule, is not given. Reading A is < 0; reading B is < −1e-8.
    - The normalisation of "max_j |R_j|" is not defined.
    - Nothing says what happens if ARPACK fails to converge.
    - The status of a run that stops at 80 iterations without reaching dr < 1e-5 is not covered by R1-R4.
    - What the rules do fix is falsifiable: R2′ is complete (below −1e-4 is INVALID, and a doubled NTAU must then meet R2), and D4 plants failures.
 3. (Q5) The run table reduction (:2375-2381) is not compatible with earlier rulings.
    - 9.12 step 5′ (:1795-1799) found n64 against n48 outside 2% (3.0%) and ruled that "no a⁵ number is read from a coarser grid". The fallback pair (n48, n64) re-admits n48, which the same bullet calls smoke-only with no κ.
    - "If it fails, n80 is added" does not say which pair then decides.
    - The C_s variation is run at n64, not at the deciding grid.
    - The window runs (rule 4, W) and the alternative start (uniqueness, 9.6) are dropped without recording what the result may then not claim.
    - Blindness itself holds: I found no κ of any a⁵ or a⁸ state in the git log, and the D checks print none.
 4. (Q7) There is no prediction. 9.22 ends in a plan and has no point forecast, band, prior or SEEN list. It cannot be frozen; a 9.20-form entry is still owed.
 5. (Q6) D1-D7 leave these untested before coding:
    - The operator-leg mapping of 𝓛 is not checked against fp89's "op" damping D = Σ Γ_t Q_k† on a real state. D2 is synthetic and D3 is scalar-only, and this is exactly the side and h.c. issue of judge 9.18 finding 1.
    - There is no two-time kernel PSD check (finding 1).
    - The gate S operator-S1 code is not in 9.22.6 and has no check.
    - The bit-identical resume is not among D1-D7.
 6. (Q4) A10 is declared as a ledger item (:2291-2299). I checked opmem.py:27-40: m enters the response only through S1, so A10 is indeed the only remaining scalar projection, given A2′. Gate S is weak:
    - one angle only;
    - on an n48 smoke whose convergence is not required, on a grid ruled not to decide;
    - no two-grid check;
    - no tolerance for the NSTEP5 500-against-1000 check.
 7. (Q3) Conservation is properly cited.
    - fp49 includes the advection phases and Q = G R, which matches A2′. I re-ran it under judge 9.18; it was OK.
    - fp89 phase 0 shows 3.5e-3 against 3.7e-3 (fp89_a5_n48h.log:12).
    - The residual is measured on one triad at n48 only. Nothing is measured on the n64 or n80 window grid, and D1 repeats n48.
 8. (Q1) C0 is in order.
    - The rule was committed in 739bca5 (14:49), the script in 5220a27 (14:50), and the log and outcome in 8eb555a (14:56).
    - I ran `tools/verify_logs.py --jobs 2 fp92_rmc_checks.py` and got OK.
    - The script implements the 9.21.5 formula and rule as written.
    - Two limits. C0 ran before the judge ruling that 9.21's own plan put first (:2192-2193). And a sketch-grade screen on a non-self-consistent B is cited as justification (ii) for amending a standing requirement (:2234). It may justify not coding a⁷; it is not a judged negative of the RMC.
 9. (Q7) "T-LRA is the exact fuller version of a⁵" and "stationary two-time LRA" hold only given A2′: the legs come from the FDT relation, not from their own correlation equation. The cost table is an estimate only (the matvec figure is about 2× low by my count) and is replaced by D7.

WHAT IT MAY CLAIM: The C0 screen of A8 failed at every angle (sketch grade). a⁸ is a conservative operator-triad closure whose equal-time positivity is checked by pre-registered rules. A10 is its only declared scalar projection.
WHAT IT MAY NOT CLAIM: That a⁸ is realisable, or that a pass is a pass of a realisable closure. That the RMC is refuted. That conservation is grid-converged on the deciding grids. That n48 can decide. Any prediction.
NOT CHECKED: BKO93 itself; the NOTES 05:10 and 05:55 evidence was read but not re-run; fp89 was not re-run (about 45 min per angle); the cost figures.
```

Note (coordinator): C0 was run before this ruling on the coordinator's instruction (a sketch screen with a committed rule), which is the departure that finding 8 records.
