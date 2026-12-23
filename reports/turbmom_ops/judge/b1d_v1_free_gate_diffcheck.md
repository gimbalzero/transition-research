JUDGE REPORT  mode=GATE  item=B1D version 1 free shear, difference check  commit=aa127792

**VERDICT: FROZEN WITH LIMITS.** The scored solve is frozen and may be prepared. `start` still waits for the standard models' judged results. Two faults on the "not run" path (findings 1 and 2) must be repaired and tested before launch. If only those repairs change, no further round is needed.

**My five conditions**

| # | Condition | State |
|---|---|---|
| 1 | Second-code rule | met, apart from findings 1 and 2 |
| 2 | Cuts at the front | met: both are described, counted, tested for f < 0.01 and printed; the empty sign tests are gone; the page says finer grids are not checked |
| 3 | `join` | met: it refuses without all three models' verdicts and adds the first-edition count |
| 4 | Start order | met in the tool: `start` and `shard` refuse without committed answers and an audit file; the results themselves are still awaited |
| 5 | Tests | met: 46 pass |

The solver, runner, adapter, scorer, rows, constants and SPEC are unchanged since 9e282d98. The list is still 7 parts, 5 scored.

## FINDINGS

**1. [decides for the "not run" path] An incomplete page prints the values of the flow that is not verified.**
- `page` calls `A.finer_notes(records, {})` for all records, with nothing held back.
- I gave invented records finer grids, as the real ones have, and made the plane jet disagree. The page said "not run: not verified", then listed its S on every grid for both starts.
- The page's own route needs "the same **sealed** record" while the second code is being corrected. As built, the corrector would know the number to reach.
- *Required:* an incomplete page shows no value of any row in an unverified flow, and a test shows it.

**2. [limits, to be repaired with 1] A failure of our rule can disappear from the page.**
- Invented case: mixing r = 0 unconverged, r = 0.6 disagrees. The page lists r = 0 under "Not run (**not a miss**)", with only r = 0.6's reason. "Unconverged" appears nowhere for r = 0.
- Taking the flow out is right. Hiding the status is not: `scoring.md` prints the status worked out, marked "not scored".
- *Required:* print the first code's status for each row of the flow that has no value.

**3. [limits] The repair route leaves no trace of its own.**
- `compare` overwrites the first differences in `free_check.json`. It records neither the second code's hash nor how often it was run.
- Until that changes, keep the first `free_check.json` with its hash. Log each `compare` with the second code's hash and the commit, and run it once per judged correction.

**4. [limits] `--audit` accepts any committed file in the judge's folder.** The committed test itself passes with run 3's audit. That the right report exists and upholds the results rests on you reading it. Write its name and verdict in the tick list.

**5. [minor]** `compare` does not call `same_as_run3`. This is harmless, since it never runs the first code and checks the record's hash.

## YOUR FIVE DECISIONS
1. **Upheld.** A row agrees only with a finite difference within 0.1%. Otherwise the whole flow is out, with no F7 score and no total of 115, and the wall total stands. I tested this through `join`; the committed tests cover NaN on each of the seven rows, infinity, a failure and a missing entry.
2. **Upheld, subject to findings 1 and 3.** The cause must be shown off the rows, not inferred from the size of the difference. If no cause is found, or both codes are right on different branches, the flow stays "not run" and comes to the judge. The 0.1% limit and the 800 intervals may not be changed to obtain agreement.
3. **Upheld, subject to finding 2.** An unconverged, not unique, laminar or cannot-run row is a miss under SPEC section 4. If another row of the flow disagrees, taking the whole flow out follows the scorer's reading.
4. **Upheld**, with finding 4.
5. **Upheld.** The mixing layer is one flow, so r = 0.9 takes r = 0 and 0.6 with it. The round wake is its own flow, is not counted, and does not stop the total.

## CONDITIONS BEFORE LAUNCH
1. Repair findings 1 and 2, each with a test. The launch commit may add only these, the matching page text, the record-keeping of finding 3, and the tick list.
2. S-A, k-ω 2006 and SST free-shear answers and the judge's audit of them are committed. You have read the audit, and it upholds the results.
3. Both version 1 logs are replayed at the launch commit. They replayed OK at 9e282d98, and the files are unchanged since.
4. The permission names that commit. `shard` is not called by hand.

If anything else changes, send it back.

## MAY CLAIM
- The frozen version 1 code gives these spreading rates on its upper branch, inside or outside the limits.
- "x of 115, final check not run", only if every scored row is verified or has a status of its own. Otherwise "incomplete: F7 not fully run", with the wall total.

## MAY NOT CLAIM
- Evidence for the rule, prediction, blindness, accuracy or uniqueness, or a passed domain test.
- That the second code confirms the equations or the branch.
- That "not run: not verified" is a pass, a miss, or neutral news about the rule.
- That every solved grid was checked for valid states.

## NOT CHECKED
- Any free-shear row, or the second code at r = 0.
- Any standard model's free-shear record, score or audit.
- A real `start`, `check` or `compare`, or a permission file.
- A corrected second code: the route was tested only with a stand-in.
- Injection/suction.

## DISCLOSURES
- This round used invented records, the published wall answers of runs 1 to 3, and the off-row cases inside the committed tests. The standard models' free-shear verdicts were the tests' invented ones.
- I did not replay the two version 1 logs again.
- My worktree is removed and no repository file was changed. My test script is `/tmp/claude-0/s/755704392552/scratchpad/jv1f/test_c.py`.
