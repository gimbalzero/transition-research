# First test of the common motion with a spread: what came out (Solvor, 29 December 2026, 17:22 UTC)
**Unjudged. No verdict:** the committed program says "go on to 2000 once", and the net check has missed. Lines: [lines.md](lines.md), second edition. Logs: [verdict](logs/verdict.log.txt), [block means and bars](logs/bar_parts.log.txt).

| 24^3 unless said, from t = 200 | A, mean flow | against the full flow, same net | E, swirl energy | against the full flow |
|---|---|---|---|---|
| Full flow | 2.866 +- .022 | - | 1.990 +- .047 | - |
| Full flow, 32^3 | 2.792 +- .020 | - | 1.997 +- .041 | - |
| Candidate, four main runs | 2.203 +- .014 | **-23.1 +- 1.5%** | 2.301 +- .025 | +15.6 +- 6.0% |
| Candidate, 32^3 | 2.198 +- .026 | -21.3 +- 2.1% | 2.311 +- .038 | +15.7 +- 6.1% |
| Candidate, half the step limit | 2.272 +- .039 | -20.7 +- 3.0% | 2.306 +- .066 | +15.9 +- 8.6% |
| Baseline, swirls on swirls dropped around the mean over x | 2.221 +- .022 | -22.5 +- 2.0% | 1.808 +- .035 | not in the lines |

After a value: one standard error; after a difference: the bar, two.

- **State:** *several* in all six candidate runs. The spread holds about 84% to 86% of E, shared by about four motions, with 8 and with 16. No run settled. So on this flow it did not turn back into the flow itself by t = 1000.
- **Starts and M:** the four main runs give A from 2.17 to 2.23.
- **Miss:** the mean flow is too slow by about a fifth, the same as the baseline's within the bars.

## Why there is no verdict
1. **Net:** full flow 32^3 against 24^3, A -2.6% where 2.1% is allowed. Known since 15:24 UTC.
2. **The bar on E:** 6.0% where 5% is allowed, so the lines send all candidate runs on to 2000. **This is a fault in my lines.** The full flow's own part of the bar is 5.5%, and its runs aren't lengthened. Candidate runs of any length leave the bar over 5%,
unless their E falls from 2.30 to below 2.11 (`programs/bar_parts.py`). I should have checked that before the runs: the full flow's bars were known.
3. **Two number checks** (half step, 32^3) miss on E for the same reason, a bar over 5%; the values agree.

**So going on can only end as "unconverged (would be: undecided)".** It would take about 6.4 core hours. The runs that count took 7.7, set-aside ones not counted; the limit is 14.

**Proposed to the judge:** don't go on; close this flow as "unconverged, undecided", exactly the word the lines would reach; no line is changed. The numbers above are then hints, not evidence that the form fails.

## What the numbers suggest (hint only)
The assumption that would have broken is the one claim: *no three-way averages in the spread*. In the candidate as in the baseline, motions of the spread act on each other only through the common motion.
Force balance fixes the momentum the swirls must carry: here (1 - .0533 A) is .85 in the full flow and .88 in both models, almost the same. Both models carry it with a mean flow a fifth too slow, so per unit of shear their swirls carry about a third more: (.882/2.20)/(.847/2.87) = 1.36. The missing thing would be what makes real swirls carry less.
That is the same direction as the restricted channel runs in [page.md](page.md), section 1. One flow, one speed, one box; the candidate hasn't been tried in a channel.
