JUDGE REPORT  mode=AUDIT  items=push/bench/audit_late_checks.md (RT5x, RT1w), audit_half_step.md (RT2x)  commit=255af248  (Leopoldina, 2026-12-27)

**VERDICT: both UPHELD WITH LIMITS.** The frozen table gives the words claimed and the numbers come out. One sentence is wrong: that a difference of 2 to 3% "can't be laid to the cut".

**1. Guard and course: in order.** Guard and WORD lines in all three logs; program 038a5f57 and commands as planned, tools unchanged since. RT5's and RT2's tracks stand in RT5x and RT2x digit for digit. RT2x's rows pushed up to t = 9.08, 10.86, 13.38 and 16.93 stand unchanged in the final csv; no kink at 8.00, 10.84, 13.41; basis the same three times; the whole state is saved each step. Nothing speaks against the restarts; I replayed none. [minor] The 02:17 launch is after "no start after 01:00 UTC", but the page lets a stopped run go on: no breach. [minor] 64883ac0 isn't in this checkout, so RT2x is compared with its branch only to 16.93.

**2. Numbers, my own lines**
| Off RT1, any time | Energy | Largest <uv> | Slopes a unit |
|---|---|---|---|
| RT5x, t = 1 to 10; 10 to 20 | 0.06%; 0.04% | 0.05%; 0.04% | +0.0017, +0.0019 (RT1 +0.0016, +0.0019) |
| RT1w, the same | 0.06%; 0.04% | 0.04%; 0.04% | the same |
| RT2x, 1 to 8; 8 to 10 | 1.6%; 2.6% (t = 9.56) | 1.7%; 1.2% | - |
| RT2x, 10 to 17; 12 to 17 | 2.2%; 0.6% | 0.5%; 0.4% | 10 to 17: +0.0002, +0.0004 (RT1 +0.0010, +0.0007) |

From the start RT1w 0.13%, 0.18%; RT5x 0.09%, 0.14%. RT5x against RT1w 0.02%. Averages below -1e-12: RT1 at 987 of 1000 steps, RT5x at 7 (last t = 0.14), RT1w at none. Budgets, from the logs: at most 0.03%, 0.03%, 0.01%.

**3. Words: right, all three,** with the cut at 1.5 only. RT2x gives no "lives": from t = 7 to 17 its energy slope is +0.014 (RT1 +0.016), outside the line in both.

**4. The step, 2.6% for 1.7%.** [decides, wording] RT1 and RT4x share step and program and are equal until births are dropped: their difference *is* the cut's, as computed. Open is its size at a finer step. The step is as large only in energy, near t = 9 to 10.5:
| Energy; <uv> off RT1, % | t = 9.5 | 10 | 10.5 | 11 | 12 to 17, most | mean, 10 to 17 |
|---|---|---|---|---|---|---|
| Half step | +2.6; +0.2 | +2.2; +0.5 | +1.4; +0.4 | +0.7; +0.2 | 0.6; 0.4 | +0.4; 0.0 |
| Cut at 3 | +1.0; -0.6 | +2.4; +0.9 | +3.0; +2.1 | +2.5; +2.8 | 1.6; 1.4 | +1.0; +0.7 |

- **RT4x:** its judged sentence stands ("agree within about 3%"). Add **(A)**: "Near t = 10 half a step moves energy about as much as the longer cut does (at most 2.6% and 3.0%), so the size of the cut's effect on energy isn't known there. In <uv> from t = 10.5 to 12 the cut's effect is clearly the larger. RT4x itself has no half step."
- **RT6:** "missed", "depends on the cut, above all <uv>" and the deeper dip (0.571; RT2x 0.608) stand; for <uv> more firmly. In its judged sentence "past t = 8 at step 0.02 only" becomes "all at step 0.02; half a step was tried with the cut at 1.5 only". In the audit, "at most 1.7% to t = 8. Neither grows" becomes "at most 1.7% to t = 8, 2.6% (energy) at t = 9.56, and at most 0.6% from t = 12 to 17: it swells in the rise and falls back". Under "Size", "by up to 1.7" becomes "by up to 1.7 in <uv> (about 0.5 at t = 9, where the misses are largest) and 2.6 in energy". "RT4x's 'over 5%' isn't safe" stays.
- **RT1:** word untouched. Its excess isn't the step's, to t = 17: 25 to 29% at half step, 24 to 29% without. The first audit's "shift of 0.08 units" doesn't carry past t = 8: from 8 to 10 the best single shift, 0.31, leaves 1.3% in energy, and <uv> asks for the opposite sign.

**5. Negative averages and the birth rule: earned for RT1,** since RT1w changes nothing else. It takes rule and border together. Not shown for another start, net or cut, nor that births whole keep averages possible in general.

**6. The energy excess: earned, narrowed.** RT1, RT5x and RT1w all end 26 to 30% above the exact runs. But this is one finding, not two, both still have a border, and the cut is at 1.5.

**7. Widest true sentence on RT1**
> "Screen-grade, checks of a known result: one start, one box, one coarse net, Re_tau 150. With its memory cut at 1.5 units, and with the bench's border and birth rule, form 1c keeps swirls alive for 20 units, from t = 10 on without a trend beyond 1% a unit. A border a hundred times finer and births entering whole, two checks that aren't independent, give the same word within 0.06% from t = 1; the memory cut at 3 units gives it within about 3%. Half the step stays within 2.6% in energy and 1.7% in largest <uv> from t = 1 to 17; from 17 to 20 there is step 0.02 only. One change was made at a time. A run that keeps every birth, to t = 10 only, differs by up to 8.9% in largest <uv>, so this run may not stand for the whole memory. The exact equations on the same waves, averaged over 128 draws with one common mean flow and no plane-average swirl, also keep swirls alive; form 1c's energy ends 26 to 30% higher. A cut can make a state look steady; this is no steady state of form 1c."

**May not be said:** "form 1c" without the cut; "lives" at half step; "converged"; "predicted"; three independent confirmations; another start, box or net; that memory fades, or that cap or fading keeps swirls alive; a steady state, friction, a real channel, a row; right or wrong.

**8. Corrections, exact words**
*audit_late_checks.md*
1. "tested to t = 8" -> "tested to t = 17".
2. Teaches 1 -> "In RT1 the small negative averages come from the bench's rule for births together with its border: with births whole there is none beyond rounding, with the finer border none after t = 0.14. One start, one net, memory cut at 1.5."
3. Teaches 2 -> "RT1's energy excess is made neither by the rule for births nor by the size of the border between 1e-6 and 1e-8. One finding, not two, with the memory cut at 1.5 only."
4. "not compared" -> "0.09%; 0.14%". "Both reduce the same thing" -> "Probably both reduce the same thing" (not measured). "Old births are the ones most reduced by the border, so" -> "Old births may be reduced more by the border (not measured), so".

*audit_half_step.md*
1. "This is as large as [...] can't be laid to the cut." -> text (A).
2. "by at most 1.2%" -> "by at most 1.2% from t = 8 to 10".
3. Attack 2 -> "The largest miss lies in a rise, where timing matters. But no single shift removes it: the best, 0.31 units, leaves 1.3% in energy from t = 8 to 10. None was taken off."

*book_entry.md*
1. Second sentence of the head -> "The late checks are judged, with limits."
2. "Half step changes it [...] to t = 20." -> "From t = 1, half the step changes it by at most 2.6% in energy and 1.7% in largest <uv>, to t = 17 only; a finer border and births entering whole, two checks that aren't independent, by at most 0.06%, to t = 20, with the same word."
3. After "larger swings at the end" add "; near t = 10 half a step moves energy about as much as this cut does".

**Not checked:** no run replayed, no state opened; budgets, guard and map certificates are from the logs; `verify_logs.py` not run (no flows allowed). When a csv was read is the author's statement; commit times agree. RT5x's and RT1w's launches: page and logs only. Exact runs: energy only. No closed, sealed or RT3 file opened. No safety control refused anything. My lines: `r.py`, `s.py` here.
