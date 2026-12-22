JUDGE REPORT  mode=GATE  item=B1D scoring script (tools/b1d_score.py)  commit=b74187f

**VERDICT: NOT TESTABLE as written. Do not freeze b74187f.**

The band, status and score arithmetic is correct. But the script scores an unfinished solve as a model failure, skips two SPEC requirements without saying so, and rests on readings that SPEC itself must settle.

"Must change" items 1-4 are script defects. Item 5 is SPEC text.

## WHAT HOLDS (my own runs, invented answers, single thread)
- The 46 tests pass. `verify_logs.py` gives OK on `validation/turbmom_b1d_score.py`.
- I wrote a separate calculation of statuses, flow scores, family scores and both headlines. It covered 12 random answer sets, 1452 row verdicts, with **0 mismatches**.
  - Covered: grid, tolerance, two-start, laminar and band rules, and missing rows.
  - Not covered by the random sets: ambient and domain sequences, second-code disagreement, and rough-solve faults. I tested these singly.
- F5 is the mean of two flows and F7 of four. Reported rows are never counted.
- The frozen inputs (`rows.json`, `rows_f7_f5t.json`, SPEC) are unchanged by this commit.

## FINDINGS

**1. [decides] An unfinished solve is scored as a model failure.**
- SPEC section 4 step 2 says "keep doubling, up to n = 25600". Free shear item 3 says "keep the doubled domain and repeat". The script accepts the following as "unconverged", which counts as fail:

| Invented case | Result |
|---|---|
| grids 200/400, 1% apart, no further doubling | unconverged |
| free shear, one domain doubling, 1% change, no repeat | unconverged |
| second tolerance only 2x tighter | unconverged |

- An ambient sequence that stops early is refused, so the script is not consistent with itself.
- The author's own test `test_domain_doubling_changes_the_result` uses a domain sequence that stops after one doubling.
- `scoring.md` point 15 calls the choice "the label only". That is wrong. With one F4 row passing and the other run with the wrong tolerance, F4 scores 50%. With that row left out, F4 is withheld.
- The reverse also passes. A free-shear domain sequence that settles, continues and then moves is "unconverged". If it settles again, it is "pass".
- `iteration_converged: false` needs no record of the grid reached or the attempts made.

**2. [decides] The sink ambient test can be skipped with no trace.**
- `ambient_sequence: null` on a sink row gives "pass" for any column. The printed row carries no mark for it.
- SPEC excuses only S-A. A k-ω or SST answer could avoid "cannot run" this way.
- `scoring.md` section 5 discloses this, but the tables do not.

**3. [decides] Section 8 is only partly applied, and the tables do not say so.**
- "Before a row is scored, its flow and model pass" three checks. The script reads only the second-code number. No field or printed line covers the laminar or manufactured checks.
- SPEC requires a second code on "every other flow with at least one model". An answer set whose only column is single-code on the curved channel is scored.
- This matters now. On the solver branch, `solver_verification.md` reports 3 round-jet manufactured-solution misses and says "Do not score F7 with `b1d_free.py`". The scorer could not tell.

**4. [limits] Unlisted fork: what "n = 25600" refers to.**
- The script takes it as the finest grid. A 25600/51200 pair becomes "unconverged".
- "Solve on n and 2n ... up to n = 25600" also allows 51200.
- Design A3.3 and both solvers support the script's reading. It can still move a row between a verdict and unconverged, and it is not among the 21 points.

**5. [limits] The headline depends on which rows and columns are supplied.**
- This is SPEC section 6's rule, not a script error.
- Invented case: every F2 row fails and all others pass, giving 87.5%. Leave out one F2 row, or enter a second-code difference of 0.0011 on Couette, and the headline becomes 100%.
- The title then says "7 of 8 families", but the label is still "1-D".
- An answer set holding only F5 and F7 is also labelled "1-D".

**6. [limits] The output does not identify its inputs.** It records no hash or commit of the row files, the answers or the scorer. A later change to a band would not show in the tables.

**7. [limits] The solver branch cannot yet feed the scorer.**
- `run_case` returns status, values, n and why. It does not return the coarser value, the tight value, `nut_max` or the sequences.
- For ΔU⁺ it tests only the difference, and `nut_ratio` reads only the rough solve. A laminar smooth solve would be missed.
- The free-shear solver returns "cannot run" where SPEC says "unconverged".
- These are adapter faults, not scorer faults.

**8. [minor]**
- The Dean-cell caveat is a table note. SPEC says "printed with the row".
- A row made "not run" by a code disagreement still prints both start values.
- Grids 1/2 are accepted.
- Sequence values unrelated to the scored value are accepted (disclosed).
- The extrapolation label appears only if the column declares the condition.

## THE 21 POINTS

| # | Ruling | Can it move a status or score? |
|---|---|---|
| 1 | **SPEC must be amended.** "That value" does not say which start. Start 1 is acceptable. I swapped two starts 0.06% apart at a band edge, and pass became fail | yes |
| 2 | Supported: only absolute bands name the centre | label only in practice |
| 3 | Per row is supported: the limit uses the row's w, and "each row has exactly one status". One clarifying sentence is wanted, because "every case is solved from two starts" invites the other reading | yes |
| 4 | Transitional rows: supported ("Both solves must meet steps 2 to 4"), and the absolute limit is the literal one. **SPEC must be amended** to say whether this covers the two fully rough rows, and to state the limit for each solve and for the difference | yes, 8 rows |
| 5 | Supported ("whatever the other start gives") | no |
| 6 | SPEC silent; acceptable | no |
| 7 | Supported: one doubling, then up to three repeats. The solver does the same | yes, F7, but the text is clear enough |
| 8 | SPEC silent; "unconverged" matches free shear | no |
| 9 | Supported: SPEC withholds the family and requires "every column shown" for the headline | only what is printed |
| 10 | Supported: "share of its rows passed", with fitted rows counted apart. Changing `cal_key` moved no score in my test | yes under the other reading |
| 11 | Acceptable | counts only |
| 12 | Equality as "inside" is acceptable | only exactly at an edge |
| 13 | Supported | whether the answers are scored |
| 14 | Supported: "that pair" is the flow and model | yes |
| 15 | **Not supported** (finding 1) | **yes, contrary to the list** |
| 16 | Supported by the two wordings | only exactly at the limit |
| 17 | SPEC says these values are printed. "None given" is honest, but such a table does not meet sections 4 and 5 | no |
| 18 | Supported | no |
| 19 | Supported by section 11 item 4 | no |
| 20 | Supported | no |
| 21 | Supported | no |

## EQUAL TREATMENT AND LATER ADJUSTMENT
- No rule reads a column's name. Renaming the columns, reversing their order and reversing the answers changed no family score and no scored-row status.
- Family differences (free-shear laminar limit, sink and F7 sequences, ΔU⁺) come from SPEC. The one gap between models is finding 2.
- What a caller can still choose after seeing results:
  - the columns shown and the rows omitted;
  - the second-code number;
  - the null ambient sequence;
  - when to stop doubling;
  - which start is called 1.
- The script detects none of these, except that it prints missing rows as "not run".

## MUST CHANGE BEFORE FREEZING
1. Unfinished grid, domain or tolerance procedures must not count as model failures. Domain sequences that continue after settling need the same treatment as ambient ones. Correct point 15.
2. A sink answer without an ambient sequence must not pass unmarked.
3. Section 8: the state of checks 1 and 2, and the "at least one model" rule, must be enforced or stated as unchecked in every table.
4. List the 25600 reading in `scoring.md`.
5. Amend SPEC on points 1 and 4, and state the readings of point 3 and of 25600 there. SPEC is frozen, so this needs the owner's approval, before any row is solved.

Findings 5, 6 and 8 may stay as declared limits. Finding 7 must be closed before real answers are scored.

**WHAT THE RESULT MAY CLAIM:** on complete, honest inputs, the script reproduces SPEC's band test, status order, flow, family and headline scores, and printed counts.

**WHAT IT MAY NOT CLAIM:** that it checks the solver or the procedure behind the numbers, that section 8 is met, that a "1-D" label means all families are present, or that 1-D is checked off (section 10 is not built, as declared).

**NOT CHECKED:**
- Any real solver output; none was run.
- Whether the strict ΔU⁺ limits can be reached.
- The profile-error definitions.
- The full rendered Markdown, line by line.
- `b1d_second.py` and the `claude/b1d-solver-free` branch.
- `tools/check_repo.py`.

I removed my own worktree afterwards. No repository file was changed.
