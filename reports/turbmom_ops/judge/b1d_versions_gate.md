JUDGE REPORT  mode=GATE  item=B1D, versions of our own rule (SPEC sections 9 and 10)  commit=f48e974 (parent 87eb22f)

**VERDICT: NOT TESTABLE as written, for scoring our own rule only.** The three reference columns are not affected and may go ahead.

One-sentence reason: "scored once, every version reported" is the right principle. But the text leaves open what a version is and how much may be calibrated, and it does not stop unreported solves on the same flows. The first rule in line (`principle-c1`) cannot meet the entry condition, and the frozen script cannot record what the text requires.

You asked for closing wordings, so I give them. Whether to adopt them is the owner's decision.

## 1. TESTABILITY: fails (decides)

| Wording | Reading A | Reading B | Smallest closing wording |
|---|---|---|---|
| "A version is a named set of equations and constants" | A new free-edge value, start, roughness or wall condition, or handling of a new flow is the same version | It is a new version | "...equations, constants, boundary, edge and start conditions, inputs and numerical options. Any change that can move a row is a new version." |
| "each new version ... committed with its derivation, its calibration flows and its prediction for the rows it is meant to repair, and the judge has passed it" | `principle-c1` is version 1 and must meet this. It repairs nothing, and `goal.md` says its fitting scripts were committed with or after their runs | It is exempt | "Version 1 is `principle-c1`, scored as it stands, with its late calibration record disclosed. The conditions below hold from version 2." |
| "the judge has passed it" | DERIVATION only | DERIVATION and GATE | Name both modes and the accepted verdicts |
| "scored once" | A solver bug, or rows "not run" under section 8, can never be rescored | Any fault found allows another scoring | "A rescore of the same version is allowed only for a fault shown without using the row's target. Both scores stay, and every column the fault touches is rerun." |
| "not by an extra constant" | The number of constants may never rise | It may rise if a derivation introduces the constant | "A new constant needs a judged derivation and is counted." |
| "refit to rows ... that are not declared calibration flows" | Flows may be declared afresh for each version, without limit | The list is fixed once | See loophole 1 |
| "rows that got worse" | Pass to fail | Larger error; and against the last version or the best one? | "rows that passed in any earlier version and fail now, and rows whose error grew by more than w/5 since the last version" |
| "when repairs keep breaking other rows" | Two versions | Ten versions | "after three versions in a row that do not raise the best number of rows passed" (the number is a choice; three matches the turnover rule in `lines.md`) |

- "Full pass" is defined, in section 10: every row of the full set. It does not say that calibration rows are included, although they are.
- [minor] Section 9 says the reference columns must be "in". Section 10 says "in and judged".

## 2. LOOPHOLES

| # | Route to a full pass without better physics | Stopped? | What would stop it |
|---|---|---|---|
| 1 | **Declare most flows as calibration.** Fitting to declared flows is allowed, with no cap, and those rows count toward a full pass. [decides] | No | One calibration list, fixed before version 1. Any addition needs the owner. Always quote passes outside it. |
| 2 | **Try variants on the same flows off the record.** The quick-screen skill bans runs "on the 1-D benchmark". Its steps 1, 3 and 4 then screen channel, pipe, Couette and jets on measured profiles and the old scorecard. The `lines.md` ladder does the same on 26 wall and 11 free-shear rows. [decides] | No | Log every solve or data screen of a candidate on a section 3 flow, in any solver. Quote that count beside the version count. |
| 3 | **Solve just beside a row** (another Re_τ) in the B1D solver. Section 8 needs off-row checks, so such runs will exist. [decides] | No | Same log. Off-row runs report agreement between codes, not distance from data. |
| 4 | **Drift and sensitivity checks.** `goal.md` requires, for every frozen set, the constant value that would centre each row, and a ±5% change of each constant. That means many scored solves per version, and it produces a tuning map. [decides] | No; the pages conflict | Say whether these run on B1D, when, and that their output may not set a constant. |
| 5 | Choose edge values, starts or other options after seeing scores. Section 4 says our rule "needs its own statement". | No | The version definition in part 1 |
| 6 | Submit a family of near-identical versions. | Partly: each is judged and counted | Require each version to name one broken assumption. |
| 7 | **Re-examine only the targets we miss.** "No target or limit is changed because our rule misses it" is good, but the work also stops "when a target or limit looks wrong", and misses decide which targets get looked at. [limits] | Partly | Changes rest on source evidence alone, are judged without our error shown, and all columns and versions are rescored. |
| 8 | A switch for one flow, disguised as a flow quantity. | Mostly: SPEC section 9 and R4 forbid it | Judge's DERIVATION |
| 9 | Drop failed versions or hard rows. | In text yes, in tooling no (part 4) | A committed version register |
| 10 | Reference rows. A row that every reference passes does not separate our rule from them. Rerunning a reference cannot raise our pass count. | Not stated | Quote our passes on rows that at least one reference fails. |

## 3. WHAT A FULL PASS MAY CLAIM: the text is partly right

**Wrong as written:**
- **[decides] "From the second version on, the rows have shaped the rule."** They shaped version 1 too.
  - Section 9 says 106 of the 108 wall-bounded rows, and all F7 and transitional rows, had been touched.
  - `principle-c1.json` lists the channel, pipe, open-channel and Couette rows of the old bar as its calibration rows. The B1D row file labels all five F7 rows as its calibration.
- **[limits] "The sealed set tests that" is too strong.**
  - `heldout1` has nine targets: channel 2, radial jet 1, radial wall jet 1, suction layer 3, sink flow 2.
  - It has none on Couette, rotation, curvature, roughness or supersonic flow.
  - Its own README says four rows need solver set-ups that do not exist.
  - It opens once. If the version it is opened for fails, no blind set is left.

**May claim:** "Version N, with C constants, after N scored versions and M logged screens, lies inside the stated limit on all 119 rows, X of them outside its calibration list."

**May not claim:** prediction, blind, universal, first-principles, or accuracy finer than the limits. 78 of the 108 wall-bounded limits are chosen floors.

**Safeguard inside the set: yes, one is available, but only if those rows are not run.**
- Naming rows that "no repair may be based on" while printing their errors for every version is weak, because everyone sees them.
- The stronger form names whole flows or data sets before version 1 and leaves them "not run". They are scored once, for the first version that passes everything else. Single Reynolds numbers are no use, because their neighbours give them away.
- The only rows our code had not touched are the two injection/suction rows (F4). Any other choice, such as the three supersonic pipe rows, is withheld but not blind.
- **Cost:**
  - "On every row" must be reworded.
  - The script withholds that family, and the headline leaves it out until the end.
  - A miss there is found late, and F4 is the only transpiration flow.
  - The rows are spent after one use.

## 4. CONFLICTS

1. **[decides] The frozen script cannot carry the record.** I ran it on invented answers:
   - `cal_key: "principle-c2"` is **refused**; only S-A, SST, k-omega-2006 and principle-c1 are accepted.
   - With `null`, all 119 rows read "no label", so the new version's calibration rows are not counted apart.
   - With `principle-c1`, a new version inherits the old labels.
   - Extra column keys for version number or number of constants are **refused**.
   - An answers file holding one version gives "100.0%, 119 of 119" with no word about earlier versions. A column's name is the only place to say it.
   - Even for `principle-c1`, 108 of 119 rows have no label. RESTART lists this as owed.
   - Closing it without touching the script: a committed register (version, commit, constants, calibration list, judge report, score, rows worse, screens) that must accompany every quoted score. Labels in the row files need their own judged amendment.
2. **[decides] `goal.md`, refits.** It says the sealed set "is read once for the new version", for every refit. SPEC says it is opened once, and the vault says a revealed set is never blind again. With many versions these cannot all hold. `goal.md` also rejects a refit that loses held-out rows; SPEC does not mention this.
3. **[decides] `goal.md`, drift and sensitivity checks**, against "scored once" (loophole 4).
4. **[limits] `lines.md` turnover.** Three judged negatives in a row on one foundation means change it in kind or bench it. SPEC does not say whether a failed version counts as one.
5. **[limits] `turbmom-run-result`, step 4:** "After a failure, start no further runs." SPEC wants every row scored.
6. **[minor] `parked_2d_3d/README.md`, step 6** still says "our rule only on the owner's go" and cites SPEC section 9 as the pattern. It may be meant for 2-D, but it no longer matches what it cites.
7. **[minor]** RESTART says stop "when stuck"; SPEC says "when repairs keep breaking other rows".
8. **[minor]** The SPEC status paragraph omits this amendment. Section 13, whose limits go with every results table, says nothing about repeated scoring.
9. **[minor]** `benchmark_1d_design.md` A3.6 still says "scored once". SPEC replaces that section, so nothing governing conflicts.

## 5. DID ANYTHING ELSE CHANGE? No.

- Five files changed: two skills, `AGENTS.md`, `RESTART.md`, `SPEC.md`. No row, band, input, status, data or script file is in the diff.
- `tools/b1d_score.py` hashes to `64b34a73...9f99d`, as recorded in `b1d/scoring.md`.
- The section 12 entry describes the change correctly. I found no committed answers file, which fits "before any row was scored".
- [limits] `AGENTS.md` also drops "running our rules on B1D" from the owner's list and adds "when 1-D is done". Later versions therefore need no owner approval. That follows from the decision as described, but the section 12 entry does not say it.

## WHAT MUST CHANGE BEFORE VERSION 1 IS SCORED
1. The version definition, and the status of `principle-c1`.
2. A calibration list fixed in advance, with passes outside it always quoted.
3. A log of every screen and off-row solve on section 3 flows.
4. A rescoring rule for faults.
5. A numeric stop rule.
6. The "from the second version on" sentence, and the reach of the sealed set.
7. A committed version register, and a way to label a new version's calibration rows.
8. `goal.md` reconciled on the sealed set and on the drift and sensitivity checks.

Withholding rows is optional and the owner's choice. If wanted, it must be fixed before version 1, because it cannot be added afterwards.

## NOT CHECKED
- The owner's approval, beyond the statements in the committed files.
- The sealed plaintext, and whether data already in the repository gives any of it away.
- `principle-c1`'s derivation and code, and any solver.
- `tools/check_repo.py`, the test suite and `verify_logs.py`; no script or log changed.
- Older result files, row by row, for which B1D rows already have a known outcome of our rule.

Scratch script: `/tmp/claude-0/s/755704392552/scratchpad/judge_versions/t.py` (invented answers only). No turbulence model was run, and I edited no repository file.
