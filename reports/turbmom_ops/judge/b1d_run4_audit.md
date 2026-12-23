JUDGE REPORT  mode=AUDIT  item=B1D runs 4 and 5 (S-A, k-omega 2006, SST on the five F7 rows)  commit=ab4767c2

**VERDICT: UPHELD WITH LIMITS.** All 15 values, statuses and pass/fail calls stand.

I re-solved every row bit for bit and found no invalid state. The limits are about labels, and one opening condition that was not met when the records were opened.

## RULINGS PER ITEM

**1. Tables follow from the records: UPHELD (decides).**
- All 15 records match the sealed SHA256SUMS. Those two files have the hashes given in launch4 and launch5. `runs.jsonl` is the two sealed run lists joined.
- My own code gives the same errors and the same 1 / 4 / 4 passes. Every accepted pair, start pair and tight-tolerance value is within its limit.
- Using the 3200-interval value instead changes no verdict.
- Running the wrapper and publish step again gives identical `answers.json` and notes. `scores.md` differs only by the added publish-call line.

**2. The wrapper: UPHELD.**
- It lets nothing through that I could construct. It refused a missing record, an added wall record ("unknown row") and a changed band.
- `b1d_publish.py` then checks again against the full row list.
- `minor`: the run 4 README mentions one refusal by the adapter. Your prompt says there were two.

**3. Opening conditions: UPHELD WITH LIMITS.**
- `limits`: SPEC section 12 says sealed runs "get a check of the signs before they are opened". Section 9d is an argument, not a check, and says itself that a patch of zeros could pass the residual test. **The condition was not met at opening.** The README discloses this.
- The gap is now closed by my re-solve of all 15 rows, both starts:

| Check | Result |
|---|---|
| Records | bit-identical starts and grid values, 15 of 15 |
| Accepted and check solves examined | 296 |
| Nodes with k, omega, nu_t or nu~ ≤ 0 | 0 |
| omega nodes under the 1e-30 floor | 0 |
| Smallest ratio to ambient | k 0.60, omega 0.67, nu_t 0.02 |
| Turbulence-equation residual, unclipped, over the field's largest term | at most 5.2e-8 |

- `minor`: relative to each node's own largest term, the residual is larger in two places.
  - S-A in the free stream reaches order one. In the two finest-grid states I located, those terms are at most 6e-13 of the field maximum.
  - k-omega at r = 0 on 800 intervals reaches 7.4e-3 in the k equation. That grid is the coarse half of the accepted pair. The page reports such failures in momentum only. S is not affected.
- The round-wake sweep log is acceptable as assembled. That flow is not scored and no published number rests on it. It may not be called replayed by one command.

**4. k-omega at r = 0.6: status stands, "turbulent, pass, finer grid failed" (decides).**
- 400 and 800 agree within 4.2e-4, which is what SPEC section 4 asks for.
- 1600 failed again from both starts. 3200 moves S by 0.017%.
- My own solver converged there to 0.06842, against the published 0.06849.

**5. Sparse-solver crashes: no published number is in doubt.** All 15 rows reproduce bit for bit, and the residual I checked uses no factorisation. The cause remains unknown. I used the same CPU model, so this says nothing about another processor type.

**6. The values are those of the published models: UPHELD WITH LIMITS.** I checked the implemented terms against the similarity equations and the published models. Independent values:

| Row | Mine | Published run, 3200 |
|---|---|---|
| S-A plane jet / round jet | 0.14357 / 0.25656 | 0.14357 / 0.25656 |
| S-A wake / r = 0 / r = 0.6 | 0.11636 / 0.08297 / 0.06544 | 0.11635 / 0.08297 / 0.06544 |
| k-omega wake / r = 0.6 | 0.11033 / 0.06842 | 0.11048 / 0.06848 |
| SST plane jet / round jet (adaptive collocation, larger ambient) | 0.11041 / 0.12627 | 0.11036 / 0.12622 |
| SST wake / r = 0.6 | 0.06243 / 0.0702, both still falling with the grid | 0.06223 / 0.06950 |

- S-A plane jet, S-A round jet and S-A r = 0 come from my coarser grids. My finest grids there drifted and did not converge.
- For k-omega, integral balances with spline derivatives fall to at most 5e-5 (k, omega) and 3e-3 (momentum) on all five rows.
- `limits`: my segregated solver collapsed on SST jets and on SST and k-omega at r = 0. It gives no evidence there. The k-omega jets and r = 0 rest on the balances and the second code. SST r = 0 rests on the second code and earlier rulings.
- `limits`: the SST omega balance is off by 1 to 3.5% on every grid. In the plane jet, where I located it, all of it sits at the outer edge. There omega drops over about 8 cells however fine the grid, and inside the layer the balance closes to 1e-6. So the SST edge is not resolved. In the jets, S from the resolved-edge run differs by 0.05% or less.
- From memory, not checked: Wilcox lists k-omega at 0.108 (plane jet), 0.094 (round jet) and a far-wake 0.326, which converts to about 0.11. All agree. The S-A values I recall (0.157, 0.248) differ from these by 9% and 3%. My solver supports the published run, and both verdicts would be the same.

**7. Labels: UPHELD WITH LIMITS.**
- `limits`: **the README table does not say that all five rows are calibration flows for k-omega 2006, and (unverified) for S-A.** SST's calibration is not known and may not be read as unseen. Only `scores.md` says this.
- `limits`: `scores.md` lacks the second-edition text that SPEC section 13 requires above every table. It prints the superseded figures "69 of 108" and "25".
- `limits`: `scores.md` says "Results may be called converged 1-D scores on the wall-bounded 1-D rows". No wall row is in it. The README warns about the headings only.
- `limits`: no row is marked single-code, which is correct by flow. For mixing, the second code was run at other ratios, not at r = 0 or 0.6. For k-omega it has no value at 0.65 in the comparison log and no valid one at 0.85. The ambient and domain procedure has one code only.
- `minor`: the wide wake limit (30%) and "not blind" are stated. Four of the five k-omega run logs are not empty, and their content is neither committed nor mentioned.

**8. Margins.**

| Passes at | S-A | k-omega | SST |
|---|---|---|---|
| half the limit | 1 | 3 | 1 |
| the limit | 1 | 4 | 4 |
| twice the limit | 4 | 5 | 4 |

At r = 0.6 the models lie at -17.1, -18.3 and -22.0% against a limit of 20.1%. The S-A fail there is by 1.9 points. That is far above the numerical error, but it does not separate the models.

**9. Before the next steps.**
- **Version 1 run:** no number needs repair. This report meets the "audited and upheld" condition once it is committed and read. The other conditions in the version 1 ruling still hold.
- **Joint k-epsilon document:** these must be settled first:
  - The joining step is committed and checked, and leaves these 15 answers unchanged. The present wrapper is fixed to three models.
  - The section 13 text and the calibration labels stand above the tables.
  - k-epsilon is labelled "calibration unknown", and single-code where that applies.
  - The k-epsilon records' own sign check is done before opening, not argued.

## WHAT THE RESULT MAY CLAIM
- "On the five free-shear rows, converged 1-D solutions of S-A, k-omega 2006 and SST lie inside the limits on 1, 4 and 4. The limits are the scatter of measured spreading rates. The rows are calibration flows for k-omega and (unverified) S-A, unknown for SST. Not blind."
- The S-A misses on both jets and the wake, the k-omega miss on the wake and the SST miss on the round jet exceed the limits by far more than any numerical error.
- With the wall rows, **shown split**: S-A 26 + 1, k-omega 25 + 4, SST 18 + 4 of 110 + 5. All three also fail the two injection/suction rows, so the totals are 27, 29 and 22 of 115, or of 117. The first-edition count stands beside it (SPEC section 13).

## WHAT IT MAY NOT CLAIM
- Blindness, prediction, accuracy, or "wall-bounded" for these rows.
- A ranking from the sums. S-A leads k-omega on walls (26 to 25), and the order reverses only through k-omega's own calibration flows. SPEC bars comparing counts across families until the calibration labels are reconciled.
- That r = 0 or r = 0.6 orders the models, or that the SST wake pass (30% limit) shows accuracy.
- That no solution exists at 1600 intervals, that the SST edge is resolved, or that signs were checked before opening.

## WHAT I RAN
- My own recompute, the full re-solve of 15 rows, the wrapper and publish tests in a clone (now deleted), and three independent numerical checks.
- The exact-solution log reproduces, run directly.

## NOT CHECKED
- `tools/verify_logs.py` failed on "git worktree add"; the disk was full at the time, partly from my own files. `serr` and `rowlimit` hit my 50 s time limit. `mms`, `spec`, `compare`, `residual` and the round-wake sweep were read or cited, not replayed.
- Another processor type, the primary model papers, the targets' sources, and the crash cause.
- Any record outside run 4 for its values. My wrapper test copied one SST wall record from run 2, which was refused; nothing in it was displayed. No sealed directory and no injection/suction data were opened.

Scratch files: /tmp/claude-0/s/755704392552/scratchpad/jaudit4 (`rows.py`, `res_*.json`, `integ.py`, `mine.py`, `bvp.py`). The audited worktree is unchanged.
