# Had A1 really arrived? Rule, fixed before A1's word is looked at (Emmeline, 2026-12-26, allowed by Ada)
Pushed while A1 runs; last seen at round 26, still far from settled (rate 0.33).
**Why.** A1's loop holds F and S in each renewal and may remove only a few per cent of the error a round, so its residuals can look small too early.
**What.** A1's last state is carried on with the same equation, even net, ages, border and box, but with Fitzwilliam's `renew_together` (only the memory G held; `claude/push-fast-sum`, 994e9d2f): pseudo step 0.5 for R and U, inner tolerance 0.1, at most 20 inner steps, then the same mixing of the last eight states.
**At most 30 evaluations.**
- **Converged** when for three evaluations running the bulk velocity, the energy and the largest <uv> each change by less than 0.05%, the sum of changes still to come (last change times q/(1 - q), q the ratio of the last two, as it is; a quantity whose last change is below 0.002% passes whatever q is) is below 0.1%, and all residuals are below the lines of the tenfold step of plan.md, as changed on 26 December, the point-by-point momentum miss below 0.005.
- **Arrived:** converged, and bulk velocity, energy and largest <uv> **each** within 0.5% of A1's.
- **Not arrived:** converged, but one of them is further off. A1's word stays in the table.
- **No answer on arrival:** not converged after 30, a map without certificate at the end, or energy above 1e4. That is never read as "settled".
- *A1 without a settled word:* the same run is made and called "second attempt"; its word is this page's "converged" or "no answer", and A1's word stays.

Both words are reported side by side; this one doesn't replace the first. The negative-average line of plan.md is read on the end state too. Only changes in per cent are printed. The same is done for any other run whose number is quoted.
**What it doesn't test:** both ways of renewing share the evaluation (memory, cap, sums), so a fault there would be missed.

**Added 2026-12-26 after the ruling (Aldous, `judge/push_bench_ratio_gate.md`, condition 9), before any arrival run:** A1's word stays in the table. Every sentence of plan.md that needs 'A1 settled' needs 'arrived' as well; 'not arrived' and 'no answer' make A1 screen-grade. Comparisons between runs use the carried-on states of both. After 'died' it isn't run. A second attempt that ends 'converged' is screen-grade.

**Program, 2026-12-26 06:40 UTC, before any arrival run:** `renew_together` in Fitzwilliam's newer version, which lets no motion lose more than four fifths of its energy in one step (the older one could make averages negative). That bends the way, not the end: every residual here is computed afresh from the state. Repeated on the first user with 24 modes: from 10% off, "arrived" after 12 evaluations.
Fitzwilliam also withdraws "3 to 5 evaluations" where the cap acts: a made-up steady state with the cap was left by both renewals, theirs and the bench's (`push/fast-sum/with_cap.log`). They can't tell whether that is their state or form 1c.

**Corrected 2026-12-26 after a ruling:** "that bends the way, not the end" holds for a settled state only. The same hold creates energy, so V-A1's "no answer on arrival" may be the hold's doing. It says nothing about A1's state, the mixing or form 1c. `renew_together` with this hold isn't used again.
