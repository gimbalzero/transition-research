# First test of the common motion with a spread: what came out (Solvor, 29 December 2026)
**Judged: [audit](../../judge/v4_first_test_audit.md), its wordings bind.** Outcome by the [lines](lines.md): **"unconverged (would be: form stopped)".** The form is neither stopped nor cleared.
Replay: `python programs/verdict.py logs/rows` ([log](logs/verdict.log.txt)); [block means](logs/bar_parts.log.txt).

## Correction, 17:26 UTC, made after the results were seen
| | Bar on d_E | Number checks on E | Word |
|---|---|---|---|
| First program ([log](logs/verdict_first_program.log.txt)) | 6.0% | "not passed" | go on to 2000 once |
| Corrected, one line of `programs/verdict.py` | 1.2% | agree | unconverged (would be: form stopped) |

**Mistake, mine:** the bar on E took the total energy and A as independent. They rise and fall together (correlation .73 to .99 in the runs), and E = total less A^2/4. The lines define E itself, block by block.
The test cases couldn't show it: they were built with a constant A. The first version of this page blamed the lines ("a bar no run can shrink") and proposed to close the test as "undecided". Both are withdrawn; the lines were sound there.

## Numbers
| 24^3 unless said, from t = 200 | A, mean flow | against the full flow, same net | E, swirl energy | against the full flow |
|---|---|---|---|---|
| Full flow | 2.866 +- .022 | - | 1.987 +- .008 | - |
| Full flow, 32^3 | 2.792 +- .020 | - | 1.994 +- .010 | - |
| Candidate, four main runs | 2.203 +- .014 | -23.1 +- 1.5% | 2.299 +- .008 | +15.7 +- 1.2% |
| Candidate, 32^3 | 2.198 +- .026 | -21.3 +- 2.1% | 2.310 +- .020 | +15.8 +- 2.3% |
| Candidate, half the step limit | 2.272 +- .039 | -20.7 +- 3.0% | 2.304 +- .012 | +16.0 +- 1.5% |
| Baseline, swirls on swirls dropped around the mean over x | 2.221 +- .022 | -22.5 +- 2.0% | 1.806 +- .008 | -9% |

After a value: one standard error; after a difference: the bar, two.

## What may be said
- In this one forced box, up to t = 1000, the candidate **didn't turn back into the flow itself**: the spread stayed shared by several motions, an effective number of about four, in all six runs. The starts share one first mean flow; 16 motions were run once.
- Its mean flow was **about a fifth too slow**, not distinguishable from the baseline's miss. It passes the 20% line by 1.6 points only, and falls short of it on 32^3 (21.3 less 2.1). **Not yet evidence that the form fails.**
- Not shown: that the two models lack the same thing. In energy they miss in opposite directions. "A third more momentum per unit of shear" only restates the miss in A.
- Net: full flow 32^3 against 24^3, A -2.6% where 2.1% is allowed.

## The repeat on 32^3 with the full flow on 48^3: NOT RUN, a stated departure from the lines
The lines ask for it after this word. **Decision (Solvor, 29 December, results seen):** not now.
- *Reason:* the two words it can realistically end in, "form stopped" and "undecided", lead to the same step: no more work on this form unless a physical claim supplies what its spread lacks. I estimate 25 to 30 core hours for that.
- *What it leaves:* the form is parked, neither stopped nor cleared, and nobody may quote this test as either. The repeat can be made whenever someone needs the answer; a judge opens its gate first.
