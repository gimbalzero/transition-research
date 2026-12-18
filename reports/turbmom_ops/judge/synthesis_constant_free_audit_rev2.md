JUDGE REPORT  mode=AUDIT  item=synthesis rev1  commit=a3ee61d
VERDICT: UPHELD WITH LIMITS
All nine fixes are applied and no judged scope is exceeded. Revision 1 does add one new factual overstatement and one internal inconsistency, and both need a text fix.

WHAT I RAN: `git diff ba84eb4 a3ee61d` on the synthesis. I checked it against the MAY/MAY NOT sections of judge/D82_derivation_rev2.md:26-28, D83_derivation_rev1.md:21-22, D84_second_opinion.md:15,19-20, D84_derivation_rev3.md:35 and D81_derivation_rev13.md:27-34. I also checked derivations.md §10.5 (13586-13587) and §10.7 (14670-14690), and commit dae7c85. I confirmed that every judge file cited in Sources exists at a3ee61d.

FIXES (previous numbering)
 1. Applied. Reading 3 now says "Given A83.1 (free gradient part of the feedback) and A83.2". The pressure-exact wording is gone.
 2. Applied:
    - Reading 1 is restricted to the families D84 allows, with SSG/TCL undecided and paper level marked.
    - "Not the ones κ depends on" is corrected: in k-ω, κ also depends on α, β and β*.
    - The lead is hedged, and the section says it is "not part of any judged claim".
 3. Applied. Reading 2 says "constant-coefficient closures only" and that state-dependent coefficients are outside every judged scope. The same limit is in the D80 "may not" cell and in the open section.
 4. Applied. Reading 4 is labelled screen-grade and not evidence. "Fact" and the future-route advice are gone. "Two to three times the batch SE" matches the entry text (derivations.md:14686).
 5. Applied:
    - S1 and "five numbers" are marked as unjudged §12 text, with S1 cited as D79 E7.
    - The Baumert equivalence is marked as a reading.
    - The high-Re limit is added, matching D82_rev2:28.
 6. Applied. The row has σ* fixed, reduced tests, joint σ*=σ on one grid only, fine-grid wall diagnostics and one decay integration (second opinion finding 5; D84_rev3:32). It also says that non-identification does not exclude a parameter-free member. The open section says whether L84 fixes κ is open.
 7. Applied. The question is now drag error, and the D80 "may not" cell lists all the missing items.
 8. Applied. "None certified inside by more than U" is added, the channel NO VERDICT is mentioned, and rev11-13 are cited.
 9. Applied. The scope sentence is removed.
 The D83 row now quotes the judge's MAY CLAIM text verbatim, and the oblique-wavenumber collapse is correctly attributed to the judge.

NEW FINDINGS
 1. "Since fixed as an option" (D81 paragraph, channel bullet) is new and overstated. Commit dae7c85 adds `hz_row`. Its check validation/turbmom_flow3d_hz_fix_check.log removes the clips (check 1 PASS), but realizability (check 2) and 1% time accuracy (check 3) both FAIL. No channel job has been rerun with it, and no judge has reviewed it.
 2. In the open section, the first bullet asks whether "the limits listed in L84" fix κ. It then says the question "includes wall blocking, rapid distortion of inhomogeneous shear and flux realizability, which D84 lists as not covered". Limits that L84 does not cover cannot be part of whether L84's limits fix κ. Two different open questions are merged into one.

WHAT IT MAY CLAIM: a scoped index of the judged claims of D80, D82, D83 and D84 (D84 at the second-opinion scope), with D81 as screen-grade only. The readings are hedged interpretations, not judged claims.
WHAT IT MAY NOT CLAIM: that the channel clip defect is fixed; any general statement about one-point closures; anything about state-dependent coefficients.

REQUIRED FIXES (text only)
 1. Replace "since fixed as an option" with a statement that the hz_row option (dae7c85) removes the clips but fails its realizability and time-accuracy checks, and that the channel has not been rerun.
 2. Split the first open bullet into two: (a) whether L84's own limits, satisfied jointly, fix κ; (b) whether the limits D84 lists as not covered fix κ.

NOT CHECKED: I did not run verify_logs, because the synthesis has no scripts of its own. I did not re-read D80, D82 rev1 or the D84 rev1/rev2 judge files beyond what my earlier audit covered. I did not read the scout charters.

Files: /home/user/transition-research/reports/turbmom_ops/synthesis_constant_free_closures.md, /home/user/transition-research/validation/turbmom_flow3d_hz_fix_check.log
