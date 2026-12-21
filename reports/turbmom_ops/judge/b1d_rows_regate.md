# Judge GATE: B1D row list re-gate (amendment 2)

JUDGE REPORT  mode=GATE  item=B1D rows.json + design §17/§18  commit=ca4a844 (branch claude/b1d-rows)
VERDICT: FROZEN WITH LIMITS

**Reason.** All six must-fix items from the previous report are closed or turned into declared limits. The rows reproduce. No model output came before amendment 2. Two kinds of problem remain, and neither stops a freeze: grid and dimension forks whose effect on a RANS row is bounded, and labelling that overstates in a few places. Each is recorded below as a limit.

**What I ran**
- I extracted `git archive ca4a844` into my scratchpad. The nine files in scope are byte-identical to the read-only copy.
- `python -I tools/b1d_rows.py --check` reported "rows.json reproduced".
- `verify_logs.py --jobs 2 validation/turbmom_b1d_rows.py` reported OK.
- `b1d_seen.py`, run with a temporary index from ca4a844, reproduced seen.json byte for byte.
- `git log --all` on the b1d paths and B1D messages:
  - §18 went in at 550d88f (on main) and was merged at e02bc64, before the revised rows at ca4a844.
  - No commit holds any SU2 or in-house model run on a B1D row. The only runs are the smokes in 0d26c77.

**Previous must-fix items**
1. **Flag: closed.** `b1d_rows.py:1010` now divides by the centre only for absolute bands. I found 0 of 108 rows flagged. The largest w is 3% for fractional bands and 0.3/7.57 ≈ 4% for ΔU⁺.
2. **Calibration labels: closed** with the three A2.6 labels. Counts are 103 rows "snr/nn/snr" and 5 Nikuradse rows "snr/cal/cal". See new finding N2.
3. **Grids, units and extraction: mostly closed** (A2.1-A2.3). Residual forks are in N1.
   - Tolerances: Re_τ DNS 0.25% (w = 0.5%), ΔU⁺ 0.15 absolute.
   - F8 and the F3 rotating pipe and curved channel are deferred to their own gates, so they cannot be tested under this freeze.
4. **Headline label: closed.** A2.4 explicitly replaces A1.3 and ties the label to §4.3. No generator is committed yet.
5. **Forks: closed** with no B1D model output.
   - Couette Re509: the centre is 0.0050274 (100PI), and the log line 25 matches.
     - The claim that LM2018 names 100PI as its main case is not backed by a reading: the row says LM2018 is "not read".
     - The fallback in A2.5 ("largest domain") gives the same run, so the choice does not depend on that claim.
     - The v7 Couette Re509 errors were known (ladder.log:74, −7% and worse). The 0.5% shift is far below those errors, and the knowledge is declared.
   - Corenflos: pure Poiseuille is excluded at step 1 and typcou5 at step 2. 108 rows remain (F2 has 24).
   - Sink-flow digitisation is now a flag on 4 rows, and their w falls back to the floor.
6. **Deviations: closed.** Both are recorded in `smokes.md` (A2.7). Smoke (c) ran at ν 0.001 and v0 0.05 with a broken wall condition; it is not a usable run of the injection row.

**New findings**

N1. **Grid and dimension forks (A2.1).**
- Pipe geometry, two readings:
  - Reading A (§7): the pipe is a "1° wedge" and the 3-D case uses "spanwise symmetry planes".
  - Reading B (A2.1): `AXISYMMETRIC= YES` in 2-D and "4 periodic spanwise cells" in 3-D.
  - A2.1 only says it replaces G1-G3, not §7.
  - The 3-D extrusion of an axisymmetric pipe grid is not defined.
- G1 is under-specified. "Ratio at most 1.15, first cell y⁺ ≤ 1" fixes neither the cell count nor whether y⁺ is taken at the first cell's height or its centre.
- Two valid G2 grids can differ by up to about the convergence tolerance, which can be w/2. A row near its band edge could flip between implementers.
- What contains this: grid files are committed per row before the run, and for a 1-D-mean RANS flow wedge against axisymmetric and symmetry against periodic make no difference. This is a limit, not a blocker.

N2. **Yang 2022 ΔU⁺ rows labelled "not named" (k-ω), so counted as unseen.**
- The rough_wall README (line 29) sets k_s = 1.05k by the authors' fit to the fully rough (Nikuradse) asymptote.
- The ΔU⁺ centres (7.57, 8.58) sit close to that asymptote (7.6, 8.3).
- So a Nikuradse-matched S_R reproduces them close to by construction. This is the same reasoning A2.6 uses to make SST's Nikuradse rows "cal".
- Effect: 2 rows of k-ω's unseen split, which is printed apart (F5 is out of the headline).

N3. **"Unseen" for k-ω means "not named in Wilcox 2008", not "never calibrated".** κ, β and β* come from earlier wall-flow work that was not read. S-A and SST have no unseen rows at all.

N4. **The Superpipe w_i note is wrong** (`b1d_rows.py` wi_source). It compares the 2% floor with 2 × 0.57% on U⁺. But λ ∝ U_b⁺⁻², so 0.57% on U⁺ propagates to 1.14% on λ, and to 2.28% at 95% if the 0.57% is σ (the data README says λ comes from integrating the profile).
- The literal rule (no uncertainty is stated for λ) still gives w_i = 0.
- 6 rows are affected.

N5. **Minor.**
- Nikuradse is labelled "paper read" after only a search of its OCR text layer. The note discloses this.
- STATE lists McKeon 2004 as both read and "not obtained".
- `seen` is keyed on the row-source directory, not the primary's. On Couette Re509 both are seen.
- A2.3 says the in-house k-ω roughness values are "never scored", but §6 and §4.3 print them with an in-house score.
- 92 of 108 rows are "not read" and carry floor bands. Corenflos has no record of a search for a lawful copy.

**WHAT IT MAY CLAIM**
- 108 deterministic, reproducible rows; centres and floors follow §4.1 with A1.2 and A2.5.
- Forks closed before any B1D model output.
- No row is non-discriminating.

**WHAT IT MAY NOT CLAIM**
- Blindness: 106 of 108 rows are seen, and the floors were written knowing v7.
- Bands from measured spread: every w is a chosen floor.
- "Never saw" for any unseen count:
  - k-ω's unseen rows are "not named in source read";
  - the Yang rows are effectively calibration rows;
  - S-A and SST have no unseen split.
- Any F3 rotating pipe, curved channel or F8 score before those setups are gated.
- A fixed headline family set: it changes as SU2 paths arrive, so headlines with different family sets may not be compared.
- That the grids are unique across implementers.

**Must-fix before launch:** none blocking. Record N1 (which reading §7 or A2.1 governs the pipe and 3-D cases) and N2 before the first F1/F5 run.

**NOT CHECKED**
- The primary papers (LM2018, Corenflos, Wilcox, McKeon): not in the repository.
- `su2_smokes.py`: needs SU2.
- The T2 window points, row by row.
- The rows that did not change since 0d26c77: spot-checked last time.

**Files**
- /tmp/claude-0/s/755704392552/scratchpad/b1drows2/reports/turbmom_ops/benchmark_1d_design.md
- /tmp/claude-0/s/755704392552/scratchpad/b1drows2/tools/b1d_rows.py
- /tmp/claude-0/s/755704392552/scratchpad/b1drows2/reports/turbmom_ops/b1d/rows.json
- /tmp/claude-0/s/755704392552/scratchpad/b1drows2/data/rough_wall/README_source.txt
