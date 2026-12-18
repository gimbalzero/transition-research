JUDGE REPORT  mode=DERIVATION  item=D83  commit=f15e59c (branch claude/d83-robust-marginality; freeze a1de1f3, bands 283c48f, claims 88cb9e4)
VERDICT: SOUND WITH LIMITS
E83.5 is correct and the sympy proof is right for the formulation that was frozen: static, constant multipliers, and an unknown feedback f whose gradient part is left free. "Exact, no assumption" overstates it, and the decisive run is a bookkeeping check, not a test.

DIFF 88cb9e4..f15e59c: only reports/turbmom_derivations.md changed (+6/-1). §1 adds the FGM arXiv:1807.07441 citation. §5 adds an "Existence" amendment: λ=(1,1,1) is always admissible, and "no positive threshold" is recorded as κ_S=0, outside the kill band. No code, band, grid or kill rule changed. `git log --all -- validation/turbmom_d83_robust*` shows only a1de1f3. No robust log exists on any branch, and the only operator outputs committed are for λ=(1,1,1) (validate.log). Nothing committed shows a κ_S being computed or seen. Uncommitted local runs cannot be checked from git.

WHAT I RAN: `tools/verify_logs.py` (1 job, nice 19) on turbmom_d83_exact.py and turbmom_d83_validate.py. Both OK at f15e59c. I did not run turbmom_d83_robust.py (it is unrun by design and has no log).

FINDINGS
 1. Pressure is not "exact, no assumption" (§4 table, last-but-one row; §0 "Plain statement"; constants draft entry "admissible multipliers … exact"). The q in E83.3 is free only because A83.1 lets f be any field that obeys the three constraints. The real f = −(u·∇)u has a gradient part fixed by u. My own argument goes further. For oblique fields, any (u,f) that satisfies only the summed lossless constraint can be moved into the componentwise class by f→f+∇q: two linear conditions on q, with u unchanged. So the componentwise information is lost in the feedback class itself, not only in the S-procedure. E83.5 is exact given A83.1+A83.2, and should be labelled that way.
 2. §8 bullet 1 puts the possible gap below κ_E down to S-procedure lossiness. By finding 1 the class equals the single-constraint class at every oblique k. Over a continuum of k, the true robust threshold then also tends to κ_E as α→0⁺ (D78 log: Φ at α/β 0.1 is 0.388010 against 0.389767 at 0). The text misstates where the gap could be.
 3. E83.2 says "the full lossless family", but the script only shows sufficiency (every constant S is lossless) plus one y-dependent counterexample. It does not show necessity. Forms with derivative weights, such as helicity ⟨curl u, f⟩, are not examined. Under D78's natural condition the helicity form appears to fail through the y=0 term q·ω_y. That is my own reasoning on paper, not shown in the entry. "Only global constant multipliers … forced" is proved only among pointwise algebraic weights.
 4. Wavenumber-dependent λ and handling k_x=0 separately are both excluded correctly. The constraints are single global sums, so there is one multiplier per constraint, and triads link k_x=0 to oblique modes. Projected-field constraints are correctly rejected (E83.5.6). The step from the certificate to "Λ maps V into V" (E83.5.1, including the boundary term λ₂vq with v=0 at both ends) checks out on paper. The claims file still marks that step as "paper".
 5. The existence amendment exists only in the text. In robust.py the fallback prints √(max Φ) wherever Nelder–Mead stops, and nothing defines "falls toward 0". The bisection is bounded to [0.1,1.5], so it would report 0.1 rather than 0 and break the 1e-4 agreement check. ratio() uses eigh(λ₁P, Σλ_iDiss_i), which assumes the weighted dissipation is positive definite. The individual Diss_i contain cross terms ⟨∂_ju_i, ν∂_iu_j⟩ and are not shown to be definite. All of this sits on the fallback path only, which runs only if F reports FALSIFIED.
 6. Blindness: P83 is D78's committed κ_E, as disclosed in §0. The kill (κ_E is outside [0.30,0.50]) follows from E83.5 together with D78's numbers before any run. With HOLDS, Part S reduces to recomputing validate.log.
 7. V stands. It reproduces D78 Φ 0.389767/0.318411 on three grids to within 1e-9, and κ_E 0.6243/0.5643 matches turbmom_d78_loglayer.log. The check partly repeats itself, since it calls the same D78 grid code, but it does confirm that the componentwise split sums correctly.
 8. E83.7 is correct: at k_x=0 the u-dissipation decouples under both L_ev0 and L_ev1, and the scale optimisation gives √λ₁. The k_x=0 outcome with no threshold is defined (κ_S=0, Kill).

IS THE RUN NEEDED: Not for the claim. It adds only the discrete null-space check (Part F) and K0. It may be run as bookkeeping, but it may not be reported as an experimental kill or a test of physics.

WHAT IT MAY CLAIM: within A78.1, A83.1 and A83.2 and the natural wall condition, a static constant-multiplier componentwise certificate gives κ_S=κ_E (0.6243/0.5643). Componentwise weights help only within single-direction invariant classes.
WHAT IT MAY NOT CLAIM: that the componentwise structure of the Navier–Stokes nonlinearity cannot fix κ; that E83.2 is the complete lossless family; a blind or experimental kill; that the true robust threshold lies below κ_E.

REQUIRED FIXES (text, before the claim is recorded)
 1. Relabel the pressure row and the constants-draft entry "exact given A83.1 (free gradient part of f)". Restate §0 to match.
 2. Correct §8 bullet 1 per finding 2.
 3. Change "full lossless family" in E83.2 to "the constant-matrix family" and list derivative-weighted forms as not examined.
 4. Either implement the existence clause and positive-definiteness check in robust.py before any run, or state that a FALSIFIED Part F stops the run and returns the entry to the judge.

NOT CHECKED: robust.py output (not run); prior-art report contents; FGM paper itself.

Files: /tmp/claude-0/s/755704392552/scratchpad/d83/reports/turbmom_derivations.md (line 14012 onward), /tmp/claude-0/s/755704392552/scratchpad/d83/validation/turbmom_d83_robust.py, /tmp/claude-0/s/755704392552/scratchpad/d83/validation/turbmom_d83_exact.py, /tmp/claude-0/s/755704392552/scratchpad/d83/reports/turbmom_ops/constants/drafts/d83_robust_marginality.json

VERDICT: SOUND WITH LIMITS (with required fixes 1–4 above)
