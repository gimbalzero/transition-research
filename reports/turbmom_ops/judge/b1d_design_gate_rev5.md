# Judge GATE: B1D 1-D benchmark design, rev5

JUDGE REPORT  mode=GATE  item=B1D rev5 (reports/turbmom_ops/benchmark_1d_design.md)  commit=c47d98e

VERDICT: FROZEN WITH LIMITS

**Reason:** all five rev4 findings are resolved. I re-applied the rules myself to five row sources inside the gate, and each gives one row list. The one fork I found (the annulus "radius ratio") has a standard reading. The other new items are wording slips that change no row.

Copy read: /tmp/claude-0/s/755704392552/scratchpad/b1d5. I also ran a read-only `git show` and `git diff` in /home/user/transition-research. They show the design file at c47d98e is byte-identical to the copy, and that c47d98e changes only that file and adds the rev4 report. I computed with inline `python3 -I` and wrote no files.

## (1) rev4 findings
- **P1 (step order): resolved.** Lines 67-92 list the steps 1-5 in order. The Ro = 0 exclusion is step 1 (line 70), so it runs before thinning.
- **P2: resolved.** Line 383 marks the old rule "superseded by section 14".
- **P3: resolved.** Lines 325-326 add the transitional-roughness plan.
- **P4: resolved.** Line 400 and line 412 say the Table 1 P is the input.
- **P5: resolved.** Lines 81-82 say Re is "the Reynolds number the source uses as the run's input parameter (e.g. Re_b ...)".

## (2) Stage-two rows, re-derived
**Rotating channel** (`brethouwer2017_table1.dat`)
- Step 1 drops Ro = 0. There are no duplicates, and more than 6 candidates remain.
- The 10% groups on Re_b are 3000 | 5000 | 10000 | 20000 | 30000+31600. Their distinct-q counts are 5/7/6/7/7. The tie goes to the larger Re, so the 30000-31600 group wins.
- Its q values are 0.45, 0.9, 1.2, 1.5, 2.1, 2.4 and 2.7. The log targets are 0.45, 0.644, 0.921, 1.318, 1.886 and 2.7.
- Rows kept: Ro = 0.45, 0.9, 1.2, 1.5, 2.1, 2.7 (Ro = 2.4 is dropped).
  - Re_τ, unstable wall: 1445, 988, 670, 462, 318, 302.
  - Re_τ, stable wall: 925, 613, 428, 363, 319, 300.
- This is rev4's reading A, and it is now the only reading.

**Curved channel** (25 Porpora stats files)
- Every Re_b group has 5 distinct R. The tie goes to Re_b = 87000.
- Rows kept: R = 3, 6, 10, 20, 40.5. The sixth target has no unused candidate (see N3).
- C_f = 2|col 10|/Re_b, taken from the first and last rows (my Re_τ matches the README):

| R | C_f convex | C_f concave |
|---|---|---|
| 3 | 2.4633e-3 | 5.3248e-3 |
| 6 | 2.9179e-3 | 5.4221e-3 |
| 10 | 3.0905e-3 | 5.4066e-3 |
| 20 | 3.2779e-3 | 5.2316e-3 |
| 40.5 | 3.4755e-3 | 4.9931e-3 |

**Rotating pipe** (`summary_all_cases.dat`)
- N = 0 is excluded. Cases 11 and 20-23 are duplicates of cases 10 and 19.
- The tie goes to Re_τ0 = 3020.16. Rows kept: N = 0.25, 0.5, 1, 2, 4.
- λ×10³ (column 12): 14.3904, 12.1004, 9.3645, 6.4135, 5.2243.

**Extra checks**
- **Superpipe λ:** surveys 22, 23 and 26 are excluded, and 4b-d and 6b-d are duplicates. Log thinning keeps surveys 4, 8, 11, 14, 18, 21, whether p is Re_D or Re_τ.
- **Cheng:** DNS only, which leaves Re 4000 and 6000 (Re_τ,t 304 and 433). README_source.txt:3 labels the Re 100 and 300 cases laminar and the Re 1000 case incipient.

## (3) New problems
- **N1 (NON-BLOCKING): annulus q fork.** Lines 81 and 99 say "q = radius ratio".
  - Reading A, α = r_i/r_o (or its inverse, which gives the same set): r_i/δ = 0.025, 0.05, 0.125, 0.25, 1, 95.5.
  - Reading B, r_i/δ: the file's first column, and the inventory's description ("r_i 0.025 to 95.5 gaps", inventory:40). It gives 0.025, 0.125, 0.75, 2.5, 14.5, 95.5.
  - Four of the six rows differ. Reading B is not a ratio of radii, so the text points to A. The stage-two gate must confirm that `rows.json` uses α.
- **N2 (NON-BLOCKING): stale step reference.** Line 102 says "(Ro > 0; step 6)", but rev5 has no step 6. The exclusion is step 1.
- **N3 (NON-BLOCKING): fewer candidates than targets.** Step 5 does not say what happens when fewer than 6 candidates remain after step 4 (curved channel, rotating pipe). Every reading keeps all of them.
- **N4 (NON-BLOCKING): rotating-pipe grouping.** Line 103 groups by nominal Re_τ0 (column 2), while lines 81-82 say to group by the input Re (Re_b, column 9). Both give the same groups and the same winner.

## (4) Verdict
FROZEN WITH LIMITS.

WHAT IT MAY CLAIM:
- frozen rules for rows, bands, weights, reference-model settings and the solver plan;
- one row list for the rotating channel, curved channel, rotating pipe, Superpipe and Cheng, as listed above.

WHAT IT MAY NOT CLAIM:
- a judged row list: `rows.json` still needs its own GATE;
- rows for F7 or F5 transitional roughness, which are outside this gate;
- blindness (line 38);
- floors chosen without knowledge of the S-A and k-ω 2006 v7 outcomes (lines 168-170);
- annulus rows until the α reading is confirmed;
- any SU2 path before feasibility smokes (a)-(c).

NOT CHECKED:
- the w_ii matches and the independence calls;
- the KKH, Corenflos, compressible, rough-wall and open-channel files;
- the calibration lists from the defining papers;
- the vault, which is sealed;
- the SU2 source;
- `verify_logs`, because no B1D scripts are committed.
