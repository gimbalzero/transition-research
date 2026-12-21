# Judge GATE: B1D 1-D benchmark design, rev3

JUDGE REPORT  mode=GATE  item=B1D rev3 (reports/turbmom_ops/benchmark_1d_design.md)  commit=2e6a64e (read from /tmp/claude-0/s/755704392552/scratchpad/b1d3; `git show 2e6a64e:` is byte-identical to the copy)
VERDICT: NOT FROZEN

**Reason:** rev3 resolves every rev2 finding. But the rules still give more than one row list in three places (F5 transitional roughness, the rotating channel, `_cpqs`), and the floor table has no floor for two of the T1 quantities that are now in the list.

## (1) rev2 findings
- **B1: resolved.** Line 229 sets `KW2006_KLIM= YES` and states that the official form is not a column.
- **B2: resolved.** Lines 182-185 use one family set for every column.
- **B3: resolved.** Line 93 makes `_cpqs` and Table 1 one reference and names both zero-stress walls.
- **F2 Re grouping: resolved.** Lines 76-82, and line 91 says "Re grouped by the 10% rule" for the annulus.
- **F2 rotating pipe, duplicates, Cheng: resolved.** Lines 69, 93 and 95.
- **F2 compressible and Nikuradse: resolved.** Lines 70 and 83-84.
- **F1 (F7 S definitions and README values): resolved by deferral.** Lines 312-315 take F7 out of the stage-two gate.
- **N2: partly resolved.** Section 13 moves the in-house free-stream conversion to the F7 plan. Lines 254-255 still assign it to `rows.json`, and the F8 similarity solvers (`bl`, `sigma`) need the same conversion. NON-BLOCKING, because in-house runs are only cross-checks.
- **N3: resolved** (declared, lines 213-216).

## (2) Is the row list deterministic? Spot checks
I applied steps 1-5, with targets processed in ascending order, using an inline python calculation. No files were written.
- **rotating_pipe_dns/summary_all_cases.dat.** Every nominal Re_τ0 group has 5 distinct N > 0. The tie goes to the larger Re, so Re_τ0 = 3020.16 with N = 0.25, 0.5, 1, 2, 4. The column-12 λ×10³ values are 14.390, 12.100, 9.365, 6.414 and 5.224. Deterministic.
- **annulus_dns/orlandi2025_axial.dat.** The 10% rule puts all 16 cases in one group. Log thinning on α gives α = 0.0244, 0.0476, 0.111, 0.200, 0.500, 0.990, each with C_f,i and C_f,o. Deterministic.
- **superpipe friction.csv.** After de-duplication and dropping the flagged surveys 22, 23 and 26, the rows are surveys 4, 8, 11, 14, 18 and 21. I get the same set whether p is Re_D or Re_τ.
- **rough_wall Nikuradse.** The rows are r/k = 15, 30.6, 60, 126 and 252. r/k = 507 drops out: its largest-Re point has k_s⁺ = 10^1.68 ≈ 48, below 70.
- **rotating_channel_dns/brethouwer2017_table1.dat.** This one is not deterministic; see finding 2.

## (3) Problems
1. **BLOCKING. The F5 transitional-roughness rule is undefined (line 99).**
   - `rough_wall_transitional` has five files.
     - Barros has no Re.
     - Thakkar 2017 has no k_s, so the k_s⁺ < 70 filter cannot be applied.
     - In MacDonald, only Λ = 0.18 has a k_s.
     - In grit and graphite (dns_points.dat), Re_τ and k_s⁺ vary together.
   - The design does not say:
     - whether each file or surface is its own quantity group;
     - which parameter plays Re and which plays q in step 4;
     - how Barros' digitised fragments (73 points, ±0.15) are de-duplicated.
   - Either fix these or move F5-transitional out of the stage-two gate, as was done for F7.
2. **BLOCKING. The rotating channel: is Ro = 0 a row?** Line 95 excludes N = 0 for the rotating pipe, but line 94 says nothing about Ro = 0.
   - Reading A (Ro = 0 included): Re_b = 20000 with Ro = 0, 0.45, 0.9, 1.2, 1.5, 2.1. The thinning is linear in p because p = 0 is present.
   - Reading B (excluded, as for the pipe): Re_b = 20000 with Ro = 0.15, 0.45, 0.65, 0.9, 1.2, 2.1.
   - A weaker fork, against the "nominal" wording: if 31600 and 30000 are merged, the result is Re_b ≈ 30000 with Ro = 0, 0.45, 1.2, 1.5, 2.1, 2.7.
3. **BLOCKING. The rotating-pipe λ (DNS) and Corenflos u_τ (experiment) have no floor.**
   - Lines 143-149 list "λ (experiment)", "drag ratio (rotating pipe)" and "C_f, Re_τ, u_τ (DNS)". The rotating-pipe T1 is now λ from DNS (line 95), and Corenflos is a hot-wire experiment.
   - No stated w_i is committed for either. The floor is therefore either 2% or 1% by analogy, or w = 0, in which case every row fails.
4. **BLOCKING (a one-line fix). The `_cpqs` C3000a and C3000b files.**
   - The README calls C3000b the "second averaging of C3000", which is a repeat run (line 68). Its file header gives a different −dP/dx (0.004414 against 0.004406).
   - Step 1 therefore gives 5 FPG rows under one reading and 6 under the other.
5. **NON-BLOCKING.** The case input for zero-friction flows is not stated.
   - Cheng: impose the tabulated θ_c, or impose zero bottom stress?
   - `_cpqs`: impose dP/dx, or impose zero APG stress?
   - The T1 target differs between readings. `rows.json` must state which.
6. **NON-BLOCKING.** The order in which step 3 processes its targets is not stated. It made no difference in my spot checks.
7. **NON-BLOCKING.** Curved-channel C_f can come from either of two sources:
   - the stats-file boundary row (column 10, Re_b u_τ²);
   - the README CASES table (rounded Re_τ).
   Line 63 favours numeric files, so the stats file is the likely reading.

## (4) Verdict
NOT FROZEN. Fix items 1-4; item 1 may instead be deferred out of the stage-two gate. No other rev2 item remains open.

**WHAT IT MAY CLAIM:**
- frozen S-A, SST and k-ω-klim settings with TMR free-stream values;
- a deterministic row list for channel, pipe, open channel, annulus, Couette, KKH, Corenflos, Cheng, curved channel, transpiration, fully rough, compressible and sink flow;
- a declared order of knowledge.

**WHAT IT MAY NOT CLAIM:**
- a rule-determined row list for the rotating channel, `_cpqs` or transitional roughness;
- defined bands for the rotating-pipe and Corenflos rows.

**NOT CHECKED:**
- KKH, pipe_dns, open-channel and channel file parameters beyond their file counts;
- the w_ii matches across references;
- the vault, which is sealed;
- the SU2 source;
- I ran no `verify_logs` scripts, because this design commits none.
