JUDGE REPORT  mode=GATE  item=B1D scoring script (tools/b1d_score.py) and the four wordings of SPEC section 4, last look  commit=4979057

**VERDICT: FROZEN WITH LIMITS. The script may be frozen at this commit.**

My last "must change" item is closed, the amended SPEC text matches the script, and I found nothing left that decides a verdict wrongly.

SHA-256 of the frozen script: `64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d`

## WHAT I RAN (invented answers, single thread)
- The 64 tests pass. `verify_logs.py` gives OK on `validation/turbmom_b1d_score.py`.
- `tools/b1d_rows.py --check` and `tools/b1d_rows_f7_f5t.py --check` both reproduce. No row file changed since b74187f, so "No centre, band or input changed" is true.
- My independent score calculation, extended to rules with no defined form and to the new second-code rule: **5082 row verdicts, 0 mismatches**. Family scores, both headlines and the "left out" lists also agree.

## 1. IS THE REMAINING ITEM CLOSED? YES.

F4 case: column "ours" has no form on F4 and passes everything else.

| Manufactured check on F4 | Headline with F7, "ours" at 9b96cdf | Now | Left out |
|---|---|---|---|
| pass | 87.5% | 87.5% | none |
| not done | **100%** | 87.5% | none |
| fail | not run by me | 87.5% | none |
| no entry | not run by me | 87.5% | none |

**New ways to turn a result into "not run", or the reverse:**
- **"No defined form" is the only exception to section 8.** An ambient sequence that does not settle still becomes "not run" if a check failed, as I ruled. The row prints "worked out: cannot run".
- **One start alone cannot declare it.** That is now refused.
- **A column that failed checks 1 and 2 no longer covers others.** This can only withhold a score, and the reason is printed.
- **[limits] "No defined form" is a declaration.** A column could declare it falsely where its checks had failed. That would bring the family back for the other columns, at the cost of its own rows failing. The reason is printed on each row.
- **[limits] A mixed flow is still withheld.** If one F4 row has no form and its sibling has a real solve with no passed checks, F4 is left out for every column. This follows from SPEC section 8, and the title says "partial: F4 left out".

**My smaller points are also closed:**
- A malformed `ambient_null` is refused; I tried five forms.
- An absent row says "no answer given".
- A withheld row prints the status it had worked out.
- Absent reference models are named under every table.

## 2. DOES THE SPEC TEXT SAY WHAT THE SCRIPT DOES? YES.

| SPEC text | Test | Result |
|---|---|---|
| Finest-grid value of the first start, ordinary tolerance | start 1, its tight value and start 2 all different | start 1's finest value is scored |
| Order when smooth and rough fail differently | 6 x 6 outcomes on all 8 ΔU⁺ rows, 288 cases | 0 mismatches |
| Laminar smooth decides as much as laminar rough | in the same 288 cases | yes |
| Grid pair and two starts within the limit | Barros row, 0.99 and 1.01 of the limit on the starts, 0.99 on the grid | correct |
| Tighter tolerance within a tenth | 0.099 and 0.101 of the limit | correct |
| The difference must also meet it | each solve's starts 0.9 of the limit apart, in opposite directions | "not unique" |
| 25600 intervals, reached by doubling | 300/600 refused in the author's tests; a failed iteration on 2 intervals refused in mine | correct |
| Per row; sink tests use both quantities | read in the code | matches |

**Small differences, none of which moves a real row [minor]:**
- In the ΔU⁺ order, the second "cannot run" can never occur. Those rows have no ambient sequence, so "no defined form" is their only route to that status.
- The ΔU⁺ text says "within a tenth", while step 3 and the script say "less than a tenth". They differ only exactly at the limit.

**Section 12's entry** is accurate on the four readings and on its cause, and both cited judge reports are committed. It leaves out two things the amendment also added [minor]:
- the order of statuses when the two solves fail differently, which changes a label only, since all of them count as fail;
- the condition that the starting grid must reach 25600 by doubling, which decides whether an answer is accepted.

The repository records the owner's approval of "four wordings". I cannot tell from it whether the owner was shown these two additions.

## 3. LIMITS OF THE FREEZE
1. The script trusts what it is given. It does not open the section 8 logs, or check that failed iterations were real attempts, that a "no defined form" claim is true, or that sequences belong to the values.
2. The headline depends on the rows and columns supplied. Any "partial" mark or absent reference model must be quoted with the score.
3. All columns must be scored from one answers file that includes the reference columns, because second-code cover is counted within the file.
4. A refused file leaves no record. Refusals must be reported by whoever runs the script.
5. Side values may print as "none given". Such a table does not yet meet SPEC sections 4 and 5.
6. The solver branch, as I read it at 2d47d89, does not supply everything the scorer needs. The adapter must work out a status per row, test the smooth and rough solves separately, and return the coarse and tight values, `nut_max` and the sequences. This does not block the freeze, but it blocks the first real score.
7. A doubled-domain solve that keeps the same spacing could need more than 25600 intervals, and a failure there cannot be recorded at its true grid. This matters only for a row that settles at the finest grid.

**Record only, not blocking:** `scoring.md` still says this version "has not been read again". Correcting that does not touch the script. Any edit to `tools/b1d_score.py` itself, even a comment, changes the hash above and ends this ruling for the edited version.

**WHAT THE RESULT MAY CLAIM:** on complete, honest inputs, the script reproduces SPEC's statuses, scores and counts. It treats every column by the same rules, and it names what was left out and why.

**WHAT IT MAY NOT CLAIM:** that the solver is verified, that the declared checks took place, that a "1-D" label means all families are present, or that 1-D is checked off.

**NOT CHECKED:**
- Real solver output, and whether the strict ΔU⁺ limits can be reached.
- The solver branches since my first reading.
- The full rendered Markdown, line by line.
- `tools/check_repo.py`.
- The committed copies of my two reports beyond their opening lines.

I worked in my own detached worktree, now removed. No repository file was changed.
