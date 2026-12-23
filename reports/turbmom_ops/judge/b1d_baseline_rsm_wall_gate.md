JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega wall rows  commit=6eaf39fa
VERDICT: NOT TESTABLE for rotating channel and rotating pipe until finding 1 is settled. FROZEN WITH LIMITS for channel, pipe, Couette and curved channel.

FINDINGS
1. **[decides] The laminar test has two definitions.** Page section 3: the laminar test uses nu_t = k/omega. Section 5 and the code use shear stress over strain rate. My off-row solves (200 cells):

| case | shear nu_t/nu | k/(omega nu) |
|---|---|---|
| channel Re_b 40000, Ro 1.6 | 0.63 | 49 |
| same, Ro 2.0 | 0.11 | 7.8 |
| pipe Re_b 150000, N 1.4 | 0.33 | 59 |

 One definition says "laminar" (a fail whatever the error), the other "turbulent". Rows at Ro 1.5-2.7 and N 2-4 may turn on it. It must be fixed before they run, and stated in SPEC for stress models.

2. **[limits] A failed solve leaves no evidence.** The record says only "iteration did not converge". A solver failure and dying turbulence look alike.

**1. Earlier conditions:** met, except two-code agreement near Ro 2.5 and N 3, where there is no converged state to compare. Text-only code: six cases within 2.8e-5 (log read). I found both codes converge and agree within 1.1e-4 at Ro 1.6, Ro 2.0 and N 1.4 (400 cells), so the page's "unconverged, not laminar" is too general. My runs are not committed: until such cases are, rows above Ro 1.0 or N 0.7 carry "no two-code comparison at this rotation".

**2. Runner:** yes. Permission, hashes, lock and separate run list work; 9 tests pass. Published options, grids, starts and stopping follow SPEC section 4. minor: 39 row cases, not 45 (six are trials).

**3. Held correction:** acceptable. Local k with a 1e-6 floor matches SPEC's scale for k. Planted errors were caught: 1e-4 of k in one wall-cell stress gave 2.4e-5; 1e-4 in omega or U gave 1e-4. It tests only whether the discrete equations are solved, not a wrong branch or wrong equations.

**4. "Unconverged":** fair. SPEC's "laminar" needs a converged solution, and both statuses count as fail, so no model gains. The row must also print the last k, nu_t/nu and distance from laminar friction, and may not be called a solver failure or a laminar prediction without them.

**5. SPEC text:** my wording, correctly inserted; eddy-viscosity models' scoring is unchanged. Missing: a section 12 entry for this change, this column in section 7, and the laminar definition.

**6. In parts:** allowed. SPEC scores each row once; it does not require one launch.
- Now: channel, pipe, Couette, curved channel, once finding 2's outputs are recorded (that changes the hashed files).
- Rotating flows: after finding 1.
- Rough walls: nothing to run, "cannot run".
- Others: SPEC does not require a second code for them; without one they are "single-code". They still need a runner.
- Keep values unopened until all parts are in. Solver and settings stay identical, or the finished parts are rerun. F1 and F2 get no family score before then.
- I found no reader for this record format in the publishing or adapter tools; it must be frozen before values are opened.

NOT CHECKED: extremes and comparison logs not reproduced (my rerun of the comparison timed out); N 2.2 and above not finished; second code not audited line by line. No row solved, no scores opened, worktree removed.

---

**Coordinator's decision on finding 1 (2026-12-22, before any row was solved with this model).** A model that transports the stresses is laminar if its
largest k/(ω ν) is below 1. The test asks whether turbulence has died; strong rotation can suppress the shear stress while turbulence lives, and the
row's error limit judges that. The shear ratio is printed beside. Eddy-viscosity models are unchanged. The amendment goes to the judge with the new hash.

---

JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega wall rows, difference  commit=52dfa9c
VERDICT: FROZEN WITH LIMITS. All six approved flows may run in parts, values unopened.

1. **Decision: sound, not fully neutral.**
 - k/omega is the model's own nu_t, and the choice predates any row.
 - **[limits]** It can favour the model where the mean flow is almost laminar but k survives. Off-row at Ro 2.0, both walls' Re_tau lie 0.9% and 0.4% above laminar, yet the state counts as turbulent (k/(omega nu) 7.8). Such a row could pass where an eddy-viscosity model with the same friction reads "laminar".
 - So any row with shear ratio below 1 must also print its distance from laminar friction; the reader prints that only for failed solves. Such a pass may not be cited as predicting turbulent transport.
 - minor: algebraic stress models stay undefined here.

2. **Findings: done.** SPEC 4, 7, 12, the page, failed-solve records and the three logged cases (largest 9.8e-5, as I found). Eddy-viscosity solver, runner and scorer are untouched, so their statuses cannot change.

3. **Runner and reader: right.**
 - I ran all six trial cases through both: 8 answers, accepted by the scorer. 17 tests pass.
 - **[limits]** A held row you later accept has no way back into the answers.

4. **Other flows: not yet.**
 - Annulus, open channel, Couette-Poiseuille, injection/suction: "single-code" is acceptable, once they have a gated runner and reader. Open channel and Couette-Poiseuille also lack SPEC section 8's laminar check.
 - Sink, supersonic: second code first. Their terms are untested by any second code, and I found no laminar check.

NOT CHECKED: rotation log not rerun; row targets not opened. Worktree removed.

---

JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega other wall flows  commit=7989db2b
VERDICT: FROZEN WITH LIMITS. These rows may run now, values unopened.

1. **Reader: as asked.** Laminar distance, transport mark, blind file, rulings and algebraic-model sentence are there. The six-flow runner and both model files are bit-identical to 52dfa9cf.

2. **Other flows:**
 - Count right: 38 rows in 26 cases, including the two set-aside Corenflos rows.
 - Locked and hashed; same grids and stopping. 12 tests pass. I ran all seven trial cases through runner and reader: 11 answers, all turbulent, both starts equal.
 - Laminar checks are there and passed, largest error 3.6e-5 (log read).
 - Near-zero wall stress: same outputs, limits and scorer as the other models.
 - **[limits] Starts differ from SPEC.** It wants each wall's own friction velocity; this code uses one rms value for both. That also holds for the curved channel now running, which I missed when I said the starts follow SPEC. It cannot matter where both starts agree. A two-wall row ending "unconverged", "not unique" or "laminar" may not be charged to the model until tried from SPEC's own starts.

3. **Conditions:**
 - Use a separate output directory. Record names repeat (ssglrr_000...), and an existing file is silently skipped as done.
 - Each reader waits only for its own rows, and I saw no tool joining the two answer files. Open neither until both runs are complete.

NOT CHECKED: laminar log not rerun; no run record opened. Worktree removed.

---

JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega joined reader  commit=74e7983e
VERDICT: joining FROZEN; page NOT TESTABLE as the quoted page; own-wall starts right, their use must change; laminar checks accepted. Open nothing yet.

1. **Join: right.** On my 13 off-row trial cases, 19 answers joined with every number unchanged. A missing part is refused and nothing is written. Double rows and differing model files are refused (tests pass).

**Page: not yet.** I built it from invented records for all 88 rows:
 - **[decides]** All 36 scored single-code rows read "not run". The scorer wants some column with an agreeing second code on that flow, and this document holds only yours. F1, F2 and F4 get no score.
 - **[decides]** Rough-wall rows read "not run" in the tables; the notes say "cannot run", which SPEC counts as fail.
 - **[decides]** Finer-grid values and labels are missing, though SPEC requires them. My invented "finer grid failed" vanished.
 - **[limits]** Also missing: failed gap-mean solves, faults and repeats from the run lists, the starts limit, the algebraic-model sentence, and why sink and supersonic are absent. Held rows lack the record hash.
 - Present: held rows, failed solves, laminar distance, transport mark, edition 2 tables.

2. **Own-wall starts:** as SPEC asks; bit-identical when off (tests pass).
 - **I correct myself.** I said the start cannot matter where both starts agree. It can. Off-row annulus (alpha 0.05, 200 cells): starting from walls 0.09/0.06, inner C_f converged to 0.00977; the rms starts gave 0.01305. From 400 cells both gave 0.0130.
 - Retrying only failed rows can therefore only help the model. Run all 24 two-wall cases from SPEC's starts before anything is opened. Those results count; the rms ones are printed beside. Page section 14 needs the same correction.
 - No reader takes these records yet.

3. **Sink and supersonic laminar checks:** good enough; rerun, largest error 3.6e-5. They use constant viscosity and no turbulence. A launch still needs the second code and a gated runner and reader.

NOT CHECKED: Couette-Poiseuille near zero stress from the tenfold own-wall start did not converge on 200 or 400 cells; finer grids not tried. No run record opened. Worktrees removed.

---

JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega, per-wall run and page  commit=c4559a0f
VERDICT: per-wall run FROZEN WITH LIMITS: it may run at c4559a0f, values unopened. Join FROZEN. Page NOT TESTABLE until finding 1 is fixed.

**1. Runner: right.** 24 cases, 47 rows; starts taken per wall. One off-row case ran in 15 s; restarting it left the record unchanged. Solver files the rows use are unchanged since both earlier runs.
- [minor] Corenflos intermediate has one reference wall; the other wall gets the same value. The five CPQS rows, also with one, stay in the rms run.

**2. Near zero stress: both are right.** With the log's wall values, started directly:
- 200 cells: both starts fail
- 400 cells: the tenfold start fails, the ordinary one converges

The runner starts at 100 cells and carries that field up, so it converges as the helper says.
- [limits] Convergence there depends on the 100-cell solve. After it both starts gave the same values, so their agreement is weak evidence of a unique solution.

**3. Join: right.** On invented records for all 88 rows, every two-wall answer came from the per-wall run and every number was unchanged. With a part missing, nothing was written.

**4. Page**

FINDINGS
1. [decides] The second-edition text is missing, though SPEC wants it directly above the tables. The page prints the stale "69 of 108" and "25 centres". The edition 1 count is missing too.
2. [limits] Held rows appear only among the row notes, and the tables call them "not run: no answer given". Nothing explains this.
3. [limits] Second code: good on the flows claimed, except strong rotation. Rotating channel Ro 2.1 and 2.7 and rotating pipe N 2 and 4 (6 rows) get verdicts without a comparison there. Off-row at Ro 2.5 and N 3 neither code converged. The row notes say so; the front text doesn't.
4. [limits] The tables print a partial headline and "of 117". Neither may be quoted.

Present and right: verdicts by its own second code, rough walls "cannot run" and apart from "not run", finer grids and labels, failed solves, faults, repeats, held hashes, laminar distance and transport mark, starts and algebraic-model sentences, reason for missing flows.

**Count to quote:** "x of 99 wall rows, 13 of them rough rows it cannot run; 13 sink and supersonic rows not run". Compare other models on the same 99 only (97 for version 1).

**5. Two parts: acceptable, on conditions.** Wall verdicts don't depend on the other 13 rows. It would spoil:
- the headline and any "of 112" until part two
- the blindness of choices still open for sink and supersonic

So before part one is opened, commit those flows' equations, solver hashes, settings and rows, and the promise to publish part two whatever it shows. Without that, wait.

NOT CHECKED: any run record, answer or score of this model; other trial cases; rulings through the join; the comparison logs (read, not rerun); second-code source; sink and supersonic code. Worktree removed.

---

## Coordinator's decision, 2026-12-22, before any value is opened

The wall flows of this model are published first (99 rows), sink and supersonic (13 rows) as a named part two, on the judge's condition in point 5. Reason: the choice of
version 2 waits on the rotating and curved rows, and their verdicts do not depend on the other 13. Part two is published whatever it shows.

---

JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega, sink and supersonic  commit=84acbddc, page and part-two freeze db48a0eb
VERDICT: the 13 rows are FROZEN WITH LIMITS and may run at 84acbddc or db48a0eb, values unopened. Open nothing until finding 1 is settled.

**1. Equations: defined and consistent.** The uniform-pressure departure and the start's bulk density are labelled.
- [minor] Sections 7, 10 and 12 still say "not coded" or "NOT ready".

**2. Runner: right.** All three off-row cases ran through runner and reader: 4 answers, corrections under 1e-5.

**3. Limiter fix: shown.** Sink, 1600 cells:

| Limiter | Held correction | Largest local residual |
|---|---|---|
| old | 1.7e-3 | 4.5e-2 |
| new | 1e-11 | 2e-7 |

Re_θ is unchanged to 1e-9.

**4. Second code: independent numerics, but one condition per flow.** The rows reach Mach 3, Re_b 33,500 and K 2.75e-6. I covered part of that gap:
- **My own solver** (different ω unknown and grid):
  - sink K 2e-6: within 2e-5
  - channel Mach 2 and 3.3: within 2e-5, extrapolated
- **Their code** at K 1.3e-6 and 3e-6: both starts turbulent and equal.
- Laminar and manufactured checks are enough.

**5. Join and one publication.** Join works: 114 answers. I see nothing against publishing all 112 together; it's cleaner than two parts. But see finding 2.

**6. Page: findings 1 to 4 closed.** The edition text stands above all eight tables. Part-two freeze is sufficient: all 11 hashes match.
- [minor] It omits the hash of `rows.json`, which feeds starts and limits.

**7. False convergence: not found.** I evaluated residuals directly, scaled by local k and ω.
- Near-zero-stress KKH and CPQS, off-row, 100 to 3200 cells, both starts, equal and unequal wall values: every accepted solve I printed was below 1e-9. Unsolved states were reported as failed.
- The stop test alone can pass an unsolved wall cell, as the old limiter shows. The held check caught that, and all eight false states I built (corrections 0.7 or more).
- [limits] The records hold no direct residual, so this is off-row evidence, not proof for each row.

FINDINGS
1. [decides, for opening] Five CPQS rows and Corenflos intermediate start both walls from one value. The page calls the other wall "without a reference value". The CPQS source file gives its stress; the k-epsilon judge reports the same for Corenflos. SPEC asks for that wall's own value. I called this minor before; that was wrong. Off-row, CPQS gave the same answer to 4e-6 either way. Still, settle it before opening, by running them or by a recorded exception, because a later retry could only help the model. The standard models share this copying.
2. [decides, for a joint page] With `--layers` the page still says "x of 99", calls the 13 "counted apart", and gives no count for them. A joint page needs its count of 112.

NOT CHECKED: any record, answer or score; TMR's page itself; own solves of the pipe or of K other than 2e-6; Corenflos source file; residuals on rotating, curved and annular flows. Worktrees removed.

---

## Coordinator's decision, 2026-12-22, about 20:10 UTC, before any value is opened

All 112 rows are published together; this replaces the two-part plan. The five CPQS rows and Corenflos intermediate are settled first, by one ruling for this model and the
three standard ones.

---

JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega, two-wall grid for six rows  commit=3aac98e3
VERDICT: FROZEN WITH LIMITS. The six may run at 3aac98e3. Correct the page text (1, 3) before anything is opened.

1. **Freeze** (limits): no run list for the six is committed, and the reason is stated. Section 18 does not say that unopened equal-start results of these rows exist.

2. **Neutral: yes.** Off-row values agree to about 1e-6 from 800 cells. Convergence moves both ways (x1, CPQS type):

| Re, wall ratio | One-wall grid | Graded grid |
|---|---|---|
| 4500, 0.033 (your logs) | fails on all to 3200 | converges on all |
| 9000, 0.08 (mine) | converges from 800 | **fails on 100 to 3200** |

   (limits) So grading does not cure the x1 failure. C12000a has ratio 0.081. An "unconverged" there stands; no second grid change. S-A, k-omega and SST need no change: both their starts converged, and SPEC fixes no grading.

3. **Grid: right.**
   - Equal walls give the old grid, and doubling is nested exactly. A Corenflos-type case agrees at 1600 cells.
   - (minor) `interpolate` still uses one-wall nodes; the effect on the transferred field is negligible.
   - (limits) The weak wall's parameter hits the 0.1 floor in all six rows, so it is not graded "by its own value". It is finer than y+ 0.4.
   - (limits) The 0.007 difference: my "grid from both walls" was the **rms** grid, equal at both walls, with solver scales changed too. It was not this one. Section 18 wrongly calls it "two-wall", and its 0.007 sentence is garbled.

4. **24-case run: acceptable as it is; it counts.** y+ 0.56 is a resolution matter that step 2 and the finer grids test. (limits) Section 18's reason applies equally to CP3, so disclose the two grid rules. No regraded rerun after opening.

SPEC "Held.": accepted, it is at line 95 here. My search at 182b11b did not find it.

NOT CHECKED: CP3 and CP2 on either grid; graded grids beyond 3200 cells. A diff command wrote record text to a tool-output file; I saw only its file list. No record, answer or score was read. Temporary directory removed.

**Coordinator, about 21:25 UTC:** permission given for the six at 3aac98e3, once. They count whatever they show; no second grid change.


---

JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega page section 18  commit=4f22c821
VERDICT: FROZEN WITH LIMITS. Section 18 is sufficient for opening once item 6 is in and the move is on the page. Solver, runner and tests are unchanged from 3aac98e3.

**1. Items 1 to 5: done.** The judge file has no numbered list of six, so I matched them to my findings.
- The table, 7.4e-9, 1.2e-8 and 7.7e-7 all agree with the committed log. Its rms and two-wall values match my own earlier runs.
- (limits) The page says equal-start results for Corenflos intermediate were "already in the run records". They come from the 24-case run, which it says was still under way. I found no such record committed, so I cannot confirm it.
- (minor) My Re 9000 case is not in that log; its source is my report.

**2. New evidence: no ruling changes.**
- (limits) The first start converges more widely on the rms grid than on the two-wall grid at 0.007 (from 100 cells, against 800), and slightly less at 0.003. So "poor grid" explains the choice made then; it is not shown to be the cause of failure.
- "Unconverged" still counts as a fail. The page may say: this iteration on this grid; off-row, the same start reached the common solution on another grid. It may not say that the model has no solution, or that the row would converge elsewhere.

**3. Moving five parts: no objection in principle.** Limits:
- Page and branch at 4f22c821 do not mention the move. It must be committed before the start.
- The lock and the solved-before check see only their own machine's files. The old machine must be unable to start these parts.
- A part with any "start" event is not unstarted.
- Both run lists must be published, and source hashes must match.
- Near-marginal convergence may depend on the machine; keep the result whatever it shows.

NOT CHECKED: that the five are unstarted; log not replayed. No record, value, status or score was opened. Temporary directory removed.


*Coordinator, 2026-12-22 about 22:00 UTC: the six added cases have not started. The setup step in the helper's session was refused by a permission check of the app; nobody worked around it, and the owner has been asked. The move of the five parts waits for the same answer.*
