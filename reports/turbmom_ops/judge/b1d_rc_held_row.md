JUDGE REPORT  mode=GATE  item=B1D side columns, held row and opening conditions  commit=5c837632

VERDICT: OPEN WITH LABELS, once the script changes in ruling 3 and one sentence on the page are committed and tested on invented records. No further round with me is needed if they are done as written.
One-sentence reason: SPEC accepts the held row because the full correction moves its quantity by less than a tenth of the limit. B and C meet what I asked, apart from three printing cases and one missing sentence.

**1. THE HELD ROW: ACCEPT**

Row: `rotating_pipe.lambda.Re0_3020.16.N4.case35`, SST-VRC. Record: 8f0322c9287adb7a0e24ef89349f672e9297b4e50ed3a1d4ba9cf347ebc302ab.

- **Basis:** SPEC section 4: "Accept" if adding the full correction once changes the quantity by less than a tenth of the step-2 limit, for every flagged solve; "the status worked out from the record then stands". The committed check says yes. My rerun of it gives identical output.
- **Precedent:** the two version 1 rows were ruled "unconverged" because their shift was not shown to be small. Here it is shown, so the same rule gives the other answer.
- **Off-row check:** the ruling does not need one. I ran one anyway to test the explanation. Case: SST-VRC pipe, Re_b 1.2e5, N 3.5, start 1, ordinary tolerance.

| intervals | max mu_t/mu | correction | lambda shift / limit | correction in u | k residual / largest term |
|---|---|---|---|---|---|
| 200 | 4e-35 | 7e1 | 8e-13 | 6e-16 | 2e-3 |
| 400 | 2e-35 | 1e2 | 4e-13 | 5e-16 | 6e-2 |
| 800 | 1e-37 | 1e11 | 0 | 2e-16 | 0.25 |

- **What this shows:** there the flag comes from k, which has vanished. The velocity is solved to rounding. k itself is not solved, but it is too small to matter. This is a likely cause for the row, not shown for it.

**How it is printed, whatever its status.** Acceptance removes only the hold. My earlier finer-grid ruling then applies, because "held" had hidden which case it is.

| status from the record | finer-grid case | printed |
|---|---|---|
| laminar | any | "laminar"; no value, error or start values |
| turbulent | only "finer grid failed", and a finer grid solved | "inside the limit" or "outside the limit", with value, error and starts |
| turbulent | moved, or no finer grid solved | "turbulent"; no value, error or start values |
| unconverged | any | that word; no value, error or start values |
| not unique | any | that word; both start values, as SPEC says |

**Exact words**
- **Always:** "Held by SPEC's correction test, then accepted by the judge without seeing the value: in at least one solve the Newton correction is above 1e-5, but adding it moves lambda by less than a tenth of the grid limit. This does not show that every unknown is solved."
- **If laminar, add:** "Laminar: the correction removes the turbulence here; no turbulent answer to compare." Then: "Off the rows, at N 3.5, the same flag came from the vanished k alone; the velocity was solved."
- **If the finer-grid case is "moved, or no finer grid solved", add, laminar or not:** "not confirmed by finer grids; possibly a coarse-grid state"
- **If turbulent, add:** "No turbulent two-code comparison at this rotation."
- **Always keep:** the finer-grid label itself, the failed checks and the guard label.
- **Above the table:** "Held rows (SPEC section 4): none open. Held and accepted by the judge: rotating_pipe.lambda.Re0_3020.16.N4.case35 [SST-VRC]."

**2. B AND C**

**B: met, with three gaps.** I ran the script on 54 invented record rows with the real published S-A and SST files. All 54 rows printed, and every parent status was found. The labels were right for the rotating channel, pipe N 1 and curved R3, and the held row printed no value. The 6 tests of the table and the coarse-grid check pass.
- (decides) `judged()` returns "held" before anything else, and `finer_case()` returns "held" for this row. So the ruling above cannot be printed yet.
- (limits) A laminar row whose finer grid moved prints no "not confirmed by finer grids". The laminar branch returns first.
- (limits) If the tighter tolerance moves a value beyond its limit, the row is "unconverged" but the script prints both start values. By SPEC step 3 such a start fails, so they must be blank. I do not know whether any row is in this case.

**C: met, with one sentence missing.** The thresholds are those of the off-row script. The swirl rule is sound: 1e-12, against 2e-21 measured. It was committed at bee23508, before the held result.
- (limits) In a laminar state the criterion will probably mark the row because of k alone. In my off-row case k's residual ratio was up to 0.25, against `glob <= 1e-4`. The thresholds stay. Add to section 14 before opening: "In a laminar row, a mark that comes only from the turbulence variables is named as such and does not change the status."

My finding 5 and the narrower wording are on the page as I asked.

**3. MAY THE HELPER GO ON: YES, ONCE**

Commit these first, tested on invented records:
1. The release applies to this row, this model and this record hash only. The script checks again that the shift is below 0.1, and refuses otherwise. Any other held row still prints "held".
2. For the released row, the finer-grid case is worked out as if it were not held. The table and words above are used.
3. "Not confirmed by finer grids" is also printed on laminar rows where it applies.
4. Start values are printed only for turbulent rows with a value and for "not unique".
5. The section 14 sentence.

Tests must cover each line of the status table and a wrong hash. Then open once and publish whatever is printed. If the script refuses, or a row fits no label, stop and come to me: do not adapt the script after seeing a value. The "may not claim" list of my last report still holds.

WHAT THE RESULT MAY CLAIM for this row: its SPEC status, with the words above.
WHAT IT MAY NOT CLAIM: that the row is fully solved; that its k or omega means anything if it is laminar; that the off-row cause is proven for the row.

NOT CHECKED
- Any value, status, correction or finer-grid label in the records. The held script was rerun and printed only yes/no and hashes.
- Off-row: 1600 and 3200 intervals, the tighter tolerance, start 2 and N 4.6. I stopped that run.
- The changes in ruling 3, which do not exist yet.

DISCLOSURE: my off-row case is a neighbour of this row and was laminar, so I have a strong hint of its status. The ruling does not depend on it. The worktree is unchanged and my scratch files are removed.

*Corrected later by the same judge on the curved R3 rows: [b1d_rc_r3_label.md](b1d_rc_r3_label.md).*
