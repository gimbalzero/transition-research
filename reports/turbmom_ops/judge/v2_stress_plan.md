JUDGE REPORT  mode=GATE (direction and honesty of a fit)  item=b1d/v2_stress_plan.md, sections 2 and 3  commit=d99c27a

**VERDICT: NOT TESTABLE. STOP.** The advice to stop is upheld, partly on other grounds than the page gives. No allowed option tests anything new about the physics.

## 1. Facts

Both logs reproduce byte for byte. My own tensor code, fit and made-up data agree with the page (only T-ID's audited data loader and its lower-end formula were reused).

| Set (real data, 1/Re trend) | χ²/dof | Slow-run penalty (limit 7.81) | Lower end | Ratio |
|---|---|---|---|---|
| Whole list | 1.54 | 24.7 | -0.86 | **1.85** |
| Without fast runs | 1.05 | 0, by construction | -0.73 | **1.50** |
| Whole list, S t ≥ 4.5 | 1.15 | 7.3 | -1.03 | 1.70 |
| Same, 1/Re² | 1.20 | **9.4** | -1.05 | 1.75 |

- `supports` **The two ratios are right.** The printed sets give 1.863 and 1.509. At P/ε = 1 they are 1.63 and 1.41, so the gap is 0.22, still above 0.15.
- `limits` **Only one of the two rotation measures crosses 0.15.** The lower end moves by 0.13. The page's answer leaves this out. The 0.15 was also set for movement along one interval, not between tables.
- `supports` **Made-up data, one true law, 16 sets per case.** The two tables differ by at most 0.14 at T-ID's errors and 0.27 at twice those. A gap of 0.35 never occurred in 96 sets, so it isn't chance under one law with these errors.
- `limits` **"Isn't a matter of noise" hides something.** In T-ID's own output the ratio moves by 0.26 along g5's interval without the fast runs. It isn't counted because g5 isn't "open". So the slow set leaves rotation loose by itself.
- `limits` **Shear number.** I get S k/ε = 19 at y⁺ 10 (Re_τ 5200), so the number is right, but the comparison means little. P/ε there is 1.7 against 3.4 to 4.7 in the fast run, b₁₂ is only -0.044, and viscous diffusion is half of ε. From y⁺ 30 outward S k/ε is 7 to 5, about the slow runs' range. It only rebuts "excluded because of shear number"; it doesn't show that the fast runs represent wall flow.
- `limits` **The other cut** has equal motivation and does give another set. It isn't equally good: with 1/Re² it is a MISFIT by T-ID's rule.
- `minor` "No honest way to choose is left" is too strong: B makes no choice of data.

## 2. The options

| | Honest? | Ruling |
|---|---|---|
| **A** Fast runs left out | **No** | Showing the failure doesn't disclose that it selected the data. Reopens only with a judged derivation that names the assumption and fixes the range of use from equations, or with a new source |
| **B** All runs, misfit declared | **Yes as a choice of data** | Still barred: stop S1 of the fit plan (MISFIT: no constants, plan stops) has fired, and so has S3 (g1\* ends on its bound). Research rule 6 is unmet. Lifting a stop after it fired needs a new reason, and none is given |
| **C** Published pressure constants | **Honest if named "published model, wall constants refitted"** | **Not admissible as our version, which the page misses.** The fit plan says of a MISFIT: "the published set isn't put in its place". SSG's rapid terms were partly fitted to rotating shear, which SPEC's calibration list excludes |
| **D** A and B both registered | **No, because it contains A** | See below |
| **E** Stop | **Yes** | Must not be reported as a refutation |

**On D.** Two registered versions, each scored once, don't break SPEC's wording. But the register keeps a best count, so the better one wins by default, and that is choosing on the test. It would also count as two versions, each needing its own Entry. It isn't a clean way to carry an ambiguity either: these aren't two ends of one valid interval, but a misfit and a selected set.

`decides` The fifth decision never says whether the fast runs are in the fit or only in the table. That is the fork between A and B.

## 3. Does T-ID's wording bind a new plan?

**Yes.**
- The audit says "a new fit", not "T-ID".
- The third-direction ruling applied it to a later version, and the third decision adopted "no refit on a trimmed list".

The coordinator has the authority to change it, but not on this ground: the outcome is known and nothing new has been learned. A judged plan can't cure that. Only the two things named under A can.

## 4. Outer constants

**They don't stop the plan by themselves.**
- α and β: an earlier gate allowed them to be held, with β's miss on decay declared. The growing-shear miss is also real (2.09 against 1.28 to 1.84) and would have to be declared too.
- σ and σ_d: allowed as "assumed: one κ in both sets", not as fitted.
- `limits` They do bar any claim on the five free-shear rows. If they were *fitted*, the decision's identifiability stop would apply. How far they move wall rows is unknown.

## 5. What would each show beyond the published constants?

- **A:** nothing usable. A pass under rotation couldn't be told from a lucky cut.
- **B:** how many rows one compromise set passes. That is a number, not evidence: a pass has no explanation and a fail was already expected.
- **C:** nothing. Plain friction is calibration.
- **D:** how far the score depends on the cut. Off-row solves would show that without a score.

## 6. Ruling

**Stop. Don't write the remaining points.** Word for word:

> "No version was fitted or scored. One constant set of this linear pressure form didn't follow our list's shear flows within errors we chose, and the set obtained without the fast runs answers rotation differently (stress ratio 1.51 against 1.86), so any refit's answer under rotation would rest on a choice of data made with the outcome known. This does not show that Reynolds-stress models fail, that fast shear is the cause, or that any benchmark row is out of reach."

**MAY CLAIM:** the two sets differ by more than chance under one law; no refit is admissible now.

**MAY NOT CLAIM:** that the class is refuted; that the constants can't be identified in principle; that the fast runs represent wall flow; that the 0.35 carries over to channel friction.

**NOT CHECKED**
- The source papers; friction under either set; how D, κ and σ move rows; the diffusion estimate from the energy budget.
- The published model's own S k/ε near the wall.
- `tools/verify_logs.py` itself: I ran the scripts directly and compared the output.
- Fewer constants, by my own code (rerun only).

**DISCLOSURES**
- My fits on cut data (14, both trends) are diagnosis. They may not choose data or constants.
- I saw the table by family and the known results quoted in SPEC section 9. No scores file, sealed, injection or stationary-shear data were opened, no flow was solved, and nothing was committed.
- Scripts and output: /tmp/claude-0/s/755704392552/scratchpad/plan.ricqDc (`s/own.py`, `s/real.py`, `s/made.py`, `real.txt`, `made.txt`).
