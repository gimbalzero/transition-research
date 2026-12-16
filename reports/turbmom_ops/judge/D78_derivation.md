JUDGE REPORT  mode=DERIVATION  item=D78  commit=601275c (branch claude/d78-marginal-stability; scripts and logs identical to b1b57fe, the only change is 11 lines in §10)
VERDICT: SOUND WITH LIMITS
The scoped negative holds, and every logged number reproduces exactly. Two problems need fixing before this goes in the ledger: the extremum's "B = ln κ/κ" comes from a family that was never declared (the declared Cess family gives a different value), and the M5 condition as frozen in §0 was never evaluated.

FINDINGS (most serious first)
 1. M5 was not evaluated as frozen, and its B value depends on the family chosen. §0 (line 11253) defines M5 as the M1–M4 neutral set plus the extremum, in family W1. The §5 M5 row cites E-k, which assumes "the neutral κ does not depend on A". The entry's own sensitivity numbers contradict that assumption for M1–M4: κ_m is 0.0119, 0.0133 and 0.0148 at A = 20, 25.4 and 30, and κ_E is 0.951, 0.974 and 0.995. In the channel the extremum is therefore a trade-off along the curve κ(A). No script computes it. The assumption holds only for M8. Also, E-k uses ν_T⁺ = 1 + κy⁺(1 − e^{−y⁺/A}), which is not W1. By my own quadrature of W1's inner limit (ν_T⁺ = ½ + ½√(1 + 4κ²y⁺²), the same form as Bof in turbmom_d78_channel.py), B(A→0) = (ln 4κ − 1)/κ. That gives −0.14 at κ 0.624 and −0.33 at κ 0.564, not −0.76 and −1.01. The conclusion that B lands far below 4.2–5.3 survives. The quoted value, and the 601275c sentence "inside the same Cess family … B at the extremum (ln κ/κ)", are wrong as written.
 2. §7 was not updated. §10 says Malkus's own construction and Sen & Veeravalli's operator were "added to 'not claimed' (§7)", but the "Not claimed" list in §7 (lines 11479–83) does not contain them. Neither does claims/D78.json.
 3. A sketch number is used as evidence. §7.4, "mis-orders the jets (S1)", rests on S1's round-jet value S 0.137 (SEEN, screen-grade), which D78 never recomputes. The M2 numbers for the plane jet and plane wake are computed with the stability line's sketch solver (`lines/stability/sketches/os_solver.py`), and D78's logs do not include that solver's validation.
 4. Overclaims in wording:
    - "No parallel free layer has an energy-neutral state" (header and §7.4): only planar layers were evaluated. The round jet was not.
    - "The log-layer value depends on nothing" (§5): it depends on the choice of operator (0.624 under L_ev0 against 0.564 under L_ev1, a 10% difference), on the natural wall condition, and on the limit ν→0.
    - Under goal.md, "constant-free" is true only in the sense of zero fitted constants. The operator, the criterion and the boundary condition are chosen structural choices and should be counted as such.
    - E-d's "any log-layer condition" holds for the Galilean-invariant growth-rate and energy criteria examined. A criterion that uses the wall frame (for example phase speed relative to the wall) is not covered.
 5. The modal search is coarse. sup over (α, β) is taken on α ∈ {0.3, 0.6, 1.0, 1.5, 2.5}, β ∈ {0, 1}, with local refinement. At Re_τ 2000, κ 0.010, the optimum sits at the refinement bound α 0.15. A narrow TS band between grid points would be missed. The N 220 check re-tests only the mode already found. So the 2000 bracket (0.005–0.010) and the "20–80×" and "falling with Re_τ" wording are not secured. Also, no sign is computed between κ 0.08 and 0.38 to exclude a second neutral member.
 6. Prior art is incomplete.
    - §10 omits items the report lists: Malkus 1979 (a defect law from stability), Iyer et al. 2019, Ierley & Malkus 1988.
    - Lessen 1978 is cited for A78.3, but what it computed for jets and wakes, which may overlap M2, is not stated.
    - The "added" claim for free-layer energy degeneracy is not checked against classical energy-stability theory for unbounded flows (I did not verify it either).
    - The "repeated" label for Reynolds & Tiederman rests on a relayed summary, not on the paper.
 7. Minor:
    - §0 mentions "Condition F2"; this should be M2.
    - §1 still says "prior-art check is pending".
    - E-c's absolute-instability exception ("reverse flow 15–20%") is a cited threshold placed under "exact".
    - The E-d sympy check covers the x-momentum operator only. I checked the scaling of the y and z momentum equations by hand: it holds.
    - The claims-file windows for Mmodal (0.005–0.03) and Menergy (0.7–1.2) are loose.
    - tools/verify_logs.py's absolute tolerance of 0.1 cannot detect changes in the modal κ values (about 0.013).

What I verified:
 - Steps checked by hand: E-b (δ|S| = 2e_xy gives the extra 2ν_t s_xy), E-g, E-h (P → ΔU, D ∝ ν/L), E-j, the scaling P/D = Φ/κ² in the log layer, and the ev1 terms in turbmom_d78_common.py.
 - Order of commits: §0 at 6d999b5 is unchanged at the head. Logs were committed at aa39f5c and ba9997b, before the comparison at 4113df4. The prior-art commit 767b6f9 entered the branch only at merge 4e50ca0, after §9, which matches §10's disclosure.
 - No constant was chosen by looking at data. A 25.4 is labelled as a fitted W1 value. The coincidence Φ ≈ 0.39 is disclosed and labelled as a would-be fit.
 - Reproduction: I extracted the commit (git archive) into the scratchpad and ran all six scripts with OMP_NUM_THREADS=1. exact, loglayer, freeshear, compare, channel (792 s) and channel2000 (351 s) are byte-identical to the committed logs apart from run time. I did not use verify_logs, because it creates git worktrees inside the repository; a byte-identical diff is the stricter check.
 - Two resolutions: log-layer Φ is identical at N 80/120/160 and H 200/400/800. The channel roots have P/D 1.0000 at both N, and the modal growth at the root is below 1e-4 at both N. Free shear agrees within 0.6% between N and a doubled domain. All within 2%.

REQUIRED FIXES
 1. Either evaluate M5 on M1–M4 in W1 along κ(A), or relabel the M5 row as M8-only. Give B at the extremum for W1 as (ln 4κ − 1)/κ, or state that ln κ/κ belongs to the undeclared family 1 + κy⁺(1 − e^{−y⁺/A}). Correct the 601275c sentence accordingly.
 2. Add Malkus's construction and Sen & Veeravalli's operator to §7 "Not claimed" and to claims/D78.json.
 3. Remove S1's round-jet number from evidence, or recompute it in the claim lane. Commit the validation of the sketch solver that the M2 numbers rely on, or mark those numbers screen-grade.
 4. Change "parallel free layer" to "planar parallel free layer". Replace "depends on nothing" with a list of the chosen operator, criterion and boundary condition, with their effect on κ.
 5. Qualify the Re_τ 2000 modal bracket and the "20–80×" and "falling" wording, or resolve them on a finer α grid.
 6. Bring §10 up to date with the omitted prior-art items. Fix the stale lines and "F2".

WHAT THE RESULT MAY CLAIM: Within L_mol, L_ev0 and L_ev1, linear and parallel, with the modal or energy criterion: B is invisible to growth-rate and energy conditions on a pure log layer (exact). Modal neutral members of W1 and W2′ at Re_τ 180–550 have κ of about 0.012–0.018 (TS boundary). Energy neutrality gives log-layer κ 0.624 or 0.564, with zero fitted constants and chosen structure, and 0.76–1.06 in the channel families. No energy-neutral state exists for the planar mixing layer (exact for any bounded viscosity), or for the planar jet and wake (numerical witness). WKB marginality is empty.
WHAT IT MAY NOT CLAIM: That marginal stability cannot set κ or B. A Malkus-extremum B of ln κ/κ in the Cess family. Anything about the round jet, pipe, Couette flow or boundary layer. Novelty over Reynolds & Tiederman, Lessen or classical energy theory. A modal κ at Re_τ 2000 beyond a coarse-grid bracket.
NOT CHECKED: The literature itself (no PDFs read). E-c's absolute-instability thresholds. The internals of os_solver.py. The paper scaling β^{−½} beyond the logged exponents.
