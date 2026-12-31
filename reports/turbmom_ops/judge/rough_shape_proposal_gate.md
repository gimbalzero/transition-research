P1 input k_s or shape: ALLOWED WITH CHANGES
P2 gaps in a shape: ALLOWED WITH CHANGES
P3 G24 mark: ALLOWED WITH CHANGES (all eight k_s rows; not passed under the goal)
P4 the 8.5 exception: ALLOWED WITH CHANGES
P5 leak: ALLOWED WITH CHANGES (algebra right, remedy too small)

JUDGE REPORT mode=GATE item=rough_shape_proposal.md commit=2eaa6f2 (page 342d8b64)
VERDICT: NOT TESTABLE as written; testable with the wording below and a gate on the shape files.
Reason: a shape is a legitimate input, but its free choices can act as a hidden 8.5, and its height datum is undefined.

FINDINGS
1. [decides] **Packing can be a hidden fitted constant.** One packing moves all five sand rows together, as 8.5 does. Their targets are seen, so "never by looking" can't be checked, and "before solving on the row" allows off-row sand trials first. The transitional data README already holds an idealised packing.
2. [decides] **No datum.** SPEC section 4 reads G24 from d = 0.092 H, taken from the source's flow. At y/H 0.25, counting from d or from the floor differs by ln(0.342/0.25)/0.4 = 0.78 in U+, about the row's limit. In pipes lambda goes roughly as R^5: half a grain in R is about 18% at r/k 15. I found no committed definition of Nikuradse's radius.
3. [decides] **P3 is weaker than `goal.md`,** where rows needing a measured input "count as not passed". Per `k_s_source`, the six transitional k_s also come from the same surface's drag.
4. [limits] "For all 13 rows" can mean one mode for all or one per row; the second permits picking.
5. [limits] P2 doesn't say which choice is scored, or what happens if the spread crosses the limit.
6. [limits] How a height map enters the 1-D solver, and how many random twins are used, is open.

**Easier?** For G24 and the transitional rows, no: k_s hands over drag, a shape doesn't. For sand, only through finding 1.
**Same table?** Same page, labelled; no ranking across inputs.

EXACT WORDING
- **P1:** "A version declares one input mode, k_s or shape, for all 13 rows at its freeze; another mode is another version. Shape files, one per surface, with source, page and datum, are committed and pass a judge's gate before any candidate of ours is solved in shape mode on any rough wall, off-row included. They serve all later versions and change only on evidence from the shape's source, judged without our errors shown. The file fixes y = 0, H or R, how Re_tau, bulk and height are formed and compared with the reference, and number and seeds of random twins. No k_s, displacement or drag of the surface enters a file or a shape-mode rule; the reference's d serves only to read the reference. Without a gated file or a defined solve the row is 'cannot run'. Every total is also given without the 13 rows, whose count stands apart, labelled with its input. Standard models and version 1 keep k_s."
- **P2:** "Each gap has one nominal choice and listed alternatives, from the source's words or measurements without flow, fixed at the same gate; one grain layer serves all five pipes. The nominal is scored, all alternatives are solved and printed. If one turns a pass into a miss, the row reads 'not decided by the published shape' and doesn't count as passed. No limit is widened. Sand's resulting intercept is printed as output."
- **P3:** "On the eight rows quoted in k_s, k_s is measured drag of the same surface. A pass with it is marked so and, for a version under the goal of 2026-12-24, doesn't count as passed. For G24 it was fitted within the same series of runs."
- **P4:** "A version under that goal can't use the first exception, nor may 8.5 enter through k_s, a packing or a shape file. It stays for versions that declare it, which are never a full pass."
- **P5:** "Whoever may not see targets gets an extract, not the file: row id and `case_inputs` only; in shape mode without k_s, k_s/k and their notes."

Record all five in SPEC section 12. Targets and limits don't change; inputs do.

PROOFS
- **A holds with limits:** a fully rough log layer, fixed kappa, only the bare number given. The factor is right. "No third way" is overstated: B could come from theory. Computing sand replaces 8.5 only if it returns the sources' line, and those lines differ (`ks_uncertainty.md`). May claim: a bare k_s means nothing without its reference line, and is measured drag.
- **B holds as an existence proof,** if spacing shrinks with height in wall units, l_x ≠ l_z, c ≠ 0, k/H → 0 and both k_s are finite. It excludes one function of k_s+ for *all* surfaces. It doesn't reach the six rows: without a preferred direction l_x = l_z and the leading term vanishes, and they sit at k_s+ 5 to 53. The 1.0 gap to cubes is confirmed (`screen_rough.md`, screen-grade) but is separate evidence. "By luck, never by being right" is not proved; no two rows share the same inputs.

TABLE
Inputs match `case_inputs` on all 13; 8.5 is not a listed pipe input. Corrections: the six "no, proof B" are unproved; "four of the six are the best posed of all" contradicts the table's own gap for grit; Barros Re_tau rests on a half-height from the facility's description, unstated.

POINT 5
lambda = 32 (r/k · k_s+/Re_D)² is right. The listed numbers miss the centres by about 3.5 to 10%, beyond the 2% limit, so the leak is approximate. Larger leaks: `value_centre`, `row_source_value`, `primary_reference.value`, G24's `w_i` and `notes`, and SPEC section 12. `case_inputs` is clean for pipes, not for G24 in shape mode, where k_s nearly gives the answer. Don't delete `k_s_plus`: `tools/b1d_score.py` reads it.

MAY CLAIM: a shape is an admissible, drag-free input.
MAY NOT CLAIM: blindness on any of the 13; that k_s-only rules are proved wrong on them; that the sand rows are determined by the published words.
NOT CHECKED: the Glasgow archive, arXiv:2106.08160, TM 1292, the Barros paper (every "published shape" statement); how far packing moves sand's drag; page sections 3 to 5 and 7. No script belongs to the item, none replayed. My extraction displayed roughness targets from unmasked fields; none is repeated here.
