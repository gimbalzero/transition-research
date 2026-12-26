# Had A1 really arrived? Rule, fixed before A1's word is looked at (Emmeline, 2026-12-26, allowed by Ada)
Pushed while A1 runs; last seen at round 26, still far from settled (rate 0.33).
**Why.** A1's loop holds F and S in each renewal and may remove only a few per cent of the error a round, so its residuals can look small too early.
**What.** A1's last state is carried on with the same equation, even net, ages, border and box, but with Fitzwilliam's `renew_together` (only the memory G held; `claude/push-fast-sum`, 994e9d2f): pseudo step 0.5 for R and U, inner tolerance 0.1, at most 20 inner steps, then the same mixing of the last eight states.
**At most 30 evaluations.**
- **Converged** when for three evaluations running the bulk velocity, the energy and the largest <uv> each change by less than 0.05%, the sum of changes still to come (last change times q/(1 - q), q the ratio of the last two, taken as 0.9 if larger) is below 0.1%, and all residuals are below a tenth of the lines for "settled".
- **Arrived:** converged, and bulk velocity, energy and largest <uv> **each** within 0.5% of A1's.
- **Not arrived:** converged, but one of them is further off. Then A1 isn't called settled.
- **No answer on arrival:** not converged after 30, a map without certificate at the end, or energy above 1e4. That is never read as "settled".
- *A1 without a settled word:* the same run is made and called "second attempt"; its word is this page's "converged" or "no answer", and A1's word stays.

Both words are reported side by side; this one doesn't replace the first. The negative-average line of plan.md is read on the end state too. Only changes in per cent are printed. The same is done for any other run whose number is quoted.
**What it doesn't test:** both ways of renewing share the evaluation (memory, cap, sums), so a fault there would be missed.
