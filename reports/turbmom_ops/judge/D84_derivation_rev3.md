JUDGE REPORT  mode=DERIVATION  item=D84 (rev2)  commit=d2ccdee (branch claude/d84-kappa-impossibility; reviewed git diff 0c8ee8b..d2ccdee and 7111cd4..d2ccdee)

VERDICT: SOUND WITH LIMITS
Fixes 1 to 7 are applied, and the proof steps are unchanged and correct. But the amended claim still puts F4 next to the solved families when its status is the same as F3a's. Sections 3, 5 and 8 also still carry superseded statements without a marker.

WHAT I RAN AND READ
- `nice -n 19`, `OMP_NUM_THREADS=1`, `verify_logs.py --jobs 1` on both D84 scripts: both OK (4 s).
- `check_claims.py`: the D84 rows pass. The only failures are two D82 rows, which are unrelated.
- The diff 7111cd4..d2ccdee: the §0 body is untouched. Only the title and the "Outcome" paragraph, which was labelled as added, changed.

FIX-BY-FIX
1. **Applied.** The title and outcome line are correct, and the old title is quoted.
2. **Applied.** "(0,∞)" is now a log-layer statement only, and the wall-bounded intervals 0.29–0.49 and 0.30–0.50 match the logs (0.2883–0.4853; 0.30–0.50).
3. **Applied in part.** The restriction to Rotta + IP is made and the joint-carrying rule is dated.
   - SSG, a member of F4 as frozen (§0 line 26 of the entry), is dropped silently.
   - See findings 1 and 3.
4. **Applied. DL is not a tautology.** The script builds the residual of k(x/√λ,t) with the coefficients scaled, differentiates it in x, and subtracts the original residual evaluated at x/√λ. This is a real chain-rule check: a wrong power of λ (σ/λ against σλ) would leave a nonzero term. I verified the scaling by hand.
   - It is checked in 1-D only, with no production term and no cross-diffusion term.
   - The "therefore only ratios" consequence is paper reasoning, but `D84.DL` labels the whole statement exact/symbolic.
   - The "not covered" reasons for Hunt–Graham blocking, inhomogeneous-shear RDT and flux realizability are each stated and labelled.
5. **Applied.** F3 limit 4 is shear-only, and the F3a mapping is corrected.
6. **Applied.** The three tautological lines are removed from the script, the log and the claims file.
7. **Applied.** RNG gives 0.3707, which I confirmed by hand from the stated constants, and the constants are labelled recalled. My own recollection is that the 1986 value of C_μ is 0.0837 (the 1992 value is 0.0845); either gives 0.370–0.371. Baumert is placed in F3b.

FINDINGS (most serious first)
1. **F4 is overstated relative to F3a.** No Rotta + IP member that carries limit 1 has been solved or exhibited: §12 says "limit 1 by the order argument E84.4 only … not built".
   - Worse, the standard IP wall treatment (Gibson–Launder wall reflection, which I cite from memory) uses ℓ/y = k^{3/2}/(εy). In the log layer this equals κ k⁺^{3/2}, so the log-layer stress state then depends on κ, and through κ on c_e. E84.1c ("does not depend on c_e") and E84.2 then fail for those members.
   - Yet the headline (line 14229) and the outcome line (§0 Outcome) list F4 with F1, F2 and F3b, and only F3a is marked "paper level only".
2. **Stale text that contradicts §12 has no inline marker:**
   - E84.3, "shown by differentiation": those lines are now removed.
   - The §5 Theorem, "families F2, F3a, F3b, F4 … κ covers (0,∞)".
   - The §5 W3 bullet, "σ becomes its ε-diffusion coefficient".
   - The §5 table, F4 limit 1 "yes".
   - §8, "What is proved … do not fix κ in M84".
   A reader who quotes §5 or §8 gets the rev1 overclaim.
3. **F4 limit 4 is treated differently from F3.** The F4 entry rests on one log-layer state (uv² < uu·vv), yet it is called "local algebraic", and it is not marked shear-only the way F3 is.
4. **The joint family σ* = σ is solved on n1000 only.** There is no second grid and no near-wall exponents or realizability. §12 says "the family is amended accordingly", but "grid-converged 0.29–0.49" belongs to the family with σ* fixed. Both families satisfy L84, so this is a labelling issue, not a hole in the proof.
5. **The `D84.DL` claim mixes kinds.** It puts the symbolic invariance and the paper consequence (fronts, patch invariants) in one exact/symbolic row. The ν→0 premise also excludes the R_t→0 edge of a front, where the damping functions act.

WHAT THE RESULT MAY CLAIM: the limits of L84 do not fix κ in F1, F2 and F3b, under A84.1, with κ solved and grid-converged over 0.29–0.49 (k-ω) and 0.30–0.50 (S-A). It may claim F3a and Rotta + IP F4 (without wall reflection) at paper level, conditional on a member that carries the stated limits together.

WHAT IT MAY NOT CLAIM:
- a solved or exhibited F4 member;
- the F4 result for wall-reflection, SSG or TCL members;
- general-strain realizability for F3 or F4;
- (0,∞) for wall-bounded solutions;
- any limit outside L84;
- novelty for the identities.

NOT CHECKED: Cazalbou, Kok, Paullay, Hunt–Graham, Gibson–Launder, Chien, Yakhot–Orszag and Oberlack (no sources read); DL in 3-D or with cross-diffusion; the second-opinion judge (fix 8, the coordinator's).

Files: /tmp/claude-0/s/755704392552/scratchpad/d84/reports/turbmom_derivations.md (D84 from line 14229, §12 from about line 14556), /tmp/claude-0/s/755704392552/scratchpad/d84/validation/turbmom_d84_kappa_exact.py, /tmp/claude-0/s/755704392552/scratchpad/d84/validation/turbmom_d84_kappa_numeric.py, /tmp/claude-0/s/755704392552/scratchpad/d84/reports/turbmom_ops/claims/D84.json

SOUND, with limits: the derivation itself is sound, and the fixes below are about wording and labels. They are required before D84 is cited.

REQUIRED FIXES
1. Put F4 (Rotta + IP) at paper level alongside F3a in the headline, the outcome line and D84.T. State that wall-reflection members break E84.1c and are not covered.
2. Add inline "superseded by §12" markers at E84.3 ("shown by differentiation"), the §5 Theorem, the §5 W3 F3a sentence, the §5 table F4 limit-1 cell and §8 "What is proved".
3. Mark F4 limit 4 as log-layer state only.
4. Say that the grid-converged interval belongs to the family with σ* fixed, or run the joint family on both grids with the same diagnostics.
5. Split D84.DL into a symbolic row (1-D, no cross-diffusion) and a paper row (the consequences).
6. State that C84 is undecided for SSG and TCL members of F4.
7. Obtain the second-opinion judge (fix 8, open).
ab0bd63 claims index: D84 rev2
9694161 D84 §13: judge rev2 fixes 1-6 (F4 at paper level, wall-reflection not covered, SSG/TCL undecided; superseded markers; F4 limit 4 log-layer only; converged interval is the sigma*-fixed family; DL split)
d2ccdee D84 claims: drop removed tautological evidence lines
 reports/turbmom_derivations.md      | 42 ++++++++++++++++++++++++++++++-------
 reports/turbmom_ops/claims/D84.json | 14 +++++++++----
 reports/turbmom_ops/claims/index.md |  9 ++++----
 3 files changed, 49 insertions(+), 16 deletions(-)
