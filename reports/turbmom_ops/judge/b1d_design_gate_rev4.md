# Judge GATE: B1D 1-D benchmark design, rev4

JUDGE REPORT  mode=GATE  item=B1D rev4 (reports/turbmom_ops/benchmark_1d_design.md)  commit=e31cbc6
I read the copy at /tmp/claude-0/s/755704392552/scratchpad/b1d4. `git show e31cbc6:` of the design is byte-identical to it.

VERDICT: NOT FROZEN

**Reason:** every rev3 finding is answered. But the new step 6 sits out of order in the "chosen in this order" list. Whether it removes Ro = 0 before or after thinning gives two different rotating-channel row lists (6 rows or 5).

## (1) rev3 findings
- **1 (transitional roughness): resolved by deferral.** Line 103 puts it outside the stage-two gate.
- **2 (Ro = 0; nominal grouping): partly resolved.**
  - Lines 85-86 say Ro = 0 is never an F3 row.
  - Lines 80-81 say grouping always uses the 10% rule.
  - The ordering fork in new problem P1 remains.
- **3 (floors): resolved.** Line 148 sets λ (DNS) at 1%, line 149 sets experimental u_τ at 2%, and line 150 gives a default.
- **4 (C3000b): resolved.** Lines 70-71 make the second averaging a duplicate, keeping the first in file order (C3000a).
- **5 (case inputs): resolved.** Line 394.
- **6 (target order): resolved.** Line 76.
- **7 (curved-channel source): resolved.** Line 100.

## (2) Re-applying the rules
I computed this with an inline python calculation and wrote no files.

**rotating_channel_dns/brethouwer2017_table1.dat**
- **Step 1:** no duplicates.
- **10% grouping on Re_b:** 3000 | 5000 | 10000 | 20000 | 30000 and 31600 (31600 is within 5.3% of 30000).
- **Distinct q per group:** with Ro = 0 counted, 6/8/7/8/8; without it, 5/7/6/7/7. The tie goes to the larger Re in both cases, so the 30000-31600 group wins either way.
- **Candidates in that group:** Ro = 0, 0.45, 0.9, 1.2 (Re_b 31600) and 1.5, 2.1, 2.4, 2.7 (Re_b 30000).
- **Reading A** (Ro = 0 removed before thinning, as line 98's "Ro > 0" suggests): log thinning gives Ro = 0.45, 0.9, 1.2, 1.5, 2.1, 2.7. That is 6 rows per wall.
  - Re_τ unstable: 1445, 988, 670, 462, 318, 302.
  - Re_τ stable: 925, 613, 428, 363, 319, 300.
- **Reading B** (step 6 applied after step 4, as the list order at lines 67-88 states): linear thinning, because p = 0 is present, gives 0, 0.45, 1.2, 1.5, 2.1, 2.7. Ro = 0 is then dropped, leaving 5 rows with Ro = 0.9 lost.
- The two readings give different lists, so the list is not deterministic.

**couette_poiseuille_cpqs**
- C3000b is a duplicate of C3000a (line 71).
- C6000a and b, and C12000a and b, differ in P, and P is a named parameter (line 79). They are therefore not duplicates.
- That leaves 5 candidates, so step 2 keeps all of them. The rows are Re_τ on the FPG wall:
  - C3000a: 281.4
  - C6000a: 525.7
  - C6000b: 532.1
  - C12000a: 979.3
  - C12000b: 997.6
- APG-wall rows are excluded (line 97). The list is deterministic.

**rotating_pipe:** both readings give the same rows, Re_τ0 = 3020.16 with N = 0.25 to 4.

## (3) Problems
- **P1 (BLOCKING).** Steps are listed 1, 2, 3, 4, 6, 5 under "chosen in this order" (lines 67-88), and the place of step 6 relative to step 3 is undefined. This gives the fork above: 6 rows or 5. Step 5 also has to act before step 3 although it is listed last. Step 5 changes no result that I checked.
- **P2 (NON-BLOCKING).** Line 377 (section 13) still says "nominal Re where the source gives one, else 10% groups", which contradicts lines 80-81 and line 391.
  - Read as still in force, it keeps 30000 and 31600 apart, and the winning group becomes Re_b = 20000.
  - I treat section 14 as superseding it.
- **P3 (NON-BLOCKING).** Section 9 (line 318) gives F7's own plan but does not list the transitional-roughness plan that line 103 promises.
- **P4 (NON-BLOCKING).** For `_cpqs` there are two possible input values of P:
  - the Table 1 P (C3000: 0.0044000; C12000a: 0.0032894);
  - the P fitted from the file (0.004406; 0.003310, which is 0.6% higher).
  - Line 394 says "the source lists as its inputs", which points to Table 1. `rows.json` must record which it uses.
- **P5 (NON-BLOCKING).** "The Re the source tabulates" (line 80) is ambiguous where a source tabulates several Re values (the rotating channel gives both Re_b and Re_τ). Grouping by Re_τ would split the groups. Reading it as the input parameter (line 394) gives Re_b.

## (4) Verdict
NOT FROZEN. The one item that blocks is the point in thinning where step 6 applies. Nothing else in rev3 remains open.

**WHAT IT MAY CLAIM:**
- everything listed under "may claim" in rev3;
- deterministic rows for `_cpqs` and the rotating pipe;
- floors defined for every T1 quantity inside the gate.

**WHAT IT MAY NOT CLAIM:**
- a rule-determined row list for the rotating channel.

**NOT CHECKED:**
- the other flows' files beyond the rev3 spot checks;
- the w_ii matches;
- the vault, which is sealed;
- the SU2 source;
- `verify_logs`, which I did not run because no scripts are committed.
