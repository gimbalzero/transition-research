# Judge report: D55 revision 2 (DERIVATION mode), commit 9c87120

Stored verbatim (2026-12-15).

```
JUDGE REPORT  mode=DERIVATION  item=D55 rev 2 (§15, withdrawal of N1, scoped negative)  commit=9c87120
VERDICT: SOUND WITH LIMITS
The withdrawal is justified by data that reproduces: the committed outer-window ratio (u′²−v′²)/|u′v′| is not one number. A65 is therefore broken as a statement about the flow physics. N1 was never solved, so this negative is about the assumption and is not a scored-row failure. Some wording and bookkeeping still go beyond what the evidence shows.

FINDINGS (most serious first)
1. What kind of negative this is. The negative refutes A65 ("one a_n in every flow") against measured anisotropy. It does not show that a constant-a_n closure fails the scored rows.
   - The rev-1 screen (`turbmom_d55_rev1_screens.log` lines 20–28) even puts the plane jet in band at a_n 2.9 with p 3.09 (S 0.1078).
   - §15's first scope bullet is correctly qualified ("one a_n consistent with the committed anisotropy data").
   - The "What remains" bullet drops that qualifier: "Negatives, scoped: … a constant-a_n normal-stress closure". It can be read as a performance negative.
   - The header says "this entry ends NEGATIVE" with no scope in that sentence.
2. Step (iii) is inferred, not shown. "A constant a_n that puts the plane jet into its band has to exceed the plane jet's own measured anisotropy" rests on two things:
   - F1's GW76 value, 0.1118 against the 0.110 edge. That is a 1.6% margin, inside the 2% grid tolerance, and §15 itself calls it screen-grade.
   - The unstated assumption that a_n|τ| at a_n = 2.56 supplies no more source than GW76's measured n. The two differ in shape: zero on the axis, and outside ξ 0.5–1 the window says nothing.
   The 1.3–1.6× and 2× excess factors therefore rest on this inference.
3. "One rule stated before reading the values" (§15; script docstring) is untrue for most rows. The channel values at Re_τ 550/950/2000 (2.246/2.489/2.899) were in the rev-1 screen log, and Eisfeld and HCG were quoted in my rev-1 report. The rows are observations and freeze nothing, so this does no harm to a prediction, but the sentence is wrong.
4. Reading (i) says the ratio "rises with Reynolds number" within the channel and the boundary layer. The log does not support that at low Re: channel Re_τ 180 gives 2.752, above 550's 2.246, and BL Re_θ 670 gives 2.055, above 1000's 1.846. It holds only from Re_τ 550 and Re_θ 1000 upward.
5. Bookkeeping is stale. `reports/turbmom_ops/claims/D55.json:6` and `claims/index.md:17` still say N1 "has no prediction row until frozen". The rev-2 negative is not recorded as a claim. Ledger row 64's status text still carries "(F1 pending)" before its revision note.
6. The open list in §15 is shorter than §13's. §15 lists g(q<0), g(m̂>0) and a layer functional as Open, which is correct: none is implied ruled out. It omits §13's "composite or signed measures … not examined", and row 64's "non-local μ and transported states are outside the class". These are not ruled out either.

Rev-1 findings addressed:
- F1: yes. The X3 note states the exact singular form.
- F2, F3, F6, F7: made moot by the withdrawal. Item (2) states what a future rule owes. Rows 66 and 67 are marked withdrawn.
- F4: partly. GW76 is now declared an observation only. "a_n chosen by the rule above" is not one number (1.81–3.41) but is moot.
- F5: yes, through the Eisfeld row and the HCG value.
- F8: yes. I checked each of the five edits in the diff.

What I ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d55_rev2_anisotropy.py` in a detached worktree at 9c87120 gave OK. I also checked the column semantics:
- Channel u′, v′ are rms and uv′ is a stress.
- BL urms, vrms are rms and uv+ is a stress.
- Sillero uu_plus, vv_plus, uv_plus are stresses (y+=0.3 values).
- Stanley uu, vv are rms and uv is a stress.
- GW76 u′, v′ are rms (axis n̂ = 0.0307).
- HCG columns are stresses.
In each case the script squares or does not square accordingly. The table values match the log.

WHAT THE RESULT MAY CLAIM:
- A65 is broken on the committed data: the window means span 1.45 (round jet) to 3.41 (channel Re_τ 4200), and the two plane-jet sources give 2.56 and about 0.
- N1 is withdrawn and was never solved.
- The rev-1 negatives on q, m̂ and a_m stand, scoped as rev 1 stated them.

WHAT IT MAY NOT CLAIM:
- That a constant-a_n closure fails the jets or any scored row.
- That a plane-jet-passing a_n must exceed 2.56. This is inferred, not shown.
- That the window rule was blind.
- That the ratio rises monotonically with Re.
- That any member not in the examined list (composite, signed, non-local or transported measures) is excluded.

NOT CHECKED: the F1 and rev-1 screen scripts were not rerun (I verified them in the rev-1 report); Eisfeld's tables themselves; the plane-jet band source file beyond the README listing; any branch other than 9c87120.
```
