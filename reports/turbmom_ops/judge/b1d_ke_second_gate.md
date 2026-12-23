JUDGE REPORT  mode=GATE  item=B1D k-epsilon, sealed comparison of the second code (free shear)  commit=181ddad75a03

VERDICT: **FROZEN WITH LIMITS.** The comparison may be run once, at this commit, into one sealed directory. Nothing has to change first. Three points must be settled before the joined page is published (findings 1 to 3).

One-sentence reason: the second code is numerically independent, its off-row agreement reproduces, and nothing in the comparison tool counts as agreement by default; but the join and its page do not yet say everything the rules say.

FINDINGS

1. (limits, before publication) **The joined page contradicts itself after agreement.** `FRONT` in `tools/b1d_ke_join.py` is fixed text: "jets and wake are single-code; they count here because another column …". On invented answers with all flows agreeing, the marks were removed but that sentence stayed. It stayed too when the plane jet was dropped.

2. (limits, before publication) **The join has two ways round the verdicts.**
   - Without `--comparison` it runs silently. All five answers are kept, so a flow that disagreed would be scored as "single-code".
   - It never uses `record_sha256`, so it cannot tell that `compare.json` belongs to the same records as the answers.
   - The published page must therefore list the hash of `compare.json`, and someone must match its five record hashes to the run list.

3. (limits, before publication) **r = 0 loses its distinction.** After agreement at r = 0.6, the r = 0 row carries the same difference and no mark, as if it had been compared. If r = 0.6 has no accepted value, r = 0 rests on r = 0.3 alone. In both cases the page must say so beside the row.

4. (limits) **One status can leak.** If a jet, the wake or r = 0.6 is not turbulent in the first code, the tool prints "the first code's row has no accepted value and keeps its status". That is no value, but it is a status. If such a line appears, record it as an opening of that row's status. r = 0 does not leak, because its line is fixed in advance.

5. (limits) **"Once" holds only inside one output directory.** With a second `--out` the tool compared again. The launch permission must name one directory, and that directory must not be deleted.

6. (limits) **A machine fault can become a lasting verdict.** `run_second` catches every `Exception`, including memory errors, and stores "gave no value". SPEC section 4 says machine faults are never a status. If a row reads "the second code gave no value", look at the stored error type before calling it a failure of the code.

7. (minor) **A failure is reported as a disagreement.** The join prints "the second code does not agree" also when the second code failed or did not settle.

8. (minor) **Old sentences on `launch_ke_free.md` are now false:** "covers the mixing layer only" and "There is no second code for the jets or the wake".

9. (minor) **Uncaught exits.** A `SystemExit` from the solver would show its message, and a value of `None` ends in a traceback without a number. I found no exit call in the two second-code files, so I see no route to the first.

ANSWERS

**1. Independent enough? Yes, numerically.**
- The second code uses spectral elements on a fitted mesh, with ln k and ln eps. The first uses finite differences on a uniform grid, with k and eps. The second imports nothing from the first.
- I re-derived the similarity coefficients of k and eps for jets, wake and mixing layer. They are right in the second code, and the first code's agree.
- Both were written from the same page, so a mistake on that page would not show.
- That the helper did not read the first code is only stated on the page. I cannot verify it.
- The first author's additions are small: the velocity ratio as a parameter, and the domain fallback. In my altered-model runs the fallback was used only at r = 0. The later level, domain and mesh checks still have to pass after it.

**2. Verification enough, in both directions? Yes, with these limits.**
- The jets, wake and r = 0.3 log reproduces byte for byte: at most 7.5e-5. r = 0.6 settles again.
- A real r = 0.3 record taken through the whole tool gives +7.5e-05, "agrees".
- *Agreement:* I put 1 % errors into the second code, altered model only.

| Error put in | Flow | S moves by | Caught at 0.1 %? |
|---|---|---|---|
| eps decay coefficient | plane jet | 2.3 % | yes |
| eps decay coefficient | wake | 4.3 % | yes |
| eps convection | r = 0.6 | 0.56 % | yes |
| eps diffusion | plane jet | 0.044 % | **no** |
| k diffusion | plane jet | 0.07 % | **no** |

  So agreement confirms the spreading rate, not every coefficient to 1 %.
- *Disagreement:* a settled difference above 0.1 % is over ten times the off-row differences, so it counts. It does not say which code is wrong.
- The published constants on jets, wake and r = 0.6 are new to the second code, so a failure there is possible and says nothing against the first.

**3. Leaving out r = 0: honest and allowed.**
- SPEC section 8 asks for agreement per flow and model, not per row, and the exclusion was fixed before any comparison.
- The failure is real. In my rerun one start had a domain change of 3e-4 against the 1e-4 limit, the other finished no doubled domain, and neither finished the finer mesh.
- The 4e-4 difference may be reported, but not as agreement.
- It is right that r = 0 falls if r = 0.6 disagrees. If r = 0.6 agrees, r = 0 may be scored, but not called checked.

**4. Rules complete? Yes for the comparison tool, not quite for the join.**
- NaN, no value, an unsettled code, or more than 0.1 % never agrees.
- An unreadable record, a status mismatch, or a hash not in the run list stops the run. An unconverged record is not compared.
- In my tests with invented values, an exception and direct writes to the screen by a child process leaked nothing.
- The join refuses a comparison without all five verdicts, and it drops the right rows. The gaps are findings 1 to 3.
- **Dropping a flow when the second code fails** is stricter than SPEC, which gives "not run" only for a disagreement and "single-code" where there is no second code. It is acceptable because it was fixed beforehand and favours nobody. The page must call it a failure of the check, not of the model or the first code. It also costs the column its F7 family score.

**5. May the single-code mark go? Yes, for each flow whose compared row agrees.** Suggested words:

> "Jets, wake and mixing layer r = 0.6: a second code, with a different discretisation and written from the same model page, gives the same spreading rate within 0.1 % on the row itself (largest difference …). r = 0 was not compared: the second code does not settle there. This checks the numerical solution, not the model or its page."

The page must also say that this comparison was made on the rows, because SPEC section 8 speaks of "parameters that are not rows". For jets and wake no such parameters exist with the published model; off the rows only the altered model was compared.

WHAT THE RESULT MAY CLAIM: that two different numerical methods give the same S on the compared rows within 0.1 %.

WHAT IT MAY NOT CLAIM: that r = 0 is checked; that the model page is right; that every coefficient is confirmed; that a failed second code shows an error in the first; anything about accuracy against measurements.

The earlier opening conditions of `b1d_ke_free_gate.md` still apply.

NOT CHECKED
- The five records, their hashes, and the run list.
- The published reference files with the join (invented answers only).
- `--run-rows` with a real permission file. I read that code, and the test shows it refuses without one.
- Whether the second code settles with the published constants on the rows.
- The committed r = 0 / 0.6 log against the first code. I reran only the second code there.

WHAT I RAN (one core): the 17 tests of both tools, all passing; the free-shear validation script (8 min); the second code on all five flows with the altered model; five runs with deliberate errors; one off-row r = 0.3 record through runner and comparison; invented records and verdicts through both tools.

DISCLOSURES
- No sealed record, value or status was opened, and no frozen case was solved with the published constants.
- The deliberate errors were made in memory only. My scratch directory is removed, and the checkout is unchanged.
