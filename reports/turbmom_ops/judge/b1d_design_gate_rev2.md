# Judge GATE: B1D 1-D benchmark design, rev2

JUDGE REPORT  mode=GATE  item=B1D rev2 (reports/turbmom_ops/benchmark_1d_design.md)  commit=bd8197d (read from the copy /tmp/claude-0/s/755704392552/scratchpad/b1d2)
VERDICT: NOT FROZEN

**Reason:** rev2 closes most of the rev1 findings. But the design still does not fully define the k-ω 2006 reference column, and the two-parameter thinning rule gives different row lists under different readings. So `rows.json` cannot yet be produced without choices by whoever writes it.

## (1) rev1 findings

**F1 (bands): mostly resolved.**
- Resolved: the unlabelled ± (design:123), "independent" (127-128), and matching on actual Re (129-130).
- Partly resolved: the free-shear floor uses "committed numeric files only" (142). Two forks remain:
  - Many S values exist only in README markdown tables. Examples: the round wake's 0.267/0.679 (round_wake_johansson2003/README.md:15,53) and Moser's β/2 (plane_wake_moser1998/README.md:14). Weygandt's S is derived by a validation script (README.txt:21).
    - Reading A: a README counts as a data file, and the round wake band is 0.27-0.68, as 4.1:148-149 assumes.
    - Reading B: it does not, and there is no round-wake row until a file is committed.
  - The mixing-layer "S" has no thickness definition. Vorticity, momentum and Görtler σ thickness differ by large factors, and the data directories use different ones.
  - NON-BLOCKING for the headline, because F7 is outside it. BLOCKING for a deterministic F7 row list.

**F2 (rows): partly resolved. BLOCKING.**
- **Re grouping in the two-parameter rule (73-76).** "Keep the Re value with the most candidates" does not say how Re values are grouped: exact equality, within 2%, or nominal.
  - annulus_dns/orlandi2025_axial.dat has R_b from 4990 to 5380:
    - exact equality keeps only the 9 cases at α ≥ 0.714 (near-plane);
    - nominal grouping keeps all 16.
  - The radius ratio is also not in the list of q parameters.
  - Nikuradse (continuous log Re) and compressible_dns (Re_b 6000/15334/34000/9760) give one row each when grouped exactly. For compressible flow, that row is M = 1.5 only, so no Mach dependence is tested.
- **Rotating pipe** (summary_all_cases.dat: Re_τ0 = 1140 has 10 runs, including the N = 4 variants L30, 2024 and FY):
  - counting runs selects Re_τ0 = 1140;
  - counting distinct N gives a 6-way tie, and Re_τ0 = 180 is selected.
  - Duplicate runs at the same N can be "nearest unused" candidates.
  - Nothing says which DR column is the centre: col 14 or col 15. They differ, e.g. row 25 has 11.59 against 8.38.
  - Nothing says whether N = 0, where the ratio is 1 by definition, is a row.
- **Superpipe duplicates.** friction.csv repeats each survey (4af…4df). Nothing says whether duplicates are removed.
- **Cheng.** Line 85 says "turbulent DNS only", but its list of exclusions names only laminar, incipient and WMLES. The source labels Re 10⁴ and 2×10⁴ as WRLES (README_source.txt:3), so those two cases are in or out depending on the reading.
- Resolved: walls capped separately, Yang split at k_s⁺ = 70, Coleman/Pirozzoli/temporal-jet exclusions, nearest-unused with tie-break for distinct p.

**F3, F4: remain resolved.**

**F5 (R11): resolved.** The mixing-length column is withdrawn (232-234), and F7 and the k-ω rough rows are printed apart. See N2.

**F6: resolved.**

**F7 (T2): resolved** (163-166).

**F8, F10, F11: remain resolved.**

**F9: resolved** (declared, design:255).

**F12: resolved.** The baseline is withdrawn and stays on the ladder.

**N1: resolved by withdrawal.**

**N2 (free stream): resolved for SU2 and the headline.**
- I checked k/U² = 9e-9/0.2² = 2.25e-7 and μ_t/μ = 0.009 against tools/su2_tmr_run.py:76-80.
- The in-house similarity conversion is deferred to `rows.json` (244-245) and is still an open choice. ν_t/ν needs a Re that similarity solvers lack. NON-BLOCKING.

**N3: partly resolved.** `reports/turbmom_ops/judge/` is still searched (198), and the B1D gate reports name every data directory. NON-BLOCKING: it errs conservative and is declared at 203-206.

**N4, N5: resolved** (179-180, 145-146).

**S-A correction: verified.** su2_tmr_run.py:73 and solver_audit/su2_tmr_flatplate.md both give WITHFT2, and the default is noft2.

## (2) Is the stage-two row list deterministic?

No. The forks are the Re grouping (annulus, Nikuradse, compressible), the rotating-pipe Re choice, duplicates, centre column and N = 0, the Cheng WRLES cases, and the F7 S definitions and file status.

## (3) New problems

- **B1. BLOCKING. The k-ω 2006 option is not named.**
  - Design:219 says only "patched KW2006 (0002)". The patch has `KW2006_KLIM` with default NO (patch:80-82).
  - The verified TMR runs used YES, which TMR calls "not part of the official model" (su2_kw06.md:34-35; su2_tmr_run.py:78).
  - Reading A is the official model without klim, which no committed check has verified. Reading B is klim, the verified one.
- **B2. NON-BLOCKING. The headline family set per column is unclear.**
  - Design:174 drops any family without SU2 numbers on every row. Design:279-280 drops only the k-ω rough rows.
  - Reading A: F5 leaves only the k-ω headline, so the columns average different family sets.
  - Reading B: F5 leaves every headline.
- **B3. NON-BLOCKING.**
  - `_cpqs` is Coleman 2017 code C (cpqs_C3000a.dat header), while `couette_poiseuille` is excluded partly because "codes A/B/C are one reference" (85). The FPG-wall rows come from that same reference, which is consistent only if that is stated.
  - The Corenflos "intermediate" moving wall has dU/dy ≈ 0 (corenflos_cases.dat header), which is the reason given for excluding Coleman's APG wall. It is included without comment.

## (4) Verdict

NOT FROZEN. To freeze it, the file must fix B1, the Re grouping rule, and the rotating-pipe, duplicate and Cheng forks. The F7 S-definition and README-as-file forks may be deferred, but only if F7 rows are explicitly excluded from the stage-two gate.

WHAT IT MAY CLAIM: a computable band rule, the S-A and SST settings verified against committed TMR checks, frozen TMR free-stream values for SU2, and a declared order of knowledge.
WHAT IT MAY NOT CLAIM: a fully specified k-ω 2006 column, or a row list that follows from the rules without choices.

NOT CHECKED:
- git history and freeze order: the copy has no .git.
- brethouwer2017 Re × Ro counts, the KKH, curved-channel and transitional-roughness parameter sets in detail, and the vault.
- SU2 source for WALL_ROUGHNESS and ROTATION, beyond grepping patch 0002.
- I ran no scripts.
