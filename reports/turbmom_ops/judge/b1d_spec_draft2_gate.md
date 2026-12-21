# Judge GATE: 1-D benchmark SPEC draft 2

JUDGE REPORT  mode=GATE  item=reports/turbmom_ops/b1d/SPEC.md (draft 2)  commit=cd27980
VERDICT: **NOT FROZEN** (mode wording: NOT TESTABLE as written)

One-sentence reason: draft 2 closes most of the earlier list, but nine rows (seven supersonic, two ΔU⁺) have a centre or an input that contradicts their own source data, the sink-flow free stream still has a fork, and section 11 leaves every band open.

Paths are relative to /tmp/claude-0/s/755704392552/scratchpad/b1d_spec/ ("Design" = reports/turbmom_ops/benchmark_1d_design.md).

## FINDINGS (most serious first)

**1. The supersonic channel centres do not match their own profiles (4 rows, 1% band).**
- `rows.json` takes C_f "as printed in the file header" and gives no normalisation. SPEC section 4 fixes Re_b and M_b, not C_f.
- I integrated the committed profiles with C_f = 2τ_w/(ρ_b u_b²). The committed log `validation/turbmom_compressible.log` already prints the same values:

| Row | Centre in rows.json | From the profile | Centre is off by |
|---|---|---|---|
| CH15A | 0.00608 | 0.00779 | −22% |
| CH15B | 0.00499 | 0.00640 | −22% |
| CH15C | 0.00418 | 0.00535 | −22% |
| CH3 | 0.00982 | 0.00700 | +40% |

- The three pipe rows match this definition (0.00874, 0.00738, 0.00621).
- I also tried ρ_w and centreline normalisations on the channel. None reproduces the headers.
- With the pipe's definition, a model that reproduced the DNS exactly would fail all four channel rows.
- Earlier row gates, including the judge's, missed this.

**2. The supersonic pipe Reynolds number is defined wrongly (3 rows).**
- SPEC says "Re_b and M_b as defined in `rows.json`". That file (and the data README) says 2u_bR/ν_w for the pipe.
- With ν_w = μ_w/ρ_w, the profiles give 8143, 20234 and 43875. With ρ_b they give 5896, 14599 and 31498. The stated values are 6000, 14600 and 31500.
- So the data use 2ρ_b u_b R/μ_w. Taking the text literally sets a Reynolds number about 28% too low in the data's own definition. That is several percent on C_f by a Re^(−1/4) estimate, against a 1% band.

**3. The new ΔU⁺ definition does not measure what the centre measures (2 rows).**
- The centre is the authors' value against ln(y⁺)/0.4 + 5.2. SPEC scores smooth minus rough, averaged over 0.2 ≤ y/H ≤ 0.3.
- I applied SPEC's definition to the DNS itself: the committed Yang profiles, and Hoyas-Jimenez smooth channels interpolated in Re_τ.

| Re_τ | SPEC definition on DNS | Centre | Difference | Band |
|---|---|---|---|---|
| 750 | 7.99 | 7.57 | +0.42 | 0.3 |
| 1000 | 8.90 | 8.58 | +0.31 | 0.3 |

- The reference data therefore fail their own row at 750 and sit at the edge at 1000.
- The rough y origin is also unstated. The file uses y − d with d = 0.092H. Measuring from the bottom instead gives 9.35 and 10.36.

**4. The bands are both fixed and open.**
- Section 5 says centre and band "are fixed before any model is scored". Section 11 item 3 leaves replacing all 108 floors to an owner decision not yet made.
- By SPEC's own text, no reference model may be scored until that is settled.

**5. Sink flow, k-ω and SST: the limit is not uniquely defined (6 rows).**
- The physics correction is right. I re-derived that k = ω = 0 is the only similarity free stream.
- The procedure says only that "μ_t/μ outside the layer [is] reduced tenfold".
  - Reading A holds k_∞ at the design section 6 value, so ω_∞ rises tenfold each time. That is the opposite of "ambient values taken to zero".
  - Reading B lowers k_∞ at fixed ω_∞.
- The outer edge of the domain is also not given.
- I did not show that a verdict flips.

**6. The solution-selection rule has gaps.**
- "ν_t = 0 everywhere" cannot catch a laminar S-A sink-flow solution, because the ambient ν̃ = 3ν gives ν_t/ν ≈ 0.21.
- If one start goes laminar and is discarded, the row could be scored on the other or called "not unique". If both do, no status is named.
- Re_τ in the starting state is undefined for sink flow and for flows with two unequal walls. The split of ν_t into k and ω is not given.

**7. The kept and replaced design clauses are incomplete.**
- **A1.2** is not listed as kept. SPEC sends the reader to section 4.1, whose Re_τ floor is 1% (DNS), while `rows.json` uses 0.5%. The numbers in `rows.json` settle it, but the citation is wrong.
- **Section 19 N2** required the two Yang rows to be relabelled "cal" for k-ω and SST before any F5 run. `rows.json` is unchanged since ca4a844 and still says "not named in source read" and "source not read". SPEC section 9 counts fitted rows apart, so the count would be wrong.
- **Section 7** describes k-ω as having "the stress limiter in the klim form". The klim is the k-production limiter, min(P, 20β*ρωk), and is separate from the stress limiter (`tools/su2_patches/0002-wilcox2006-komega.patch`). Design section 6 has it right.
- **F5 headline.** Section 6 admits a family when "all of its rows have been run". It does not say whether F5 may enter with 7 rows while transitional roughness has none.
- The version string in `rows.json` still says no model has been run on any row.

**8. Two statements about the supersonic settings are not supported.**
- S/T_w = 0.41 "within 0.3%" in all eight files: I get 0.37% for CH3 and 0.43% for P3. The other six are within 0.1%.
- Pr = 0.71 "as in the source simulations" is stated only in the pipe README. The channel README gives no Pr, and the SU2 branch used 0.72 for the channel (D5).
- Uniform force per volume is supported for the channel.

**9. The disclosed SU2 split depends on the reading.**
- My recount of the 2b86a5b run files gives S-A 11 passes.
- Applying the grid tolerance per row, k-ω has 2 passes and 11 unsettled, and SST has 4 and 4.
- SPEC's 0/13 and 3/5 follow if both walls of a case must settle together. The totals agree (13 and 8).
- The "at least 7" k-ω rows from the spectral values are confirmed.

## Previous must-fix items

| # | Item | Status |
|---|---|---|
| 1 | Known results | Closed; see finding 9 |
| 2 | Rotating frame | **Closed**; one rule for all models, consistent with the recorded decision |
| 3 | F8 claim and free stream | **Partly**; claim fixed, limit ambiguous (finding 5) |
| 4 | ΔU⁺ extraction | **Not closed**; defined, but inconsistent with the centre (finding 3) |
| 5 | F6 settings | **Not closed**; gas and forcing fixed, C_f and pipe Re_b not (findings 1, 2) |
| 6 | Multiple solutions | **Mostly closed**; gaps in finding 6 |
| 7 | Clause conflicts | **Mostly closed**; setup gates and k-ω roughness resolved, finding 7 remains |
| 8 | Solver check | **Closed**; 0.1%, per-model coverage, and a disagreement outcome |
| 9 | Checked off | **Closed**; needs F7 and transitional roughness, and names `principle-c1` |

## Can the 108 rows be frozen for interim "wall-bounded 1-D" scoring?
- **Open F7 and transitional rows (items 1 and 2): these do not block.** The interim label and "check nothing off" are honest.
- **Open bands (item 3): this blocks scoring** until the owner's decision is recorded.
- **Not all 108 rows are ready.** Nine are defective (F6: 7, ΔU⁺: 2), and the six F8 rows are not uniquely defined for k-ω and SST. I found no definition fault in the other 93.

## MUST FIX BEFORE FREEZE
1. The C_f definition and centres of the four supersonic channel rows.
2. The Re_b definition of the three supersonic pipe rows.
3. A ΔU⁺ definition and centre that refer to the same quantity, with the y origin stated.
4. The recorded owner decision on the bands.
5. The sink-flow ambient limit for k-ω and SST: what is held, what goes to zero, and where the edge is.
6. The laminar-solution test and the status when one or both starts are discarded.
7. The kept-clause list (A1.2, section 19 N2 with the Yang labels applied), the klim wording, and whether F5 may enter the headline on its 7 rows.

Text corrections, not blocking alone: the 0.3% claim, the source of the channel Pr, the per-row or per-case basis of the SU2 counts, and the stale version string.

WHAT THE RESULT MAY CLAIM: nothing yet. Once fixed, converged 1-D scores on "wall-bounded 1-D" rows with chosen bands.

WHAT IT MAY NOT CLAIM:
- blindness;
- completeness of 1-D momentum transport;
- comparability with SU2 or v7 scores;
- that the bands are measurement uncertainty (every w is a chosen floor, and 92 primaries were not read).

WHAT I RAN: `tools/verify_logs.py` on `validation/turbmom_b1d_rows.py` (OK); read-only recounts of `rows.json` (108 rows, 82 cases, 2 unseen), the DNS files, the spectral CSV and the SU2 run files; a read-only GitHub API look at the new 1-D solver branch, whose latest commit adds only a state note.

NOT CHECKED:
- primary papers, including the channel's C_f definition and Pr;
- the C_f normalisation of the annulus, curved-channel and injection rows against their profiles;
- any turbulence-model solve, so no flip is shown for findings 5 and 6;
- the SU2 runs themselves (read, not re-run);
- the uncommitted supersonic SU2 values;
- the sealed vault.

FINAL: **NOT FROZEN**. Must-fix items 1-7 above.
