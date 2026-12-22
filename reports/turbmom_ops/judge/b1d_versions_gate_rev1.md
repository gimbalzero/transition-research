JUDGE REPORT  mode=GATE rev1  item=B1D, versions of our own rule  commit=cc5fd3e (compared with f48e974)

**VERDICT: NOT TESTABLE yet, for scoring our own rule only.** The reference columns are not affected.

One-sentence reason: most of the eight items are properly closed. But four sentences still let two careful people reach different answers on what version 1 is bound by, how many passes count as outside calibration, what M counts, and whether a full pass is possible at all.

The four wordings below would close it. If they go in as written, a comparison of the text is enough; no new gate is needed.

## A. THE EIGHT ITEMS

| # | Item | State | Evidence and remainder |
|---|---|---|---|
| 1 | Version definition; status of `principle-c1` | **Partly** | The definition is closed: "Any change that can move a row is a new version." The version 1 exemption is not (B1). |
| 2 | Fixed calibration list, passes outside it quoted | **Partly** | The list is fixed: "No constant is fitted to, or chosen on, any other flow. An addition needs the owner." What a later version inherits from version 1 is open (B2). |
| 3 | Log of screens and off-row solves | **Partly** | Every solver and off-row points are covered. "Candidate" and the unit of M are undefined (B3). |
| 4 | Scoring again after a fault | **Closed** | "only for a fault shown without using a row's target. Both scores stay..." |
| 5 | Numeric stop rule | **Closed** | "three versions in a row that do not raise the best number of rows passed" |
| 6 | What a full pass says; reach of the sealed set | **Closed** | "The rows have shaped every version, the first included ... It is not a prediction." The flows the sealed set lacks are named correctly. |
| 7 | Register; labels for later versions | **Closed for the register** | `versions.md` exists and must accompany every score. Labels are honestly listed as owed. The register has no column for the calibration rows it says it will list, nor for the judge's report path [minor]. |
| 8 | `goal.md` reconciled | **Partly** | See below. |

**Item 8 in detail:**
- The sealed set is settled by the stricter reading: opened once.
- Drift and sensitivity checks are settled: not run on these rows before a full pass.
- `goal.md`'s rule that a refit which gains calibration rows but loses held-out rows "is rejected" is not mentioned. SPEC only reports lost rows. [limits]
- The "stricter one is followed" statement is only in `versions.md`, and only for the sealed set. SPEC itself does not say it.
- Smallest wording, in SPEC: "Where this differs from `goal.md`, the stricter reading holds until the owner edits that page. A refit that loses a row outside the calibration list is reported and is not adopted as the best version."

## B. WHAT STILL DECIDES

**B1. Version 1's exemption is too wide, and "as it stands" is undefined.**
- "The conditions below hold from version 2" covers every later bullet. Read literally, version 1 is free of the screen log, the rescoring limit, the register and the stop rule. That sentence came from my first report; it was too loose.
- "As it stands" forks on the flows `principle-c1` has no declared form for:
  - Reading A: they are "cannot run" and fail.
  - Reading B: existing options are switched on. `src/turbmom/rotcurv.py` has a rotation and curvature rule with two more constants, 1.213 and 1.166, "fitted on 14 rotating-channel rows".
  - B changes the constant count and fits rows outside the list. The owed statement covers free shear only, so it does not settle this. Roughness, supersonic flow and curvature are open in the same way.
- **Closing wording:** "Version 1 is exempt from Entry, Calibration list and Constants only. It is the six numbers of `constants/calibration/principle-c1.json` with no added option. Before scoring, a judged statement says for each flow of section 3 which form is used; a flow with none is 'cannot run'."

**B2. Later versions can count version 1's calibration rows as "outside the list".**
- The list has channel (5 rows) and pipe (12, Superpipe included). That leaves 102 of 119 rows outside.
- `principle-c1.json` also declares open channel and Couette as calibration, because s was picked with their errors printed. The F7 labels do the same for all five free-shear rows. That is 17 more rows.
- A version 2 that keeps s = ½ and the free-shear choices would quote those 17 as outside. Or it would break "chosen on any other flow" at once. The text does not say which.
- **Closing wording:** "A version that keeps a number or choice of an earlier version keeps its calibration rows too; X leaves them out."

**B3. Screens: "candidate" and M are not defined, and paper derivation falls in the gap.**
- `RESTART.md` says the current work is a paper derivation for rotation, curvature and the moving wall. This matters now, not at version 2.
- Reading A: comparing a term, an assumption or a fitted shape with rotating-channel profiles is not a "candidate" and is not logged.
- Reading B: it is logged.
- One log line could also cover a scan of 100 values. M would then be 1 or 100.
- The text does not say when a line is written, so an unfavourable screen can be left out unnoticed.
- **Closing wording:** "A candidate is any formula, term, assumption or constant that may enter a version. Reading a flow's data to choose or check one is a screen, on paper too. M counts formula or value times flow, so a scan of n values on one flow counts n. The line is committed with the script or note, before the next screen. Outcomes already known when a derivation is written go in its SEEN list."
- A related gap: "whether or not the point is a row" can be read as allowing a candidate to be solved on a row in the 1-D solver before it is scored. The skill forbids that; SPEC does not. **Add:** "No candidate is solved on a row in the 1-D solver before it is scored."

**B4. The two held-back rows contradict three other sentences.**
- Section 9: "scored once, on every row". Section 9's full pass: "inside the limit on all rows". Section 10: "passes every row of that full set".
- While the two rows are "not run", no version can have a full pass, so the stop at a full pass can never trigger. Someone else would call 117 of 117 a full pass.
- If they are run later for the same version, the rule on scoring again would forbid it, because there is no fault.
- "Not run for our rule" does not stop a derivation from using this flow's profiles or an older solver. That would end their value as a last check.
- By SPEC section 6, F4 leaves the headline for every column shown beside ours. Reference headlines in that table then differ from those in the reference-only table.
- **Closing wording:** "Until the owner decides, 'every row' means the other 117. Passing them all is reported as '117 of 117, two held back', is not a full pass, and stops the work for the owner. Running the two rows later for that version is part of its one scoring. Until then no candidate is solved on, or compared with, this flow in any solver or on paper."

## C. OTHER NEW POINTS

1. **[limits] Calibration on a close neighbour.** The mixing layer at r = 0.9 is on the list; r = 0 and r = 0.6 are scored. A constant fitted at 0.9 is close to fitted on the other two, yet both count as outside. Either drop r = 0.9 from the list, or mark the two rows as "same flow as a calibration flow".
2. **[limits] "Homogeneous turbulence" is broad.** Section 3 lists homogeneous shear, strain and rotation. A rotation constant could be fitted there and the rotating-channel rows still count as outside. That may be legitimate, since it is a different flow, but the text should name which cases are meant.
3. **[limits] "Smooth plane channel" is loose.** It could be read to include the supersonic, rotating or open channel. Add: "incompressible, not rotating, two walls at rest, no transpiration".
4. **[limits] Zero-pressure-gradient layers** belong to the future 2-D set. Using them here makes them calibration rows there.
5. **[limits] The stop rule can be passed by screening.** A candidate can be screened in an older solver on the same flows until it fits, then scored as one version. This is disclosed through M, not prevented. A low version count must never be quoted without M.
6. **[limits] "Outside the list" does not mean "never seen".** By the standard in `principle-c1.md`, clause (b), a choice made after a row's outcome was shown makes that row calibration. After version 1, that applies to every row a repair targets.
7. **[limits] Turnover in `lines.md`** (three judged negatives in a row) is still not reconciled with the stop rule.
8. **[minor] "One version at a time" in `versions.md` is wrong.** The script accepts several columns. What it cannot do is record the version count, the number of constants or a new label set.
9. **[minor] Stale text.** The SPEC status paragraph and section 13 still do not mention versions. `AGENTS.md` still says "every row", with no word about the two held back.

## D. WHAT ELSE CHANGED

- Files changed since f48e974: SPEC section 9 and one section 12 row, `versions.md`, two skills, `RESTART.md`, and my stored report.
- No row, band, input, status, data or script file changed. The script's SHA-256 is still `64b34a73...9f99d`.
- The section 12 row says the coordinator made this change "under the owner's authority of that day", and that later versions need the judge, not the owner. That gap from my first report is closed.

## WHAT MAY BE DONE NOW
- The three reference columns may be scored, once their solver is accepted.
- Paper work on our rule may go on if its data comparisons are logged as in B3 from the start.
- Version 1 may not be scored until B1 to B4 are in, its per-flow statement is judged, and the references are in and judged.

## NOT CHECKED
- The owner's approvals, beyond what `RESTART.md` and SPEC section 12 state.
- Whether any screen has been run since 2026-12-22 without being logged; the register is empty.
- The full history behind "the only ones our code has not touched". That rests on `rows.json` and the inventories. A text search found no solve of our rule on that flow.
- `principle-c1`'s equations, any solver, and the solver branches.
- `check_repo.py`, the tests and `verify_logs.py`; no script or log changed.

No turbulence model was run and no repository file was edited.
