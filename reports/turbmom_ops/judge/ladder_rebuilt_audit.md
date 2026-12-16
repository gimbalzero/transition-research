# Judge report (verbatim): rebuilt test ladder and error-size fixes 7-8, AUDIT at b66afd2

Stored as returned by the judge on 2026-12-16. The earlier report is
[ladder_and_error_size_v1_audit.md](ladder_and_error_size_v1_audit.md).

JUDGE REPORT  mode=AUDIT (re-audit of two instruments)  item=A rebuilt test ladder; B error-size fixes 7-8  commit=b66afd27822f7e81c12598c68939bc649f7aac6e

VERDICT A (ladder): UPHELD WITH LIMITS.
VERDICT B (error-size fixes 7-8): UPHELD.
Reason: the ladder reproduces its log. It was frozen before its log. It runs exactly the bar's rows, and its textbook baseline gives the stated numbers when I re-implement it independently. However, the project documents still describe the withdrawn two-baseline ladder. One baseline row (textbook mixing layer r = 0) is a harness artefact that is not disclosed and that the two-grid filter cannot catch. The boundary-layer count of the baseline depends on the grid.

What I ran: `verify_logs --jobs 2 validation/turbmom_ladder.py` gave OK. pytest on test_ladder_baselines and test_error_size: 17 passed. `error_size --check` and `constants --check`: both current. I also ran three scratch scripts, all in the scratchpad, with no repository file touched (the working tree is clean):
- an independent textbook solver for 8 parallel rows;
- the textbook boundary layers on 5 grids;
- textbook mixing-layer probes.

FINDINGS, ITEM A (most serious first)
A1. Fix 3 is not resolved, and the documents contradict the frozen rule.
   - lines.md:112-118 still has "two throwaway baselines (a bare κy length, and that length with its outer part shortened by a fixed factor)… does not beat both has shown nothing". It also still says step 2 "must produce the logarithmic slope" and that step 4's two inflows "show the measured inflow does not drive the answer".
   - goal.md:51-52 says tier 0a/0b means "beats both throwaway baselines". README.md:158-159 says the same.
   - The frozen rule, by contrast (ladder.py:65-75), has one baseline to beat. The floor, the log-law reading and the inflow reading take no part in the verdict.
A2. The textbook r = 0 mixing layer is a harness artefact, and no committed file says so.
   - Committed value: S 0.7246, z 24.58, "has value" (log:103). It passes every two-grid check.
   - My probes at mix_n 1601: umin_rel 1e-2 gives S 0.738 and umin_rel 1e-3 gives 1.703; each run ends within about 0.3 s. At r = 0.3 the same baseline gives 0.0854, and at r = 0.6 it gives 0.0844. The logged r = 0.6 and r = 0.9 values are both 0.0844, inside the 0.06-0.11 band.
   - So the floor drives the r = 0 value, not the textbook model. The baseline loses a row it would plausibly pass, which lowers the step-3 threshold from 5 passes to 4.
   - The "every check within 2%" filter cannot detect an artefact that does not depend on the grid.
A3. The step-4 count of 22/34 is real at the ladder's grids but depends on the grid.
   - Textbook boundary-layer passes on each grid: primary 22; apg_dx 0.0025 22; bl_n 640 / y1 0.15 22; bl_n 160 / y1 0.6 22; the bar's full mode (apg_dx 0.02) 18.
   - Largest shifts from the primary grid: 0.57 points in x, 0.59 points in y-fine and 1.0 point in y-coarse (m18n x 2100), all inside the 2% check.
   - The bar's S-A 19 and k-ω 5 are read at the bar's grids, so 22 against 19 is not like-for-like. The Principle and the textbook are compared on the same grids.
A4. I recomputed the parallel rows independently (my own solver, 2×10^5 points). Results: channel186 +7.20, channel550 -0.65, channel4179 +0.22, pipe496 +8.41, pipe12055 +6.59, open_channel541 +2.09, couette509 -38.65, couette1975 -32.23. All match the log.
   - The wall damping uses the owning wall's stress (sigma.py:478-490). The boundary-layer damping uses the current iterate's wall gradient, and its delta99 cap is read from the previous station.
   - delta for Couette = half-gap is a registered choice, and it decides 6 Couette rows.
   - Shared machinery: sigma.march uses the Principle's c for remesh (disclosed). Nothing else from the candidate enters the length.
A5. The frozen criterion is applied correctly (script unchanged from 8936995 to b66afd2), and it is meaningful. Applying it to the bar's references against the textbook:
   - Step 2: S-A 10 vs 9, BEATS; k-ω BEATS.
   - Step 3: S-A 4 vs 3, BEATS; k-ω BEATS.
   - Step 4: S-A 19 vs 22, no; k-ω no; Principle no.
   - Weakest rule that beats the baseline on each step:
     - Step 2: ≥10/26 rows passed, with median |z| ≤ the baseline's on the same rows (about 1.3-1.44).
     - Step 3: ≥4/11 rows passed.
     - Step 4: ≥23/34 rows passed; condition (b) then adds nothing, because the baseline's median is 0.
   - Step 4 is therefore stricter than any fitted reference reaches on the bar.
A6. Freeze order holds: 8936995 (06:19) has the rule, and 05553f4 (06:31) has the log.
   - "8936995 contains no results" is only literally false: its tree still carries the withdrawn v1 log (Principle numbers) and error_size.json.
   - Textbook peeking is declared (log:25). But baselines.py:20 says a cut "changes no row: checked 2026-12-16". That means textbook row outcomes were seen before the freeze, and that check is not committed.
   - The change from a strict to a ≤ median in (b) was made after v1. It is harmless, but it is not explained.
A7. Fixes 1, 2, 4 and 5 are resolved in the script and the log. Rows are exactly the bar's: 26 / 11 / 34, plus 5 separated rows listed and not run.
   - The ladder scores the KKH rows against ±3%, a band the bar's log does not print. error_size leaves the same rows out.
   - Not varied: the wall-jet y grid (disclosed) and the similarity domain L.
   - Fix 6 is not resolved: verification.md has no ladder row.
A8. The 0.09 δ cap is unverified (disclosed). The step-4 threshold rests on it.

FINDINGS, ITEM B
B1. Fix 7 is resolved. At error_size.py:292-294 the KKH rows are now left out for every model. S-A penalised is 68 rows (10 inf), 0.51/4.61. A test was added and the check is current.
B2. Fix 8 is resolved (profile_diag.py:21 now matches verification.md:124). The provenance statement was added.

WHAT A "BEATS THE TEXTBOOK BASELINE ON STEP N" MAY CLAIM: on the bar's rows, at the ladder's grids, the candidate passes more rows than a damped mixing length with the stated textbook constants, and its median miss is no larger.
WHAT IT MAY NOT CLAIM:
- a bar pass;
- beating S-A or k-ω;
- that the rule produces the log law, or that it is independent of the inflow;
- convergence in grid directions that were not varied;
- on step 3, that the margin is fair while the r = 0 row stands;
- on step 4, a count comparable with the bar's.

TIERS 0a/0b: not yet. They may be defined on this frozen rule only after required fixes 1, 2 and 4.

REQUIRED FIXES
1. Rewrite lines.md:112-118, goal.md:51-52 and 59-63, and README.md:158-159 so that they match the frozen rule.
2. Disclose the textbook r = 0 artefact and its effect on step 3 in the script and the log, or score that row as no value.
3. State in the log that the step-4 counts depend on the grid (textbook 18 at the bar's grid) and that no fitted reference reaches 23.
4. Add a verification.md row for the ladder.
5. Commit the "cut changes no row" check, or label it as uncommitted.

NOT CHECKED:
- Launder 1973 Table 1 and Escudier: not read; no source copy here.
- Fresh-container replay: replayed in this checkout only.
- profile_diag: not re-run, because only its docstring changed.
- Candidates other than the Principle: none run.
