JUDGE REPORT  mode=DERIVATION  item=D84 (rev3)  commit=ab0bd63 (branch claude/d84-kappa-impossibility; reviewed git diff d2ccdee..ab0bd63)

VERDICT: SOUND WITH LIMITS. The limits are the same as in rev2. Fixes 1, 2, 5 and 6 are applied in full. Fixes 3 and 4 are applied in §13 and in D84.T, but two older lines still say the opposite. The diff adds no new physics and does not touch §0.

WHAT I RAN AND READ
- `git diff d2ccdee ab0bd63`: 3 files changed.
  - `reports/turbmom_derivations.md`: the headline, the Outcome paragraph, 5 inline markers, and a new §13.
  - `reports/turbmom_ops/claims/D84.json`: coverage, E1c, T, DL, and a new DLc.
  - `reports/turbmom_ops/claims/index.md`, regenerated.
- No scripts or logs changed, so I did not re-run `verify_logs.py`. Rev2 had verified both D84 scripts.
- `nice -n 19 python3 tools/check_claims.py`: the D84 rows pass. The only 2 failures are the same D82 rows as in rev2, which have nothing to do with D84.
- §0 freeze body: no line in it changed. Only the title and the Outcome paragraph changed, and the Outcome is labelled as added.

FIX-BY-FIX
1. **Applied.**
   - The headline, the Outcome, D84.T and D84.E1c now put Rotta + IP F4 "at paper level only", next to F3a.
   - §13.1 says that wall-reflection members (Gibson–Launder) break E84.1c and are not covered.
2. **Applied.** "Superseded by §12/§13" markers are at E84.3, the §5 Theorem, the §5 W3 F3a sentence, the §5 table F4 limit-1 cell and §8 "What is proved".
3. **Applied in part.** §13.3 and the D84.E1c row say "log-layer realizability only". But the §5 table F4 limit-4 cell (derivations.md:14429) still reads "local algebraic", with no marker.
4. **Applied in part.** §13.4 and D84.T now attach the grid-converged interval to the σ*-fixed family. But the D84.W3 claim row (D84.json; index.md) is unchanged and still reads "also with sigma* scaled jointly; grids agree to 2e-4". A reader could take that as a grid check of the joint family, which §13.4 says does not exist.
5. **Applied.** D84.DL is now symbolic and limited to 1-D with no cross-diffusion. The consequences are a new paper row, D84.DLc, labelled `proof: paper`, `evidence` none.
6. **Applied.** "Undecided for SSG and TCL" is in the headline, the Outcome, §13.6 and D84.T.

SCOPE CHECK
Against the rev2 "may claim" list:
- No new statement goes beyond that list.
- (0,∞) still appears at derivations.md:14404-14405 and 14418, inside the Theorem block that now carries the superseded marker, and §12 fix 2 withdraws it. I do not count this as an overclaim.
- The "solved witnesses" for F1, F2 and F3b are W1-W3 and the logs, as in rev2.

REQUIRED FIXES (labels only; no re-judge needed if they are applied as stated)
1. Add a marker, or the words "log-layer state only", to the F4 limit-4 cell of the §5 table.
2. Make the D84.W3 claim row say that the joint σ*=σ family is one grid only (n 1000), with no near-wall diagnostics, and that the 2e-4 grid agreement belongs to the σ*-fixed family.
3. Second-opinion judge (fix 7): still open, and outside this scope.

WHAT THE RESULT MAY CLAIM: as in rev2. Under A84.1, the limits of L84 do not fix κ in F1, F2 and F3b; κ is solved and grid-converged over 0.29–0.49 (k-ω, σ* fixed) and 0.30–0.50 (S-A). The same holds for F3a and for Rotta + IP F4 without wall reflection, at paper level only.

WHAT IT MAY NOT CLAIM:
- a solved F4 member, or coverage of wall-reflection, SSG or TCL members;
- realizability under general strain;
- (0,∞) for wall-bounded solutions;
- a grid check of the joint family;
- any limit outside L84;
- novelty.

NOT CHECKED: re-running the scripts (unchanged since rev2); the literature sources (as in rev2); the second-opinion judge.

Files: /tmp/claude-0/s/755704392552/scratchpad/d84/reports/turbmom_derivations.md (D84 from line 14229, §13 at the end of the entry), /tmp/claude-0/s/755704392552/scratchpad/d84/reports/turbmom_ops/claims/D84.json

SOUND (with the rev2 limits), with required fixes 1-2 above.
