# Judge GATE round 2 on Result 116 (reservation at 9062598), stored verbatim

JUDGE REPORT  mode=GATE (round 2)  item=R116  commit=9062598
VERDICT: PASS WITH CONDITIONS (G1-G4; G1 must be fixed in the file before launch)
GC meets C1 and C3-C6 and finding 7, and it is conservative, so it adds no shortcut. But C2 fixes the S-A ZPG F1 base at a step that the committed JSON contradicts. That creates a new fork, which changes reference-column marks.

FINDINGS (most serious first)
1. New fork in C2 and §B:57, the S-A F1 base step. R116.md:173 says "zpg:3626, 3969, 4061 at B' dx 0.0025", and :57 gives L2 = 0.000625. The committed `turbmom_r113_rescore.json` `touched["S-A|zpg:3626/3969/4061"]` has `step: 0.005`, `seq` keys {0.005, 0.01}, and B equal to the 0.005 value. R113.md:380 agrees: "base step dx/4 (0.005...)". The forks:
   - Reading A (follow C2): L0 at 0.0025 cannot reproduce B' under C1, so all 3 cells are NOT TESTED (reproduction).
   - Reading B (follow the JSON): the sequence is 0.005 → 0.0025 → 0.00125, and the cells are tested.
   This changes the S-A bracket and so the C5 reference sentence. I also checked the 28 R115 APG candidates: all have `on.step` = 0.005 and none is at 0.0025. The 0.0025 → 0.000625 branch at :57 and C6 therefore applies to no candidate. → G1: state the S-A F1 base as 0.005 → 0.0025 → 0.00125, or state that the source JSON `step` field governs.
2. C1 has a gap for one cell. k-ω ratio:wake_jet has src "R113 F5 (STALL, inherited)" in the candidates JSON but has no `touched` entry in R113. C1 names bases only for "F1/F2/F3/F4". The forks:
   - Reading A: l0_ref is R106 B = 1.03327.
   - Reading B: the members' R106 B (S:plane_wake 0.110416, S:plane_jet 0.106861), compared per member, consistent with C6's ratio rule.
   - Reading C: undefined, so the cell is NOT TESTED.
   → G2: name it.
3. The frozen verdict text contradicts C4. §G verdict 5 (:134) must still be printed and says NOT TESTED cells "fail in both bracket ends". §D:89 brackets only UNDECIDED cells. C4 counts NOT TESTED cells as passes at P^hi. GC prevails, but the printed sentence would be false. → G3: restate verdict 5 in GC.
4. Fork for a tagged cell that ends NOT TESTED. Kept tags fail at both ends (C4), and GRID/CAP tags "lapse and are replaced by this decision" (§D:84). A GRID-y or CAP candidate that is NOT TESTED has no decision. The forks:
   - Reading A: the tag lapses, so the cell passes at P^hi.
   - Reading B: the tag stands, so the cell fails at both ends.
   This concerns the 6 S-A and 2 k-ω tagged cells, which are reference columns, so it affects only the C5 sentence. → G4.

MET
- C1: fields exist. R106 `cells[col][key]["B"]`; R113 `touched[...]["B"]`; R115 `cells[...]["on"]["B"]`. The l0_ref record is required.
- C2: the L0 rule is per cell, and each base gets its own sequence.
- C3: the e2 = 0 rule is single, and KNOB precedence is stated.
- C4: there is one bracket rule, and verdict 2 is conservative.
- C5: the score formula matches `turbmom_r115_rescore.py`:60,542 (mean over families of passes/NFAM from progress_benchmark.json), and it reproduces R115 `new_total` (Principle 0.40688). The eligible list and the reference sentence with defined above/below/not separated are frozen. For the K columns the current reading is the R113 total, because R115 has none for them. That is consistent, since no K-column APG candidates exist.
- C6: every knob used by a non-declared candidate is listed. The candidate sources are R109 par/zpg/kkh, R115 APG at 0.005, k-ω sim_n. The omitted R106 knobs (r52_ml_n, mix_n, kl_sim_n, kl_mix, nxi/max_step, wake grid) belong to no tested candidate, and a catch-all KNOB is provided. All ratios are exactly 2.
- Finding 7: declared at :210-213.
- Freeze: `git diff 90a1505 9062598` touches only R116.md and the judge file. No r116 rescore script or log exists, so nothing has been solved.

WHAT THE RESULT MAY CLAIM: as GATE 1, with the verdict 2 order under C4's bracket.
WHAT IT MAY NOT CLAIM: as GATE 1. The reference-column placement for S-A also may not be claimed until G1 and G4 are resolved.
NOT CHECKED: I did not re-run verify_logs. The candidate script and log are unchanged since 90a1505, where GATE 1 verified them. I did not check the cost estimates, which under reading B of G1 are smaller for S-A ZPG.
