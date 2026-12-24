JUDGE REPORT  mode=GATE, short ruling  item=b1d/v2_tid.md  commit=2e5af25b

- **Stage one, T-ID: GO** at 2e5af25b, once text changes A and B below are committed. No code or limit changes.
- **Stage two, T-ROT: GO WITH CONDITIONS**: only after an OPEN, COUNTED and its audit, and after changes C and D are coded and its made-up check is rerun.

*Store this as its own file. The runner accepts a report only if it holds exactly one line per stage, so appending this to `v2_tid_gate.md` would close it.*

## 1. The slow-run check: samples, not the check
- I ran the author's code on my own twelve seeds per case. It returns my earlier numbers exactly: 8.2 to 18.6 and 9.3 to 16.0. On the author's seeds it gives 5.0 to 22.2 and 6.6 to 17.0.
- **My "24 of 24 caught" was a small-sample result and overstated the check.** The 40-set figures replace it.
- The committed log supports the claims: 71 of 80 caught with both trends, 6 of 80 missed by both, 3 split; false alarm in 2 of 80.
- **One claim needs narrowing.** "No two-law set ended FIXED or as a counted OPEN" holds for the 12 sets run through the full rule. The 80 sets were run on best fits only, so the final label of the 6 missed ones is not known.
- **The limit stays at 7.81.** Moving it now would be tuning to made-up results.

**Change A.** Put this in section 4, and beside every outcome other than MISFIT:
> "No misfit was found. This does not show that one set holds at all shear numbers. In made-up data where the constants switch between LRR's and SSG's from slow to fast shear, the check missed 6 of 80 sets with both trend forms. With one law it raised a false alarm in 2 of 80. Smaller or other changes were not tested, and SSG's quadratic slow term is not seen at all."

In section 5, add "in the twelve sets run through the complete rule" wherever the two-law outcomes are summarised.

## 2. UNDECIDED: acceptable, with a reading fixed now
The label stays, so the code stays. The runner already prints both forms' outcomes. What may be done follows from the pair.

**Change B.** Add to section 4:
> "UNDECIDED always keeps the exception shut. If the two forms give FIXED and OPEN, NOT COUNTED, what may be said and done is as for OPEN, NOT COUNTED: the law may be fitted on the list alone, and the constant at its yardstick is named. If either form gives MISFIT, it is treated as MISFIT. If one gives OPEN, COUNTED and the other FIXED or OPEN, NOT COUNTED, the law may be fitted on the list alone, and the report says that the answer depends on the assumed trend."

This is a clarification of consequences, made before any real number. It opens nothing.

## 3. g1 in T-ROT: not intended
g1 has no yardstick, so it can never be named, and it trades against g1\*. Binding it can fail a right law, and did so in 2 of 24.

**Change C.** Rule 4 becomes:
> "All five are refitted together. Of g1\*, g3\*, g4 and g5, those not named must stay inside their stage-one 95% intervals; if one leaves, no single set fits. g1 has no yardstick and is not bound by this line; rule 2 limits it with the others. If it leaves its interval, that is reported."

This loosens the rule, and the page must say so. It is acceptable because no real number exists and rule 2 still limits all five together. The rerun must show that two different laws are still caught.

## 4. "Named" in T-ROT: only the constants that count
An open constant that does not count gives no reason to use the exception. The author's reading would also let T-ROT end in "does not fix g4", for a constant already ruled irrelevant.

**Change D.**
> "'Named' means the constants that count in stage one, with both forms of the trend. If no constant counts with both, stage two is not run. An open constant that does not count is bound by rule 4 like the others."

In the code, `named` is now `one["named"]`, which holds every open constant and comes from the 1/Re_λ form only.

## 5. Are changes 1 to 11 in?

| Change | State |
|---|---|
| 1 to 7 | in as worded; I checked text and code |
| 8 | in: the fitted trend is taken out before rule 3 |
| 9 | in as I worded it; replaced by C and D |
| 10 | in: final verdict from three readings, the interval test and rule 4 |
| 11 | in |

- **Reproduction:** `turbmom_v2_tid_penalty` and `turbmom_v2_tid_madeup` reproduce (verify_logs OK).
- **Runner:** it refuses without a committed report that says GO, and stage two refuses without stage one's outcome. I tried both refusals. Every fit and printout that stage one uses ran without error on one made-up set.
- **Known before the run:** at the page's errors no in-class made-up set gives OPEN, COUNTED (0 of 18; 0 of 36 with the "told x 2" and trend cases). The run mainly tells MISFIT from no misfit.

**MAY CLAIM after stage one:** what the table in section 4 of the earlier gate allows, with sentence A beside any outcome other than MISFIT.
**MAY NOT CLAIM:** that no misfit means the form is right; that the check is certain; that a class is dead.

**NOT CHECKED**
- `turbmom_v2_trot_madeup` was not replayed to the end: my run was cut off at two minutes. It must be rerun for C and D anyway.
- The final labels of the 6 missed sets, and any two-law change smaller than LRR to SSG.
- Stage one was not run and no model was evaluated on real data. My worktree and scripts are removed; nothing was committed.
