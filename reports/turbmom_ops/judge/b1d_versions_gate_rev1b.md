JUDGE REPORT  mode=GATE rev1  item=B1D, versions of our own rule  commit=c3fc4ac ("the two injection/suction rows are kept as a final check for our rule (owner)"; compared with cc5fd3e and f48e974)

This replaces the report I sent on cc5fd3e. It stands alone.

**VERDICT: NOT TESTABLE yet, for scoring our own rule only.** The three reference columns are not affected.

One-sentence reason: the new commit settles the held-back rows apart from one conflict with section 8. Three other points still let two careful people reach different answers: what version 1 is bound by, which rows count as outside calibration, and what counts as a screen.

If the four "must add" wordings below go in as written, a comparison of the text is enough; no new gate is needed.

## A. THE EIGHT ITEMS OF MY FIRST REPORT

| # | Item | State | Evidence and remainder |
|---|---|---|---|
| 1 | Version definition; status of `principle-c1` | **Partly** | Definition closed: "Any change that can move a row is a new version." The version 1 exemption is open (B1). |
| 2 | Fixed calibration list | **Partly** | List fixed: "No constant is fitted to, or chosen on, any other flow. An addition needs the owner." Inheritance from version 1 is open (B2). |
| 3 | Log of screens and off-row solves | **Partly** | Every solver and off-row points are covered. "Candidate" and the unit of M are undefined (B3). |
| 4 | Scoring again after a fault | **Closed** | "only for a fault shown without using a row's target. Both scores stay..." |
| 5 | Numeric stop rule | **Closed** | "three versions in a row that do not raise the best number of rows passed" |
| 6 | What a full pass says; reach of the sealed set | **Closed** | "The rows have shaped every version, the first included ... It is not a prediction." |
| 7 | Register; labels for later versions | **Closed for the register** | Labels are listed as owed. The table has no column for a version's calibration rows or its judge reports [minor]. |
| 8 | `goal.md` reconciled | **Partly** | The sealed set and the drift checks are settled. `goal.md`'s rule that a refit which loses held-out rows "is rejected" is not mentioned, and SPEC does not say that the stricter reading holds [limits]. |

Wording for item 8: "Where this differs from `goal.md`, the stricter reading holds until the owner edits that page. A refit that loses a row outside the calibration list is reported and is not adopted as the best version."

## B. MUST ADD BEFORE VERSION 1 IS SCORED (each decides)

**B1. Version 1's exemption is too wide, and "as it stands" is undefined.**
- "The conditions below hold from version 2" also frees version 1 from the screen log, the rescoring limit, the register, the stop rule and now the final check. That sentence came from my first report; it was too loose.
- For flows where `principle-c1` has no declared form, reading A says "cannot run". Reading B switches on existing options.
- `src/turbmom/rotcurv.py` is such an option. It has two more constants, 1.213 and 1.166, "fitted on 14 rotating-channel rows".
- The owed statement covers free shear only. Curvature, roughness, supersonic flow and transpiration are open too.
- **Wording:** "Version 1 is exempt from Entry, Calibration list and Constants only. It is the six numbers of `constants/calibration/principle-c1.json` with no added option. Before scoring, a judged statement says for each flow of section 3, F4 included, which form is used; a flow with none is 'cannot run'."

**B2. Later versions can count version 1's calibration rows as "outside the list".**
- The list holds 17 scored rows: channel 5, pipe 12.
- `principle-c1`'s own declarations add open channel 6, Couette 6 and free shear 5. That is 17 more.
- A version 2 that keeps s = ½ and the free-shear choices either counts those 17 as outside or breaks "chosen on any other flow". The text does not say which.
- **Wording:** "A version that keeps a number or choice of an earlier version keeps its calibration rows too; X leaves them out."

**B3. Screens: paper derivation falls in the gap.**
- `RESTART.md` gives the current work as a paper derivation for rotation, curvature and the moving wall, so this matters now.
- Comparing a term or an assumption with known profiles may or may not be a comparison "of a candidate".
- A scan of 100 values may count as 1 or 100. Nothing says when a line must be written.
- "Whether or not the point is a row" can also be read as allowing a solve on a row in the 1-D solver before scoring. Only the skill forbids that.
- **Wording:** "A candidate is any formula, term, assumption or constant that may enter a version. Reading a flow's data to choose or check one is a screen, on paper too. M counts formula or value times flow, so a scan of n values on one flow counts n. The line is committed with the script or note, before the next screen. Outcomes already known when a derivation is written go in its SEEN list. No candidate is solved on a row in the 1-D solver before it is scored."

**B4. The final check: nearly closed, one conflict left.**

Closed by c3fc4ac:
- "Every row" now excepts the two rows.
- A full pass and section 10 include them.
- The version that passes the 117 is scored on them "unchanged" and "once".
- Every quoted score says "of 117, final check not run".
- A miss is reported and stops the work.
- The ban covers "any solver" and any comparison with that flow's data.

Still open:
- **Section 8 against the ban.** Section 8 requires a laminar exact solution, a manufactured solution of the rule's equations, and code agreement on the flow before a row is scored. The ban says no version "is solved on that flow ... in any solver, until a version passes the other 117 rows". Reading A holds the solver checks until then. Reading B runs them earlier and breaks the ban. The text also does not say what those checks may show.
- **When the check opens.** "Passes the other 117 rows" could mean the raw table or the audited result. If the check is opened on a pass that later falls, it is spent for nothing.
- **Wording:** "The check is opened only after the judge has upheld the pass on the 117. The section 8 checks of our rule on this flow are made then, before the two rows are run, away from the rows' parameters, and report agreement between codes only."

## C. LIMITS THAT GO WITH ANY RESULT
1. **The final check is held back, not blind.** Both targets are printed in the repository, for example in `b1d/bands_notes.md`, and the reference scores on them will be public. It is one simulation at one Reynolds number and one blowing rate, with a chosen 1% floor. A pass supports transpiration at that condition, not general prediction.
2. **After a missed check the rows are "ordinary rows".** A later version that passes all 119 has had no final check. Its full pass must say so; section 9's "What a full pass says" does not yet.
3. **Calibration on a close neighbour.** The mixing layer at r = 0.9 is on the calibration list, while r = 0 and r = 0.6 are scored and would count as outside. Mark them as "same flow as a calibration flow", or drop r = 0.9.
4. **"Homogeneous turbulence" is broad.** Section 3 lists shear, strain and rotation. Name the cases meant.
5. **"Smooth plane channel" is loose.** Add: "incompressible, not rotating, two walls at rest, no transpiration".
6. **Zero-pressure-gradient layers** used for calibration here become calibration rows in the later 2-D set.
7. **The stop rule can be passed by screening.** A candidate can be screened in an older solver until it fits, then scored as one version. M discloses this but does not prevent it, so a low version count must never be quoted without M.
8. **"Outside the list" does not mean "never seen".** By clause (b) of `principle-c1.md`, a choice made after a row's outcome was shown makes that row calibration.
9. **Turnover in `lines.md`** (three judged negatives in a row) is not reconciled with the stop rule.

**Minor:**
- `versions.md` says the script "shows one version at a time". It accepts several columns; what it cannot record is the version count, the number of constants or a new label set.
- By SPEC section 6, F4 leaves the headline for every column shown beside ours. Reference headlines there will differ from the reference-only table.
- `AGENTS.md` still says "scored once on every row", without the two exceptions.
- The SPEC status paragraph and section 13 do not mention versions or the final check.

## D. WHAT ELSE CHANGED
- c3fc4ac changes only `b1d/SPEC.md` and `b1d/versions.md`.
- Since f48e974, no row, band, input, status, data or script file has changed. The script's SHA-256 is still `64b34a73...9f99d`.
- The section 12 row records the final check as "the owner's own decision". It also states that later versions need the judge, not a new approval by the owner.

## WHAT MAY BE DONE NOW
- The reference columns may be scored on all 119 rows, once their solver is accepted.
- Paper work on our rule may go on if its data comparisons are logged as in B3 from the start and leave the injection/suction flow alone.
- Version 1 may not be scored until B1 to B4 are in, its per-flow statement is judged, and the references are in and judged.

## NOT CHECKED
- The owner's decisions, beyond what the committed files state.
- Whether any unlogged screen has been run since 2026-12-22; the register is empty.
- The full history behind "the only ones our code has not touched". That rests on `rows.json` and the inventories. A text search found no solve of our rule on that flow.
- `principle-c1`'s equations, any solver, and the solver branches.
- `check_repo.py`, the tests and `verify_logs.py`; no script or log changed.

No turbulence model was run and no repository file was edited.
