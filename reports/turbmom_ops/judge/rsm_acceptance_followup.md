JUDGE REPORT  mode=GATE (follow-up)  item=SSG/LRR-omega solver acceptance test  commit=120536c9

**VERDICT: conditions 1 to 5 are met, so it may merge. Conditions 6 to 8 are met too.** On the definition, the code is right and my wording was wrong. I found one gap that my gate missed: sink flow. It does not hold the merge.

## 1. Conditions

| Condition | Status | Evidence |
|---|---|---|
| 1. Laminar, tighter solve, held correction, missing field | met | In `judge_value`, a test for each; all 8 tests pass |
| 2. New names, logs remade on both classes | met | See ruling 2 for the wording |
| 3. Row in `nightly_drift.md` | met | Also covers the new `accept_cases` class log |
| 4. Comparison text and script | met | The script reproduces its log: 34 quantities, PASS |
| 5. "Not a SPEC status" text | met | Section 2 of the page |
| 6. Whether the false state was met; moving wall; direct 200-cell line | met | `accept_cases` reproduces exactly on AVX-512 (3 min 53 s) |
| 7. What to repeat for another law | met | Section 4a |
| 8. Row guard on every off-row solve of both scripts | met | Stored cases: 83 solves compared, none stopped |

- `check_repo.py` passes at this commit.
- **The merge needs a hand.** A trial merge with `claude/upbeat-ptolemy-prz23u` conflicts in `nightly_drift.md`. Keep both sides' entries.
- Condition 9 (the fit's final points) stays open until the fit exists.

## 2. The definition: keep the code, correct my wording

- My two sentences contradict each other. The quoted passage calls both differing solves false. The sentence after it exempts the one that meets the ratio test.
- The page carries both sentences, so the code does not depart from the page. It follows the second one.
- The AVX2 annulus solve shows why that is right. Start 2 on 200 cells is 0.14% off and meets the ratio test. Its twin is 26.5% off and is the false one.
- "Not classified" is the correct name. The solve is not accused, and it is not cleared either.

**Replace the passage from "If two solves on the same cells" to "not the false one." with:**

> "A solve that fails this ratio test is called a **false coarse-grid state** if its distance falls by more than 8 times for any quantity, or if another converged solve on the same cells differs from it by more than a tenth of the pair limit. Anything else is 'not classified'; this includes a solve that meets the ratio test while another on the same cells differs from it. Only the name 'ordinary grid error' clears a solve."

- This is a text change only. No code change and no new run are needed. It may go in with the merge.
- (minor) A right solve whose next grid failed is also called false when its twin differs. That errs on the safe side. The name is a flag, not proof.

## 3. Six digits: good enough

- Rounding to six digits can create or hide a difference of at most about 1e-5. That is a twentieth of the 2e-4 line.
- The result means "equal to within about 1e-5", not "identical". The page's words, "not at all to the digits printed", are correct.
- The script reads the two committed logs. It says nothing about a fresh run. `verify_logs.py` still ignores differences below 0.1, so CI does not protect the friction values.

## 4. A gap I missed (limits): sink flow

- `judge_value` does not read `domain_sequence` or `ambient_sequence`. A sink value that moves when the domain is doubled would still come out as "value". SPEC makes such a start "unconverged".
- The scorer does check both, so published rows are protected.

**Condition before any sink solve of version 2:**

> "For sink flow `judge_value` returns no value when the doubled domain moves the value by more than the step-2 limit, when the ambient sequence has not settled, or when either field is missing where SPEC requires it. One test for each."

**Until then, add to section 2 of the page:**

> "For sink flow the doubled domain and the ambient sequence are not checked here."

**NOT CHECKED**
- The off-row set was not re-run, and nothing was run on AVX2. I read those logs.
- The guard's record for the off-row set, which goes to stderr only.
- Commits on the branch outside this test.

**DISCLOSURES**
- One process at a time. The only solves were the stored off-row cases and the unit tests' channel at Re_τ 700.
- No row was solved, and nothing sealed or closed was opened. My search filters removed injection lines.
- My worktree is removed. Nothing was committed or pushed.
