# Judge report: D86 amendments §12-§13

JUDGE REPORT  mode=DERIVATION  item=D86 (§12, §13)  commit=726c6869
VERDICT: SOUND WITH LIMITS
P86b″ follows from the closure's own similarity problem, computed by a spatial solver that is independent of the referee's code. P86c′ and P86d can be falsified, and findings 4, 5 and 8 are resolved. But the ±0.59% prediction width is an assumption rather than a result, the constants registry was not amended, and the anchor physics is separated from rival M only by the sign of a sub-1% change in the wall jet.

What I ran:
- `verify_logs.py --jobs 2 validation/turbmom_d86_lobe_anchor.py` on a scratch git copy of 726c686: OK.
- Diffs from 507d165 and 9b5eb34 to 726c686.
- The script's `spatial()` with a rival-M rule added.
- The Mehta dip test at tolerances of 2%, 3% and 5%.

All scratch files are in /tmp/claude-0/s/755704392552/scratchpad/judge_d86b/.

FINDINGS
1. **The registry is stale** (`constants/drafts/d86_lobe_anchor.json`, untouched since 9b5eb34). It still lists the ln-y vertex (`walljet.ym_interp`) and the 10⁻⁹ strict lobe end. It does not list the 1% dip tolerance, which is a new chosen structural ingredient even though it reuses the 1% value. The §6 table still lists f 0.5-2. §12 says "this section holds", but the registry is the hard-rule artifact. This must be fixed before GATE.
2. **The ±0.59% width is chosen, not derived** (derivations.md §13.3). It assumes that R's gap between the march and the similarity solution is no larger than S_today's gap, and that gap itself is not explained:
   - without the lag correction the similarity S_today is 0.59% above the scored value (0.05838 vs 0.05803);
   - with the lag correction it is 0.53% below (0.05772).

   A86.2″ is declared together with its failure modes, so this is a limit. In practice the falsifier is set by e_R (up to 4%).
3. **T1 is not independent code.** It reimplements the referee's quadrature in the same way (`tml.py`: same √g′ form, same root search for the front). The independence comes from T2, a different formulation (spatial ODE shooting). T2 gives 1.6254 at r 0.9, which agrees with T1's 1.6255. I re-derived T2:
   - −ΦΦ″ = dτ/dη, and s′ = −Φ/(2Λ);
   - Λ matches `sigma.H`, the 'stream' branch;
   - today's anchor at the 50% point matches `sigma.edges`;
   - S matches scorecard.py:500;
   - mix_dx 0.01 (FULL) and umin_rel 1e-2 match.

   The referee's value is recorded as SEEN (§13.3 "Blindness").
4. **P86b″ cannot separate L from M.** My run gives R_M = 1.62554 (r 0.6) and 1.62547 (r 0.9), against R_L = 1.62464 and 1.62543, so L/M is 0.99945 and 0.99998. The entry says L = M "exactly" only on the symmetric start profile. On the spatial state the two differ by 0.055%, which is still below any error. The entry already says P86b″ is not evidence for A86.1.
5. **P86c′ can be falsified, but a pass is nearly tautological.** M gives exactly 1, so it falsifies L. However, any downward change of any size passes, and that is the direction the edge shift implies. NOT CHECKED: whether the wall-jet path the Principle is scored on keeps "the same grid" (remesh) when the edge moves.
6. **P86d: rival U is weak.** It is separated from L only on jet and wake rows whose values were known (declared). Against M, the discrimination rests on P86c′ alone, as §12.4 states.
7. **Lag model.** The edges are contracted about their midpoint, and the part that depends on absolute position is not computed (declared). I estimate it is well under 0.6%, but I did not compute it.
8. **GATE ambiguity.** S_today is pinned to the base-config value, but §12.2 does not say on which grid R itself is formed (the base grid or the R106 fine grid).
9. **Claims file.** D86.json relabels the frozen-shape P1 claim as "under" D86.A2c, but that claim does not depend on A86.2″.

Resolved:
- **Finding 4:** E7 is in the log and replays: the origin shifts +7.3 and −1234.5, and the full-domain jet, are reproduced.
- **Finding 5:** the text now names the symmetry plane, the jump is stated, and "monotone (noise level)" is withdrawn. I verified "2% would still leave interior anchors": at 2%, 3% and 5% the counts are 2/8, 4/8, 1/8, 2/8 and 5/8.
- **Finding 8:** S_today 0.05803137 and 0.05800136 are confirmed in `turbmom_r113_rescore.json`, and e_R is defined.

§0 and the frozen material:
- The diff from 507d165 changes only the title/status line, so §0 is unchanged.
- No earlier line of the script or log was removed.
- The branch commits touch only the derivations file, the ledger row #122, the script and log, and the claims files.
- Amendment 2 adds no data reads, and the earlier reads are not held-out sets.
- No run of item 9′ or of any rival exists.

WHAT THE RESULT MAY CLAIM:
- P86b″ is derived from the closure's own similarity solution, conditional on A86.2″.
- P86c′ and P86d are frozen before any solve.
- One anchor definition, with no new fitted number.

WHAT IT MAY NOT CLAIM:
- That an in-band P86b″ supports A86.1 or separates it from c′ = 1.236 on mixing layers.
- That the ±0.59% width is derived.
- That a P86c′ pass is more than a sign.
- That P86d's jet and wake rows are blind.
- That the anchor is stable above 1% reversals, label-free, or valid off the chord or in SU2.

NOT CHECKED:
- Remesh in the wall-jet march path.
- The position-dependent lag term.
- The inventor's screens.
- Angenent 1988.
- The referee's `conv.py`.
