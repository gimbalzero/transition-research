# Coordinator handover

## CI recovery checkpoint, 2026-12-13 07:15 UTC

**Integrations stopped.** Gates 49046178290 and 49058023698 failed on R106 R1, R2y and R5 timeouts.
Nightly 49048190530 failed on R5 time and a missing R27 footer. Issue #9 is open.
Main 955e81c gives each large audit configuration a dedicated runner and restores the full duct output.
The original R27 log passed locally, as did 18 CI tests and repository integrity.
Check the latest main gate containing 955e81c. An older run on 1d36e73 uses the old limits.
Nightly dispatches 49080753978, 49080789447 and 49080791414 cover 4/7 plus the current
positions of R5 and R27 (0/7 and 1/7). Confirm those jobs before closing #9. No green claim yet.

The workspace stopped mid-replay. After CI recovery use fresh pinned worktrees and capture
stdout to durable logs with exit codes. No local replay process remained at this checkpoint.

- Wildcard and stability code unchanged at the tips below. Re-run a36 with at least 12000 s,
  retaining all output for comparison of the timed kernel rows. Run S9 selfcheck, all CASE VARIANT
  rows of s9_runs.log in order, then verdict. Only two S9 rows completed before interruption.
- D54 integrated pytest was interrupted. Repeat both logs and pytest on e7a281e.
- R111 at 5e02b81 passed Coff, I0, I1, I2x and I2y on Python 3.12.14 with numpy 2.5.3,
  scipy 1.18.1 and sympy 1.14.0. Recheck at b3b7d79 including Con, I2xy, I4y and verdict.
  R112 reached 885b2ae without a final report. No R112 replay certified. Audit before any rescore.
- The native hill screen reached only a=3 on both strides. Finish both sharpnesses from
  the public NASA source per dense.md before drawing conclusions. The tenth review remains due.
  Include a proposal for separate stress-profile and drag scores on one unseen flow with a fixed rule.
- Owner sandbox commits are separate. No changes to scoring or judged line status.

## Coordinator checkpoint, 2026-12-13 02:45 UTC

The working score is 30.5% under R109, held-out 1/8. No upward movement. Check CI first. Main gate 49046178290 and nightly 49048190530 still running at this checkpoint. Issue #9 stays open until green. The floating canary reported package drift as a failure before 35fd99e. Its fix still needs confirmation in CI.

- R109 second opinion at ce58b24 upheld with limits. D45, D48 and D51 independent reports recorded at 847b75a. The unrestricted D48 wake inference failed, and its replay remains incomplete.
- D54 merged at e7a281e. Both frozen logs replayed at 83db171. Both opinions SOUND WITH LIMITS. PARTIAL only, assumption 61. No exclusion of the local class or change to requirements. Integrated tests in flight.
- Pending replays on pinned packages, in separate worktrees. Compare wildcard 868e0d3 with 9bc61ac and stability f1a4249 with 42dc968. Both report negative screens. Neither counts as a judged failure. Rebuild all 28 stability arrays before checking its verdict. Check timings and interpreter metadata separately on a36.
- R111 reports 33/34 at b3b7d79. Verify nine logs and audit before reserving any rescore. Reservation 39ff0f5 predates scripts. The first harness and first output share e1edd88. R112 still incomplete at 24e4fd4, reservation 91c1f5c. Its scripts also arrived in stages. Check later tips before integrating. No silent scoring changes.
- Native hill protocol 1bcd6ac. Extraction matched all 609 columns. Manufactured screen and tenth review pending. Review 10 scout and prior-art follow-ups at 7dab2d3, 49 ratings (2 N0, 18 N1, 29 N2). Seven outstanding paper copies added to the wanted list. No priority claim.
- Resume by fetching remote branches. Do not assume a pending replay passed. Preserve the owner decisions on the cylinder, licence, outside review, history and data requests.

## Original handover below, superseded by the checkpoint above

# Hand-over to the next coordinator (written 2026-12-13 02:05 UTC)

The owner has paused the Claude Code coordinator and is handing the work to Codex. Read this file first, then
`AGENTS.md`, `reports/turbmom_ops/lines.md` and the `turbmom-parent-orchestrate` skill. `RESTART.md` is the running
log; its sections before 2026-12-13 are history and some of its opening text is out of date.

## Where the research stands

- **No single rule has been found.** No line has moved the bar upward since the lines were opened (nine strategy
  reviews).
- **Bar: 30.5%** on benchmark v4, the audited reading of Result 109 (verification PASS). It read 45.2% before the
  numerics audit (Result 106). No model changed: cells that were not numerically converged no longer count.
  K2B (c1.0) 30.5% and the Principle 28.9% lead and are not distinguishable; Result 61 26.7%; k-ω 21.0%; S-A 25.9%.
  Result 52 (40.1%) is not audited: excluded, not beaten. Held-out line 1/8 (Result 61), not re-read.
- **Novelty register:** 45 items, none rated new (N0 2, N1 18, N2 25).
- **Carried facts 1-55** are in `ideas/backlog.md`. The most useful recent one (54, now the standing screen in
  `entry_exam.md`): at matched local state, plane Couette flow carries about 1.8 times the channel's normal-stress
  difference, so no purely local map fits both.
- Main is at the commit that contains this file. CI on the latest commits was still running when this was written:
  check it first. The nightly (issue #9) was red; a fix for the engulf log is on main (8f7777f) and nightly run
  49048190530 was in progress. Keep the issue open until a nightly is green.

## Work in flight when the coordinator stopped

Each session was told to finish only its frozen run, push to its own branch, and stop without messaging. Nothing below
is merged or judged. For each: fetch the branch, check that the frozen script is unchanged since the freeze commit,
replay the log in a fresh worktree with the pinned packages, then do the listed step.

| Item | Branch | Freeze (acknowledged) | What to do with the outcome |
|---|---|---|---|
| Wildcard a36: backlog I23, eddy superposition, published Perry-Marusic eddy (rated N1) | `line/wildcard` | 9bc61ac | Sketch lane. Replay, merge, record as a carried fact (56 onward). If it dies, the line has no charter left: bench it or run the scout. |
| Stability S9: backlog I24, stochastic linear response (N2) | `line/stability` | 42dc968 | Sketch lane. Replay, merge, carried fact. The lead's paper kill P1 (k and vv diverge with the wavenumber cutoff) may end the form. Its "blind" channel reading is semi-blind. |
| D54: class statement, no local (S, Ω, k, ε[, ν]) map fits channel and Couette normal stresses | `research/turbmom-d54-class-statement` | 8d6b5e9 | Claim lane. Replay both logs; judge in DERIVATION mode; prior art AFTER; second opinion (below). It may come out STANDS, REFUTED or PARTIAL. Note: the entry-exam log on main already reads Hoyas-Oberlack Couette 2000 (ratio 1.52), which was blind for D54; the session was told not to merge main before its run. |
| R111: converged edge read, pressure-gradient boundary layers (numerics only) | `research/turbmom-r111-edge-read` | reservation at 39ff0f5, GATE passed with limits | Replay logs; judge AUDIT; verification row. It decides nothing about scoring: making the interpolated read the scored read needs its own reservation. |
| R112: numerics audit of Result 52 | `research/turbmom-r112-r52-audit` | reservation at 91c1f5c, GATE passed with limits | Replay logs; judge AUDIT; verification row. Its overall claim is already refuted by committed data (mixing layers, round jet); the result is the per-cell table. Any change to `tools/progress.py` to read its JSON is the coordinator's, after the audit. |

Sessions (Claude Code Remote; Codex cannot message them, read their branches instead): wildcard lead ...qmtdLm,
stability lead ...UQtqDh, D54 ...CbwtEL, R111 ...FDgrPhNm, R112 ...pFpF8x. Archive them once their branches are
processed. The heartbeat scheduled task is disabled.

**Reported after this file was first written (not replayed, not merged, not judged):** D54 finished at 83db171 with
its frozen-rule verdict **PARTIAL** (both sub-verdicts partial; nothing refuted). Without the Reynolds number as an
argument, 7 blind pairs count and the Couette-over-channel ratio is 1.48-1.96, all above the noise floor 0.243, but the
three Hoyas-Oberlack pairs miss the stricter 2 × floor line; the floor comes from one low-Reynolds-number pair. With
the turbulent Reynolds number matched within 10% no channel/Couette pair exists, so that class is untested. The
session asks that the assumptions-ledger row proposed in D54 §4 be added at merge. Treat the class statement as NOT
established until it is judged.

## Second opinions owed (Codex is the standing second-opinion judge)

Per `second_opinion.md`, in this order:
1. **Result 109** (the bar moved, downward). Report: `judge/R109_audit.md`; result: `reports/turbmom_results/R109.md`.
2. D45, D48, D51 (owed from earlier).
3. D54, once its own judge report exists.
Store each report verbatim in `reports/turbmom_ops/judge/` and add the row to `verification.md`.

## Done in the last session (all on main)

- Result 109 applied; README, scoreboard, planner, goal, citation file and progress history restated.
- Result 108 closed as a NULL (judge AUDIT upheld with limits; corrections appended).
- Standing screen adopted: `entry_exam.md`, `validation/turbmom_entry_exam_targets.py`.
- Five dense separated-flow datasets committed, with a survey (`separated_data_survey.md`). The coarse column layout
  that stopped Result 108 was our own subset of the Xiao hills, not a limit of the data (fact 55).
- Rules added to `AGENTS.md`: session rotation, message economy, and "architecture changes update the documents in
  the same change" (checklist in `orchestration.md`).
- Scout report of 2026-12-13 stored; charters I23, I24, I25 in the backlog (I25, scale-resolved transport, is not
  started).

## Next, in the order the coordinator would have taken it

1. Process the five branches above.
2. If Result 111 shows the interpolated read converges: reserve the scoring change (applies to every column on that
   path), judge, then re-read the bar with the Result 109 machinery.
3. If D54 stands after judging: add it to the ledger and to `requirements.md`; it rules out every purely local
   algebraic stress map, including the two leading columns' ability to return normal stresses.
4. Re-extract the Xiao periodic hills from the full source fields (a data task) and reconsider the torque check that
   Result 108 could not make.
5. Tenth strategy review (it was due at 04:44 UTC on 2026-12-13).
6. Open items owed: novelty checks listed under `owed` in `novelty.json`; Drive uploads of papers marked
   "open (upload)" in `papers.md`.

## Decisions that are the owner's

The unsteady solver for the cylinder row; the licence; an outside reviewer; the history rewrite (authorised once the
sessions are merged and archived); outreach for the blocked datasets (Gloerfelt & Cinnella, Krank).
