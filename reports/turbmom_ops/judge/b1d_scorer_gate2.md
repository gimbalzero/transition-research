JUDGE REPORT  mode=GATE  item=B1D scoring script (tools/b1d_score.py), second reading  commit=9b96cdf

**VERDICT: NOT TESTABLE as written, because of one new script defect (finding 1) and the open SPEC wording.**

My items 1 to 4 are closed and the arithmetic is right. But the new section 8 rule turns a rule's "cannot run" failure into "not run". That removes the family from every column's headline, contrary to SPEC section 5.

## WHAT HOLDS (my own runs, invented answers, single thread)
- The 59 tests pass. `verify_logs.py` gives OK on `validation/turbmom_b1d_score.py`. SPEC and the row files are unchanged.
- I repeated my independent calculation on the new format, with 14 random sets of three columns.
  - It covered ambient and domain sequences, failed iterations, faults in the smooth or the rough solve, section 8 results, second-code differences and single-code pairs.
  - **5082 row verdicts, 0 mismatches.** Family scores, both headlines and the "left out" lists also agree.
  - In that calculation I used the author's "not run" readings, so it checks the arithmetic and not those readings.

## 1. MY "MUST CHANGE" ITEMS

| Item | State | What I tested |
|---|---|---|
| 1. Unfinished procedures | **Closed, with a limit** | Refused: grids stopped at 400 or 19200; domain sequences of 2, 3 or 4 values still moving; domain moving after it settled; ΔU⁺ difference unmet at 400. Accepted as "unconverged": the same faults at 25600 or after four doublings. |
| 2. Sink with no ambient sequence | **Closed** | Null alone is refused, and so is a non-zero ω. With a reason it passes, and the reason is printed on the row. |
| 3. Section 8 | **Closed as asked, but it caused finding 1** | A missing, failed or "not done" check gives "not run", and there is a printed table. |
| 4. The 25600 reading | **Closed** | Listed as point 22. |

- **Limit on item 1:** `grid: 2, attempts: ["x"]` is still accepted as "unconverged". SPEC does not say what counts as a finished attempt, so the script can only print the record.
- **Limit on item 2:** a k-ω column could state `k: 0, omega: 0` with any reason and pass. It is now visible, not prevented.
- My earlier findings 5, 6 and the Dean-cell part of 8 are also answered ("partial", hashes, mark on the row).

## 2. THE THREE NEW READINGS

**(a) "Not run" even where the answer is "cannot run": NOT SUPPORTED for "no defined form". [decides]**
- SPEC section 5 defines "cannot run" as "the rule has no defined form for this flow" and says it **counts as fail**.
- A rule with no form has no "manufactured solution of that model's equations". It can never truthfully pass check 2, so under this reading that SPEC status could never be scored.
- Invented case: column "ours" has no form on F4 and everything else passes.

| Manufactured check on F4 | Headline with F7, "ours" | F4 |
|---|---|---|
| declared "pass" (untrue) | 87.5% | scored 0 |
| declared "not done" (true) | **100%** | left out for every column |

- This would mostly help our own rule, the one SPEC says still needs its own free-shear statement.
- The same applies when such a row becomes "not run" because no column has a second code on the flow.
- The reading **is** supported where a solver exists: an ambient sequence that does not settle, or two codes that disagree. There, "before a row is scored, its flow and model pass" applies.
- My ruling on point 14 stands for disagreeing codes only.

**(b) "At least one model" counts only the same answers file: ACCEPTABLE AS A LIMIT.**
- SPEC's wording is a fact about the project, not about a file. This reading is stricter: it can withhold a score but never award one.
- Its cost is that a row's status depends on the other columns in the file. My single-code column scored alone lost all eight families. Beside a reference column it scored in full.
- The final table must therefore come from one file that includes the reference columns.
- Two loose ends [minor]:
  - A column that itself fails checks 1 and 2, or answers only one row of the flow, still counts as cover.
  - Point 23 puts in quotation marks a sentence that is not in SPEC. The actual text is "every other flow with at least one model".

**(c) Unsettled free-shear domain with fewer than four doublings is refused: SUPPORTED.**
- SPEC gives "unconverged" only if S "still changes" after the repeats. The draft free-shear solver on the solver branch also makes four doublings.

## 3. CAN A BAD RESULT BE KEPT OUT WITHOUT A TRACE?

I made every F2 row fail in column "m". The full headline is 87.5%.

| Route | Headline | Trace in the tables |
|---|---|---|
| Leave out one F2 row | 100% | Title says "partial: F2 left out"; flow shows "5 of 6 run"; row says "not run". **No reason is given.** |
| Declare a section 8 check failed | 100% | "Partial", the reason on each row, and both start values |
| Refused file, then the row deleted and resubmitted | 100% | Same as the first line. **Nothing shows that an answer was refused.** |
| Leave out the whole column | column absent | **None.** The table looks complete. |

- **Rows and pairs:** no route is without a trace. What is missing is the reason for an absent row. A withheld pair also does not show the status it had worked out, in the Markdown or the JSON.
- **Whole columns:** yes, one can vanish without a trace. The script never says that a reference model of SPEC section 7 is absent.
- One column's gap removes the family for all columns. That is SPEC section 6, and it is now labelled.
- I class these as limits. They must be stated with any result.

## 4. FREEZING ONCE SPEC CARRIES THE READINGS

**Yes, once finding 1 is closed.** The script already implements all four readings. Points I would word more tightly:

- **Start 1.** Say "the finest-grid value of start 1, at the ordinary tolerance". Otherwise the tight-tolerance value is a second candidate.
- **Verdict per row.** Add that two rows of one case may have different statuses, and that the sink ambient and domain tests still use both Re_θ and H.
- **ΔU⁺, eight rows.**
  - Say which tests the limit covers: the grid pair, one tenth of it for the tolerance test, and the two starts.
  - Say that a laminar smooth solve decides the row as much as a laminar rough one.
  - Give the order when the two solves fail differently.
- **25600.**
  - Say whether it counts points or intervals. The solver counts intervals and the scorer says points.
  - Say that the starting grid must reach 25600 by doubling. A ladder from 300 stops at 19200 and can then never be reported as unconverged, because it is refused.

## OTHER FINDINGS
- [minor] A malformed `ambient_null` (for example a string) on a start whose iteration failed crashes with a `TypeError` instead of a refusal. Nothing is scored.
- [limits] Section 8 results and log paths are declared, not opened. This is disclosed.
- [limits] The solver branch still cannot feed the scorer (my earlier finding 7). It must be closed before real answers are scored.

## MUST CHANGE BEFORE FREEZING
1. A row with no defined form must keep "cannot run" and count as a fail, whatever section 8 says about checks that cannot exist. Correct point 14.
2. The SPEC amendment, on the owner's decision, before any row is solved.

If only these change, a mechanical comparison and one test of the F4 case above are enough. No full new gate is needed.

**WHAT THE RESULT MAY CLAIM (once frozen):** on complete, honest inputs, the script reproduces SPEC's statuses, scores and counts, and names every family left out.

**WHAT IT MAY NOT CLAIM:** that the declared checks took place, that failed iterations were real attempts, that all reference models are present, or that 1-D is checked off.

**NOT CHECKED:**
- Real solver output, and whether the strict ΔU⁺ limits can be reached.
- The solver branch beyond my first reading.
- The full rendered Markdown, line by line.
- `tools/check_repo.py`.

I worked in my own detached worktree, now removed. No repository file was changed. I fetched the branch, because 9b96cdf was not in the local clone.
