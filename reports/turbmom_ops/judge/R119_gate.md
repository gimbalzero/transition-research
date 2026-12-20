# Judge GATE: R119

JUDGE REPORT  mode=GATE  item=R119  commit=8df5bbc (branch claude/r119-baseline-r118-rows; read from the copy /tmp/claude-0/s/755704392552/scratchpad/r119_gate, with git read-only in /home/user/transition-research)
VERDICT: FROZEN WITH LIMITS
The rule, rows, targets, bands, convergence definition and comparison rule are all fixed by committed text and code, and I found no lever left for a post-hoc choice. The blind claim holds under R118's definition. One factual sentence in §7 is wrong, and some R118 audit and referee limits are not carried over.

FINDINGS (most serious first)
1. **§7: the frictionless-wall path is not "the KKH rows' path".** In `sigma.parallel` (sigma.py:537-546), when `tw_hi <= 1e-9*tw_lo` the code sets j0 = n−1, so the stressed wall owns the whole gap. Then `parallel_length` (baselines.py:66) caps l at 0.09 × 1, the half-gap, and there is no damping at y = 2. For Cheng and CPQS, τ(2) = 1 − 2/2 = 0 exactly, so this branch runs. The KKH rows use τ = tf − a·y with a non-zero upper-wall stress (scorecard.py:399-407), so they take the split branch. The frictionless branch has therefore never been run with the textbook length. This also weakens §8's "low by 4-6%" expectation, which was drawn from KKH. The behaviour is as the reservation describes: cap 0.09 × half-gap, whole gap owned by the stressed wall.
2. **The round wake path exists.** `_AXI` contains "round_wake" (sigma.py:1167), so `similarity_length` applies λ_axi 0.11 times the distance from the axis to f = 0.1 (baselines.py:106-112). Whether 0.11 holds for an axisymmetric wake is not checked; this is declared in §7 and §10.8.
3. **Blind claim: true under "no committed outcome".**
   - I ran `grep -i textbook` over every `validation/*.log` and `*.json`, every `reports/` .md/.log, and `git grep` over all 217 refs.
   - No file holds a textbook value on Sillero, Eitel-Amor, HRTF, Nagib, Superpipe, Rkein, Cheng, CPQS or the round wake.
   - `turbmom_d76_baselines.log` scores other baselines on Rkein (a constant and Clauser), not the textbook.
   - The neighbouring outcomes in §6 match `turbmom_ladder.log`: pipe +6.6 to +8.4%, ZPG −0.7 to +4.6%, KKH −4.0 to −6.0%, plane wake 0.037, round jet 0.0845, and the Bobke APG rows in band at 18 of 20.
   - Not verifiable: the uncommitted smoke tests of 2026-12-16 (ladder log, "Seen before the verdict rule was frozen").
4. **Comparison: c1's side is fully seen.**
   - The rule is lines.md:129-135. It was frozen on 2026-12-16 and its conditions are quoted exactly. The row set is R118's 57 c1 headline rows. I found no tuning lever.
   - lines.md defines the rule "on the bar's rows". R119 uses it on rows outside the bar; this is disclosed in §5.
   - c1's 33/57 is known, and §8 expects c1 to win. Nowhere does the reservation state plainly that only the textbook column is unknown.
   - It also omits that the same spec ("principle", ladder log line 14) did not beat the textbook on ladder steps 3 and 4 (ladder log lines 141-195).
5. **ARTEFACT override.** The ladder sets harness-floor values to "no value" for the baseline only. R119 scores through R118's `two_level`, which has no such class, so a textbook round wake at the bisection cap S = 50 counts as a band failure. That reading is unambiguous, but the reservation does not say the override is off.
6. **Limits not carried over from R118:**
   - Audit: "no physical conclusion on Rkein".
   - Referee: some Rkein failures are two-level resolved.
   - Referee: c1's Sillero 5/5 is not out-of-sample. This matters because those rows enter the comparison.
   - R118 §3.2: Superpipe rows 22, 23 and 26 may be affected by roughness.
   - R118 §12: the Superpipe κ/facility offset.
   - Audit finding 6: R118 committed no `.runs` file, and R119 does not require one for the ZPG launch count.

   Carried over: HRTF/Nagib (§10.6), CPQS in view (§10.1-2), restart and exit 137 (§4, §10.3), two-level only (§10.4), in-house interim (§10.5).
7. **The textbook column shares the c1 harness.** The remesh trigger and the similarity edge read sigma's edge (c 1.118). This is disclosed in the ladder log and the registry note, and it is a limit on calling the baseline independent of c1.

Checked and found correct:
- `src/` is unchanged from d9a1d31 to 8df5bbc (empty diff).
- `_sig_kw` passes `ladder`, and `_inflow_kw` returns {} for "principle".
- The row counts add up: 60 headline rows, 11 Int.
- The z values can be computed from the JSON err values and the bands.

**Ingredients.** κ 0.41, A⁺ 26, λ_w 0.09 (from memory, primary source not read), λ_plane 0.125, λ_axi 0.11, and the PTS points 0.1, 0.9 and 0.99. Chosen: δ per flow and the ownership branch. Nothing is new.

WHAT THE RESULT MAY CLAIM: the textbook's pass counts on these rows, and the lines.md verdict of c1 against it on the 57 comparison rows. Both are in-house interim readings. The textbook rows are blind in the sense that no committed outcome exists for them.

WHAT IT MAY NOT CLAIM: a ladder step, a bar change or a win over S-A or k-ω. It may not claim that the comparison is blind on c1's side, or that its rows give no information about the outcome (§6). It may not claim the KKH path stands for Cheng and CPQS, any physics on Rkein, results in SU2, 2-D or 3-D, or that λ_axi is valid for the wake.

NOT CHECKED: no script has run; I made no solver call, so that I would not see any outcome. The Launder 1973 table and Escudier 0.09 were not read. Uncommitted smoke tests cannot be checked.

FROZEN WITH LIMITS. Required in the write-up, none blocking launch:
- (a) Correct §7's KKH sentence.
- (b) State that c1's column is seen, and that c1 did not beat the textbook on ladder steps 3 and 4.
- (c) Carry the R118 audit and referee limits in finding 6.
- (d) State that no ARTEFACT override applies.
- (e) Commit the ZPG `.runs`/run log.
